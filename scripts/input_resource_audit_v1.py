from __future__ import annotations

from pathlib import Path

import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
import time
import psutil

import numpy as np
import pandas as pd


SCHEMA = "HCM_INPUT_RESOURCE_AUDIT_V1"

DATASETS = {
    "sunspots": "real-data/sunspots_full.csv",
    "hadcet_monthly": "real-data/hadcet_monthly.csv",
    "fred_indpro": "real-data/fred_indpro_monthly.csv",
    "co2": "real-data/co2_atmospheric_clean.csv",
    "passengers": "real-data/airline_passengers.csv",
    "cosmic_rays": "real-data/cosmic_rays_clean.csv",
    "extended": "real-data/sunspots_global_extended.csv",
    "temperature": "real-data/temperature_global.csv",
    "sp500": "real-data/sp500.csv",
}

BASE_DATASET = "real-data/sunspots_full.csv"
EXTENDED_DATASET = "real-data/sunspots_global_extended.csv"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fingerprint(path: Path) -> dict:
    if not path.is_file():
        return {
            "path": str(path),
            "exists": False,
            "sha256": None,
            "size_bytes": None,
        }

    stat = path.stat()
    return {
        "path": str(path),
        "exists": True,
        "sha256": sha256_file(path),
        "size_bytes": stat.st_size,
    }


def source_paths(root: Path) -> list[Path]:
    paths = {root / item for item in DATASETS.values()}
    paths.add(root / BASE_DATASET)
    paths.add(root / EXTENDED_DATASET)
    return sorted(paths)


def numeric_classification(values) -> dict:
    series = pd.Series(values)
    numeric = pd.to_numeric(series, errors="coerce")
    finite = numeric.replace([np.inf, -np.inf], np.nan).dropna()

    result = {
        "input_count": int(len(series)),
        "numeric_count": int(numeric.notna().sum()),
        "finite_count": int(len(finite)),
        "non_numeric_count": int(numeric.isna().sum()),
        "non_finite_count": int(
            np.isinf(
                numeric.dropna().to_numpy(dtype=np.float64)
            ).sum()
        ),
        "constant": None,
        "standard_deviation": None,
    }

    if len(finite):
        values_array = finite.to_numpy(dtype=np.float64)
        std = float(np.std(values_array))
        result["constant"] = bool(std < 1e-12)
        result["standard_deviation"] = std

    return result


def date_diagnostics(values) -> dict:
    """
    Normalize Series, PeriodIndex, DatetimeIndex, or array-like
    date values without relying on Series.asi8.
    """
    if isinstance(values, pd.PeriodIndex):
        normalized = values.to_timestamp()

    elif isinstance(values, pd.DatetimeIndex):
        normalized = values

    elif isinstance(values, pd.Series):
        if isinstance(values.dtype, pd.PeriodDtype):
            normalized = values.dt.to_timestamp()
        else:
            normalized = pd.to_datetime(
                values,
                errors="coerce",
                utc=True,
            )

    else:
        normalized = pd.to_datetime(
            values,
            errors="coerce",
            utc=True,
        )

    dates = pd.DatetimeIndex(normalized)
    dates = dates[~dates.isna()]

    if len(dates) == 0:
        return {
            "explicit_timestamp_values": 0,
            "duplicate_timestamps": 0,
            "cadence_seconds_median": None,
            "cadence_regular": None,
        }

    ordered = dates.sort_values()
    duplicate_count = int(ordered.duplicated().sum())
    unique = ordered.drop_duplicates()

    if len(unique) < 2:
        cadence = None
        regular = None
    else:
        deltas = np.diff(unique.asi8)
        cadence = float(np.median(deltas) / 1_000_000_000)
        regular = bool(np.all(deltas == deltas[0]))

    return {
        "explicit_timestamp_values": int(len(dates)),
        "duplicate_timestamps": duplicate_count,
        "cadence_seconds_median": cadence,
        "cadence_regular": regular,
    }


