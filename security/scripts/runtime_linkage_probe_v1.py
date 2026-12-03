#!/usr/bin/env python3
"""Bounded, non-confirmatory runtime linkage observation for the HCM container.

Uses synthetic in-memory inputs only. It does not load real datasets, invoke
scripts.generate_report, evaluate strict_claim.json, access the network, or write files.
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib
import io
import json
import os
import platform
import re
import sqlite3
import ssl
import sys
import time
import zlib
from pathlib import Path
from typing import Iterable

SCHEMA = "HCM_RUNTIME_LINKAGE_OBSERVATION_V1"
AUTHORITY = "NONE"
CLASSIFICATION = "NON_CONFIRMATORY_RUNTIME_OBSERVATION_ONLY"

TARGET_LIBRARY_TOKENS = (
    "_ssl", "_sqlite3", "libssl.so", "libcrypto.so", "libsqlite3.so",
    "openblas", "libsystemd", "libacl", "ncurses", "libmount",
    "libblkid", "libuuid",
)


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def parse_proc_maps(text: str) -> list[str]:
    """Return unique absolute mapped paths; anonymous mappings are omitted."""
    found: set[str] = set()
    for line in text.splitlines():
        fields = line.split(maxsplit=5)
        if len(fields) != 6:
            continue
        path = fields[5]
        if not path.startswith("/"):
            continue
        if path.endswith(" (deleted)"):
            path = path[:-10]
        found.add(path)
    return sorted(found)


def parse_mountinfo(
    text: str,
    mount_point: str = "/tmp",
) -> list[dict]:
    """Return mount records for one exact mount point."""

    def unescape(value: str) -> str:
        return re.sub(
            r"\\([0-7]{3})",
            lambda match: chr(int(match.group(1), 8)),
            value,
        )

    records = []

    for line in text.splitlines():
        if " - " not in line:
            continue

        before, after = line.split(" - ", 1)
        before_fields = before.split()
        after_fields = after.split()

        if len(before_fields) < 6 or len(after_fields) < 3:
            continue

        observed_mount = unescape(before_fields[4])

        if observed_mount != mount_point:
            continue

        records.append({
            "mount_point": observed_mount,
            "mount_options": before_fields[5].split(","),
            "filesystem_type": after_fields[0],
            "source": unescape(after_fields[1]),
            "super_options": after_fields[2].split(","),
            "raw_line": line,
        })

    return records


def select_target_paths(paths: Iterable[str]) -> list[str]:
    return sorted({
        path for path in paths
        if any(token in path.lower() for token in TARGET_LIBRARY_TOKENS)
    })


def _module_path(module: object) -> str | None:
    value = getattr(module, "__file__", None)
    return str(value) if value else None


def main() -> int:
    started = time.monotonic()
    expected_sha = os.environ.get("EXPECTED_SOURCE_SHA", "")
    if not re.fullmatch(r"[0-9a-f]{40}", expected_sha):
        print(json.dumps({
            "schema": SCHEMA,
            "authority": AUTHORITY,
            "classification": CLASSIFICATION,
            "status": "BLOCKED",
            "reason": "EXPECTED_SOURCE_SHA_MISSING_OR_INVALID",
        }, sort_keys=True))
        return 2

    # The project module prints informational lines during import; suppress
    # those lines so stdout contains exactly one machine-readable JSON document.
    with contextlib.redirect_stdout(io.StringIO()):
        determinism = importlib.import_module("analysis.hard_determinism_lock")
        fixed_precision = importlib.import_module("analysis.fixed_precision")

    import numpy as np
    import _ssl
    import _sqlite3

    # Small synthetic numerical kernel. No HCM statistic or claim is evaluated.
    left = np.arange(4096, dtype=np.float64).reshape(64, 64)
    right = left @ left.T
    numeric_digest = sha256_bytes(np.ascontiguousarray(right).tobytes())

    # In-memory SQLite operations; FTS5 is exercised only if compiled in.
    connection = sqlite3.connect(":memory:")
    compile_options = sorted(
        row[0] for row in connection.execute("PRAGMA compile_options")
    )
    fts5_compiled = any(option == "ENABLE_FTS5" for option in compile_options)
    fts5_status = "NOT_AVAILABLE"
    fts5_match_count = None
    if fts5_compiled:
        connection.execute(
            "CREATE VIRTUAL TABLE runtime_probe_fts USING fts5(body)"
        )
        connection.execute(
            "INSERT INTO runtime_probe_fts(body) VALUES (?)",
            ("synthetic runtime linkage probe",),
        )
        fts5_match_count = connection.execute(
            "SELECT count(*) FROM runtime_probe_fts "
            "WHERE runtime_probe_fts MATCH ?",
            ("synthetic",),
        ).fetchone()[0]
        fts5_status = "EXERCISED"
    session_compiled = any(option == "ENABLE_SESSION" for option in compile_options)
    connection.close()

    # Construct a local TLS context only. No socket or network operation occurs.
    tls_context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    tls_context.minimum_version = ssl.TLSVersion.TLSv1_2

    compressed = zlib.compress(b"HCM runtime linkage probe", level=6)
    decompressed = zlib.decompress(compressed)
    fixed_value = fixed_precision.freeze_float(0.123456789, digits=6)

    maps_text = Path("/proc/self/maps").read_text(
        encoding="utf-8", errors="replace"
    )
    mountinfo_text = Path("/proc/self/mountinfo").read_text(
        encoding="utf-8",
        errors="replace",
    )

    tmp_mount_records = []

    for line in mountinfo_text.splitlines():
        if " - " not in line:
            continue

        before, after = line.split(" - ", 1)
        before_fields = before.split()
        after_fields = after.split()

        if len(before_fields) < 6 or len(after_fields) < 3:
            continue

        mount_point = before_fields[4]

        if mount_point != "/tmp":
            continue

        tmp_mount_records.append({
            "mount_point": mount_point,
            "mount_options": before_fields[5].split(","),
            "filesystem_type": after_fields[0],
            "source": after_fields[1],
            "super_options": after_fields[2].split(","),
            "raw_line": line,
        })
    mapped_paths = parse_proc_maps(maps_text)
    target_paths = select_target_paths(mapped_paths)

    report = {
        "schema": SCHEMA,
        "authority": AUTHORITY,
        "classification": CLASSIFICATION,
        "status": "OBSERVED",
        "source_identity": {
            "expected_source_sha": expected_sha,
            "identity_source": "workflow_input_bound_to_github_sha",
        },
        "process": {
            "pid": os.getpid(),
            "ppid": os.getppid(),
            "uid": os.getuid(),
            "gid": os.getgid(),
            "executable": sys.executable,
            "argv": list(sys.argv),
            "cwd": os.getcwd(),
            "python_version": sys.version,
            "platform": platform.platform(),
        },
        "project_modules": {
            "hard_determinism_lock": _module_path(determinism),
            "determinism_manifest": determinism.determinism_manifest(),
            "fixed_precision": _module_path(fixed_precision),
            "freeze_float_synthetic_result": fixed_value,
        },
        "native_extensions": {
            "_ssl": _module_path(_ssl),
            "_sqlite3": _module_path(_sqlite3),
        },
        "workload": {
            "kind": "small_synthetic_in_memory_runtime_smoke",
            "numpy_version": np.__version__,
            "numpy_result_shape": list(right.shape),
            "numpy_result_sha256": numeric_digest,
            "sqlite_version": sqlite3.sqlite_version,
            "sqlite_compile_options": compile_options,
            "sqlite_fts5_compiled": fts5_compiled,
            "sqlite_fts5_status": fts5_status,
            "sqlite_fts5_match_count": fts5_match_count,
            "sqlite_session_compiled": session_compiled,
            "sqlite_session_api_exercised": False,
            "openssl_version": ssl.OPENSSL_VERSION,
            "tls_context_created": isinstance(tls_context, ssl.SSLContext),
            "network_access_attempted": False,
            "quic_api_exercised": False,
            "zlib_round_trip_ok": decompressed == b"HCM runtime linkage probe",
            "real_dataset_read": False,
            "generate_report_invoked": False,
            "strict_claim_loaded": False,
            "scientific_metric_computed": False,
        },
        "mount_observation": {
            "source": "/proc/self/mountinfo",
            "tmp_mount_records": tmp_mount_records,
            "tmp_mount_record_count": len(tmp_mount_records),
        },
        "runtime_linkage": {
            "proc_maps_sha256": sha256_bytes(maps_text.encode("utf-8")),
            "mapped_path_count": len(mapped_paths),
            "target_library_paths": target_paths,
            "mapped_paths": mapped_paths,
        },
        "duration_seconds": round(time.monotonic() - started, 6),
        "limitations": [
            "This is a diagnostic process, not the production application entrypoint.",
            "Mapped paths establish process mappings, not application call reachability.",
            "LD_DEBUG output is collected separately by the workflow.",
            "Observed bindings do not establish exploitability or non-exploitability.",
            "Libraries absent from this probe remain UNKNOWN for other workloads.",
        ],
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
