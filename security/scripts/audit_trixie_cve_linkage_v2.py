#!/usr/bin/env python3
"""Read-only Debian package/file/ELF linkage evidence collector, V2.

Uses only the Python standard library. It does not install, update, remove,
modify, or execute target packages; it does not access the network; and it
makes no CVE applicability, exploitability, remediation, or promotion verdict.
Incomplete observations remain UNKNOWN or PARTIAL.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path
from typing import BinaryIO

SCHEMA = "HCM_TRIXIE_CVE_LINKAGE_AUDIT_V2"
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
SOURCE_EXCLUDED_DIRS = {
    ".git", ".venv", "venv", "node_modules", "__pycache__",
    "tests", "test", "fixtures", "vendor",
}
SOURCE_EXCLUDED_PREFIXES = (
    "security/scripts/audit_trixie_cve_",
)
MAX_PACKAGE_FILES = 20000
MAX_ELF_FILES = 4000
MAX_SOURCE_MATCHES = 3000
MAX_SOURCE_BYTES = 1_000_000
MAX_PROGRAM_HEADERS = 4096
MAX_DYNAMIC_BYTES = 16 * 1024 * 1024
MAX_STRTAB_BYTES = 16 * 1024 * 1024
MAX_ELF_STRING_BYTES = 4096

PT_LOAD = 1
PT_DYNAMIC = 2
DT_NULL = 0
DT_NEEDED = 1
DT_STRTAB = 5
DT_STRSZ = 10
DT_SONAME = 14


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
    except Exception as exc:  # observation errors are retained, not converted to absence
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
    complete = result.get("returncode") == 0 and len(rows) == len(TARGET_PACKAGES)
    return {
        "query": result,
        "status": "OBSERVED_COMPLETE" if complete else "UNKNOWN_OR_PARTIAL",
        "requested_package_count": len(TARGET_PACKAGES),
        "observed_package_count": len(rows),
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
        "status": "COMPLETE_FOR_QUERIED_PACKAGES" if not unknown else "PARTIAL_UNKNOWN_PACKAGES",
        "files": records, "unknown_packages": unknown,
        "unique_paths": len(unique_paths),
    }


def owner(path: str) -> dict:
    return run(["dpkg-query", "-S", path])


def _read_exact(stream: BinaryIO, offset: int, size: int, file_size: int,
                max_size: int = MAX_DYNAMIC_BYTES) -> bytes:
    if offset < 0 or size < 0 or size > max_size or offset + size > file_size:
        raise ValueError("ELF read is outside file bounds or configured size limit")
    stream.seek(offset)
    data = stream.read(size)
    if len(data) != size:
        raise ValueError("short ELF read")
    return data


def _cstring(table: bytes, offset: int) -> str:
    if offset < 0 or offset >= len(table):
        raise ValueError("dynamic string offset outside string table")
    end = table.find(b"\0", offset, min(len(table), offset + MAX_ELF_STRING_BYTES + 1))
    if end < 0:
        raise ValueError("dynamic string is unterminated or exceeds size limit")
    return table[offset:end].decode("utf-8", errors="replace")


def parse_elf_stream(stream: BinaryIO, file_size: int) -> dict:
    """Extract ELF header identity and DT_NEEDED/DT_SONAME without external tools."""
    try:
        ident = _read_exact(stream, 0, 16, file_size, 16)
        if ident[:4] != b"\x7fELF":
            return {"status": "UNKNOWN", "reason": "not_elf"}
        elf_class, data_encoding = ident[4], ident[5]
        if elf_class not in (1, 2) or data_encoding not in (1, 2):
            raise ValueError("unsupported ELF class or byte order")
        endian = "<" if data_encoding == 1 else ">"
        is_64 = elf_class == 2
        header_fmt = endian + ("HHIQQQIHHHHHH" if is_64 else "HHIIIIIHHHHHH")
        header_size = struct.calcsize(header_fmt)
        header = struct.unpack(header_fmt, _read_exact(stream, 16, header_size, file_size, 256))
        e_type, e_machine, _version, _entry, e_phoff, _shoff, _flags, _ehsize, e_phentsize, e_phnum, *_rest = header
        ph_fmt = endian + ("IIQQQQQQ" if is_64 else "IIIIIIII")
        ph_size = struct.calcsize(ph_fmt)
        if e_phnum == 0 or e_phnum > MAX_PROGRAM_HEADERS:
            if e_phnum == 0:
                return {
                    "status": "OBSERVED", "elf_class": 64 if is_64 else 32,
                    "machine": e_machine, "elf_type": e_type,
                    "endianness": "little" if endian == "<" else "big",
                    "soname": None, "needed_libraries": [],
                    "dynamic_section_status": "NO_PROGRAM_HEADERS",
                }
            raise ValueError("program header count exceeds limit or uses unsupported extended count")
        if e_phentsize < ph_size:
            raise ValueError("program header entry is shorter than ELF specification")
        ph_table_size = e_phentsize * e_phnum
        if ph_table_size > MAX_DYNAMIC_BYTES:
            raise ValueError("program header table exceeds size limit")
        ph_blob = _read_exact(stream, e_phoff, ph_table_size, file_size, MAX_DYNAMIC_BYTES)
        loads, dynamic_segments = [], []
        for index in range(e_phnum):
            start = index * e_phentsize
            values = struct.unpack(ph_fmt, ph_blob[start:start + ph_size])
            if is_64:
                p_type, _p_flags, p_offset, p_vaddr, _p_paddr, p_filesz, _p_memsz, _p_align = values
            else:
                p_type, p_offset, p_vaddr, _p_paddr, p_filesz, _p_memsz, _p_flags, _p_align = values
            if p_type == PT_LOAD:
                loads.append((p_offset, p_vaddr, p_filesz))
            elif p_type == PT_DYNAMIC:
                dynamic_segments.append((p_offset, p_filesz))
        base = {
            "status": "OBSERVED", "elf_class": 64 if is_64 else 32,
            "machine": e_machine, "elf_type": e_type,
            "endianness": "little" if endian == "<" else "big",
        }
        if not dynamic_segments:
            return {**base, "soname": None, "needed_libraries": [],
                    "dynamic_section_status": "NO_PT_DYNAMIC"}
        dyn_fmt = endian + ("qQ" if is_64 else "iI")
        dyn_size = struct.calcsize(dyn_fmt)
        entries = []
        for dyn_offset, dyn_bytes in dynamic_segments:
            if dyn_bytes > MAX_DYNAMIC_BYTES or dyn_bytes < dyn_size:
                raise ValueError("dynamic segment has invalid size")
            blob = _read_exact(stream, dyn_offset, dyn_bytes, file_size, MAX_DYNAMIC_BYTES)
            terminated = False
            for pos in range(0, len(blob) - dyn_size + 1, dyn_size):
                tag, value = struct.unpack(dyn_fmt, blob[pos:pos + dyn_size])
                if tag == DT_NULL:
                    terminated = True
                    break
                entries.append((tag, value))
            if not terminated:
                raise ValueError("dynamic segment lacks DT_NULL terminator")
        strtab_vaddr = next((value for tag, value in entries if tag == DT_STRTAB), None)
        strtab_size = next((value for tag, value in entries if tag == DT_STRSZ), None)
        needed_offsets = [value for tag, value in entries if tag == DT_NEEDED]
        soname_offset = next((value for tag, value in entries if tag == DT_SONAME), None)
        if strtab_vaddr is None or strtab_size is None:
            if needed_offsets or soname_offset is not None:
                raise ValueError("dynamic string table metadata is missing")
            return {**base, "soname": None, "needed_libraries": [],
                    "dynamic_section_status": "NO_STRING_TABLE_ENTRIES"}
        if strtab_size > MAX_STRTAB_BYTES:
            raise ValueError("dynamic string table exceeds size limit")
        strtab_offset = None
        for p_offset, p_vaddr, p_filesz in loads:
            if p_vaddr <= strtab_vaddr < p_vaddr + p_filesz:
                candidate = p_offset + (strtab_vaddr - p_vaddr)
                if (strtab_vaddr - p_vaddr) + strtab_size <= p_filesz:
                    strtab_offset = candidate
                    break
        if strtab_offset is None:
            raise ValueError("dynamic string table virtual address cannot be mapped to file bytes")
        table = _read_exact(stream, strtab_offset, strtab_size, file_size, MAX_STRTAB_BYTES)
        needed = [_cstring(table, offset) for offset in needed_offsets]
        soname = _cstring(table, soname_offset) if soname_offset is not None else None
        return {
            **base, "soname": soname, "needed_libraries": needed,
            "dynamic_section_status": "OBSERVED",
        }
    except Exception as exc:
        return {
            "status": "UNKNOWN", "reason": "elf_parse_error",
            "error_type": type(exc).__name__, "error": str(exc),
        }


def elf_metadata(path: str) -> dict:
    try:
        with open(path, "rb") as stream:
            size = os.fstat(stream.fileno()).st_size
            return parse_elf_stream(stream, size)
    except FileNotFoundError:
        return {"status": "UNKNOWN", "reason": "file_not_found"}
    except PermissionError:
        return {"status": "UNKNOWN", "reason": "permission_denied"}
    except OSError as exc:
        return {"status": "UNKNOWN", "reason": "io_error", "error": str(exc)}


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
    output, examined, unknown = [], 0, 0
    truncated = False
    for item in files:
        if not item.get("exists") or not item.get("is_file"):
            continue
        path = item["path"]
        try:
            with open(path, "rb") as stream:
                if stream.read(4) != b"\x7fELF":
                    continue
        except OSError:
            continue
        if len(output) >= MAX_ELF_FILES:
            truncated = True
            break
        examined += 1
        metadata = elf_metadata(path)
        if metadata.get("status") != "OBSERVED":
            unknown += 1
        dependencies = []
        for name in metadata.get("needed_libraries", []):
            candidates = library_map.get(name, [])
            dependencies.append({
                "needed": name,
                "resolution_status": "CANDIDATE_PATHS_FOUND" if candidates else "UNKNOWN_NO_LDCONFIG_MATCH",
                "candidate_paths": candidates,
                "resolution_scope": "ldconfig_cache_only_not_runtime_loader_proof",
            })
        real_path = os.path.realpath(path)
        output.append({
            "path": path, "real_path": real_path,
            "package_from_dpkg_file_list": item["package"],
            "path_owner_query": owner(path),
            "real_path_owner_query": owner(real_path) if real_path != path else None,
            "elf": metadata, "dependencies": dependencies,
        })
    if truncated:
        status = "PARTIAL_LIMIT_REACHED"
    elif examined == 0:
        status = "UNKNOWN_NO_ELF_FILES_IN_SCOPE"
    elif unknown:
        status = "PARTIAL_UNKNOWN_ELF_METADATA"
    else:
        status = "OBSERVED"
    return {
        "status": status, "parser": "PYTHON_STDLIB_ELF_DYNAMIC_V1",
        "elf_files_examined": examined, "elf_files": output,
        "unknown_elf_count": unknown, "limit_reached": truncated,
        "interpretation": (
            "DT_NEEDED and ldconfig candidate paths do not prove actual runtime "
            "loading, loader selection, symbol binding, or code reachability."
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
                item["elf"] = elf_metadata(origin)
            output[name] = item
        except Exception as exc:
            output[name] = {
                "status": "UNKNOWN", "error_type": type(exc).__name__,
                "error": str(exc),
            }
    return output


def _source_path_excluded(path: Path, root: Path) -> bool:
    try:
        relative = path.relative_to(root).as_posix()
    except ValueError:
        return True
    if any(part in SOURCE_EXCLUDED_DIRS for part in path.relative_to(root).parts):
        return True
    return relative.startswith(SOURCE_EXCLUDED_PREFIXES)


def source_callsite_candidates() -> dict:
    root = Path("/app")
    if not root.is_dir():
        return {"status": "UNKNOWN", "reason": "source_root_not_found", "matches": []}
    matches, files_seen, truncated = [], 0, False
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SOURCE_SUFFIXES:
            continue
        if _source_path_excluded(path, root):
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
                    "match_type": "STATIC_TEXT_MATCH_ONLY_NOT_CALL_GRAPH",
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
        "excluded_directory_names": sorted(SOURCE_EXCLUDED_DIRS),
        "excluded_collector_prefixes": list(SOURCE_EXCLUDED_PREFIXES),
        "matches": matches, "truncated": truncated,
        "interpretation": (
            "Static text matches are candidate references, not a call graph, "
            "control-flow proof, invocation proof, or reachability proof. "
            "Test, vendor, virtual-environment, and collector self-matches are excluded."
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
    try:
        collector_sha256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    except OSError:
        collector_sha256 = None
    report = {
        "schema": SCHEMA,
        "audit_type": "READ_ONLY_LINKAGE_EVIDENCE_COLLECTION",
        "authority": "NONE",
        "collector": {
            "path": str(Path(__file__)),
            "sha256": collector_sha256,
            "elf_parser": "PYTHON_STDLIB_ELF_DYNAMIC_V1",
        },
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
            "ELF DT_NEEDED entries do not prove actual runtime loading or symbol binding.",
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
