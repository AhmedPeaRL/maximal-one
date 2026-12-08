from __future__ import annotations

import argparse
import hashlib
import json
import re
import posixpath
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

SOURCE_EXTENSIONS = {".js", ".mjs", ".cjs"}
HTML_EXTENSIONS = {".html", ".htm"}
EXCLUDED_DIRS = {
    ".git", ".venv", "venv", "node_modules", "__pycache__",
    "artifacts", "dist", "build", "coverage"
}
IDENTIFIER = re.compile(r"[A-Za-z_$][A-Za-z0-9_$]*")


def tokenize(source: str) -> list[dict]:
    """Conservative lexer: records identifiers, strings and punctuation only."""
    tokens = []
    i = 0
    line = 1
    n = len(source)

    def add(kind, value, at_line):
        tokens.append({"kind": kind, "value": value, "line": at_line})

    while i < n:
        ch = source[i]

        if ch in " \t\r":
            i += 1
            continue
        if ch == "\n":
            line += 1
            i += 1
            continue

        if source.startswith("//", i):
            end = source.find("\n", i + 2)
            if end < 0:
                break
            i = end
            continue

        if source.startswith("/*", i):
            end = source.find("*/", i + 2)
            if end < 0:
                raise ValueError(f"UNTERMINATED_BLOCK_COMMENT_LINE_{line}")
            line += source[i:end + 2].count("\n")
            i = end + 2
            continue

        if ch in ("'", '"', "`"):
            quote = ch
            start_line = line
            i += 1
            value = []
            closed = False
            while i < n:
                current = source[i]
                if current == "\\":
                    if i + 1 < n:
                        if source[i + 1] == "\n":
                            line += 1
                        value.append(source[i:i + 2])
                        i += 2
                        continue
                if current == quote:
                    i += 1
                    closed = True
                    break
                if current == "\n":
                    line += 1
                    if quote != "`":
                        raise ValueError(f"UNTERMINATED_STRING_LINE_{start_line}")
                value.append(current)
                i += 1
            if not closed:
                raise ValueError(f"UNTERMINATED_STRING_LINE_{start_line}")
            # Template literals are opaque by design; no interpolation parsing.
            add("template" if quote == "`" else "string", "".join(value), start_line)
            continue

        if ch == "/" and i + 1 < n:
            # Regex literal heuristic: slash after expression-start tokens.
            previous = tokens[-1]["value"] if tokens else None
            regex_context = previous is None or previous in {
                "(", "[", "{", "=", ":", ",", ";", "!", "?", "return",
                "=>", "&&", "||", "??"
            }
            if regex_context and not source.startswith("/=", i):
                start_line = line
                i += 1
                in_class = False
                escaped = False
                while i < n:
                    current = source[i]
                    if current == "\n":
                        break
                    if escaped:
                        escaped = False
                    elif current == "\\":
                        escaped = True
                    elif current == "[":
                        in_class = True
                    elif current == "]":
                        in_class = False
                    elif current == "/" and not in_class:
                        i += 1
                        while i < n and source[i].isalpha():
                            i += 1
                        break
                    i += 1
                add("regex", "<regex>", start_line)
                continue

        match = IDENTIFIER.match(source, i)
        if match:
            add("id", match.group(0), line)
            i = match.end()
            continue

        add("punct", ch, line)
        i += 1

    return tokens


class ScriptHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts = []
        self._inside = False
        self._src = None
        self._buffer = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "script":
            return
        if self._inside:
            return
        self._inside = True
        values = {k.lower(): v for k, v in attrs}
        self._src = values.get("src")
        self._buffer = []

    def handle_data(self, data):
        if self._inside:
            self._buffer.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "script" and self._inside:
            self.scripts.append({"src": self._src, "inline": "".join(self._buffer)})
            self._inside = False
            self._src = None
            self._buffer = []

def extract_html_scripts(source: str) -> list[dict]:
    parser = ScriptHTMLParser()
    parser.feed(source)
    if parser._inside:
        parser.scripts.append({"src": parser._src, "inline": "".join(parser._buffer)})
    return parser.scripts


def _window(tokens, i, before=0, after=8):
    return tokens[max(0, i - before): min(len(tokens), i + after)]


