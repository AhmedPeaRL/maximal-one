#!/usr/bin/env python3
"""Conservative static inventory of possible callers of quarantined benchmarks.

This tool never imports or executes target benchmark modules. It scans Git-tracked
text files and reports literal references plus unresolved dynamic execution sites.
It is not a complete call graph, sandbox, or proof of runtime non-execution.
"""
from __future__ import annotations

import ast
import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

TARGETS = (
    "analysis/real_lorenz_benchmark.py",
    "analysis/adversarial_noise_test.py",
    "analysis/structural_intelligence_test.py",
    "analysis/real_chaotic_benchmark.py",
    "analysis/lorenz96_benchmark.py",
    "analysis/archive/non_evidence/lorenz96_patch_legacy.py",
)
MAX_FILE_BYTES = 2 * 1024 * 1024
SELF_PATHS = {
    "scripts/benchmark_caller_inventory_v3.py",
    "tests/test_benchmark_caller_inventory_v3.py",
}

# Names whose calls may launch code or import modules. Alias resolution is
# deliberately conservative and file-local; unresolved forms remain visible.
SUBPROCESS_FUNCS = {"run", "Popen", "call", "check_call", "check_output"}
OS_FUNCS = {"system", "popen", "popen2", "popen3", "popen4"}
IMPORT_FUNCS = {"import_module", "__import__"}
RUNPY_FUNCS = {"run_path", "run_module"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def normalize(value: str) -> str:
    value = value.replace("\\", "/").strip()
    while value.startswith("./"):
        value = value[2:]
    return value


def target_for(value: str) -> str | None:
    value = normalize(value)
    dotted = value[:-3].replace("/", ".") if value.endswith(".py") else value
    for target in TARGETS:
        if value == target or dotted == target[:-3].replace("/", "."):
            return target
    return None


def dotted(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        left = dotted(node.value)
        return f"{left}.{node.attr}" if left else node.attr
    return ""


def literal_strings(node: ast.AST) -> list[str] | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, (ast.List, ast.Tuple)):
        out: list[str] = []
        for item in node.elts:
            if not isinstance(item, ast.Constant) or not isinstance(item.value, str):
                return None
            out.append(item.value)
        return out
    return None


def source_kind(path: str) -> str:
    if path in TARGETS:
        return "target_implementation"
    if path.startswith(".github/workflows/"):
        return "workflow"
    if path.startswith("tests/"):
        return "test"
    if path.startswith("docs/") or path.endswith((".md", ".rst")):
        return "documentation"
    if path.startswith("analysis/archive/non_evidence/"):
        return "archived_non_evidence"
    return "source_or_configuration"


class AliasScanner(ast.NodeVisitor):
    def __init__(self, path: str):
        self.path = path
        self.aliases: dict[str, str] = {}
        self.matches: list[dict[str, Any]] = []
        self.unresolved: list[dict[str, Any]] = []

    def resolve(self, name: str) -> str:
        # Resolve exact aliases and module-prefix aliases (e.g. sp.run where
        # sp was imported as subprocess). Longest matching prefix wins.
        seen: set[str] = set()
        while name and name not in seen:
            seen.add(name)
            if name in self.aliases:
                name = self.aliases[name]
                continue
            parts = name.split(".")
            replaced = False
            for index in range(len(parts) - 1, 0, -1):
                prefix = ".".join(parts[:index])
                if prefix in self.aliases:
                    name = self.aliases[prefix] + "." + ".".join(parts[index:])
                    replaced = True
                    break
            if not replaced:
                break
        return name

    def add_match(self, kind: str, target: str, node: ast.AST, detail: str = "") -> None:
        self.matches.append({
            "path": self.path, "line": getattr(node, "lineno", 1),
            "kind": kind, "target": target, "detail": detail,
            "category": source_kind(self.path),
        })

    def add_unresolved(self, kind: str, call: str, node: ast.AST, detail: str = "") -> None:
        self.unresolved.append({
            "path": self.path, "line": getattr(node, "lineno", 1),
            "kind": kind, "call": call, "detail": detail,
        })

    def visit_Import(self, node: ast.Import) -> None:
        for item in node.names:
            bound = item.asname or item.name.split(".")[0]
            self.aliases[bound] = item.name if item.asname else item.name.split(".")[0]
            target = target_for(item.name)
            if target:
                self.add_match("static_import", target, node, item.name)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        module = node.module or ""
        for item in node.names:
            bound = item.asname or item.name
            full = f"{module}.{item.name}" if module else item.name
            self.aliases[bound] = full
            target = target_for(full)
            if target:
                self.add_match("static_from_import", target, node, full)

    def visit_Assign(self, node: ast.Assign) -> None:
        value = node.value
        rhs = dotted(value)
        if isinstance(value, ast.Call) and dotted(value.func) == "getattr" and len(value.args) >= 2:
            base = dotted(value.args[0])
            attr = value.args[1]
            if isinstance(attr, ast.Constant) and isinstance(attr.value, str):
                rhs = f"{self.resolve(base)}.{attr.value}"
        if rhs:
            rhs = self.resolve(rhs)
            for target_node in node.targets:
                if isinstance(target_node, ast.Name):
                    self.aliases[target_node.id] = rhs
        self.generic_visit(node)

    def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
        if isinstance(node.target, ast.Name) and node.value is not None:
            rhs = dotted(node.value)
            if rhs:
                self.aliases[node.target.id] = self.resolve(rhs)
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        raw = dotted(node.func)
        call = self.resolve(raw)
        # Resolve a call through getattr(module, "func") even if it is inline.
        if isinstance(node.func, ast.Call) and dotted(node.func.func) == "getattr" and len(node.func.args) >= 2:
            base = self.resolve(dotted(node.func.args[0]))
            attr = node.func.args[1]
            if isinstance(attr, ast.Constant) and isinstance(attr.value, str):
                call = f"{base}.{attr.value}"

        # Imports: importlib.import_module, imported aliases, __import__.
        if call in {"importlib.import_module", "__import__"} or call.endswith(".__import__") or call.endswith(".import_module"):
            arg = node.args[0] if node.args else None
            if arg is not None and isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                target = target_for(arg.value)
                if target:
                    self.add_match("literal_dynamic_import", target, node, arg.value)
            else:
                self.add_unresolved("dynamic_import_argument", call, node)

        # runpy execution references.
        if call in {"runpy.run_path", "runpy.run_module"} or call.endswith(".run_path") or call.endswith(".run_module"):
            arg = node.args[0] if node.args else None
            if arg is not None and isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                target = target_for(arg.value)
                if target:
                    self.add_match("runpy_execution_reference", target, node, arg.value)
            else:
                self.add_unresolved("dynamic_runpy_argument", call, node)

        # Process execution: subprocess aliases and os.system/popen aliases.
        leaf = call.rsplit(".", 1)[-1]
        is_subprocess = "." in call and call.split(".")[-2] == "subprocess" and leaf in SUBPROCESS_FUNCS
        is_os = "." in call and call.split(".")[-2] == "os" and leaf in OS_FUNCS
        if is_subprocess or is_os:
            arg = node.args[0] if node.args else None
            values = literal_strings(arg) if arg is not None else None
            if values is None:
                self.add_unresolved("dynamic_process_command", call, node)
            else:
                found = False
                for value in values:
                    # For argv arrays, check every literal element. For a shell
                    # command string, detect target path/module substrings.
                    target = target_for(value)
                    if target is None:
                        for candidate in TARGETS:
                            dotted_candidate = candidate[:-3].replace("/", ".")
                            if candidate in value or dotted_candidate in value:
                                target = candidate
                                break
                    if target:
                        self.add_match("process_execution_reference", target, node, value)
                        found = True
                if not found and isinstance(arg, ast.Constant) and isinstance(arg.value, str) and any(x in arg.value for x in ("$", "{", "+")):
                    self.add_unresolved("dynamic_process_command", call, node, "command string contains interpolation or composition markers")

        # Dynamic execution primitives are unresolved unless the code string is literal.
        if call in {"eval", "exec", "compile", "builtins.eval", "builtins.exec", "builtins.compile"}:
            arg = node.args[0] if node.args else None
            if not isinstance(arg, ast.Constant) or not isinstance(arg.value, str):
                self.add_unresolved("dynamic_code_execution", call, node)

        self.generic_visit(node)


def scan_python(path: str, text: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str | None]:
    try:
        tree = ast.parse(text, filename=path)
    except SyntaxError as exc:
        return [], [], f"{exc.__class__.__name__}: {exc.msg} at line {exc.lineno}"
    scanner = AliasScanner(path)
    scanner.visit(tree)
    return scanner.matches, scanner.unresolved, None


def main() -> int:
    root = Path.cwd()
    listing = subprocess.run(["git", "ls-files", "-z"], check=True, capture_output=True).stdout
    paths = sorted(p.decode("utf-8", "surrogateescape") for p in listing.split(b"\0") if p)
    matches: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    parse_errors: list[dict[str, str]] = []
    target_hashes: dict[str, str] = {}
    scanned_text = 0
    scanned_python = 0
    skipped: list[dict[str, str]] = []

    for rel in paths:
        path = Path(rel)
        if rel in SELF_PATHS:
            continue
        candidate = root / path
        if candidate.is_symlink():
            skipped.append({"path": rel, "reason": "symlink_not_followed"})
            continue
        try:
            data = candidate.read_bytes()
        except OSError as exc:
            skipped.append({"path": rel, "reason": f"read_error: {exc.__class__.__name__}"})
            continue
        if len(data) > MAX_FILE_BYTES:
            skipped.append({"path": rel, "reason": "over_size_limit"})
            continue
        if b"\0" in data:
            skipped.append({"path": rel, "reason": "binary_content"})
            continue
        try:
            source = data.decode("utf-8")
        except UnicodeDecodeError:
            skipped.append({"path": rel, "reason": "non_utf8"})
            continue
        scanned_text += 1
        if rel in TARGETS:
            target_hashes[rel] = sha256(data)
        if path.suffix.lower() == ".py":
            scanned_python += 1
            found, dynamic, error = scan_python(rel, source)
            matches.extend(found)
            unresolved.extend(dynamic)
            if error:
                parse_errors.append({"path": rel, "error": error})
        # Text-only references are retained as context, not treated as callers.
        for line_no, line in enumerate(source.splitlines(), 1):
            for target in TARGETS:
                if target in line and not any(m["path"] == rel and m["line"] == line_no and m["target"] == target for m in matches):
                    matches.append({"path": rel, "line": line_no, "kind": "textual_reference", "target": target, "detail": line.strip()[:240], "category": source_kind(rel)})

    head = subprocess.run(["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
    branch = subprocess.run(["git", "branch", "--show-current"], check=True, capture_output=True, text=True).stdout.strip()
    payload = {
        "schema": "HCM_BENCHMARK_CALLER_INVENTORY_V3",
        "branch": branch,
        "commit": head,
        "completeness_status": "INCOMPLETE_DYNAMIC_EXECUTION" if unresolved or parse_errors or skipped else "STATIC_SCAN_COMPLETE_WITH_RUNTIME_LIMITATIONS",
        "scan_scope": "git_tracked_text_files",
        "tracked_files_total": len(paths),
        "scanned_text_files": scanned_text,
        "scanned_python_files": scanned_python,
        "skipped_files": skipped,
        "parse_errors": parse_errors,
        "match_count": len(matches),
        "matches": sorted(matches, key=lambda x: (x["path"], x["line"], x["kind"], x["target"])),
        "unresolved_dynamic_sites_count": len(unresolved),
        "unresolved_dynamic_sites": sorted(unresolved, key=lambda x: (x["path"], x["line"], x["kind"])),
        "target_file_sha256": target_hashes,
        "limitations": [
            "Static AST and text inventory only; not a complete call graph or runtime trace.",
            "Alias propagation is conservative and file-local; control-flow and scope-sensitive dataflow are not fully modeled.",
            "Reflection, monkey-patching, computed imports, generated code, native extensions, multiprocessing, ctypes, other unmodeled process APIs, external consumers, and runtime-only dispatch may remain undetected.",
            "Dynamic execution sites remain unresolved and must not be interpreted as safe.",
            "No quarantined benchmark target is imported or executed; no network access or repository mutation is performed.",
        ],
    }
    out = root / "artifacts" / "benchmark_caller_inventory_v3.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({k: payload[k] for k in ("schema", "branch", "commit", "completeness_status", "tracked_files_total", "scanned_text_files", "scanned_python_files", "match_count", "unresolved_dynamic_sites_count", "parse_errors", "skipped_files")}, indent=2))
    return 0 if not parse_errors and not skipped else 2


if __name__ == "__main__":
    raise SystemExit(main())
