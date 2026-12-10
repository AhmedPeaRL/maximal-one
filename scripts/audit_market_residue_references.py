#!/usr/bin/env python3
"""Bounded lexical and Python-AST inventory for retired market executor references."""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
from pathlib import Path

SCHEMA = "HCM_MARKET_RESIDUE_REFERENCE_AUDIT_V1"

EXCLUDED_AUDIT_FILES = {
    "scripts/audit_market_residue_references.py",
    "tests/test_market_residue_reference_audit.py",
    ".github/workflows/market-residue-reference-audit-review-v1.yml",
}

PATTERNS = [
    (
        "executor_path",
        re.compile(r"scripts[\\/]+market_executor\.py", re.IGNORECASE),
    ),
    (
        "executor_identifier",
        re.compile(r"\bmarket_executor\b", re.IGNORECASE),
    ),
    (
        "simulate_upload_function",
        re.compile(r"\bsimulate_market_upload\b", re.IGNORECASE),
    ),
    (
        "execution_log_reference",
        re.compile(r"\bmarket_execution_log\.json\b", re.IGNORECASE),
    ),
    (
        "uploaded_status",
        re.compile(
            r"""(?:["']status["']\s*:\s*["']uploaded["']|
                 \bstatus\s*=\s*["']uploaded["'])""",
            re.IGNORECASE | re.VERBOSE,
        ),
    ),
    (
        "market_upload_language",
        re.compile(
            r"\b(?:mock|simulat(?:e|ed|ing))\s+(?:market\s+)?upload\b",
            re.IGNORECASE,
        ),
    ),
    (
        "market_exporter_path",
        re.compile(
            r"(?<![A-Za-z0-9_])core[\\/]+market_exporter\.js"
            r"(?![A-Za-z0-9_.-])",
            re.IGNORECASE,
        ),
    ),
    (
        "market_exporter_identifier",
        re.compile(r"\bmarket_exporter\b", re.IGNORECASE),
    ),
    (
        "export_market_signal_function",
        re.compile(r"\bexportMarketSignal\b"),
    ),
    (
        "extracted_signal_path",
        re.compile(r"\bpublic[\\\\/]extracted_signal\.json\b", re.IGNORECASE),
    ),
    (
        "market_ready_signal_path",
        re.compile(r"\bpublic[\\\\/]market_ready_signal\.json\b", re.IGNORECASE),
    ),
    (
        "market_export_language",
        re.compile(
            r"\b(?:export|format|prepare|publish)\s+(?:a\s+)?market\s+signal\b",
            re.IGNORECASE,
        ),
    ),
    (
        "market_harness_module",
        re.compile(r"\bmarket_harness\b", re.IGNORECASE),
    ),
    (
        "signal_extractor_module",
        re.compile(r"\bsignal_extractor\b", re.IGNORECASE),
    ),
    (
        "market_decision_path",
        re.compile(
            r"\bpublic[\\/]+market_decision\.json\b",
            re.IGNORECASE,
        ),
    ),
    (
        "market_hint_identifier",
        re.compile(r"\bmarket_hint\b", re.IGNORECASE),
    ),   
    (
        "market_decision_engine_module",
        re.compile(r"\bmarket_decision_engine\b", re.IGNORECASE),
    ),
    (
        "market_decision_engine_path",
        re.compile(
            r"analysis[\\/]+market_decision_engine\.py",
            re.IGNORECASE,
        ),
    ),
    (
        "market_harness_path",
        re.compile(
            r"analysis[\\/]+market_harness\.py",
            re.IGNORECASE,
        ),
    ),
    (
        "signal_extractor_path",
        re.compile(
            r"analysis[\\/]+signal_extractor\.py",
            re.IGNORECASE,
        ),
    ),
    (
        "build_market_hint_function",
        re.compile(r"\bbuild_market_hint\b", re.IGNORECASE),
    ),
]

PROCESS_CALLS = {
    "run",
    "Popen",
    "system",
    "check_call",
    "check_output",
}


def scan_text(text: str, path: str = "") -> list[dict]:
    hits = []

    for line_number, line in enumerate(text.splitlines(), start=1):
        for label, pattern in PATTERNS:
            if pattern.search(line):
                hits.append({
                    "kind": "lexical_reference",
                    "term": label,
                    "line": line_number,
                    "excerpt": line.strip()[:300],
                    "reference_class": classify_reference(path, line),
                })

    return hits