def analyze_javascript(source: str, path: str) -> dict:
    tokens = tokenize(source)
    imports = []
    api_hits = []
    unresolved_dynamic = []

    for i, token in enumerate(tokens):
        value = token["value"]

        # Static imports and re-exports: import ... from "x", export ... from "x".
        if value in {"import", "export"}:
            window = _window(tokens, i, after=24)
            if value == "import" and len(window) > 1 and window[1]["value"] == "(":
                arg = window[2] if len(window) > 2 else None
                literal = arg["value"] if arg and arg["kind"] == "string" else None
                imports.append({
                    "line": token["line"], "kind": "dynamic_import",
                    "specifier": literal, "resolution": "LITERAL" if literal else "NON_LITERAL"
                })
                if not literal:
                    unresolved_dynamic.append({"line": token["line"], "kind": "dynamic_import"})
                continue
            if value == "import" and len(window) > 1 and window[1]["value"] == ".":
                continue
            found = None
            if value == "import" and len(window) > 1 and window[1]["kind"] == "string":
                found = window[1]
            else:
                saw_from = False
                for candidate in window[1:]:
                    if candidate["value"] == ";":
                        break
                    if candidate["value"] == "from":
                        saw_from = True
                        continue
                    if saw_from and candidate["kind"] == "string":
                        found = candidate
                        break
            if found:
                imports.append({
                    "line": token["line"],
                    "kind": "static_import" if value == "import" else "re_export",
                    "specifier": found["value"],
                    "resolution": "LITERAL"
                })

        if value == "require" and i + 2 < len(tokens) and tokens[i + 1]["value"] == "(":
            arg = tokens[i + 2]
            literal = arg["value"] if arg["kind"] == "string" else None
            imports.append({
                "line": token["line"], "kind": "require",
                "specifier": literal, "resolution": "LITERAL" if literal else "NON_LITERAL"
            })
            if not literal:
                unresolved_dynamic.append({"line": token["line"], "kind": "require"})

        # Surface indicators are lexical references, not proof of execution.
        categories = {
            "network": {"fetch", "XMLHttpRequest", "WebSocket", "EventSource", "sendBeacon"},
            "dynamic_code": {"eval", "Function"},
            "process": {"process", "child_process", "spawn", "exec", "execFile", "fork"},
            "filesystem": {"fs", "readFile", "readFileSync", "writeFile", "writeFileSync",
                           "createReadStream", "createWriteStream", "unlink", "mkdir"},
            "browser_storage": {"localStorage", "sessionStorage", "indexedDB"},
            "workers": {"Worker", "SharedWorker", "importScripts"},
            "navigation": {"location", "open"}
        }
        for category, names in categories.items():
            if token["kind"] == "id" and value in names:
                api_hits.append({
                    "line": token["line"], "category": category, "symbol": value
                })

    counts = Counter(item["category"] for item in api_hits)
    return {
        "path": path,
        "token_count": len(tokens),
        "import_references": imports,
        "api_surface_references": api_hits,
        "api_surface_counts": dict(sorted(counts.items())),
        "unresolved_dynamic_references": unresolved_dynamic,
        "lexical_status": "SCANNED"
    }


def _resolve_relative(
    specifier: str,
    source_path: str,
    known_paths: set[str],
) -> str | None:
    if not specifier.startswith("."):
        return None

    base = posixpath.normpath(
        posixpath.join(
            posixpath.dirname(source_path),
            specifier,
        )
    )

    candidates = [base]

    if not posixpath.splitext(base)[1]:
        candidates.extend(
            base + ext
            for ext in sorted(SOURCE_EXTENSIONS)
        )

        candidates.extend(
            posixpath.join(base, "index" + ext)
            for ext in sorted(SOURCE_EXTENSIONS)
        )

    for candidate in candidates:
        if candidate in known_paths:
            return candidate

    return None


