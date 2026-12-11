#!/usr/bin/env python3
"""Read-only Debian Snapshot index and APT dependency audit.

This script never installs, upgrades, removes, or downloads packages. It:
- queries snapshot.debian.org's machine-readable timestamp API;
- selects the earliest available Debian and Debian-Security snapshots at or
  after the required package-publication floor;
- runs apt-get update against only those immutable snapshot URLs;
- verifies the exact package versions pinned by the current Dockerfile; and
- runs apt-get simulations for the same package groups.

A PASS means only that the selected snapshot indexes contain the exact versions
and APT can resolve the simulated transactions. It is not a successful Docker
build and does not authorize changing the Dockerfile.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

API = "https://snapshot.debian.org/mr/timestamp"
ARCHIVES = ("debian", "debian-security")
REQUIRED_AFTER = "20261209T000000Z"
TIMESTAMP_RE = re.compile(r"^\d{8}T\d{6}Z$")
APT_SOURCE_LIST_PATH = Path("/tmp/hcm-debian-snapshot.list")
APT_SOURCE_ARTIFACT_NAME = "debian-snapshot.list"

PACKAGE_GROUPS = {
    "security_core": {
        "libc6": "2.41-12+deb13u6",
        "libc-bin": "2.41-12+deb13u6",
        "openssl": "3.5.10-1~deb13u1",
        "libssl3t64": "3.5.10-1~deb13u1",
        "openssl-provider-legacy": "3.5.10-1~deb13u1",
    },
    "base_pins": {
        "zlib1g": "1:1.3.dfsg+really1.3.1-1+deb13u1",
        "libzstd1": "1.5.7+dfsg-1+deb13u1",
    },
}


def parse_timestamp_payload(payload: dict[str, Any], archive: str, floor: str) -> list[str]:
    """Return valid timestamps for one archive, filtered to >= floor."""
    result = payload.get("result", {})
    if isinstance(result, dict):
        values = result.get(archive, [])
    elif isinstance(result, list):
        if all(isinstance(item, str) for item in result):
            # The archive query parameter commonly returns a bare timestamp list.
            values = result
        else:
            values = [
                item.get("timestamp")
                for item in result
                if isinstance(item, dict) and item.get("archive") == archive
            ]
    else:
        values = []

    return sorted({
        value for value in values
        if isinstance(value, str)
        and TIMESTAMP_RE.fullmatch(value)
        and value >= floor
    })


def fetch_timestamps(archive: str, floor: str) -> tuple[list[str], str, str]:
    query = urllib.parse.urlencode({"after": floor, "archive": archive})
    url = f"{API}?{query}"
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "maximal-one-snapshot-audit/1.0", "Accept": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        raw = response.read()
    payload = json.loads(raw.decode("utf-8"))
    return parse_timestamp_payload(payload, archive, floor), hashlib.sha256(raw).hexdigest(), raw.decode("utf-8")


def make_sources(debian_ts: str, security_ts: str) -> str:
    return "\n".join([
        f"deb [check-valid-until=no signed-by=/usr/share/keyrings/debian-archive-keyring.pgp] https://snapshot.debian.org/archive/debian/{debian_ts}/ trixie main",
        f"deb [check-valid-until=no signed-by=/usr/share/keyrings/debian-archive-keyring.pgp] https://snapshot.debian.org/archive/debian/{debian_ts}/ trixie-updates main",
        f"deb [check-valid-until=no signed-by=/usr/share/keyrings/debian-archive-keyring.pgp] https://snapshot.debian.org/archive/debian-security/{security_ts}/ trixie-security main",
        "",
    ])


def run_command(args: list[str], *, env: dict[str, str] | None = None) -> dict[str, Any]:
    completed = subprocess.run(args, text=True, capture_output=True, env=env, check=False)
    return {
        "argv": args,
        "returncode": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
    }


def madison_has_version(output: str, package: str, version: str) -> bool:
    for line in output.splitlines():
        columns = [part.strip() for part in line.split("|")]
        if len(columns) >= 2 and columns[0] == package and columns[1] == version:
            return True
    return False


def write_outputs(output_dir: Path, report: dict[str, Any], text_parts: list[str]) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "debian-snapshot-reproducibility-v1.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (output_dir / "debian-snapshot-reproducibility-v1.txt").write_text(
        "\n\n".join(text_parts) + "\n", encoding="utf-8"
    )
    manifest = []
    for path in sorted(output_dir.rglob("*")):
        if path.is_file() and path.name != "SHA256SUMS":
            relative_path = path.relative_to(output_dir).as_posix()
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            manifest.append(f"{digest}  {relative_path}")
    (output_dir / "SHA256SUMS").write_text("\n".join(manifest) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts")
    parser.add_argument("--required-after", default=REQUIRED_AFTER)
    args = parser.parse_args()
    output_dir = Path(args.output_dir)
    parts: list[str] = []
    output_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "schema": "HCM_DEBIAN_SNAPSHOT_REPRODUCIBILITY_AUDIT_V1",
        "status": "NOT_RUN",
        "authority": "NONE",
        "required_after_utc": args.required_after,
        "source_commit": os.environ.get("HCM_SOURCE_COMMIT", "UNKNOWN"),
        "workflow_run_id": os.environ.get("HCM_WORKFLOW_RUN_ID", "UNKNOWN"),
        "job_id": os.environ.get("HCM_JOB_ID", "UNKNOWN"),
        "base_image": os.environ.get("HCM_BASE_IMAGE", "UNKNOWN"),
        "platform": os.environ.get("HCM_PLATFORM", "UNKNOWN"),
        "selected_snapshots": {},
        "api_sha256": {},
        "api_timestamps": {},
        "package_versions": PACKAGE_GROUPS,
        "apt_update": None,
        "package_index_checks": {},
        "simulations": {},
        "limitations": [
            "No package was installed, upgraded, removed, or downloaded.",
            "A passing index and simulation audit is not a successful Docker build.",
            "A passing result does not itself authorize changing the Dockerfile.",
            "Snapshot timestamps are selected independently for the Debian and Debian-Security archives.",
        ],
    }

    try:
        selected: dict[str, str] = {}
        missing_archives: list[str] = []
        for archive in ARCHIVES:
            timestamps, digest, raw_payload = fetch_timestamps(archive, args.required_after)
            report["api_sha256"][archive] = digest
            report["api_timestamps"][archive] = timestamps
            (output_dir / f"snapshot-api-{archive}.json").write_text(
                raw_payload + "\n", encoding="utf-8"
            )
            if not timestamps:
                missing_archives.append(archive)
                parts.append(f"{archive}: no timestamp returned at or after {args.required_after}")
            else:
                selected[archive] = timestamps[0]
        if missing_archives:
            report["status"] = "NO_SNAPSHOT_CANDIDATE_AFTER_REQUIRED_DATE"
            report["missing_archives"] = missing_archives
            report["selected_snapshots"] = selected
            write_outputs(output_dir, report, parts)
            print(report["status"])
            return 0
        report["selected_snapshots"] = selected
        parts.append("Selected snapshots (earliest available at/after the required floor):\n" + json.dumps(selected, indent=2))
    except Exception as exc:  # preserve evidence for API/network/JSON failures
        report["status"] = "SNAPSHOT_TIMESTAMP_API_ERROR"
        report["error"] = f"{type(exc).__name__}: {exc}"
        parts.append(report["error"])
        write_outputs(output_dir, report, parts)
        print(report["status"], report["error"], file=sys.stderr)
        return 2

    sources_text = make_sources(selected["debian"], selected["debian-security"])
    sources_path = APT_SOURCE_LIST_PATH
    lists_dir = Path("/var/lib/apt/lists-hcm-snapshot-v1")
    (lists_dir / "partial").mkdir(parents=True, exist_ok=True)
    sources_path.write_text(sources_text, encoding="utf-8")
    (output_dir / APT_SOURCE_ARTIFACT_NAME).write_text(sources_text, encoding="utf-8")

    apt_options = [
        "-o", f"Dir::Etc::sourcelist={sources_path}",
        "-o", "Dir::Etc::sourceparts=-",
        "-o", f"Dir::State::lists={lists_dir}",
        "-o", "APT::Get::List-Cleanup=0",
        "-o", "Acquire::Check-Valid-Until=false",
        "-o", "Acquire::Retries=3",
    ]
    update = run_command(["apt-get", *apt_options, "update"])
    report["apt_update"] = update
    parts.append("APT UPDATE\n" + update["stdout"] + update["stderr"])
    if update["returncode"] != 0:
        report["status"] = "SNAPSHOT_APT_UPDATE_FAILED"
        write_outputs(output_dir, report, parts)
        print(report["status"], file=sys.stderr)
        return 2

    all_versions_present = True
    for group_name, packages in PACKAGE_GROUPS.items():
        for package, version in packages.items():
            result = run_command(["apt-cache", *apt_options, "madison", package])
            present = madison_has_version(result["stdout"], package, version)
            report["package_index_checks"][f"{package}={version}"] = {
                "present": present,
                "madison": result["stdout"],
                "stderr": result["stderr"],
                "returncode": result["returncode"],
            }
            all_versions_present = all_versions_present and present
            parts.append(f"APT MADISON {package}={version}\n{result['stdout']}{result['stderr']}")

    if not all_versions_present:
        report["status"] = "PINNED_PACKAGE_VERSION_NOT_PRESENT_IN_SELECTED_SNAPSHOTS"
        write_outputs(output_dir, report, parts)
        print(report["status"], file=sys.stderr)
        return 1

    for group_name, packages in PACKAGE_GROUPS.items():
        pins = [f"{name}={version}" for name, version in packages.items()]
        simulation = run_command([
            "apt-get", *apt_options, "-s", "--no-install-recommends", "install", *pins
        ])
        report["simulations"][group_name] = simulation
        parts.append(f"APT SIMULATION {group_name}\n{simulation['stdout']}{simulation['stderr']}")
        if simulation["returncode"] != 0:
            report["status"] = "APT_DEPENDENCY_SIMULATION_FAILED"
            write_outputs(output_dir, report, parts)
            print(report["status"], file=sys.stderr)
            return 1

    inrelease_hashes = {}
    apt_index_hashes = {}
    for path in sorted(lists_dir.rglob("*")):
        if path.is_file():
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            apt_index_hashes[path.relative_to(lists_dir).as_posix()] = digest
            if path.name.endswith("InRelease"):
                inrelease_hashes[path.name] = digest
    report["inrelease_sha256"] = inrelease_hashes
    report["apt_index_sha256"] = apt_index_hashes
    report["status"] = "SNAPSHOT_INDEX_AND_DEPENDENCY_SIMULATION_PASS"
    report["interpretation"] = (
        "Exact pinned versions were present in the selected immutable snapshot indexes, "
        "and APT simulations resolved. A separate exact-commit Docker build and security "
        "rescan are still required before any Dockerfile snapshot pin is accepted."
    )
    parts.append("INRELEASE SHA256\n" + json.dumps(inrelease_hashes, indent=2, sort_keys=True))
    parts.append("APT INDEX SHA256\n" + json.dumps(apt_index_hashes, indent=2, sort_keys=True))
    parts.append("FINAL STATUS\n" + report["status"])
    write_outputs(output_dir, report, parts)
    print(report["status"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
