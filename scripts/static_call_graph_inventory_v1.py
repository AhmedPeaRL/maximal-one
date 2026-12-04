from __future__ import annotations

import argparse
import ast
import importlib.util
import json
import os
from collections import deque
from pathlib import Path

EXCLUDED_DIRS = {
    ".git", ".venv", "venv", "node_modules",
    "__pycache__", "artifacts"
}

NETWORK_ROOTS = {
    "requests", "urllib", "http", "httpx",
    "aiohttp", "socket", "ftplib", "smtplib",
    "websocket", "websockets", "boto3"
}

FILE_CALLS = {
    "open", "read_text", "read_bytes",
    "write_text", "write_bytes", "read_csv",
    "to_csv", "mkdir", "makedirs", "remove",
    "unlink", "rename", "replace", "copy",
    "copy2", "move", "rmtree"
}

PROCESS_CALLS = {
    "run", "Popen", "call", "check_call",
    "check_output", "system", "popen"
}

DYNAMIC_IMPORT_CALLS = {
    "__import__", "import_module"
}


def docker_entrypoint(root: Path) -> dict:
    path = root / "Dockerfile"

    if not path.is_file():
        return {
            "status": "DOCKERFILE_MISSING",
            "path": "Dockerfile"
        }

    for line in path.read_text(
        encoding="utf-8",
        errors="replace"
    ).splitlines():

        line = line.strip()

        if line.startswith("ENTRYPOINT "):
            raw = line[len("ENTRYPOINT "):]

            try:
                value = json.loads(raw)
            except Exception:
                value = raw

            return {
                "status": "FOUND",
                "value": value
            }

    return {
        "status": "ENTRYPOINT_NOT_FOUND"
    }


def module_index(root: Path) -> dict[str, Path]:
    result = {}

    for path in root.rglob("*.py"):

        relative = path.relative_to(root)

        if any(
            part in EXCLUDED_DIRS
            for part in relative.parts
        ):
            continue

        parts = list(
            relative.with_suffix("").parts
        )

        if parts[-1] == "__init__":
            parts.pop()

        if parts:
            result[".".join(parts)] = path

    return result


def module_from_path(
    root: Path,
    path_text: str
) -> str | None:

    candidate = (
        root / path_text
    ).resolve()

    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return None

    if not candidate.is_file():
        return None

    if candidate.suffix != ".py":
        return None

    parts = list(
        candidate.relative_to(root)
        .with_suffix("")
        .parts
    )

    if parts[-1] == "__init__":
        parts.pop()

    return ".".join(parts) if parts else None


def dotted(node: ast.AST) -> str:

    if isinstance(node, ast.Name):
        return node.id

    if isinstance(node, ast.Attribute):
        prefix = dotted(node.value)
        return (
            f"{prefix}.{node.attr}"
            if prefix else node.attr
        )

    # Preserve method names when the receiver is a call,
    # e.g. Path("input.csv").read_text()
    if isinstance(node, ast.Call):
        return dotted(node.func)

    if isinstance(node, ast.Subscript):
        return dotted(node.value)

    return "<dynamic>"


def literal_string(node: ast.AST) -> str | None:

    if (
        isinstance(node, ast.Constant)
        and isinstance(node.value, str)
    ):
        return node.value

    return None


def relative_import_name(
    current_module: str,
    level: int,
    module_name: str | None
) -> str:

    if level == 0:
        return module_name or ""

    package = current_module.rpartition(".")[0]

    relative = "." * level + (
        module_name or ""
    )

    try:
        return importlib.util.resolve_name(
            relative,
            package
        )
    except (ImportError, ValueError):
        return ""