def csv_structure(
    path: Path,
    skip_initial_lines: int = 0,
) -> dict:
    """
    Count logical CSV records with csv.reader.
    reader.line_num tracks physical lines, so quoted multiline
    fields are not incorrectly counted as multiple records.
    """
    result = {
        "path": str(path),
        "status": "NOT_SCANNED",
        "logical_records": 0,
        "physical_lines": 0,
        "expected_width": None,
        "malformed_width_records": 0,
        "skipped_initial_lines": 0,
        "parser_error": None,
    }

    if not path.is_file():
        result["status"] = "MISSING"
        return result

    try:
        with path.open(
            "r",
            encoding="utf-8-sig",
            newline="",
            errors="replace",
        ) as stream:
            sample = stream.read(8192)
            stream.seek(0)
            skipped_lines = 0

            for _ in range(max(0, int(skip_initial_lines))):
                if stream.readline() == "":
                    break
                skipped_lines += 1

            sample = stream.read(8192)

            try:
                dialect = csv.Sniffer().sniff(
                    sample,
                    delimiters=",;\t|",
                )
            except csv.Error:
                dialect = csv.excel

            stream.seek(0)

            for _ in range(skipped_lines):
                stream.readline()

            reader = csv.reader(
                stream,
                dialect,
                strict=True,
            )
            expected_width = None

            for row in reader:
                if not row:
                    continue

                result["logical_records"] += 1

                if expected_width is None:
                    expected_width = len(row)
                    result["expected_width"] = expected_width
                elif len(row) != expected_width:
                    result["malformed_width_records"] += 1

            result["physical_lines"] = (
                reader.line_num + skipped_lines
            )

            result["skipped_initial_lines"] = skipped_lines
            result["status"] = "SCANNED"

    except Exception as exc:
        result["status"] = "PARSER_ERROR"
        result["parser_error"] = (
            f"{type(exc).__name__}: {exc}"
        )

    return result


def worker(mode: str, input_path: str) -> int:
    """
    Runs inside an isolated child process.
    The production parser source is imported unchanged.
    """
    try:
        if mode == "load_series":
            from analysis.load_real_datasets import load_series
            values = load_series(input_path)

        elif mode == "load_sunspots":
            import scripts.prepare_canonical_inputs as canonical
            canonical.BASE_DATASET = input_path
            values = canonical.load_sunspots()

        else:
            raise ValueError(f"Unknown worker mode: {mode}")

        array = np.asarray(values, dtype=np.float64)

        payload = {
            "status": "OK",
            "mode": mode,
            "input_path": input_path,
            "output_count": int(array.size),
            "output_size_bytes": int(array.nbytes),
            "all_finite": bool(np.all(np.isfinite(array))),
            "mean": float(np.mean(array)) if array.size else None,
            "standard_deviation": (
                float(np.std(array)) if array.size else None
            ),
        }

    except SystemExit as exc:
        payload = {
            "status": "SYSTEM_EXIT",
            "mode": mode,
            "input_path": input_path,
            "exit_code": exc.code,
            "message": str(exc),
        }

    except BaseException as exc:
        payload = {
            "status": "ERROR",
            "mode": mode,
            "input_path": input_path,
            "exception_type": type(exc).__name__,
            "message": str(exc),
        }

    print(json.dumps(payload, sort_keys=True))
    return 0


