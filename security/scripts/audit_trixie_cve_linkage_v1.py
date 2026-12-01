#!/usr/bin/env python3
"""Read-only Debian package/file/ELF linkage evidence collector.

Observations only: no package installation, update, removal, filesystem
mutation, network access, or CVE verdicts. Missing/incomplete evidence is
reported as UNKNOWN.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

SCHEMA = "HCM_TRIXIE_CVE_LINKAGE_AUDIT_V1"
TARGET_PACKAGES = [
    "libncursesw6", "ncurses-base", "ncurses-bin", "libtinfo6",
    "libssl3t64", "openssl", "openssl-provider-legacy", "libsqlite3-0",
    "libsystemd0", "libudev1", "libacl1", "bsdutils", "util-linux",
    "libblkid1", "liblastlog2-2", "libmount1", "libsmartcols1",
    "libuuid1", "login", "mount", "perl-base",
]
COMMANDS = [
    "infocmp", "mount", "umount", "findmnt", "nsenter",
    "setfacl", "getfacl", "openssl", "systemd-homed",
]
SOURCE_SUFFIXES = {
    ".py", ".pyi", ".sh", ".bash", ".c", ".h", ".cc", ".cpp",
    ".js", ".mjs", ".cjs", ".ts", ".tsx", ".yml", ".yaml",
}
SOURCE_TOKENS = [
    "sqlite3", "_sqlite3", "ssl", "_ssl", "openssl", "ncurses",
    "terminfo", "setfacl", "getfacl", "systemd-homed",
    "Archive::Tar", "mount", "umount", "findmnt", "nsenter",
]
MAX_PACKAGE_FILES = 20000
MAX_ELF_FILES = 4000
MAX_SOURCE_MATCHES = 3000
MAX_SOURCE_BYTES = 1_000_000


def run(argv: list[str], timeout: int = 15) -> dict:
    try:
        p = subprocess.run(
            argv, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=timeout, check=False, env={**os.environ, "LC_ALL": "C"},
        )
        return {
            "status": "completed", "returncode": p.returncode,
            "stdout": p.stdout.strip(), "stderr": p.stderr.strip(),
        }
    except FileNotFoundError:
        return {"status": "UNKNOWN", "reason": "tool_not_found"}
    except subprocess.TimeoutExpired:
        return {"status": "UNKNOWN", "reason": "timeout"}
    except Exception as exc:
        return {
            "status": "UNKNOWN", "reason": "execution_error",
            "error_type": type(exc).__name__, "error": str(exc),
        }


def package_inventory() -> dict:
    result = run([
        "dpkg-query", "-W",
        "-f=${binary:Package}\\t${Version}\\t${db:Status-Status}\\n",
        *TARGET_PACKAGES,
    ])
    rows = []
    if result["status"] == "completed":
        for line in result["stdout"].splitlines():
            fields = line.split("\t")
            if len(fields) == 3:
                rows.append({
                    "package": fields[0], "version": fields[1],
                    "status": fields[2],
                })
    return {
        "query": result,
        "status": (
            "OBSERVED" if result.get("returncode") == 0 and rows
            else "UNKNOWN_OR_PARTIAL"
        ),
        "packages": rows,
    }


def package_files(packages: list[dict]) -> dict:
    if not packages:
        return {
            "status": "UNKNOWN_NO_PACKAGE_ROWS",
            "files": [], "unknown_packages": [], "unique_paths": 0,
        }
    records, seen_pairs, unique_paths, unknown = [], set(), set(), []
    for package in packages:
        name = package["package"]
        result = run(["dpkg-query", "-L", name])
        if result["status"] != "completed" or result["returncode"] != 0:
            unknown.append({"package": name, "status": "UNKNOWN", "query": result})
            continue
        for raw in result["stdout"].splitlines():
            path = raw.strip()
            pair = (name, path)
            if not path or pair in seen_pairs:
                continue
            seen_pairs.add(pair)
            unique_paths.add(path)
            exists = os.path.lexists(path)
            item = {
                "package": name, "path": path, "exists": exists,
                "is_symlink": Path(path).is_symlink() if exists else None,
                "is_file": Path(path).is_file() if exists else None,
            }
            if exists:
                item["real_path"] = os.path.realpath(path)
            records.append(item)
            if len(records) >= MAX_PACKAGE_FILES:
                return {
                    "status": "PARTIAL_LIMIT_REACHED", "files": records,
                    "unknown_packages": unknown,
                    "unique_paths": len(unique_paths),
                }
    return {
        "status": "COMPLETE_FOR_QUERIED_PACKAGES", "files": records,
        "unknown_packages": unknown, "unique_paths": len(unique_paths),
    }


def owner(path: str) -> dict:
    return run(["dpkg-query", "-S", path])


def readelf_metadata(path: str, readelf: str) -> dict:
    header = run([readelf, "-h", path], timeout=10)
    dynamic = run([readelf, "-d", path], timeout=10)
    if header["status"] != "completed" or header["returncode"] != 0:
        return {"status": "UNKNOWN", "header": header, "dynamic": dynamic}
    header_text = header["stdout"]
    class_match = re.search(r"Class:\s*(.+)", header_text)
    machine_match = re.search(r"Machine:\s*(.+)", header_text)
    needed, soname = [], None
    if dynamic["status"] == "completed" and dynamic["returncode"] == 0:
        for line in dynamic["stdout"].splitlines():
            match = re.search(r"Shared library: \[(.*?)\]", line)
            if match:
                needed.append(match.group(1))
            match = re.search(r"Library soname: \[(.*?)\]", line)
            if match:
                soname = match.group(1)
        dynamic_status = "OBSERVED"
    else:
        dynamic_status = "UNKNOWN"
    return {
        "status": "OBSERVED",
        "elf_class": class_match.group(1).strip() if class_match else None,
        "machine": machine_match.group(1).strip() if machine_match else None,
        "soname": soname, "needed_libraries": needed,
        "dynamic_section_status": dynamic_status,
    }


def ldconfig_inventory() -> dict:
    tool = shutil.which("ldconfig")
    if not tool:
        return {"status": "UNKNOWN", "reason": "ldconfig_not_found", "libraries": {}}
    result = run([tool, "-p"])
    if result["status"] != "completed" or result["returncode"] != 0:
        return {"status": "UNKNOWN", "query": result, "libraries": {}}
    libraries: dict[str, list[str]] = {}
    for line in result["stdout"].splitlines():
        match = re.match(r"\s*(\S+)\s+\([^)]*\)\s+=>\s+(\S+)", line)
        if match:
            libraries.setdefault(match.group(1), []).append(match.group(2))
    return {"status": "OBSERVED", "libraries": libraries}


def elf_inventory(files: list[dict], library_map: dict) -> dict:
    readelf = shutil.which("readelf")
    if not readelf:
        return {"status": "UNKNOWN", "reason": "readelf_not_found", "elf_files": []}
    output, examined = [], 0
    for item in files:
        if not item.get("exists") or not item.get("is_file"):
            continue
        path = item["path"]
        try:
            with open(path, "rb") as stream:
                is_elf = stream.read(4) == b"\x7fELF"
        except OSError:
            continue
        if not is_elf:
            continue
        examined += 1
        if len(output) >= MAX_ELF_FILES:
            break
        metadata = readelf_metadata(path, readelf)
        dependencies = []
        for name in metadata.get("needed_libraries", []):
            candidates = library_map.get(name, [])
            dependencies.append({
                "needed": name,
                "resolution_status": "OBSERVED" if candidates else "UNKNOWN",
                "candidate_paths": candidates,
                "resolution_scope": "ldconfig_cache_only",
            })
        real_path = os.path.realpath(path)
        output.append({
            "path": path, "real_path": real_path,
            "package_from_dpkg_file_list": item["package"],
            "path_owner_query": owner(path),
            "real_path_owner_query": owner(real_path) if real_path != path else None,
            "elf": metadata, "dependencies": dependencies,
        })
    return {
        "status": "OBSERVED", "readelf_path": readelf,
        "elf_files_examined": examined, "elf_files": output,
        "limit_reached": examined > MAX_ELF_FILES,
        "interpretation": (
            "DT_NEEDED and ldconfig candidates do not prove actual runtime "
            "loading, loader selection, or code reachability."
        ),
    }


def command_inventory() -> dict:
    output = {}
    for name in COMMANDS:
        path = shutil.which(name)
        item = {"present_in_path": path is not None, "resolved_path": path}
        if path:
            item["real_path"] = os.path.realpath(path)
            item["owner_query"] = owner(path)
        else:
            item["absence_interpretation"] = "NOT_FOUND_IN_PATH_ONLY"
        output[name] = item
    return output


def python_extension_inventory() -> dict:
    output = {}
    for name in ("_ssl", "_sqlite3"):
        try:
            spec = importlib.util.find_spec(name)
            origin = spec.origin if spec else None
            item = {
                "available": spec is not None, "origin": origin,
                "status": "OBSERVED" if origin else "UNKNOWN",
            }
            if origin and Path(origin).is_file():
                item["owner_query"] = owner(origin)
                readelf = shutil.which("readelf")
                item["elf"] = (
                    readelf_metadata(origin, readelf) if readelf else
                    {"status": "UNKNOWN", "reason": "readelf_not_found"}
                )
            output[name] = item
        except Exception as exc:
            output[name] = {
                "status": "UNKNOWN", "error_type": type(exc).__name__,
                "error": str(exc),
            }
    return output


def source_callsite_candidates() -> dict:
    root = Path("/app")
    if not root.is_dir():
        return {"status": "UNKNOWN", "reason": "source_root_not_found", "matches": []}
    matches, files_seen, truncated = [], 0, False
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SOURCE_SUFFIXES:
            continue
        try:
            if path.stat().st_size > MAX_SOURCE_BYTES:
                continue
            content = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        files_seen += 1
        for line_number, line in enumerate(content.splitlines(), 1):
            tokens = [t for t in SOURCE_TOKENS if t.lower() in line.lower()]
            if tokens:
                matches.append({
                    "path": str(path), "line": line_number, "tokens": tokens,
                    "match_type": "STATIC_TEXT_MATCH_ONLY",
                    "excerpt": line.strip()[:300],
                })
                if len(matches) >= MAX_SOURCE_MATCHES:
                    truncated = True
                    break
        if truncated:
            break
    return {
        "status": "PARTIAL_LIMIT_REACHED" if truncated else "OBSERVED",
        "source_root": str(root), "files_examined": files_seen,
        "matches": matches, "truncated": truncated,
        "interpretation": (
            "Static text matches are candidate callsites, not a call graph, "
            "control-flow proof, invocation proof, or reachability proof."
        ),
    }


def process_identity() -> dict:
    try:
        raw = Path("/proc/1/cmdline").read_bytes()
        argv = [x.decode("utf-8", "replace") for x in raw.split(b"\0") if x]
        return {
            "status": "OBSERVED", "pid1_argv": argv,
            "pid1_executable": os.readlink("/proc/1/exe"),
            "scope": "audit-container invocation, not production entrypoint",
        }
    except Exception as exc:
        return {"status": "UNKNOWN", "error_type": type(exc).__name__, "error": str(exc)}


def main() -> int:
    packages = package_inventory()
    rows = packages.get("packages", [])
    files = package_files(rows)
    ldmap = ldconfig_inventory()
    report = {
        "schema": SCHEMA,
        "audit_type": "READ_ONLY_LINKAGE_EVIDENCE_COLLECTION",
        "authority": "NONE",
        "source": {
            "python_executable": sys.executable,
            "working_directory": os.getcwd(),
            "platform": sys.platform,
        },
        "package_inventory": packages,
        "package_file_inventory": files,
        "elf_dynamic_linkage": elf_inventory(files.get("files", []), ldmap.get("libraries", {})),
        "ldconfig_cache": {
            "status": ldmap.get("status"),
            "library_names": sorted(ldmap.get("libraries", {}).keys()),
        },
        "commands": command_inventory(),
        "python_extensions": python_extension_inventory(),
        "source_callsite_candidates": source_callsite_candidates(),
        "audit_process_identity": process_identity(),
        "limitations": [
            "This report is not a CVE applicability or exploitability verdict.",
            "dpkg-query ownership is limited to package database metadata.",
            "readelf DT_NEEDED does not prove a library was loaded at runtime.",
            "ldconfig cache candidates do not prove dynamic-loader resolution.",
            "Static source matches do not prove call-graph or entrypoint reachability.",
            "PID 1 here is the audit invocation, not necessarily the app entrypoint.",
            "Missing tools, incomplete mappings, and unresolved links remain UNKNOWN.",
            "No CVE is marked fixed, exploitable, waived, suppressed, or false positive.",
            "No package installation, update, removal, or network access is attempted.",
        ],
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
