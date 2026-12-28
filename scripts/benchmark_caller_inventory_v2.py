#!/usr/bin/env python3
from __future__ import annotations

import ast
import hashlib
import json
import subprocess
from pathlib import Path

TARGETS = (
    "analysis/real_lorenz_benchmark.py",
    "analysis/adversarial_noise_test.py",
    "analysis/structural_intelligence_test.py",
    "analysis/real_chaotic_benchmark.py",
    "analysis/lorenz96_benchmark.py",
    "analysis/archive/non_evidence/lorenz96_patch_legacy.py",
)

MAX_FILE_BYTES = 2 * 1024 * 1024
SELF_PATH = "scripts/benchmark_caller_inventory_v2.py"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def module_name(path: str) -> str:
    return path[:-3].replace("/", ".") if path.endswith(".py") else path


def normalize_path(value: str) -> str:
    value = value.replace("\\", "/").strip()
    while value.startswith("./"):
        value = value[2:]
    return value


def target_for_value(value: str) -> str | None:
    normalized = normalize_path(value)
    dotted = normalized[:-3].replace("/", ".") if normalized.endswith(".py") else normalized

    for target in TARGETS:
        if normalized == target or dotted == module_name(target):
            return target
    return None


def classify_path(path: str) -> str:
    if path in TARGETS:
        return "target_implementation"
    if path.startswith(".github/workflows/"):
        return "workflow"
    if path.startswith("tests/"):
        return "test"
    if path.startswith("analysis/archive/non_evidence/"):
        return "archived_non_evidence"
    if path.startswith("docs/") or path.endswith((".md", ".rst")):
        return "documentation"
    if path.endswith((".py", ".js", ".ts", ".yml", ".yaml", ".sh")):
        return "source_or_configuration"
    return "other"


def dotted_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        prefix = dotted_name(node.value)
        return f"{prefix}.{node.attr}" if prefix else node.attr
    return ""


def literal_string(node: ast.AST) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def is_static_command(node: ast.AST) -> bool:
    if isinstance(node, ast.Constant):
        return isinstance(node.value, str)
    if isinstance(node, (ast.List, ast.Tuple)):
        return all(
            isinstance(item, ast.Constant)
            and isinstance(item.value, str)
            for item in node.elts
        )
    return False


def resolve_from_module(relative_path: str, node: ast.ImportFrom) -> str:
    if node.level == 0:
        return node.module or ""

    current_module = module_name(relative_path)
    package_parts = current_module.split(".")[:-1]
    keep = max(0, len(package_parts) - (node.level - 1))
    prefix = package_parts[:keep]

    if node.module:
        prefix.extend(node.module.split("."))

    return ".".join(prefix)


def scan_python_source(source: str, relative_path: str):
    matches = []
    unresolved = []
    parse_error = None

    try:
        tree = ast.parse(source, filename=relative_path)
    except SyntaxError as exc:
        return matches, unresolved, {
            "path": relative_path,
            "line": exc.lineno,
            "reason": "syntax_error",
            "message": exc.msg,
        }

    def add(target, node, kind, detail):
        matches.append({
            "target": target,
            "path": relative_path,
            "line": getattr(node, "lineno", None),
            "kind": kind,
            "detail": detail,
            "category": classify_path(relative_path),
        })

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                target = target_for_value(alias.name)
                if target:
                    add(target, node, "static_import", alias.name)

        elif isinstance(node, ast.ImportFrom):
            base = resolve_from_module(relative_path, node)
            target = target_for_value(base)
            if target:
                add(target, node, "static_from_import", base)

            for alias in node.names:
                combined = f"{base}.{alias.name}" if base else alias.name
                target = target_for_value(combined)
                if target:
                    add(target, node, "static_from_import", combined)

        elif isinstance(node, ast.Call):
            name = dotted_name(node.func)
            first = node.args[0] if node.args else None
            first_literal = literal_string(first) if first is not None else None

            if name in ("importlib.import_module", "__import__"):
                target = target_for_value(first_literal) if first_literal else None
                if target:
                    add(target, node, "literal_dynamic_import", first_literal)
                elif first is not None:
                    unresolved.append({
                        "path": relative_path,
                        "line": node.lineno,
                        "kind": "dynamic_import_argument",
                        "call": name,
                    })

            elif name in ("runpy.run_module", "runpy.run_path"):
                target = target_for_value(first_literal) if first_literal else None
                if target:
                    add(target, node, "runpy_execution_reference", first_literal)
                elif first is not None:
                    unresolved.append({
                        "path": relative_path,
                        "line": node.lineno,
                        "kind": "dynamic_runpy_argument",
                        "call": name,
                    })

            elif (
                name in (
                    "subprocess.run",
                    "subprocess.Popen",
                    "subprocess.call",
                    "subprocess.check_call",
                    "subprocess.check_output",
                    "os.system",
                )
                or name.startswith("os.exec")
                or name.startswith("os.spawn")
            ):
                literals = [
                    item.value for item in ast.walk(node)
                    if isinstance(item, ast.Constant)
                    and isinstance(item.value, str)
                ]
                found = False
                for value in literals:
                    target = target_for_value(value)
                    if target:
                        add(target, node, "process_execution_reference", value)
                        found = True
                
                if not found and first is not None and not is_static_command(first):
                    unresolved.append({
                        "path": relative_path,
                        "line": node.lineno,
                        "kind": "dynamic_process_command",
                        "call": name,
                    })

        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            target = target_for_value(node.value)
            if target:
                add(target, node, "literal_target_reference", node.value)

    matches.sort(key=lambda x: (
        x["target"], x["path"], x["line"] or 0, x["kind"], x["detail"]
    ))
    unresolved.sort(key=lambda x: (
        x["path"], x["line"] or 0, x["kind"]
    ))
    return matches, unresolved, parse_error