def run_child(
    script_path: Path,
    mode: str,
    input_path: Path,
    timeout_seconds: int,
) -> dict:
    repo_root = script_path.resolve().parents[1]

    command = [
        sys.executable,
        "-m",
        "scripts.input_resource_audit_v1",
        "--worker",
        mode,
        str(input_path.resolve()),
    ]

    started = time.perf_counter()
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=repo_root,
    )

    peak_rss = 0
    sampled_cpu_seconds = 0.0
    timed_out = False

    try:
        child = psutil.Process(process.pid)

        while True:
            try:
                stdout, stderr = process.communicate(timeout=0.05)
                break
            except subprocess.TimeoutExpired:
                try:
                    info = child.memory_info()
                    peak_rss = max(peak_rss, int(info.rss))
                    cpu = child.cpu_times()
                    sampled_cpu_seconds = (
                        float(cpu.user) + float(cpu.system)
                    )
                except psutil.Error:
                    pass

                if time.perf_counter() - started > timeout_seconds:
                    timed_out = True
                    process.kill()
                    stdout, stderr = process.communicate()
                    break

        try:
            info = child.memory_info()
            peak_rss = max(peak_rss, int(info.rss))
            cpu = child.cpu_times()
            sampled_cpu_seconds = (
                float(cpu.user) + float(cpu.system)
            )
        except psutil.Error:
            pass

    except psutil.Error:
        stdout, stderr = process.communicate()

    elapsed = time.perf_counter() - started

    payload = None
    for line in reversed((stdout or "").splitlines()):
        try:
            payload = json.loads(line)
            break
        except json.JSONDecodeError:
            continue

    return {
        "mode": mode,
        "input_path": str(input_path),
        "process_return_code": process.returncode,
        "timed_out": timed_out,
        "elapsed_seconds": elapsed,
        "sampled_cpu_seconds": sampled_cpu_seconds,
        "sampled_peak_rss_bytes": peak_rss,
        "stdout_json": payload,
        "stderr": (stderr or "")[-12000:],
        "measurement_note": (
            "RSS and CPU are sampled while the child is alive; "
            "short-lived peaks may be missed."
        ),
    }


def workspace_files(root: Path, output_dir: Path) -> set[str]:
    excluded = {
        ".git",
        "__pycache__",
        ".venv",
        "venv",
    }

    found = set()

    for current, dirs, files in os.walk(root):
        dirs[:] = [
            name for name in dirs
            if name not in excluded
        ]

        current_path = Path(current)

        try:
            current_path.relative_to(output_dir)
            continue
        except ValueError:
            pass

        for name in files:
            path = current_path / name
            try:
                relative = path.relative_to(root)
            except ValueError:
                continue

            found.add(relative.as_posix())

    return found


def source_code_paths(root: Path) -> list[Path]:
    return [
        root / "scripts/input_resource_audit_v1.py",
        root / "tests/test_input_resource_audit_v1.py",
        root / "analysis/load_real_datasets.py",
        root / "scripts/prepare_canonical_inputs.py",
        root / ".github/workflows/input-resource-audit-review-v1.yml",
    ]
    

def read_cgroup_limits() -> dict:
    def read_value(path: str):
        try:
            return Path(path).read_text(
                encoding="utf-8"
            ).strip()
        except (OSError, UnicodeError):
            return None

    return {
        "cpu_max": read_value(
            "/sys/fs/cgroup/cpu.max"
        ),
        "memory_max": read_value(
            "/sys/fs/cgroup/memory.max"
        ),
    }


