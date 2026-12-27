"""Synthetic Lorenz benchmark generator.

This module must never create, replace, or modify the canonical observed
sunspot dataset at real-data/sunspots_full.csv.
"""
from __future__ import annotations

import csv
import io
import json
import math
import os
import tempfile
from pathlib import Path
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = REPOSITORY_ROOT / "real-data" / "synthetic"
CANONICAL_SUNSPOT_FILE = REPOSITORY_ROOT / "real-data" / "sunspots_full.csv"


def generate_lorenz(n: int = 2000, dt: float = 0.01) -> list[float]:
    if n < 2:
        raise ValueError("n must be at least 2")
    if not math.isfinite(dt) or dt <= 0:
        raise ValueError("dt must be a finite positive number")

    sigma = 10.0
    beta = 8.0 / 3.0
    rho = 28.0
    x, y, z = 1.0, 1.0, 1.0
    values: list[float] = []

    for _ in range(n):
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z

        x += dx * dt
        y += dy * dt
        z += dz * dt

        if not math.isfinite(x):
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
        raise RuntimeError(
            "Canonical observed sunspot path is not a regular file"
        )

    return canonical


def _assert_not_canonical_alias(path: Path, canonical: Path) -> None:
    path = Path(path)

    try:
        resolved = path.resolve(strict=False)
    except (OSError, RuntimeError) as exc:
        raise RuntimeError(
            f"Cannot safely resolve output destination: {path}"
        ) from exc

    if resolved == canonical:
        raise RuntimeError(
            f"Refusing to write to the canonical observed dataset: {path}"
        )

    try:
        path.lstat()
    except FileNotFoundError:
        return
    except OSError as exc:
        raise RuntimeError(
            f"Cannot inspect output destination; refusing to write: {path}"
        ) from exc

    try:
        aliases_canonical = os.path.samefile(path, canonical)
    except OSError as exc:
        raise RuntimeError(
            f"Cannot verify output destination identity; refusing to write: {path}"
        ) from exc

    if aliases_canonical:
        raise RuntimeError(
            f"Refusing to overwrite an alias of the canonical dataset: {path}"
        )


def _atomic_write_pair(
    files: list[tuple[Path, bytes]],
) -> None:
    """Stage both outputs first, then atomically replace each destination.

    Each destination replacement is atomic individually. The pair is not a
    filesystem-wide transaction if the second replacement fails.
    """
    canonical = _canonical_path()
    destinations = [Path(path) for path, _ in files]

    resolved_destinations: list[Path] = []

    for path in destinations:
        _assert_not_canonical_alias(path, canonical)

        try:
            resolved = path.resolve(strict=False)
        except (OSError, RuntimeError) as exc:
            raise RuntimeError(
                f"Cannot safely resolve output destination: {path}"
            ) from exc

        if resolved in resolved_destinations:
            raise RuntimeError(
                "Output destinations resolve to the same path"
            )

        resolved_destinations.append(resolved)

    for path in destinations:
        path.parent.mkdir(parents=True, exist_ok=True)
        _assert_not_canonical_alias(path, canonical)

    staged: list[tuple[Path, Path]] = []

    try:
        for (path, payload) in files:
            path = Path(path)

            fd, temporary_name = tempfile.mkstemp(
                prefix=f".{path.name}.",
                suffix=".tmp",
                dir=path.parent,
            )

            temporary = Path(temporary_name)
            staged.append((temporary, path))

            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(payload)
                    stream.flush()
                    os.fsync(stream.fileno())
            except Exception:
                try:
                    os.close(fd)
                except OSError:
                    pass
                raise

        # Re-check every destination immediately before replacement.
        for path in destinations:
            _assert_not_canonical_alias(path, canonical)

        for temporary, destination in staged:
            os.replace(temporary, destination)

        synced_directories = {path.parent for path in destinations}

        for directory in synced_directories:
            flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)
            directory_fd = os.open(directory, flags)

            try:
                os.fsync(directory_fd)
            finally:
                os.close(directory_fd)

    finally:
        for temporary, _ in staged:
            try:
                temporary.unlink()
            except FileNotFoundError:
                pass


def main(
    output_dir: Path | str = DEFAULT_OUTPUT_DIR,
    n: int = 2000,
    dt: float = 0.01,
) -> dict[str, Any]:
    output_dir = Path(output_dir)

    output_file = output_dir / "lorenz_x.csv"
    provenance_file = output_dir / "lorenz_x.provenance.json"

    # Validate both destinations before generating or writing either output.
    canonical = _canonical_path()
    _assert_not_canonical_alias(output_file, canonical)
    _assert_not_canonical_alias(provenance_file, canonical)

    values = generate_lorenz(n=n, dt=dt)

    csv_buffer = io.StringIO(newline="")
    writer = csv.writer(csv_buffer)
    writer.writerow(["value"])
    writer.writerows((value,) for value in values)
    data_bytes = csv_buffer.getvalue().encode("utf-8")

    provenance = {
        "schema": "HCM_SYNTHETIC_LORENZ_DATASET_PROVENANCE_V1",
        "data_kind": "SYNTHETIC",
        "scientific_role": "METHOD_AND_PIPELINE_BENCHMARK_ONLY",
        "not_observed_sunspot_data": True,
        "not_independent_empirical_evidence": True,
        "generator": "Lorenz system explicit Euler integration",
        "parameters": {
            "sigma": 10.0,
            "beta": 8.0 / 3.0,
            "rho": 28.0,
        },
        "initial_state": [1.0, 1.0, 1.0],
        "sample_count": int(n),
        "time_step": float(dt),
        "output_file": str(output_file),
        "canonical_sunspot_file_modified": False,
    }

    provenance_bytes = (
        json.dumps(provenance, indent=2, sort_keys=True) + "\n"
    ).encode("utf-8")

    _atomic_write_pair(
        [
            (output_file, data_bytes),
            (provenance_file, provenance_bytes),
        ]
    )

    return {
        "data_file": output_file,
        "provenance_file": provenance_file,
        "metadata": provenance,
    }


if __name__ == "__main__":
    result = main()
    print(f"Synthetic Lorenz benchmark written to {result['data_file']}")
    print(f"Provenance written to {result['provenance_file']}")