def classify_reference(path: str, line: str) -> str:
    normalized = path.replace("\\", "/").lower()
    suffix = Path(normalized).suffix.lower()

    if normalized.startswith("tests/") or "/tests/" in normalized:
        return "test_fixtures"

    if suffix in {".md", ".rst", ".txt"}:
        return "historical_documentation"

    # Serialized evidence is data, not executable dynamic dispatch.
    if suffix in {".json", ".csv"}:
        return "other_tracked_artifacts"

    dynamic_pattern = re.compile(
        r"\bimport\s*\(|"
        r"\brequire\s*\(\s*(?![\"'])|"
        r"\bimportlib\.import_module\s*\(|"
        r"\b__import__\s*\(|"
        r"\b(?:eval|Function)\s*\(|"
        r"\bgetattr\s*\(",
        re.IGNORECASE,
    )

    if dynamic_pattern.search(line):
        return "dynamic_references"

    static_pattern = re.compile(
        r"^\s*(?:"
        r"from\s+[\w.]+\s+import\b|"
        r"import\s+(?!\()|"
        r"export\s+(?:\*|\{).*?\s+from\b|"
        r"\brequire\s*\(\s*[\"']"
        r")",
        re.IGNORECASE,
    )

    if static_pattern.search(line):
        return "static_imports_reexports"

    if suffix in {".py", ".js", ".mjs", ".cjs"}:
        return "executable_source_references"

    return "other_tracked_artifacts"


def classify_ast_reference(item: dict, path: str) -> str:
    kind = item.get("kind", "")

    if kind in {
        "python_ast_import",
        "python_ast_import_from",
    }:
        return "static_imports_reexports"

    if kind in {
        "python_ast_function_call",
        "python_ast_process_dispatch",
    }:
        return "executable_source_references"

    if kind in {
        "python_ast_dynamic_import",
        "python_ast_dynamic_reference",
    }:
        return "dynamic_references"

    return classify_reference(path, item.get("target", ""))


def dotted_name(node: ast.AST) -> str:
    parts = []

    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value

    if isinstance(node, ast.Name):
        parts.append(node.id)

    return ".".join(reversed(parts))


def contains_market_reference(value: str) -> bool:
    normalized = value.lower()

    tokens = (
        "market_executor",
        "market_exporter",
        "exportmarketsignal",
        "export_market_signal",
        "simulate_market_upload",
        "market_ready_signal",
        "market_decision",
        "market_harness",
        "signal_extractor",
        "extracted_signal",
    )

    return any(token in normalized for token in tokens)


def scan_python_ast(source: str) -> tuple[list[dict], str | None]:
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return [], f"line {exc.lineno}: {exc.msg}"

    hits = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                target = alias.name

                if contains_market_reference(target):
                    hits.append({
                        "kind": "python_ast_import",
                        "line": node.lineno,
                        "target": target,
                    })

        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            imported = [
                alias.name for alias in node.names
            ]
            target = module + "." + ".".join(imported)

            if contains_market_reference(target):
                hits.append({
                    "kind": "python_ast_import_from",
                    "line": node.lineno,
                    "target": target,
                })

        elif isinstance(node, ast.Call):
            name = dotted_name(node.func)
            leaf = name.rsplit(".", 1)[-1]

            constants = [
                item.value
                for item in ast.walk(node)
                if isinstance(item, ast.Constant)
                and isinstance(item.value, str)
            ]

            joined = " ".join(constants)

            if leaf in {
                "simulate_market_upload",
                "exportMarketSignal",
                "export_market_signal",
            }:
                hits.append({
                    "kind": "python_ast_function_call",
                    "line": node.lineno,
                    "target": name,
                })

            if leaf in {
                "import_module",
                "__import__",
            } and contains_market_reference(joined):
                hits.append({
                    "kind": "python_ast_dynamic_import",
                    "line": node.lineno,
                    "target": name,
                    "string_arguments": constants,
                })

            if leaf in {
                "getattr",
                "eval",
            } and contains_market_reference(joined):
                hits.append({
                    "kind": "python_ast_dynamic_reference",
                    "line": node.lineno,
                    "target": name,
                    "string_arguments": constants,
                })

            if leaf in PROCESS_CALLS:
                if contains_market_reference(joined):
                    hits.append({
                        "kind": "python_ast_process_dispatch",
                        "line": node.lineno,
                        "target": name,
                        "string_arguments": constants,
                    })

    return hits, None