def analyze_source(
    source: str,
    module: str,
    index: dict[str, Path]
) -> dict:

    tree = ast.parse(source)

    imports = []
    dynamic_imports = []
    call_sites = []
    file_operations = []
    process_operations = []
    network_symbols = []
    script_path_literals = []

    script_path_bindings = {}

    for candidate in ast.walk(tree):

        if isinstance(candidate, ast.Assign):
            targets = candidate.targets
            value = candidate.value

        elif isinstance(candidate, ast.AnnAssign):
            targets = [candidate.target]
            value = candidate.value

        else:
            continue

        if (
            len(targets) == 1
            and isinstance(targets[0], ast.Name)
            and isinstance(value, ast.Call)
            and dotted(value.func).rsplit(".", 1)[-1] == "Path"
            and value.args
        ):
            path_value = literal_string(value.args[0])

            if path_value:
                script_path_bindings[targets[0].id] = path_value

    function_names = {
        node.name
        for node in ast.walk(tree)
        if isinstance(
            node,
            (ast.FunctionDef, ast.AsyncFunctionDef)
        )
    }

    parents = {}

    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[child] = parent

    for node in ast.walk(tree):

        if isinstance(node, ast.Import):

            for alias in node.names:
                imports.append({
                    "line": node.lineno,
                    "module": alias.name,
                    "kind": "import"
                })

        elif isinstance(node, ast.ImportFrom):

            imports.append({
                "line": node.lineno,
                "module": node.module or "",
                "level": node.level,
                "names": [
                    item.name
                    for item in node.names
                ],
                "kind": "from"
            })

        elif isinstance(node, ast.Call):

            name = dotted(node.func)
            leaf = name.rsplit(".", 1)[-1]

            caller = "<module>"
            parent = parents.get(node)

            while parent is not None:

                if isinstance(
                    parent,
                    (
                        ast.FunctionDef,
                        ast.AsyncFunctionDef
                    )
                ):
                    caller = parent.name
                    break

                parent = parents.get(parent)

            call_sites.append({
                "line": node.lineno,
                "caller": caller,
                "callee": name,
                "resolution": (
                    "SAME_MODULE_FUNCTION"
                    if name in function_names
                    else "UNRESOLVED_OR_EXTERNAL"
                )
            })

            if leaf in DYNAMIC_IMPORT_CALLS:
                target = (
                    literal_string(node.args[0])
                    if node.args else None
                )

                dynamic_imports.append({
                    "line": node.lineno,
                    "call": name,
                    "target": target,
                    "resolution": (
                        "LITERAL_TARGET"
                        if target
                        else "UNRESOLVED_DYNAMIC_IMPORT"
                    )
                })

            if (
                leaf in FILE_CALLS
                or name.startswith("os.path.")
                or name.startswith("pathlib.Path.")
            ):
                file_operations.append({
                    "line": node.lineno,
                    "call": name
                })

            if (
                leaf in PROCESS_CALLS
                or name.startswith("subprocess.")
            ):

                resolved_targets = []

                if node.args and isinstance(
                    node.args[0],
                    (ast.List, ast.Tuple)
                ):

                    argv = node.args[0].elts

                    for index, argument in enumerate(argv):

                        literal = literal_string(argument)

                        if (
                            literal == "-m"
                            and index + 1 < len(argv)
                        ):

                            target = literal_string(
                                argv[index + 1]
                            )

                            if target:
                                resolved_targets.append({
                                    "kind": "module",
                                    "target": target
                                })

                        if (
                            literal
                            and literal.endswith(".py")
                        ):

                            resolved_targets.append({
                                "kind": "script_path",
                                "target": literal
                            })

                        if (
                            isinstance(argument, ast.Call)
                            and dotted(argument.func) == "str"
                            and argument.args
                            and isinstance(
                                argument.args[0],
                                ast.Name
                            )
                        ):

                            path_target = script_path_bindings.get(
                                argument.args[0].id
                            )

                            if path_target:
                                resolved_targets.append({
                                    "kind": "script_path",
                                    "target": path_target
                                })

                process_operations.append({
                    "line": node.lineno,
                    "call": name,
                    "arguments_ast": (
                        ast.unparse(node.args[0])
                        if node.args
                        else None
                    ),
                    "keyword_names": sorted(
                        keyword.arg or "<dynamic>"
                        for keyword in node.keywords
                    ),
                    "resolved_targets": resolved_targets
                })

                for target in resolved_targets:

                    if target["kind"] == "module":

                        dynamic_imports.append({
                            "line": node.lineno,
                            "call": name,
                            "target": target["target"],
                            "resolution": (
                                "SUBPROCESS_MODULE_LITERAL"
                            )
                        })

        elif isinstance(node, ast.Attribute):

            name = dotted(node)
            root_name = name.split(".", 1)[0]

            if root_name in NETWORK_ROOTS:
                network_symbols.append({
                    "line": node.lineno,
                    "symbol": name
                })

        elif isinstance(node, ast.Constant):

            value = literal_string(node)

            if value and value.endswith(".py"):
                script_path_literals.append(value)

    return {
        "module": module,
        "imports": imports,
        "dynamic_imports": dynamic_imports,
        "call_sites": call_sites,
        "file_operations": file_operations,
        "process_operations": process_operations,
        "network_capable_symbols": network_symbols,
        "script_path_literals": sorted(
            set(script_path_literals)
        )
    }