def collect_audit_failures(report: dict) -> list[str]:
    failures = []

    optional_missing = {"extended"}

    for item in report.get("load_series_runs", []):
        dataset = item.get("dataset", "unknown")
        status = item.get("status", "NO_STATUS")

        if (
            status == "MISSING_SOURCE"
            and dataset in optional_missing
        ):
            continue

        if status != "OK":
            failures.append(
                f"{dataset}: parser status is {status}"
            )

        measurement = item.get("measurement")

        if not isinstance(measurement, dict):
            failures.append(
                f"{dataset}: missing measurement record"
            )
            continue

        if measurement.get("timed_out"):
            failures.append(
                f"{dataset}: worker timed out"
            )

        if measurement.get("process_return_code") != 0:
            failures.append(
                f"{dataset}: non-zero process return code"
            )

        payload = measurement.get("stdout_json")

        if not isinstance(payload, dict):
            failures.append(
                f"{dataset}: missing structured worker output"
            )
        elif payload.get("status") != "OK":
            failures.append(
                f"{dataset}: worker status is "
                f"{payload.get('status')}"
            )

    canonical = report.get("load_sunspots_run", {})

    if canonical.get("status") != "OK":
        failures.append(
            "canonical load_sunspots status is not OK"
        )

    if canonical.get("timed_out"):
        failures.append(
            "canonical load_sunspots timed out"
        )

    if canonical.get("process_return_code") != 0:
        failures.append(
            "canonical load_sunspots returned non-zero"
        )

    canonical_payload = canonical.get("stdout_json")

    if (
        not isinstance(canonical_payload, dict)
        or canonical_payload.get("status") != "OK"
    ):
        failures.append(
            "canonical load_sunspots has invalid worker output"
        )

    if report.get("changed_input_files"):
        failures.append(
            "input source files changed during audit"
        )

    if report.get("changed_source_code_files"):
        failures.append(
            "source code files changed during audit"
        )

    for item in report.get("csv_structure", []):
        if item.get("status") == "PARSER_ERROR":
            failures.append(
                f"CSV structural scan failed: {item.get('path')}"
            )

    return failures