def build_report(repo_root: Path) -> dict:
    tracked_result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=repo_root,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    tracked = tracked_result.stdout.decode(
        "utf-8",
        errors="strict",
    ).split("\0")

    paths = sorted(
        path
        for path in tracked
        if path and path not in EXCLUDED_AUDIT_FILES
    )

    hits = []
    read_errors = []
    parse_errors = []
    scanned = 0

    for relative in paths:
        path = repo_root / relative

        if "market_executor" in relative.lower():
            hits.append({
                "path": relative,
                "kind": "tracked_path_reference",
                "reference_class": classify_reference(relative, relative),
                "term": "executor_identifier",
                "line": 0,
                "excerpt": relative,
            })

        if "market_execution_log" in relative.lower():
            hits.append({
                "path": relative,
                "kind": "tracked_path_reference",
                "reference_class": classify_reference(relative, relative),
                "term": "execution_log_reference",
                "line": 0,
                "excerpt": relative,
            })

        try:
            raw = path.read_bytes()
        except OSError as exc:
            read_errors.append({
                "path": relative,
                "error": str(exc),
            })
            continue

        try:
            content = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue

        scanned += 1

        for item in scan_text(content, relative):
            hits.append({
                "path": relative,
                **item,
            })

        if relative.endswith(".py"):
            ast_hits, parse_error = scan_python_ast(content)

            for item in ast_hits:
                hits.append({
                    "path": relative,
                    **item,
                    "reference_class": classify_ast_reference(
                        item,
                        relative,
                    ),
                })

            if parse_error:
                parse_errors.append({
                    "path": relative,
                    "error": parse_error,
                })

    hits.sort(
        key=lambda item: (
            item.get("path", ""),
            item.get("line", 0),
            item.get("kind", ""),
            item.get("term", item.get("target", "")),
        )
    )

    reference_class_counts = {}

    for item in hits:
        category = item.get(
            "reference_class",
            "unclassified",
        )
        reference_class_counts[category] = (
            reference_class_counts.get(category, 0) + 1
        )

    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo_root,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    ).stdout.strip()

    return {
        "schema": SCHEMA,
        "source_commit": commit,
        "analysis_mode": (
            "TRACKED_FILE_LEXICAL_SCAN_PLUS_PYTHON_AST_CALLSITE_SCAN"
        ),
        "status": (
            "REVIEW_REQUIRED"
            if hits or read_errors or parse_errors
            else "NO_MATCHES_FOUND_WITHIN_DECLARED_SCOPE"
        ),
        "tracked_files_considered": len(paths),
        "utf8_text_files_scanned": scanned,
        "audit_files_excluded_to_avoid_self_matches": sorted(
            EXCLUDED_AUDIT_FILES
        ),
        "hits": hits,
        "reference_class_counts": reference_class_counts,
        "read_errors": read_errors,
        "python_parse_errors": parse_errors,
        "limitations": [
            "The lexical scan covers UTF-8 text in Git-tracked files only; binary files are skipped.",
            "The Python AST scan records literal imports, named function calls, "
            "literal importlib.import_module and __import__ targets, and selected "
            "literal strings passed to getattr, eval, and subprocess calls. "
            "It does not resolve computed targets, arbitrary reflection, aliases "
            "that hide dynamic loading, or runtime-generated commands.",
            "JavaScript is scanned lexically, not with an ECMAScript AST; aliases, computed properties, bundlers, and indirect dispatch may remain unresolved.",
            "Documentation and historical references are findings for manual classification, not proof of executable call sites.",
            "A zero-hit result would mean no matching reference was found within this bounded scan, not proof that execution is impossible.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()

    parser.add_argument("--repo-root", default=".")
    parser.add_argument(
        "--output",
        default="artifacts/market_residue_reference_audit_v1.json",
    )

    args = parser.parse_args()

    root = Path(args.repo_root).resolve()
    report = build_report(root)

    output = root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)

    output.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "source_commit": report["source_commit"],
        "status": report["status"],
        "tracked_files_considered": report["tracked_files_considered"],
        "utf8_text_files_scanned": report["utf8_text_files_scanned"],
        "hit_count": len(report["hits"]),
        "read_errors": len(report["read_errors"]),
        "python_parse_errors": len(report["python_parse_errors"]),
        "output": str(output.relative_to(root)),
    }, indent=2))

    if report["read_errors"] or report["python_parse_errors"]:
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
