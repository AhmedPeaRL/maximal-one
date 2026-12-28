#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

TARGETS = [
    "analysis/real_lorenz_benchmark.py",
    "analysis/adversarial_noise_test.py",
    "analysis/structural_intelligence_test.py",
    "analysis/real_chaotic_benchmark.py",
    "analysis/lorenz96_benchmark.py",
    "analysis/archive/non_evidence/lorenz96_patch_legacy.py",
]

MAX_FILE_BYTES = 2 * 1024 * 1024
SELF_PATH = "scripts/benchmark_caller_inventory.py"


def git_output(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def aliases_for(target: str) -> tuple[str, ...]:
    path = Path(target)
    module = target[:-3].replace("/", ".") if target.endswith(".py") else target
    return tuple(sorted({target, path.name, path.stem, module}))


def classify_path(path: str) -> str:
    if path in TARGETS:
        return "target_implementation"
    if path.startswith(".github/workflows/"):
        return "workflow"
    if path.startswith("tests/"):
        return "test"
    if path.startswith("analysis/archive/non_evidence/"):
        return "archived_non_evidence"
    if path.startswith("docs/") or path.endswith((".md", ".rst")):
        return "documentation"
    if path.endswith((".py", ".js", ".ts", ".yml", ".yaml", ".sh")):
        return "source_or_configuration"
    return "other"


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    commit = git_output(root, "rev-parse", "HEAD")
    branch = git_output(root, "branch", "--show-current")

    tracked = git_output(root, "ls-files", "-z").split("\0")
    tracked = [p for p in tracked if p]

    missing_targets = [p for p in TARGETS if p not in tracked]
    if missing_targets:
        raise SystemExit(
            "Required target files are not tracked: "
            + ", ".join(missing_targets)
        )

    target_hashes = {}
    for target in TARGETS:
        target_hashes[target] = sha256_bytes(
            (root / target).read_bytes()
        )

    aliases = {target: aliases_for(target) for target in TARGETS}

    matches = []
    skipped = []
    scanned = 0

    for relative in tracked:
        if relative == SELF_PATH:
            continue

        path = root / relative

        if not path.is_file():
            skipped.append({"path": relative, "reason": "not_regular_file"})
            continue

        try:
            size = path.stat().st_size
            if size > MAX_FILE_BYTES:
                skipped.append({"path": relative, "reason": "over_size_limit"})
                continue

            raw = path.read_bytes()

            if b"\0" in raw:
                skipped.append({"path": relative, "reason": "binary"})
                continue

            content = raw.decode("utf-8")
        except UnicodeDecodeError:
            skipped.append({"path": relative, "reason": "non_utf8"})
            continue
        except OSError as exc:
            skipped.append({
                "path": relative,
                "reason": f"read_error:{type(exc).__name__}",
            })
            continue

        scanned += 1

        for line_number, line in enumerate(content.splitlines(), start=1):
            folded = line.casefold()

            for target, target_aliases in aliases.items():
                found = [
                    alias for alias in target_aliases
                    if alias.casefold() in folded
                ]

                if found:
                    matches.append({
                        "target": target,
                        "path": relative,
                        "line": line_number,
                        "category": classify_path(relative),
                        "matched_aliases": found,
                        "excerpt": line.strip()[:500],
                    })

    matches.sort(
        key=lambda item: (
            item["target"],
            item["path"],
            item["line"],
        )
    )

    report = {
        "schema": "HCM_BENCHMARK_CALLER_INVENTORY_V1",
        "commit": commit,
        "branch": branch,
        "scan_scope": "git_tracked_files",
        "tracked_files_total": len(tracked),
        "scanned_text_files": scanned,
        "skipped_files": skipped,
        "target_file_sha256": target_hashes,
        "match_count": len(matches),
        "matches": matches,
        "limitations": [
            "This is a lexical static inventory, not a complete call graph.",
            "Dynamic imports, reflection, generated code, external consumers, "
            "and runtime-only calls may not be detected.",
            "No benchmark module is imported or executed by this script.",
            "No network access or repository mutation is performed.",
        ],
    }

    output_dir = root / "artifacts"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / "benchmark_caller_inventory.json"

    output_path.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "schema": report["schema"],
        "commit": commit,
        "branch": branch,
        "tracked_files_total": len(tracked),
        "scanned_text_files": scanned,
        "skipped_files": len(skipped),
        "match_count": len(matches),
        "artifact": "artifacts/benchmark_caller_inventory.json",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