def run_audit(root: Path, output_dir: Path) -> dict:
    root = root.resolve()
    output_dir = output_dir.resolve()

    real_data_dir = (root / "real-data").resolve()

    try:
        output_dir.relative_to(real_data_dir)
    except ValueError:
        pass
    else:
        raise ValueError(
            "Output directory must be outside real-data/"
        )

    output_dir.mkdir(parents=True, exist_ok=True)

    before_workspace = workspace_files(root, output_dir)
    paths = source_paths(root)

    before = {
        str(path.relative_to(root)): fingerprint(path)
        for path in paths
    }

    code_paths = source_code_paths(root)

    code_before = {
        str(path.relative_to(root)): fingerprint(path)
        for path in code_paths
    }

    structural = [
        csv_structure(
            path,
            skip_initial_lines=(
                1
                if path.name == "temperature_global.csv"
                else 0
            ),
        )
        for path in paths
    ]

    parser_runs = []

    for name, relative in DATASETS.items():
        path = root / relative

        if not path.is_file():
            parser_runs.append({
                "dataset": name,
                "status": "MISSING_SOURCE",
                "path": relative,
            })
            continue

        measurement = run_child(
            Path(__file__).resolve(),
            "load_series",
            path,
            timeout_seconds=300,
        )

        worker_result = measurement.get("stdout_json") or {}

        parser_runs.append({
            "dataset": name,
            "status": worker_result.get(
                "status",
                "NO_STRUCTURED_RESULT",
            ),
            "path": relative,
            "measurement": measurement,
        })
        
    base_path = root / BASE_DATASET

    if base_path.is_file():
        canonical_run = run_child(
            Path(__file__).resolve(),
            "load_sunspots",
            base_path,
            timeout_seconds=300,
        )
    else:
        canonical_run = {
            "status": "MISSING_SOURCE",
            "path": BASE_DATASET,
        }

    canonical_run["status"] = (
        (canonical_run.get("stdout_json") or {}).get(
            "status",
            "NO_STRUCTURED_RESULT",
        )
    )

    after = {
        str(path.relative_to(root)): fingerprint(path)
        for path in paths
    }
    code_after = {
        str(path.relative_to(root)): fingerprint(path)
        for path in code_paths
    }

    changed_source_code_files = [
        key
        for key in code_before
        if code_before[key] != code_after[key]
    ]

    after_workspace = workspace_files(root, output_dir)

    changed_inputs = []
    for key in before:
        if before[key] != after[key]:
            changed_inputs.append(key)

    report = {
        "schema": SCHEMA,
        "repository": "AhmedPeaRL/maximal-one",
        "execution_mode": "READ_ONLY_INPUT_RESOURCE_AUDIT",
        "source_parser_files": {
            "analysis/load_real_datasets.py": (
                "production parser imported without modification"
            ),
            "scripts/prepare_canonical_inputs.py": (
                "load_sunspots() only; main() was not called"
            ),
        },
        "execution_identity": {
            "commit_sha": os.environ.get("GITHUB_SHA"),
            "git_ref": os.environ.get("GITHUB_REF"),
            "python_version": sys.version,
            "audit_schema": SCHEMA,
        },
        "runner_resources": {
            "logical_cpu_count": os.cpu_count(),
            "physical_memory_total_bytes": (
                psutil.virtual_memory().total
            ),
            "available_memory_at_start_bytes": (
                psutil.virtual_memory().available
            ),
            "filesystem_total_bytes": (
                psutil.disk_usage(str(root)).total
            ),
            "filesystem_free_bytes": (
                psutil.disk_usage(str(root)).free
            ),
            "cgroup_limits": read_cgroup_limits(),
            "resource_scope_note": (
                "Host-visible CPU and memory values are not "
                "assumed to be container quotas. Raw cgroup "
                "limits are recorded separately when available."
            ),
        },
        "source_fingerprints_before": before,
        "source_fingerprints_after": after,
        "source_code_fingerprints_before": code_before,
        "source_code_fingerprints_after": code_after,
        "changed_source_code_files": changed_source_code_files,
        "changed_input_files": changed_inputs,
        "csv_structure": structural,
        "load_series_runs": parser_runs,
        "load_sunspots_run": canonical_run,
        "workspace_files_created": sorted(
            after_workspace - before_workspace
        ),
        "workspace_files_removed": sorted(
            before_workspace - after_workspace
        ),
        "timestamp_diagnostics": {
            "status": "NOT_EXPOSED_BY_PRODUCTION_PARSER_API",
            "note": (
                "The production parsers return normalized numeric "
                "arrays and do not expose source timestamps. "
                "No cadence is inferred from row order."
            ),
        },
        "limitations": [
            "This is a static input and parser-resource audit, not a scientific analysis.",
            "RSS and CPU are sampled; very short peaks may be missed.",
            "CSV structural width checks are independent diagnostics, not a replacement parser.",
            "Cadence is not inferred from row order or invented dates.",
            "A successful parser run does not establish data provenance or replication independence.",
        ],
        "scientific_claim_support": False,
        "confirmatory_authority": False,
        "promotion_authority": False,
        "authority": "NONE",
    }

    report["audit_failures"] = collect_audit_failures(report)

    report_path = output_dir / "input_resource_audit_v1.json"
    report_path.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    manifest = {
        "schema": "HCM_INPUT_RESOURCE_AUDIT_HASH_MANIFEST_V1",
        "report": report_path.name,
        "report_sha256": sha256_file(report_path),
        "report_size_bytes": report_path.stat().st_size,

        "source_fingerprints_before": before,
        "source_fingerprints_after": after,

        "source_code_fingerprints_before": code_before,
        "source_code_fingerprints_after": code_after,

        "source_code_fingerprints_unchanged": (
            not changed_source_code_files
        ),
        "changed_source_code_files": changed_source_code_files,

        "source_fingerprints_unchanged": not changed_inputs,
        "changed_input_files": changed_inputs,
    }

    (output_dir / "sha256_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", nargs=2, metavar=("MODE", "PATH"))
    parser.add_argument(
        "--root",
        default=".",
        help="Repository root",
    )
    parser.add_argument(
        "--output-dir",
        default="artifacts/input-resource-audit",
    )
    args = parser.parse_args()

    if args.worker:
        return worker(args.worker[0], args.worker[1])

    report = run_audit(
        Path(args.root),
        Path(args.output_dir),
    )

    print(json.dumps({
        "schema": report["schema"],
        "changed_input_files": report["changed_input_files"],
        "report": str(
            Path(args.output_dir) / "input_resource_audit_v1.json"
        ),
        "authority": "NONE",
    }, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
