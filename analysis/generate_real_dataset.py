"""Synthetic Lorenz benchmark generator with generation-level publication.

This module must never create, replace, or modify the canonical observed
sunspot dataset at real-data/sunspots_full.csv.

Readers must resolve the current generation through current.json and verify
its manifest and payload hashes before using the files.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import os
import re
import shutil
import tempfile
import uuid
from pathlib import Path
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = REPOSITORY_ROOT / "real-data" / "synthetic"
CANONICAL_SUNSPOT_FILE = REPOSITORY_ROOT / "real-data" / "sunspots_full.csv"
DATA_FILENAME = "lorenz_x.csv"
PROVENANCE_FILENAME = "lorenz_x.provenance.json"
GENERATION_MANIFEST_FILENAME = "generation.json"
CURRENT_POINTER_FILENAME = "current.json"


def _sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _fsync_directory(directory: Path) -> None:
    flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)
    descriptor = os.open(directory, flags)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _write_fsynced(path: Path, payload: bytes) -> None:
    with path.open("xb") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())


def generate_lorenz(n: int = 2000, dt: float = 0.01) -> list[float]:
    if n < 2:
        raise ValueError("n must be at least 2")
    if not math.isfinite(dt) or dt <= 0:
        raise ValueError("dt must be a finite positive number")

    sigma, beta, rho = 10.0, 8.0 / 3.0, 28.0
    x, y, z = 1.0, 1.0, 1.0
    values: list[float] = []
    for _ in range(n):
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        if not all(math.isfinite(v) for v in (x, y, z)):
            raise RuntimeError("Lorenz generator produced a non-finite value")
        values.append(x)
    return values


def _canonical_path() -> Path:
    try:
        canonical = Path(CANONICAL_SUNSPOT_FILE).resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise RuntimeError(
            "Cannot resolve the canonical observed sunspot file; refusing to write"
        ) from exc
    if not canonical.is_file():
        raise RuntimeError("Canonical observed sunspot path is not a regular file")
    return canonical


def _assert_not_canonical_alias(path: Path, canonical: Path) -> None:
    path = Path(path)
    try:
        resolved = path.resolve(strict=False)
    except (OSError, RuntimeError) as exc:
        raise RuntimeError(f"Cannot safely resolve output destination: {path}") from exc
    if resolved == canonical:
        raise RuntimeError(f"Refusing to write to the canonical observed dataset: {path}")
    try:
        path.lstat()
    except FileNotFoundError:
        return
    except OSError as exc:
        raise RuntimeError(
            f"Cannot inspect output destination; refusing to write: {path}"
        ) from exc
    try:
        aliases = os.path.samefile(path, canonical)
    except OSError as exc:
        raise RuntimeError(
            f"Cannot verify output destination identity; refusing to write: {path}"
        ) from exc
    if aliases:
        raise RuntimeError(f"Refusing to overwrite an alias of the canonical dataset: {path}")


def _ensure_real_directory(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    if path.is_symlink() or not path.is_dir():
        raise RuntimeError(f"Output directory is not a real directory: {path}")


def _publish_generation(output_dir: Path, data_bytes: bytes, provenance_base: dict[str, Any]) -> dict[str, Any]:
    """Publish one immutable generation, then atomically switch current.json.

    The only visibility/commit point is os.replace(temp_current, current.json).
    A failed pointer replacement leaves the previous pointer untouched; the
    completed generation may remain as an unreferenced orphan for later cleanup.
    """
    canonical = _canonical_path()
    output_dir = Path(output_dir)
    _assert_not_canonical_alias(output_dir / CURRENT_POINTER_FILENAME, canonical)
    _ensure_real_directory(output_dir)
    generations_dir = output_dir / "generations"
    _ensure_real_directory(generations_dir)

    generation_id = uuid.uuid4().hex
    staging_dir = Path(tempfile.mkdtemp(prefix=".staging-", dir=generations_dir))
    final_dir = generations_dir / generation_id
    published = False
    try:
        _assert_not_canonical_alias(output_dir / CURRENT_POINTER_FILENAME, canonical)
        provenance = dict(provenance_base)
        provenance.update({
            "generation_id": generation_id,
            "data_file": DATA_FILENAME,
            "data_sha256": _sha256(data_bytes),
            "canonical_sunspot_file_modified": False,
        })
        provenance_bytes = (json.dumps(provenance, indent=2, sort_keys=True) + "\n").encode("utf-8")

        _write_fsynced(staging_dir / DATA_FILENAME, data_bytes)
        _write_fsynced(staging_dir / PROVENANCE_FILENAME, provenance_bytes)

        manifest = {
            "schema": "HCM_SYNTHETIC_LORENZ_GENERATION_MANIFEST_V1",
            "generation_id": generation_id,
            "data_file": DATA_FILENAME,
            "data_sha256": _sha256(data_bytes),
            "provenance_file": PROVENANCE_FILENAME,
            "provenance_sha256": _sha256(provenance_bytes),
        }
        manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")
        _write_fsynced(staging_dir / GENERATION_MANIFEST_FILENAME, manifest_bytes)
        _fsync_directory(staging_dir)

        # Atomic directory rename on the same filesystem; target is unique.
        os.rename(staging_dir, final_dir)
        published = True
        _fsync_directory(generations_dir)

        pointer = {
            "schema": "HCM_SYNTHETIC_LORENZ_CURRENT_POINTER_V1",
            "generation_id": generation_id,
            "manifest_file": f"generations/{generation_id}/{GENERATION_MANIFEST_FILENAME}",
            "manifest_sha256": _sha256(manifest_bytes),
        }
        pointer_bytes = (json.dumps(pointer, indent=2, sort_keys=True) + "\n").encode("utf-8")
        fd, temporary_name = tempfile.mkstemp(
            prefix=".current.", suffix=".tmp", dir=output_dir
        )
        temporary_pointer = Path(temporary_name)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(pointer_bytes)
                stream.flush()
                os.fsync(stream.fileno())
            _assert_not_canonical_alias(output_dir / CURRENT_POINTER_FILENAME, canonical)
            os.replace(temporary_pointer, output_dir / CURRENT_POINTER_FILENAME)
            _fsync_directory(output_dir)
        finally:
            try:
                temporary_pointer.unlink()
            except FileNotFoundError:
                pass

        return {
            "generation_id": generation_id,
            "generation_dir": final_dir,
            "data_file": final_dir / DATA_FILENAME,
            "provenance_file": final_dir / PROVENANCE_FILENAME,
            "manifest_file": final_dir / GENERATION_MANIFEST_FILENAME,
            "current_pointer": output_dir / CURRENT_POINTER_FILENAME,
            "metadata": provenance,
        }
    finally:
        if staging_dir.exists():
            shutil.rmtree(staging_dir, ignore_errors=True)
        # If pointer publication failed, retain the immutable generation as an
        # orphan; never delete a generation that may already be referenced.


def read_current_generation(output_dir: Path | str) -> dict[str, Any]:
    """Resolve and verify the current generation before returning its paths."""
    output_dir = Path(output_dir)
    if output_dir.is_symlink() or not output_dir.is_dir():
        raise RuntimeError("Synthetic output directory is missing or is not a real directory")
    generations_dir = output_dir / "generations"
    if generations_dir.is_symlink() or not generations_dir.is_dir():
        raise RuntimeError("Generation directory is missing or is not a real directory")
    pointer_path = output_dir / CURRENT_POINTER_FILENAME
    if pointer_path.is_symlink():
        raise RuntimeError("Current-generation pointer must not be a symlink")
    try:
        pointer = json.loads(pointer_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError("Current-generation pointer is missing or invalid") from exc

    generation_id = pointer.get("generation_id")
    if not isinstance(generation_id, str) or not re.fullmatch(r"[0-9a-f]{32}", generation_id):
        raise RuntimeError("Current-generation pointer contains an invalid generation id")
    expected_manifest_path = f"generations/{generation_id}/{GENERATION_MANIFEST_FILENAME}"
    if pointer.get("manifest_file") != expected_manifest_path:
        raise RuntimeError("Current-generation pointer contains an unexpected manifest path")

    generation_dir = generations_dir / generation_id
    if generation_dir.is_symlink() or not generation_dir.is_dir():
        raise RuntimeError("Current generation directory is missing or is not a real directory")
    manifest_path = generation_dir / GENERATION_MANIFEST_FILENAME
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise RuntimeError("Current generation manifest is missing or is not a regular file")
    try:
        manifest_bytes = manifest_path.read_bytes()
    except OSError as exc:
        raise RuntimeError("Current generation manifest is unavailable") from exc
    if _sha256(manifest_bytes) != pointer.get("manifest_sha256"):
        raise RuntimeError("Current generation manifest checksum mismatch")

    try:
        manifest = json.loads(manifest_bytes)
    except json.JSONDecodeError as exc:
        raise RuntimeError("Current generation manifest is invalid JSON") from exc
    if manifest.get("generation_id") != generation_id:
        raise RuntimeError("Generation identity mismatch")
    if manifest.get("data_file") != DATA_FILENAME or manifest.get("provenance_file") != PROVENANCE_FILENAME:
        raise RuntimeError("Generation manifest contains unexpected file names")

    data_path = generation_dir / DATA_FILENAME
    provenance_path = generation_dir / PROVENANCE_FILENAME
    if (data_path.is_symlink() or provenance_path.is_symlink()
            or not data_path.is_file() or not provenance_path.is_file()):
        raise RuntimeError("Current generation payload paths are not regular files")
    try:
        data_bytes = data_path.read_bytes()
        provenance_bytes = provenance_path.read_bytes()
    except OSError as exc:
        raise RuntimeError("Current generation payload is incomplete") from exc
    if _sha256(data_bytes) != manifest.get("data_sha256"):
        raise RuntimeError("Current generation data checksum mismatch")
    if _sha256(provenance_bytes) != manifest.get("provenance_sha256"):
        raise RuntimeError("Current generation provenance checksum mismatch")

    return {
        "generation_id": generation_id,
        "generation_dir": generation_dir,
        "data_file": data_path,
        "provenance_file": provenance_path,
        "manifest_file": manifest_path,
        "current_pointer": pointer_path,
        "manifest": manifest,
        "provenance": json.loads(provenance_bytes),
    }


def main(output_dir: Path | str = DEFAULT_OUTPUT_DIR, n: int = 2000, dt: float = 0.01) -> dict[str, Any]:
    values = generate_lorenz(n=n, dt=dt)
    csv_buffer = io.StringIO(newline="")
    writer = csv.writer(csv_buffer)
    writer.writerow(["value"])
    writer.writerows((value,) for value in values)
    data_bytes = csv_buffer.getvalue().encode("utf-8")
    provenance_base = {
        "schema": "HCM_SYNTHETIC_LORENZ_DATASET_PROVENANCE_V2",
        "data_kind": "SYNTHETIC",
        "scientific_role": "METHOD_AND_PIPELINE_BENCHMARK_ONLY",
        "not_observed_sunspot_data": True,
        "not_independent_empirical_evidence": True,
        "generator": "Lorenz system explicit Euler integration",
        "parameters": {"sigma": 10.0, "beta": 8.0 / 3.0, "rho": 28.0},
        "initial_state": [1.0, 1.0, 1.0],
        "sample_count": int(n),
        "time_step": float(dt),
    }
    return _publish_generation(Path(output_dir), data_bytes, provenance_base)


if __name__ == "__main__":
    result = main()
    print(f"Synthetic Lorenz benchmark written to {result['data_file']}")
    print(f"Current-generation pointer: {result['current_pointer']}")