def resolve_import_edges(
    module: str,
    record: dict,
    index: dict[str, Path]
) -> list[dict]:

    edges = []

    for item in record["imports"]:

        base = relative_import_name(
            module,
            item.get("level", 0),
            item.get("module")
        )

        candidates = [base] if base else []

        if item["kind"] == "from":

            candidates.extend(
                f"{base}.{name}"
                for name in item.get("names", [])
                if base
            )

        local = sorted({
            candidate
            for candidate in candidates
            if candidate in index
        })

        edges.append({
            "line": item["line"],
            "statement": item,
            "local_targets": local,
            "classification": (
                "LOCAL"
                if local
                else "EXTERNAL_OR_UNRESOLVED"
            )
        })

    return edges


def build_inventory(
    root: Path,
    source_commit: str
) -> dict:

    index = module_index(root)
    docker = docker_entrypoint(root)

    entry = docker.get("value")
    start_modules = []

    if isinstance(entry, list):

        for i, value in enumerate(entry[:-1]):

            if (
                value == "-m"
                and isinstance(entry[i + 1], str)
            ):
                start_modules.append(
                    entry[i + 1]
                )

    if not start_modules:
        start_modules = [
            "scripts.generate_report"
        ]

    queue = deque(start_modules)

    visited = set()
    modules = {}
    import_edges = []
    unresolved_dynamic = []
    script_references = set()
    subprocess_target_records = []
    unresolved_process_targets = []

    while queue:

        module = queue.popleft()

        if module in visited:
            continue

        visited.add(module)

        path = index.get(module)

        if path is None:

            modules[module] = {
                "module": module,
                "status": "UNRESOLVED_LOCAL_MODULE"
            }
            continue

        try:

            source = path.read_text(
                encoding="utf-8"
            )

            record = analyze_source(
                source,
                module,
                index
            )

            record["path"] = str(
                path.relative_to(root)
            )

            modules[module] = record

        except Exception as exc:

            modules[module] = {
                "module": module,
                "path": str(path.relative_to(root)),
                "status": "PARSE_OR_READ_FAILURE",
                "error": (
                    f"{type(exc).__name__}: {exc}"
                )
            }
            continue

        script_references.update(
            record["script_path_literals"]
        )

        edges = resolve_import_edges(
            module,
            record,
            index
        )

        for edge in edges:

            import_edges.append({
                "source": module,
                **edge
            })

            queue.extend(
                edge["local_targets"]
            )

        for operation in record["process_operations"]:

            targets = operation.get(
                "resolved_targets",
                []
            )

            if not targets:

                unresolved_process_targets.append({
                    "source": module,
                    "line": operation["line"],
                    "call": operation["call"],
                    "arguments_ast": operation.get(
                        "arguments_ast"
                    ),
                    "classification": (
                        "UNRESOLVED_PROCESS_TARGET"
                    )
                })

                continue

            for target in targets:

                if target["kind"] == "module":

                    target_module = target["target"]

                else:

                    target_module = module_from_path(
                        root,
                        target["target"]
                    )

                is_local = (
                    target_module in index
                    if target_module
                    else False
                )

                target_record = {
                    "source": module,
                    "line": operation["line"],
                    "call": operation["call"],
                    "target_kind": target["kind"],
                    "target": target["target"],
                    "local_module": target_module,
                    "classification": (
                        "LOCAL"
                        if is_local
                        else "EXTERNAL_OR_UNRESOLVED"
                    )
                }

                subprocess_target_records.append(
                    target_record
                )

                if is_local:

                    queue.append(target_module)

                else:

                    unresolved_process_targets.append(
                        target_record
                    )

        for item in record["dynamic_imports"]:

            target = item.get("target")

            if not target:

                unresolved_dynamic.append({
                    "source": module,
                    **item
                })

            elif target in index:

                queue.append(target)

    script_path_records = []

    for value in sorted(script_references):

        target = module_from_path(
            root,
            value
        )

        script_path_records.append({
            "literal": value,
            "local_module": target,
            "classification": (
                "PATH_REFERENCE_NOT_PROVEN_EXECUTION"
            )
        })

    def collect(field):

        output = []

        for module, record in modules.items():

            if "status" in record:
                continue

            output.extend(
                {
                    "source": module,
                    **item
                }
                for item in record[field]
            )

        return sorted(
            output,
            key=lambda item: (
                item["source"],
                item["line"]
            )
        )

    return {
        "schema": "HCM_STATIC_CALL_GRAPH_INVENTORY_V1",
        "source_commit": source_commit,
        "analysis_mode": (
            "STATIC_AST_ONLY_NO_IMPORT_EXECUTION"
        ),
        "docker": docker,
        "entry_modules": start_modules,
        "reachable_module_count": sum(
            1
            for item in modules.values()
            if "path" in item
        ),
        "modules": modules,
        "import_edges": import_edges,
        "script_path_references": script_path_records,
        "call_sites": collect("call_sites"),
        "file_operations": collect("file_operations"),
        "process_operations": collect("process_operations"),
        "network_capable_symbols": collect(
            "network_capable_symbols"
        ),
        "subprocess_targets": subprocess_target_records,
        "unresolved_process_targets": unresolved_process_targets,
        "unresolved_dynamic_imports": (
            unresolved_dynamic
        ),
        "limitations": [
            "This is a static AST inventory, not a complete runtime call graph.",
            "Reflection, attribute dispatch, generated code, plugins, and environment-dependent imports may remain unresolved.",
            "A script path literal is not proof that the script executes.",
            "A network-capable import or symbol is not proof of a network request.",
            "Absence from this report is not proof that an operation is impossible."
        ]
    }


