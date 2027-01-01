#!/usr/bin/env python3
"""Budgeted, conservative static inventory of possible benchmark callers.

This tool never imports or executes target benchmark modules. It scans Git-tracked
text files and reports literal references plus unresolved dynamic execution sites.
It is not a complete call graph, sandbox, or proof of runtime non-execution.
A budget-limited or otherwise incomplete scan always writes a JSON report and exits
non-zero so that CI can preserve the partial evidence without implying completeness.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import stat
import subprocess
import time
import os
from pathlib import Path, PurePosixPath
from typing import Any, Callable

TARGETS = (
    "analysis/real_lorenz_benchmark.py",
    "analysis/adversarial_noise_test.py",
    "analysis/structural_intelligence_test.py",
    "analysis/real_chaotic_benchmark.py",
    "analysis/lorenz96_benchmark.py",
    "analysis/archive/non_evidence/lorenz96_patch_legacy.py",
)
DEFAULT_MAX_FILE_BYTES = 2 * 1024 * 1024
DEFAULT_MAX_TOTAL_BYTES = 64 * 1024 * 1024
DEFAULT_MAX_SECONDS = 180.0
SELF_PATHS = {
    "scripts/benchmark_caller_inventory_v3.py",
    "tests/test_benchmark_caller_inventory_v3.py",
}
SUBPROCESS_FUNCS = {"run", "Popen", "call", "check_call", "check_output"}
OS_FUNCS = {"system", "popen", "popen2", "popen3", "popen4"}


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
        values: list[str] = []
        for item in node.elts:
            if not isinstance(item, ast.Constant) or not isinstance(item.value, str):
                return None
            values.append(item.value)
        return values
    return None


def partial_literal_strings(
    node: ast.AST | None,
) -> tuple[list[tuple[int, str]], list[dict[str, Any]]]:
    """Return known string arguments and preserve every dynamic position."""
    if node is None:
        return [], [{"index": 0, "expression_type": "MissingArgument"}]

    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [(0, node.value)], []

    if isinstance(node, (ast.List, ast.Tuple)):
        values: list[tuple[int, str]] = []
        dynamic: list[dict[str, Any]] = []

        for index, item in enumerate(node.elts):
            if isinstance(item, ast.Constant) and isinstance(item.value, str):
                values.append((index, item.value))
            else:
                dynamic.append({
                    "index": index,
                    "expression_type": type(item).__name__,
                })

        return values, dynamic

    return [], [{
        "index": 0,
        "expression_type": type(node).__name__,
    }]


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
    """Small file-local alias scanner; unresolved dynamic forms stay unresolved."""

    def __init__(self, path: str):
        self.path = path
        self.aliases: dict[str, str] = {}
        self.matches: list[dict[str, Any]] = []
        self.unresolved: list[dict[str, Any]] = []

    def resolve(self, name: str) -> str:
        expanded_aliases: set[str] = set()

        while name:
            if name in self.aliases and name not in expanded_aliases:
                expanded_aliases.add(name)
                replacement = self.aliases[name]

                if replacement == name:
                    break

                name = replacement
                continue

            parts = name.split(".")
            replaced = False

            for index in range(len(parts) - 1, 0, -1):
                prefix = ".".join(parts[:index])

                if (
                    prefix in self.aliases
                    and prefix not in expanded_aliases
                ):
                    expanded_aliases.add(prefix)

                    suffix = ".".join(parts[index:])
                    replacement = self.aliases[prefix]
                    next_name = (
                        f"{replacement}.{suffix}"
                        if suffix
                        else replacement
                    )

                    if next_name == name:
                        break

                    name = next_name
                    replaced = True
                    break

            if not replaced:
                break

        return name

    def add_match(self, kind: str, target: str, node: ast.AST, detail: str = "") -> None:
        self.matches.append({
            "path": self.path,
            "line": getattr(node, "lineno", 1),
            "kind": kind,
            "target": target,
            "detail": detail,
            "category": source_kind(self.path),
        })

    def add_unresolved(
        self,
        kind: str,
        call: str,
        node: ast.AST,
        detail: str = "",
        dynamic_arguments: list[dict[str, Any]] | None = None,
    ) -> None:
        record = {
            "path": self.path,
            "line": getattr(node, "lineno", 1),
            "kind": kind,
            "call": call,
            "detail": detail,
        }
        if dynamic_arguments is not None:
            record["dynamic_arguments"] = dynamic_arguments
        self.unresolved.append(record)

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
        call = self.resolve(dotted(node.func))
        if isinstance(node.func, ast.Call) and dotted(node.func.func) == "getattr" and len(node.func.args) >= 2:
            base = self.resolve(dotted(node.func.args[0]))
            attr = node.func.args[1]
            if isinstance(attr, ast.Constant) and isinstance(attr.value, str):
                call = f"{base}.{attr.value}"

        if call in {"importlib.import_module", "__import__"} or call.endswith(".import_module") or call.endswith(".__import__"):
            arg = node.args[0] if node.args else None
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                target = target_for(arg.value)
                if target:
                    self.add_match("literal_dynamic_import", target, node, arg.value)
            else:
                self.add_unresolved("dynamic_import_argument", call, node)

        if call in {"runpy.run_path", "runpy.run_module"} or call.endswith(".run_path") or call.endswith(".run_module"):
            arg = node.args[0] if node.args else None
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                target = target_for(arg.value)
                if target:
                    self.add_match("runpy_execution_reference", target, node, arg.value)
            else:
                self.add_unresolved("dynamic_runpy_argument", call, node)

        leaf = call.rsplit(".", 1)[-1]
        is_subprocess = "." in call and call.split(".")[-2] == "subprocess" and leaf in SUBPROCESS_FUNCS
        is_os = "." in call and call.split(".")[-2] == "os" and leaf in OS_FUNCS
        if is_subprocess or is_os:
            arg = node.args[0] if node.args else None

            if arg is None:
                accepted_keywords = (
                    {"args"} if is_subprocess
                    else {"command", "cmd"}
                )

                arg = next(
                    (
                        keyword.value
                        for keyword in node.keywords
                        if keyword.arg in accepted_keywords
                    ),
                    None,
                )

            values, dynamic_arguments = partial_literal_strings(arg)

            shell_keyword = next(
                (
                    keyword
                    for keyword in node.keywords
                    if keyword.arg == "shell"
                ),
                None,
            )

            if (
                is_subprocess
                and shell_keyword is not None
                and not (
                    isinstance(shell_keyword.value, ast.Constant)
                    and isinstance(shell_keyword.value.value, bool)
                )
            ):
                self.add_unresolved(
                    "dynamic_process_shell_mode",
                    call,
                    node,
                    "shell mode is not a literal boolean",
                )

            found = False

            for index, value in values:
                target = target_for(value)
                if target is None:
                    for candidate in TARGETS:
                        dotted_candidate = candidate[:-3].replace("/", ".")
                        if candidate in value or dotted_candidate in value:
                            target = candidate
                            break

                if target:
                    self.add_match(
                        "process_execution_reference",
                        target,
                        node,
                        f"argv[{index}]={value}",
                    )
                    found = True

            if dynamic_arguments:
                self.add_unresolved(
                    "dynamic_process_command",
                    call,
                    node,
                    "command contains non-literal argument elements",
                    dynamic_arguments,
                )
            elif (
                not found
                and isinstance(arg, ast.Constant)
                and isinstance(arg.value, str)
                and any(x in arg.value for x in ("$", "{", "+"))
            ):
                self.add_unresolved(
                    "dynamic_process_command",
                    call,
                    node,
                    "command string contains interpolation or composition markers",
                )

        if call in {"eval", "exec", "compile", "builtins.eval", "builtins.exec", "builtins.compile"}:
            arg = node.args[0] if node.args else None
            if not isinstance(arg, ast.Constant) or not isinstance(arg.value, str):
                self.add_unresolved("dynamic_code_execution", call, node)

        self.generic_visit(node)


def scan_python(path: str, text: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str | None]:
    try:
        tree = ast.parse(text, filename=path)
    except SyntaxError as exc:
        return [], [], f"SyntaxError: {exc.msg} at line {exc.lineno}"
    scanner = AliasScanner(path)
    scanner.visit(tree)
    return scanner.matches, scanner.unresolved, None


def _safe_regular_file(root: Path, rel: str) -> tuple[Path | None, str | None]:
    """Reject symlinks in every path component and paths escaping the checkout."""
    try:
        root_real = root.resolve(strict=True)
        relative = PurePosixPath(rel)
        if relative.is_absolute() or any(part in {"", ".", ".."} for part in relative.parts):
            return None, "unsafe_relative_path"
        current = root_real
        for part in relative.parts:
            current = current / part
            info = current.lstat()
            if stat.S_ISLNK(info.st_mode):
                return None, "symlink_not_followed"
        resolved = current.resolve(strict=True)
        resolved.relative_to(root_real)
        if not resolved.is_file():
            return None, "not_regular_file"
        return resolved, None
    except FileNotFoundError:
        return None, "missing_file"
    except (OSError, RuntimeError, ValueError):
        return None, "unsafe_or_unreadable_path"


def build_inventory(
    root: Path,
    paths: list[str],
    *,
    head: str,
    branch: str,
    max_file_bytes: int = DEFAULT_MAX_FILE_BYTES,
    max_total_bytes: int = DEFAULT_MAX_TOTAL_BYTES,
    max_seconds: float = DEFAULT_MAX_SECONDS,
    output_path: Path | None = None,
    progress: Callable[[str], None] | None = print,
    clock: Callable[[], float] = time.monotonic,
) -> tuple[dict[str, Any], int]:
    """Build and persist an inventory, returning (payload, process exit code)."""
    started = clock()
    matches: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    parse_errors: list[dict[str, str]] = []
    target_hashes: dict[str, str] = {}
    skipped: list[dict[str, str]] = []
    processed_paths: list[str] = []
    excluded_paths = sorted(p for p in paths if p in SELF_PATHS)
    scan_paths = [p for p in paths if p not in SELF_PATHS]
    scanned_text = 0
    scanned_python = 0
    total_bytes_read = 0
    budget_reason: str | None = None
    remaining_paths: list[str] = []
    partial_path: str | None = None
    partial_line: int | None = None

    for index, rel in enumerate(scan_paths, 1):
        elapsed = clock() - started
        if elapsed >= max_seconds:
            budget_reason = "elapsed_time_budget_exhausted"
            remaining_paths = scan_paths[index - 1:]
            if progress:
                progress(f"[{index}/{len(scan_paths)}] BUDGET STOP time path={rel} elapsed={elapsed:.3f}s")
            break

        if progress:
            progress(f"[{index}/{len(scan_paths)}] START path={rel}")

        safe_path, path_error = _safe_regular_file(root, rel)
        if path_error:
            skipped.append({"path": rel, "reason": path_error})
            processed_paths.append(rel)
            if progress:
                progress(f"[{index}/{len(scan_paths)}] SKIP path={rel} reason={path_error}")
            continue

        try:
            file_size = safe_path.stat().st_size  # type: ignore[union-attr]
        except OSError as exc:
            reason = f"stat_error:{exc.__class__.__name__}"
            skipped.append({"path": rel, "reason": reason})
            processed_paths.append(rel)
            if progress:
                progress(f"[{index}/{len(scan_paths)}] SKIP path={rel} reason={reason}")
            continue

        if file_size > max_file_bytes:
            skipped.append({"path": rel, "reason": "over_per_file_byte_limit", "bytes": str(file_size)})
            processed_paths.append(rel)
            if progress:
                progress(f"[{index}/{len(scan_paths)}] SKIP path={rel} reason=over_per_file_byte_limit bytes={file_size}")
            continue

        if total_bytes_read + file_size > max_total_bytes:
            budget_reason = "total_byte_budget_exhausted"
            remaining_paths = scan_paths[index - 1:]
            if progress:
                progress(f"[{index}/{len(scan_paths)}] BUDGET STOP total_bytes path={rel} next_bytes={file_size}")
            break

        try:
            data = safe_path.read_bytes()  # type: ignore[union-attr]
        except OSError as exc:
            reason = f"read_error:{exc.__class__.__name__}"
            skipped.append({"path": rel, "reason": reason})
            processed_paths.append(rel)
            if progress:
                progress(f"[{index}/{len(scan_paths)}] SKIP path={rel} reason={reason}")
            continue

        total_bytes_read += len(data)
        processed_paths.append(rel)
        if len(data) > max_file_bytes:
            skipped.append({"path": rel, "reason": "over_per_file_byte_limit_after_read", "bytes": str(len(data))})
            if progress:
                progress(f"[{index}/{len(scan_paths)}] SKIP path={rel} reason=over_per_file_byte_limit_after_read bytes={len(data)}")
            continue
        if b"\0" in data:
            skipped.append({"path": rel, "reason": "binary_content"})
            if progress:
                progress(f"[{index}/{len(scan_paths)}] SKIP path={rel} reason=binary_content bytes={len(data)}")
            continue
        try:
            source = data.decode("utf-8")
        except UnicodeDecodeError:
            skipped.append({"path": rel, "reason": "non_utf8"})
            if progress:
                progress(f"[{index}/{len(scan_paths)}] SKIP path={rel} reason=non_utf8 bytes={len(data)}")
            continue

        scanned_text += 1
        if rel in TARGETS:
            target_hashes[rel] = sha256(data)
        
        file_matches: list[dict[str, Any]] = []

        if PurePosixPath(rel).suffix.lower() == ".py":
            scanned_python += 1

            if progress:
                progress(
                    f"[{index}/{len(scan_paths)}] "
                    f"PHASE ast-start path={rel}"
                )

            file_matches, dynamic, error = scan_python(rel, source)
            matches.extend(file_matches)
            unresolved.extend(dynamic)

            if error:
                parse_errors.append({"path": rel, "error": error})

            if clock() - started >= max_seconds:
                budget_reason = "elapsed_time_budget_exhausted"
                partial_path = rel
                remaining_paths = scan_paths[index:]

                if progress:
                    progress(
                        f"[{index}/{len(scan_paths)}] "
                        f"BUDGET STOP after-ast path={rel}"
                    )
                break

        # Only inspect matches from this file.
        static_keys = {
            (item["line"], item["target"])
            for item in file_matches
        }

        if progress:
            progress(
                f"[{index}/{len(scan_paths)}] "
                f"PHASE text-start path={rel}"
            )

        lines = source.splitlines()

        for line_no, line in enumerate(lines, 1):
            if line_no == 1 or line_no % 128 == 0:
                if clock() - started >= max_seconds:
                    budget_reason = "elapsed_time_budget_exhausted"
                    partial_path = rel
                    partial_line = line_no
                    remaining_paths = scan_paths[index:]

                    if progress:
                        progress(
                            f"[{index}/{len(scan_paths)}] "
                            f"BUDGET STOP text path={rel} "
                            f"line={line_no}"
                        )
                    break

            for target in TARGETS:
                key = (line_no, target)

                if target in line and key not in static_keys:
                    matches.append({
                        "path": rel,
                        "line": line_no,
                        "kind": "textual_reference",
                        "target": target,
                        "detail": line.strip()[:240],
                        "category": source_kind(rel),
                    })
                    static_keys.add(key)

        if budget_reason:
            break

        if progress:
            progress(f"[{index}/{len(scan_paths)}] DONE path={rel} bytes={len(data)} phase=complete")

        elapsed_after_file = clock() - started
        if elapsed_after_file >= max_seconds:
            budget_reason = "elapsed_time_budget_exhausted"
            remaining_paths = scan_paths[index:]
            if progress:
                progress(f"[{index}/{len(scan_paths)}] BUDGET STOP time-after-file elapsed={elapsed_after_file:.3f}s")
            break

    elapsed_seconds = max(0.0, clock() - started)
    if budget_reason:
        completeness = "INCOMPLETE_BUDGET_EXHAUSTED"
    elif skipped or parse_errors:
        completeness = "INCOMPLETE_FILE_ERRORS"
    elif unresolved:
        completeness = "INCOMPLETE_DYNAMIC_EXECUTION"
    else:
        completeness = "STATIC_SCAN_COMPLETE_WITH_RUNTIME_LIMITATIONS"

    ordered_matches = sorted(matches, key=lambda x: (x["path"], x["line"], x["kind"], x["target"]))
    ordered_unresolved = sorted(unresolved, key=lambda x: (x["path"], x["line"], x["kind"]))
    payload: dict[str, Any] = {
        "schema": "HCM_BENCHMARK_CALLER_INVENTORY_V3",
        "branch": branch,
        "commit": head,
        "completeness_status": completeness,
        "budget_exhausted": budget_reason is not None,
        "budget_reason": budget_reason,
        "budget": {
            "max_file_bytes": max_file_bytes,
            "max_total_bytes": max_total_bytes,
            "max_elapsed_seconds": max_seconds,
        },
        "elapsed_seconds": round(elapsed_seconds, 6),
        "total_bytes_read": total_bytes_read,
        "scan_scope": "git_tracked_text_files",
        "tracked_files_total": len(paths),
        "excluded_self_files": excluded_paths,
        "processed_files_count": len(processed_paths),
        "processed_paths": processed_paths,
        "remaining_files_count": len(remaining_paths),
        "remaining_paths": remaining_paths,
        "scanned_text_files": scanned_text,
        "scanned_python_files": scanned_python,
        "skipped_files": skipped,
        "parse_errors": parse_errors,
        "match_count": len(ordered_matches),
        "matches": ordered_matches,
        "unresolved_dynamic_sites_count": len(ordered_unresolved),
        "unresolved_dynamic_sites": ordered_unresolved,
        "target_file_sha256": target_hashes,
        "partial_path": partial_path,
        "partial_line": partial_line,
        "limitations": [
            "Static AST and text inventory only; not a complete call graph or runtime trace.",
            "Alias propagation is conservative and file-local; control-flow and scope-sensitive dataflow are not fully modeled.",
            "Reflection, monkey-patching, computed imports, generated code, native extensions, multiprocessing, ctypes, other unmodeled process APIs, external consumers, and runtime-only dispatch may remain undetected.",
            "Dynamic execution sites remain unresolved and must not be interpreted as safe.",
            "Any skipped file, parse error, unresolved dynamic site, or exhausted budget prevents a complete disposition.",
            "No quarantined benchmark target is imported or executed; no network access or repository mutation is performed.",
        ],
    }

    destination = output_path or (root / "artifacts" / "benchmark_caller_inventory_v3.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    if budget_reason:
        exit_code = 3
    elif skipped or parse_errors or unresolved:
        exit_code = 2
    else:
        exit_code = 0
    return payload, exit_code


def resolve_branch_name(
    github_ref: str,
    github_ref_name: str,
    local_branch: str,
) -> str:
    """Resolve a branch name without mistaking tags for branches."""
    prefix = "refs/heads/"

    if not github_ref:
        return local_branch

    if not github_ref.startswith(prefix):
        return ""

    branch_from_ref = github_ref[len(prefix):]

    if not branch_from_ref:
        return ""

    if (
        github_ref_name
        and github_ref_name != branch_from_ref
    ):
        return ""

    return branch_from_ref


def git_metadata(root: Path) -> tuple[list[str], str, str]:
    listing = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        check=True,
        capture_output=True,
    ).stdout

    paths = sorted(
        p.decode("utf-8", "surrogateescape")
        for p in listing.split(b"\0")
        if p
    )

    head = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()

    local_branch = subprocess.run(
        ["git", "branch", "--show-current"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()

    branch = resolve_branch_name(
        os.environ.get("GITHUB_REF", ""),
        os.environ.get("GITHUB_REF_NAME", ""),
        local_branch,
    )

    return paths, head, branch


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-file-bytes", type=int, default=DEFAULT_MAX_FILE_BYTES)
    parser.add_argument("--max-total-bytes", type=int, default=DEFAULT_MAX_TOTAL_BYTES)
    parser.add_argument("--max-seconds", type=float, default=DEFAULT_MAX_SECONDS)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    if args.max_file_bytes < 1 or args.max_total_bytes < 1 or args.max_seconds <= 0:
        parser.error("all budgets must be positive")

    root = Path.cwd()
    paths, head, branch = git_metadata(root)
    payload, exit_code = build_inventory(
        root,
        paths,
        head=head,
        branch=branch,
        max_file_bytes=args.max_file_bytes,
        max_total_bytes=args.max_total_bytes,
        max_seconds=args.max_seconds,
        output_path=args.output,
        progress=lambda message: print(message, flush=True),
    )
    summary = {key: payload[key] for key in (
        "schema", "branch", "commit", "completeness_status", "budget_exhausted",
        "budget_reason", "tracked_files_total", "processed_files_count",
        "remaining_files_count", "total_bytes_read", "elapsed_seconds",
        "scanned_text_files", "scanned_python_files", "match_count",
        "unresolved_dynamic_sites_count", "parse_errors", "skipped_files",
        "partial_path", "partial_line",
    )}
    print(json.dumps(summary, indent=2, sort_keys=True))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