def build_inventory(root: Path, source_commit: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{40}", source_commit):
        raise ValueError("EXPECTED_COMMIT_MUST_BE_40_LOWERCASE_HEX")

    files = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        if path.suffix.lower() in SOURCE_EXTENSIONS | HTML_EXTENSIONS:
            files.append((relative.as_posix(), path))

    files.sort(key=lambda item: item[0])
    known_js = {name for name, _ in files if Path(name).suffix.lower() in SOURCE_EXTENSIONS}
    records = []
    html_script_references = []
    parse_failures = []

    for name, path in files:
        try:
            source = path.read_text(encoding="utf-8")
            if path.suffix.lower() in HTML_EXTENSIONS:
                scripts = extract_html_scripts(source)
                for number, item in enumerate(scripts, start=1):
                    if item["src"]:
                        html_script_references.append({
                            "html_path": name, "script_number": number,
                            "src": item["src"], "classification": "HTML_SCRIPT_SRC_REFERENCE"
                        })
                    if item["inline"].strip():
                        record = analyze_javascript(item["inline"], f"{name}#inline-script-{number}")
                        records.append(record)
                continue
            records.append(analyze_javascript(source, name))
        except Exception as exc:
            parse_failures.append({
                "path": name, "error": f"{type(exc).__name__}: {exc}"
            })

    module_edges = []
    unresolved_local = []
    all_api_hits = []
    all_unresolved_dynamic = []

    for record in records:
        source_path = record["path"].split("#", 1)[0]
        for item in record["import_references"]:
            specifier = item.get("specifier")
            local = _resolve_relative(specifier, source_path, known_js) if specifier else None
            if specifier and specifier.startswith(".") and local is None:
                unresolved_local.append({
                    "source": record["path"], "line": item["line"], "specifier": specifier
                })
            module_edges.append({
                "source": record["path"], "line": item["line"],
                "kind": item["kind"], "specifier": specifier,
                "local_target": local,
                "classification": (
                    "LOCAL_RESOLVED" if local else
                    "LOCAL_UNRESOLVED" if specifier and specifier.startswith(".") else
                    "BARE_OR_NON_LITERAL"
                )
            })
        all_api_hits.extend(
            {"source": record["path"], **hit}
            for hit in record["api_surface_references"]
        )
        all_unresolved_dynamic.extend(
            {"source": record["path"], **hit}
            for hit in record["unresolved_dynamic_references"]
        )

    api_counts = Counter(hit["category"] for hit in all_api_hits)
    digest = hashlib.sha256()
    for name, path in files:
        digest.update(name.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")

    return {
        "schema": "HCM_JAVASCRIPT_STATIC_SURFACE_INVENTORY_V1",
        "source_commit": source_commit,
        "analysis_mode": "BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST",
        "scope": {
            "tracked_candidate_extensions": [".js", ".mjs", ".cjs", ".html", ".htm"],
            "excluded_directories": sorted(EXCLUDED_DIRS),
            "javascript_file_count": len(known_js),
            "html_file_count": sum(1 for name, _ in files if Path(name).suffix.lower() in HTML_EXTENSIONS),
            "scanned_javascript_units": len(records),
            "tree_source_digest_sha256": digest.hexdigest()
        },
        "files": records,
        "module_references": module_edges,
        "html_script_references": html_script_references,
        "api_surface_counts": dict(sorted(api_counts.items())),
        "api_surface_references": all_api_hits,
        "unresolved_local_imports": unresolved_local,
        "unresolved_dynamic_references": all_unresolved_dynamic,
        "scan_failures": parse_failures,
        "limitations": [
            "This is a lexical surface inventory, not an ECMAScript AST or call graph.",
            "Identifier references do not prove execution, reachability, exploitability, or runtime effects.",
            "Template literals are treated as opaque strings; expressions inside them are not scanned.",
            "Regex-literal recognition is heuristic and may miss or misclassify edge cases.",
            "Computed property access, reflection, generated code, aliases, indirect calls, bundler behavior, and environment-dependent loading may be unresolved.",
            "HTML script references are inventoried; external script contents are scanned only if present as repository files.",
            "No browser engine, DOM, network, server, or application code is executed."
        ]
    }


def render_markdown(report: dict) -> str:
    scope = report["scope"]
    lines = [
        "# JavaScript Static Surface Inventory V1",
        "",
        f"- Source commit: `{report['source_commit']}`",
        f"- Mode: `{report['analysis_mode']}`",
        f"- JavaScript files: **{scope['javascript_file_count']}**",
        f"- HTML files: **{scope['html_file_count']}**",
        f"- JavaScript units scanned: **{scope['scanned_javascript_units']}**",
        f"- Import references: **{len(report['module_references'])}**",
        f"- API surface references: **{len(report['api_surface_references'])}**",
        f"- Unresolved local imports: **{len(report['unresolved_local_imports'])}**",
        f"- Unresolved dynamic references: **{len(report['unresolved_dynamic_references'])}**",
        f"- Scan failures: **{len(report['scan_failures'])}**",
        "",
        "## API surface counts",
        ""
    ]
    for category, count in report["api_surface_counts"].items():
        lines.append(f"- `{category}`: {count}")
    lines.extend(["", "## Limitations", ""])
    lines.extend(f"- {item}" for item in report["limitations"])
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected-sha", required=True)
    parser.add_argument("--root", default=".")
    parser.add_argument("--output-dir", default="artifacts")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)

    report = build_inventory(root, args.expected_sha)
    (output / "javascript_static_surface_inventory_v1.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (output / "javascript_static_surface_inventory_v1.md").write_text(
        render_markdown(report), encoding="utf-8"
    )

    if report["scan_failures"]:
        print(f"SCAN_FAILURES={len(report['scan_failures'])}")
        return 1

    print(json.dumps({
        "source_commit": report["source_commit"],
        "javascript_files": report["scope"]["javascript_file_count"],
        "html_files": report["scope"]["html_file_count"],
        "units_scanned": report["scope"]["scanned_javascript_units"],
        "scan_failures": 0,
        "api_surface_counts": report["api_surface_counts"]
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