def render_markdown(data: dict) -> str:

    lines = [
        "# Static Call-Graph Inventory V1",
        "",
        f"- Exact source commit: `{data['source_commit']}`",
        f"- Analysis mode: `{data['analysis_mode']}`",
        f"- Docker entrypoint: `{json.dumps(data['docker'])}`",
        f"- Entry modules: `{', '.join(data['entry_modules'])}`",
        f"- Reachable local modules: **{data['reachable_module_count']}**",
        f"- Import edges: **{len(data['import_edges'])}**",
        f"- Call sites: **{len(data['call_sites'])}**",
        f"- File operations: **{len(data['file_operations'])}**",
        f"- Process operations: **{len(data['process_operations'])}**",
        f"- Subprocess targets: **{len(data['subprocess_targets'])}**",
        f"- Unresolved subprocess targets: **{len(data['unresolved_process_targets'])}**",
        f"- Network-capable symbols: **{len(data['network_capable_symbols'])}**",
        f"- Unresolved dynamic imports: **{len(data['unresolved_dynamic_imports'])}**",
        "",
        "## Modules",
        ""
    ]

    for module, record in sorted(
        data["modules"].items()
    ):
        lines.append(
            f"- `{module}`: `{record.get('path', record.get('status'))}`"
        )

    lines.extend([
        "",
        "## Process operations",
        ""
    ])

    for item in data["process_operations"]:
        lines.append(
            f"- `{item['source']}:{item['line']}` — `{item['call']}`"
        )

    lines.extend([
        "",
        "## Subprocess targets",
        ""
    ])

    for item in data["subprocess_targets"]:

        lines.append(
            f"- `{item['source']}:{item['line']}` — "
            f"`{item['call']}` → `{item['target']}` "
            f"({item['classification']})"
        )

    lines.extend([
        "",
        "## Unresolved subprocess targets",
        ""
    ])

    for item in data["unresolved_process_targets"]:

        lines.append(
            f"- `{item['source']}:{item['line']}` — "
            f"`{item['call']}` — "
            f"`{item['classification']}`"
        )

    lines.extend([
        "",
        "## Network-capable symbols",
        ""
    ])

    for item in data["network_capable_symbols"]:
        lines.append(
            f"- `{item['source']}:{item['line']}` — `{item['symbol']}`"
        )

    lines.extend([
        "",
        "## Unresolved dynamic imports",
        ""
    ])

    for item in data["unresolved_dynamic_imports"]:
        lines.append(
            f"- `{item['source']}:{item['line']}` — `{item['call']}`"
        )

    lines.extend([
        "",
        "## Limitations",
        ""
    ])

    lines.extend(
        f"- {item}"
        for item in data["limitations"]
    )

    return "\n".join(lines) + "\n"


