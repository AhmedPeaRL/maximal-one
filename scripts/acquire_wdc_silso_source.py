#!/usr/bin/env python3
"""Acquire and compare the official WDC-SILSO monthly SN V2.0 series.

Read-only with respect to real-data/sunspots_full.csv. The script writes only
raw acquisition evidence and a JSON report under real-data/source-snapshots/wdc_silso/.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import urllib.error
import urllib.request
import tempfile
from urllib.parse import urlparse
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
ANALYSIS_FILE = ROOT / "real-data" / "sunspots_full.csv"
OUTPUT_DIR = ROOT / "real-data" / "source-snapshots" / "wdc_silso"
RAW_FILE = OUTPUT_DIR / "SN_m_tot_V2.0.csv"
REPORT_FILE = OUTPUT_DIR / "comparison_report.json"
SOURCE_URL = "https://www.sidc.be/SILSO/DATA/SN_m_tot_V2.0.csv"
INFO_URL = "https://www.sidc.be/SILSO/infosnmtot"
DOI = "https://doi.org/10.24414/qnza-ac80"
LICENSE = "CC BY-NC 4.0"
MAX_DOWNLOAD_BYTES = 20 * 1024 * 1024
TIMEOUT_SECONDS = 45


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str | None:
    if not path.is_file():
        return None
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic_write(path: Path, data: bytes) -> None:
    path = Path(path)
    canonical = ANALYSIS_FILE.resolve(strict=False)

    if path.resolve(strict=False) == canonical:
        raise RuntimeError(
            "Refusing to write to the canonical analysis file"
        )

    if ANALYSIS_FILE.exists() and path.exists():
        try:
            if os.path.samefile(path, ANALYSIS_FILE):
                raise RuntimeError(
                    "Refusing to overwrite an alias of the canonical analysis file"
                )
        except OSError:
            pass

    path.parent.mkdir(parents=True, exist_ok=True)

    fd, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.",
        suffix=".tmp",
        dir=path.parent,
    )
    temporary = Path(temporary_name)

    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())

        os.replace(temporary, path)

        directory_fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)

    finally:
        try:
            temporary.unlink()
        except FileNotFoundError:
            pass


class SIDCOnlyRedirectHandler(urllib.request.HTTPRedirectHandler):
    APPROVED_HOSTS = {"www.sidc.be", "sidc.be"}

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlparse(newurl)

        if (
            target.scheme != "https"
            or target.hostname not in self.APPROVED_HOSTS
            or target.port not in (None, 443)
            or target.username is not None
            or target.password is not None
        ):
            raise urllib.error.HTTPError(
                newurl,
                code,
                "Blocked redirect outside approved SIDC HTTPS hosts",
                headers,
                fp,
            )

        return super().redirect_request(
            req, fp, code, msg, headers, newurl
        )

def fetch_source() -> bytes:
    request = urllib.request.Request(
        SOURCE_URL,
        headers={
            "User-Agent": "HCM-WDC-SILSO-readonly-audit/1.0",
            "Accept": "text/csv,text/plain;q=0.9,*/*;q=0.1",
        },
        method="GET",
    )

    opener = urllib.request.build_opener(SIDCOnlyRedirectHandler())

    with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
        status = getattr(response, "status", 200)
        if status != 200:
            raise RuntimeError(
                f"Official source returned HTTP {status}"
            )

        final_url = urlparse(response.geturl())
        if (
            final_url.scheme != "https"
            or final_url.hostname not in SIDCOnlyRedirectHandler.APPROVED_HOSTS
        ):
            raise RuntimeError(
                "Official source ended outside approved HTTPS SIDC hosts"
            )

        data = response.read(MAX_DOWNLOAD_BYTES + 1)

    if not data:
        raise RuntimeError("Official source returned an empty response")

    if len(data) > MAX_DOWNLOAD_BYTES:
        raise RuntimeError(
            "Official source exceeded the 20 MiB safety limit"
        )

    return data


def canonical_decimal(value: Decimal) -> str:
    """Normalize harmless decimal formatting differences for exact value checks."""
    normalized = value.normalize()
    return format(normalized, "f")


def parse_rows(data: bytes, label: str) -> list[dict[str, Any]]:
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{label}: source is not valid UTF-8") from exc

    rows: list[dict[str, Any]] = []
    reader = csv.reader(io.StringIO(text), delimiter=";", strict=True)
    for line_number, raw in enumerate(reader, start=1):
        if not raw or all(not cell.strip() for cell in raw):
            continue
        if len(raw) != 7:
            raise ValueError(
                f"{label}: line {line_number} has {len(raw)} columns; expected 7"
            )
        cells = [cell.strip() for cell in raw]
        try:
            year = int(cells[0])
            month = int(cells[1])
            decimal_year = Decimal(cells[2])
            value = Decimal(cells[3])
            error = Decimal(cells[4])
            observations = int(cells[5])
            definitive = int(cells[6])
        except (ValueError, InvalidOperation) as exc:
            raise ValueError(f"{label}: invalid numeric field on line {line_number}") from exc

        if year < 1749 or not 1 <= month <= 12:
            raise ValueError(f"{label}: invalid year/month on line {line_number}")
        if not all(x.is_finite() for x in (decimal_year, value, error)):
            raise ValueError(f"{label}: non-finite numeric value on line {line_number}")
        if value < 0 and value != Decimal("-1"):
            raise ValueError(f"{label}: invalid sunspot value on line {line_number}")
        if error < 0 and error != Decimal("-1"):
            raise ValueError(f"{label}: invalid standard deviation on line {line_number}")
        if observations < -1 or definitive not in (0, 1):
            raise ValueError(f"{label}: invalid count/status on line {line_number}")

        # SILSO decimal-year values follow its documented time convention.
        # Validate the year interval and monotonicity without imposing a
        # guessed month-midpoint formula.
        if not Decimal(year) <= decimal_year < Decimal(year + 1):
            raise ValueError(f"{label}: decimal year outside its calendar year on line {line_number}")

        rows.append({
            "year": year,
            "month": month,
            "period": f"{year:04d}-{month:02d}",
            "decimal_year": decimal_year,
            "value": value,
            "error": error,
            "observations": observations,
            "definitive": definitive,
            "normalized": (
                str(year), f"{month:02d}", canonical_decimal(decimal_year),
                canonical_decimal(value), canonical_decimal(error),
                str(observations), str(definitive)
            ),
        })
    if not rows:
        raise ValueError(f"{label}: no data rows found")
    return rows


def check_monthly_sequence(rows: list[dict[str, Any]], label: str) -> dict[str, Any]:
    if rows[0]["period"] != "1749-01":
        return {"passed": False, "reason": f"{label} does not begin at 1749-01"}
    gaps: list[dict[str, str]] = []
    duplicates: list[str] = []
    previous_key: tuple[int, int] | None = None
    previous_decimal: Decimal | None = None
    seen: set[str] = set()
    for row in rows:
        key = (row["year"], row["month"])
        period = row["period"]
        if period in seen:
            duplicates.append(period)
        seen.add(period)
        if previous_decimal is not None and row["decimal_year"] <= previous_decimal:
            gaps.append({"after": "non-increasing decimal-year", "before": period})
        previous_decimal = row["decimal_year"]
        if previous_key is not None:
            py, pm = previous_key
            expected = (py + 1, 1) if pm == 12 else (py, pm + 1)
            if key != expected:
                gaps.append({"after": f"{py:04d}-{pm:02d}", "before": period})
        previous_key = key
    return {
        "passed": not gaps and not duplicates,
        "row_count": len(rows),
        "first_period": rows[0]["period"],
        "last_period": rows[-1]["period"],
        "gap_count": len(gaps),
        "duplicate_count": len(duplicates),
        "gaps_sample": gaps[:10],
        "duplicates_sample": duplicates[:10],
    }


def compare_prefix(local_rows: list[dict[str, Any]], source_rows: list[dict[str, Any]]) -> dict[str, Any]:
    mismatches: list[dict[str, Any]] = []
    if len(source_rows) < len(local_rows):
        return {
            "passed": False,
            "local_rows": len(local_rows),
            "source_rows": len(source_rows),
            "mismatch_count": 1,
            "mismatches": [{"reason": "official source is shorter than the repository analysis file"}],
        }
    for index, local in enumerate(local_rows):
        source = source_rows[index]
        if local["normalized"] != source["normalized"]:
            mismatches.append({
                "row_index_1_based": index + 1,
                "local_period": local["period"],
                "source_period": source["period"],
                "local_values": list(local["normalized"]),
                "source_values": list(source["normalized"]),
            })
            if len(mismatches) >= 20:
                break
    return {
        "passed": len(mismatches) == 0,
        "local_rows": len(local_rows),
        "source_rows": len(source_rows),
        "matched_prefix_rows": len(local_rows) if not mismatches else None,
        "mismatch_count_at_least": len(mismatches),
        "mismatches_sample": mismatches,
    }


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    started = datetime.now(timezone.utc).isoformat()
    analysis_hash_before = sha256_file(ANALYSIS_FILE)
    report: dict[str, Any] = {
        "schema": "HCM_WDC_SILSO_MONTHLY_SOURCE_AUDIT_V1",
        "status": "FAIL",
        "created_at_utc": started,
        "source_url": SOURCE_URL,
        "source_info_url": INFO_URL,
        "dataset": "International Sunspot Number V2.0 — monthly mean total",
        "doi": DOI,
        "license": LICENSE,
        "analysis_file": "real-data/sunspots_full.csv",
        "analysis_file_sha256_before": analysis_hash_before,
        "analysis_file_modified": False,
        "prefix_match": False,
        "sequence_checks_passed": False,
        "errors": [],
    }

    try:
        if analysis_hash_before is None:
            raise FileNotFoundError("Required analysis file real-data/sunspots_full.csv is missing")
        source_bytes = fetch_source()
        source_hash = sha256_bytes(source_bytes)
        atomic_write(RAW_FILE, source_bytes)
        report["raw_source_file"] = "real-data/source-snapshots/wdc_silso/SN_m_tot_V2.0.csv"
        report["raw_source_sha256"] = source_hash
        report["raw_source_bytes"] = len(source_bytes)

        local_bytes = ANALYSIS_FILE.read_bytes()
        local_rows = parse_rows(local_bytes, "repository analysis file")
        source_rows = parse_rows(source_bytes, "official WDC-SILSO source")
        local_sequence = check_monthly_sequence(local_rows, "repository analysis file")
        source_sequence = check_monthly_sequence(source_rows, "official source")
        prefix = compare_prefix(local_rows, source_rows)

        report.update({
            "analysis_file_sha256": sha256_bytes(local_bytes),
            "analysis_row_count": len(local_rows),
            "analysis_first_period": local_rows[0]["period"],
            "analysis_last_period": local_rows[-1]["period"],
            "source_row_count": len(source_rows),
            "source_first_period": source_rows[0]["period"],
            "source_last_period": source_rows[-1]["period"],
            "source_missing_value_count": sum(row["value"] == Decimal("-1") for row in source_rows),
            "source_provisional_row_count": sum(row["definitive"] == 0 for row in source_rows),
            "analysis_sequence": local_sequence,
            "source_sequence": source_sequence,
            "prefix_comparison": prefix,
            "prefix_match": bool(prefix["passed"]),
            "sequence_checks_passed": bool(local_sequence["passed"] and source_sequence["passed"]),
        })
        if not report["sequence_checks_passed"]:
            report["errors"].append("Monthly sequence checks failed")
        if not report["prefix_match"]:
            report["errors"].append("Repository analysis file does not match the official source prefix")
        report["status"] = "PASS" if not report["errors"] else "FAIL"

    except (OSError, urllib.error.URLError, ValueError, RuntimeError, csv.Error) as exc:
        report["errors"].append(f"{type(exc).__name__}: {exc}")
        report["status"] = "FAIL"

    analysis_hash_after = sha256_file(ANALYSIS_FILE)
    report["analysis_file_sha256_after"] = analysis_hash_after
    report["analysis_file_modified"] = analysis_hash_before != analysis_hash_after
    if report["analysis_file_modified"]:
        report["status"] = "FAIL"
        report["errors"].append("Analysis file hash changed during read-only acquisition")
    report["completed_at_utc"] = datetime.now(timezone.utc).isoformat()

    atomic_write(
        REPORT_FILE,
        (json.dumps(report, indent=2, sort_keys=True) + "\n").encode("utf-8"),
    )
    print(json.dumps({
        "status": report["status"],
        "prefix_match": report.get("prefix_match"),
        "sequence_checks_passed": report.get("sequence_checks_passed"),
        "analysis_file_modified": report.get("analysis_file_modified"),
        "errors": report["errors"],
        "report_file": str(REPORT_FILE.relative_to(ROOT)),
    }, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
