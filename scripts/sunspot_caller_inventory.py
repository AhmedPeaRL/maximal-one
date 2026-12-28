from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "reports" / "sunspot_caller_inventory.json"
MAX_FILE_BYTES = 2_000_000

TOKENS = {
    "generator_module": r"generate_real_dataset",
    "generator_function": r"generate_lorenz",
    "generation_publisher": r"_publish_generation",
    "generation_reader": r"read_current_generation",
    "current_pointer": r"current\.json",
    "generation_manifest": r"generation\.json",
    "synthetic_csv": r"lorenz_x\.csv",
    "provenance_json": r"lorenz_x\.provenance\.json",
    "canonical_dataset": r"sunspots_full\.csv",
    "default_output": r"DEFAULT_OUTPUT_DIR",
    "canonical_constant": r"CANONICAL_SUNSPOT_FILE",
}


COMPILED = {
    name: re.compile(pattern, re.IGNORECASE)
    for name, pattern in TOKENS.items()
}


def classify_path(path: str) -> str:
    lower = path.lower()

    if lower.startswith(".github/workflows/"):
        return "workflow"
    if lower.startswith("tests/"):
        return "test"
    if lower.startswith(("docs/", "protocol/", "economy/")):
        return "documentation"
    if lower.startswith(("analysis/", "scripts/", "core/", "api/")):
        return "source"
    if lower.startswith("real-data/"):
        return "data"
    return "other"


def scan_bytes(path: str, payload: bytes) -> list[dict]:
    if b"\x00" in payload:
        return []

    text = payload.decode("utf-8", errors="replace")
    digest = hashlib.sha256(payload).hexdigest()
    findings = []

    for line_number, line in enumerate(text.splitlines(), 1):
        matched = [
            name for name, pattern in COMPILED.items()
            if pattern.search(line)
        ]

        if matched:
            findings.append({
                "path": path,
                "category": classify_path(path),
                "line": line_number,
                "terms": matched,
                "text": line[:300],
                "file_sha256": digest,
            })

    return findings


def tracked_paths() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )

    return [
        os.fsdecode(item)
        for item in result.stdout.split(b"\x00")
        if item
    ]


def main() -> int:
    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()

    matches = []
    scanned = 0
    skipped_large = []
    skipped_binary = []
    unreadable = []

    for name in tracked_paths():
        path = ROOT / name

        try:
            size = path.stat().st_size
            if size > MAX_FILE_BYTES:
                skipped_large.append(name)
                continue

            payload = path.read_bytes()

        except OSError as exc:
            unreadable.append({
                "path": name,
                "error": type(exc).__name__,
            })
            continue

        if b"\x00" in payload:
            skipped_binary.append(name)
            continue

        scanned += 1
        matches.extend(scan_bytes(name, payload))

    report = {
        "schema": "HCM_SUNSPOT_TRACKED_OCCURRENCE_INVENTORY_V1",
        "repository": os.environ.get("GITHUB_REPOSITORY"),
        "source_commit": commit,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "tracked_file_count": len(tracked_paths()),
        "scanned_text_file_count": scanned,
        "skipped_large_files": skipped_large,
        "skipped_binary_files": skipped_binary,
        "unreadable_files": unreadable,
        "match_count": len(matches),
        "matches": matches,
        "limitations": [
            "Static text occurrence inventory, not a complete call graph.",
            "Dynamic imports, reflection, generated code, runtime dispatch, "
            "and indirect consumers may not be discovered.",
            "Binary files and files above the declared size limit are excluded.",
            "Documentation references are retained and must be classified "
            "separately from executable callers.",
        ],
        "interpretation": (
            "Discovery evidence only. No claim of complete caller coverage, "
            "runtime behavior, or authorization is made."
        ),
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "source_commit": commit,
        "scanned_text_file_count": scanned,
        "match_count": len(matches),
        "skipped_large_count": len(skipped_large),
        "skipped_binary_count": len(skipped_binary),
        "unreadable_count": len(unreadable),
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