def scan_text_references(text: str, relative_path: str):
    matches = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for target in TARGETS:
            tokens = (target, module_name(target))
            for token in tokens:
                if token.casefold() in line.casefold():
                    matches.append({
                        "target": target,
                        "path": relative_path,
                        "line": line_number,
                        "kind": "textual_reference",
                        "detail": token,
                        "category": classify_path(relative_path),
                    })
    return matches


def git_output(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.rstrip("\n")


def main():
    root = Path(__file__).resolve().parents[1]
    commit = git_output(root, "rev-parse", "HEAD")
    branch = git_output(root, "branch", "--show-current")

    tracked = [
        item for item in git_output(root, "ls-files", "-z").split("\0")
        if item
    ]

    missing = [target for target in TARGETS if target not in tracked]
    if missing:
        raise SystemExit("Missing tracked targets: " + ", ".join(missing))

    target_hashes = {
        target: sha256_bytes((root / target).read_bytes())
        for target in TARGETS
    }

    matches = []
    unresolved = []
    parse_errors = []
    skipped = []
    scanned_python = 0
    scanned_text = 0

    for relative in tracked:
        if relative == SELF_PATH:
            continue

        path = root / relative

        if path.is_symlink() or not path.is_file():
            skipped.append({"path": relative, "reason": "symlink_or_not_regular"})
            continue

        try:
            if path.stat().st_size > MAX_FILE_BYTES:
                skipped.append({"path": relative, "reason": "over_size_limit"})
                continue
            raw = path.read_bytes()
            if b"\0" in raw:
                skipped.append({"path": relative, "reason": "binary"})
                continue
            content = raw.decode("utf-8")
        except UnicodeDecodeError:
            skipped.append({"path": relative, "reason": "non_utf8"})
            continue
        except OSError as exc:
            skipped.append({
                "path": relative,
                "reason": f"read_error:{type(exc).__name__}",
            })
            continue

        scanned_text += 1

        if relative.endswith(".py"):
            scanned_python += 1
            found, unknown, error = scan_python_source(content, relative)
            matches.extend(found)
            unresolved.extend(unknown)
            if error:
                parse_errors.append(error)
        else:
            matches.extend(scan_text_references(content, relative))

    matches.sort(key=lambda x: (
        x["target"], x["path"], x["line"] or 0, x["kind"]
    ))

    if parse_errors:
        completeness = "INCOMPLETE_PARSE_ERRORS"
    elif unresolved:
        completeness = "INCOMPLETE_DYNAMIC_EXECUTION"
    else:
        completeness = "BOUNDED_STATIC_INVENTORY_ONLY"

    report = {
        "schema": "HCM_BENCHMARK_CALLER_INVENTORY_V2",
        "commit": commit,
        "branch": branch,
        "scan_scope": "git_tracked_files",
        "tracked_files_total": len(tracked),
        "scanned_text_files": scanned_text,
        "scanned_python_files": scanned_python,
        "skipped_files": skipped,
        "target_file_sha256": target_hashes,
        "match_count": len(matches),
        "matches": matches,
        "unresolved_dynamic_sites": unresolved,
        "parse_errors": parse_errors,
        "completeness_status": completeness,
        "limitations": [
            "Static inventory only; not a complete call graph.",
            "Computed imports, reflection, generated code, external consumers, "
            "and runtime-only calls may remain undetected.",
            "No target benchmark module is imported or executed.",
            "No network access or repository mutation is performed.",
        ],
    }

    output_dir = root / "artifacts"
    output_dir.mkdir(exist_ok=True)
    output = output_dir / "benchmark_caller_inventory_v2.json"
    output.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "schema": report["schema"],
        "commit": commit,
        "branch": branch,
        "tracked_files_total": len(tracked),
        "scanned_text_files": scanned_text,
        "scanned_python_files": scanned_python,
        "matches": len(matches),
        "unresolved_dynamic_sites": len(unresolved),
        "parse_errors": len(parse_errors),
        "completeness_status": completeness,
        "artifact": "artifacts/benchmark_caller_inventory_v2.json",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
