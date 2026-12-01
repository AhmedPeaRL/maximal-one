#!/usr/bin/env python3
"""Read-only applicability inventory for selected Debian Trixie CVEs.

This script collects observations only.
It does not declare vulnerabilities fixed, exploitable, or false positive.
It does not install, update, remove, or modify system packages.
"""

from __future__ import annotations

import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


SCHEMA = "HCM_TRIXIE_CVE_APPLICABILITY_AUDIT_V1"

PACKAGE_NAMES = [
    "libncursesw6",
    "ncurses-bin",
    "libtinfo6",

    "libssl3t64",
    "openssl",
    "openssl-provider-legacy",

    "libsqlite3-0",

    "libsystemd0",
    "libudev1",

    "libacl1",

    "bsdutils",
    "util-linux",
    "libblkid1",
    "liblastlog2-2",
    "libmount1",
    "libsmartcols1",
    "libuuid1",
    "login",
    "mount",

    "perl-base",
]

COMMAND_NAMES = [
    "infocmp",
    "mount",
    "umount",
    "findmnt",
    "nsenter",
    "setfacl",
    "getfacl",
    "openssl",
    "systemd-homed",
]

SYSTEMD_PATHS = [
    "/usr/lib/systemd/systemd-homed",
    "/lib/systemd/systemd-homed",
    "/usr/lib/systemd/systemd-homed.service",
    "/lib/systemd/systemd-homed.service",
]

SQLITE_FEATURES = [
    "ENABLE_FTS5",
    "ENABLE_SESSION",
    "ENABLE_PREUPDATE_HOOK",
    "SECURE_DELETE",
]


def run(argv: list[str], timeout: int = 10) -> dict:
    try:
        result = subprocess.run(
            argv,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            check=False,
        )
        return {
            "status": "completed",
            "returncode": result.returncode,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
        }
    except FileNotFoundError:
        return {"status": "not_found"}
    except subprocess.TimeoutExpired:
        return {"status": "timeout"}
    except Exception as exc:
        return {
            "status": "error",
            "error_type": type(exc).__name__,
            "error": str(exc),
        }


def package_inventory() -> dict:
    result = run([
        "dpkg-query",
        "-W",
        "-f=${binary:Package}\t${Version}\t${db:Status-Status}\n",
        *PACKAGE_NAMES,
    ])

    rows = []
    if result.get("status") == "completed":
        for line in result["stdout"].splitlines():
            fields = line.split("\t")
            if len(fields) == 3:
                rows.append({
                    "package": fields[0],
                    "version": fields[1],
                    "status": fields[2],
                })

    return {
        "query": result,
        "observed_packages": rows,
    }


def command_inventory() -> dict:
    output = {}

    for name in COMMAND_NAMES:
        path = shutil.which(name)

        item = {
            "present_in_path": path is not None,
            "resolved_path": path,
        }

        if path:
            item["real_path"] = os.path.realpath(path)
            item["owner_query"] = run([
                "dpkg-query",
                "-S",
                path,
            ])

        output[name] = item

    return output


def systemd_inventory() -> dict:
    output = {}

    for candidate in SYSTEMD_PATHS:
        path = Path(candidate)
        output[candidate] = {
            "exists": path.exists(),
            "is_file": path.is_file(),
            "is_executable": os.access(candidate, os.X_OK),
        }

    return output


def python_runtime_inventory() -> dict:
    output = {
        "python_version": sys.version,
        "platform": platform.platform(),
    }

    try:
        import sqlite3

        options = []
        try:
            options = [
                row[0]
                for row in sqlite3.connect(":memory:").execute(
                    "PRAGMA compile_options"
                )
            ]
        except Exception:
            pass

        output["sqlite"] = {
            "module_version": sqlite3.version,
            "runtime_version": sqlite3.sqlite_version,
            "compile_options": options,
            "selected_features": {
                feature: any(
                    feature in option for option in options
                )
                for feature in SQLITE_FEATURES
            },
        }
    except Exception as exc:
        output["sqlite"] = {
            "status": "error",
            "error_type": type(exc).__name__,
            "error": str(exc),
        }

    try:
        import ssl

        output["openssl_runtime"] = {
            "version": ssl.OPENSSL_VERSION,
            "version_info": list(ssl.OPENSSL_VERSION_INFO),
        }
    except Exception as exc:
        output["openssl_runtime"] = {
            "status": "error",
            "error_type": type(exc).__name__,
            "error": str(exc),
        }

    for module_name in ("sqlite3", "ssl"):
        try:
            spec = importlib.util.find_spec(module_name)
            output.setdefault("python_modules", {})[module_name] = {
                "available": spec is not None,
                "origin": spec.origin if spec else None,
            }
        except Exception as exc:
            output.setdefault("python_modules", {})[module_name] = {
                "status": "error",
                "error": str(exc),
            }

    return output


def perl_inventory() -> dict:
    return {
        "archive_tar": run([
            "perl",
            "-MArchive::Tar",
            "-e",
            (
                "print $Archive::Tar::VERSION, qq(\\n); "
                "print $INC{'Archive/Tar.pm'}, qq(\\n);"
            ),
        ]),
    }


def runtime_identity() -> dict:
    status = {}

    try:
        for line in Path("/proc/self/status").read_text().splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                if key in (
                    "Uid",
                    "Gid",
                    "CapEff",
                    "CapPrm",
                    "CapBnd",
                    "NoNewPrivs",
                ):
                    status[key] = value.strip()
    except Exception as exc:
        status["read_error"] = str(exc)

    return {
        "uid": os.getuid(),
        "gid": os.getgid(),
        "proc_status": status,
        "container_runtime_context": (
            "Observed from inside the current process. "
            "This does not independently prove host configuration."
        ),
    }


def main() -> int:
    report = {
        "schema": SCHEMA,
        "audit_type": "READ_ONLY_OBSERVATION",
        "authority": "NONE",
        "source": {
            "python_executable": sys.executable,
            "working_directory": os.getcwd(),
        },
        "package_inventory": package_inventory(),
        "commands": command_inventory(),
        "systemd_paths": systemd_inventory(),
        "python_runtime": python_runtime_inventory(),
        "perl": perl_inventory(),
        "runtime_identity": runtime_identity(),
        "interpretation_limits": [
            "Presence does not establish exploitability.",
            "Absence from PATH does not prove absence from the image.",
            "Package ownership does not establish vulnerable code reachability.",
            "Runtime feature availability does not prove attacker reachability.",
            "Container restrictions do not constitute a package fix.",
            "No CVE is marked fixed, waived, suppressed, or false positive.",
            "No package installation or modification was attempted.",
        ],
    }

    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