def main() -> int:

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--expected-sha",
        required=True
    )

    parser.add_argument(
        "--root",
        default="."
    )

    args = parser.parse_args()

    expected = args.expected_sha.strip().lower()

    if (
        len(expected) != 40
        or any(
            char not in "0123456789abcdef"
            for char in expected
        )
    ):
        raise SystemExit(
            "Expected SHA must be 40 lowercase hexadecimal characters."
        )

    if (
        os.environ.get("GITHUB_SHA")
        and os.environ["GITHUB_SHA"].lower() != expected
    ):
        raise SystemExit(
            "GITHUB_SHA does not match --expected-sha."
        )

    if (
        os.environ.get("GITHUB_REF")
        and os.environ["GITHUB_REF"]
        != "refs/heads/review/type1-v4-remediation"
    ):
        raise SystemExit(
            "This inventory is restricted to the Review branch."
        )

    root = Path(args.root).resolve()

    data = build_inventory(
        root,
        expected
    )

    output = root / "artifacts"
    output.mkdir(
        parents=True,
        exist_ok=True
    )

    (output / "static_call_graph_inventory_v1.json").write_text(
        json.dumps(
            data,
            indent=2,
            sort_keys=True
        ) + "\n",
        encoding="utf-8"
    )

    (output / "static_call_graph_inventory_v1.md").write_text(
        render_markdown(data),
        encoding="utf-8"
    )

    print(json.dumps({
        "source_commit": expected,
        "reachable_module_count": data["reachable_module_count"],
        "import_edges": len(data["import_edges"]),
        "call_sites": len(data["call_sites"]),
        "file_operations": len(data["file_operations"]),
        "process_operations": len(data["process_operations"]),
        "network_capable_symbols": len(data["network_capable_symbols"]),
        "unresolved_dynamic_imports": len(
            data["unresolved_dynamic_imports"]
        )
    }, sort_keys=True))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
