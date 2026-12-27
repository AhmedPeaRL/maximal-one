"""Legacy-named entry point for a SYNTHETIC Lorenz benchmark only.

This module must never create, replace, or modify the canonical observed
sunspot dataset at real-data/sunspots_full.csv.
"""
from __future__ import annotations

import csv
import json
import math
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


def main(output_dir: Path | str = DEFAULT_OUTPUT_DIR, n: int = 2000, dt: float = 0.01) -> dict[str, Any]:
    output_dir = Path(output_dir)
    output_file = output_dir / "lorenz_x.csv"
    provenance_file = output_dir / "lorenz_x.provenance.json"

    if output_file.resolve() == CANONICAL_SUNSPOT_FILE.resolve():
        raise RuntimeError("Refusing to write synthetic data to the canonical sunspot path")

    values = generate_lorenz(n=n, dt=dt)
    output_dir.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["value"])
        writer.writerows((value,) for value in values)

    provenance = {
        "schema": "HCM_SYNTHETIC_LORENZ_DATASET_PROVENANCE_V1",
        "data_kind": "SYNTHETIC",
        "scientific_role": "METHOD_AND_PIPELINE_BENCHMARK_ONLY",
        "not_observed_sunspot_data": True,
        "not_independent_empirical_evidence": True,
        "generator": "Lorenz system explicit Euler integration",
        "parameters": {"sigma": 10.0, "beta": 8.0 / 3.0, "rho": 28.0},
        "initial_state": [1.0, 1.0, 1.0],
        "sample_count": int(n),
        "time_step": float(dt),
        "output_file": str(output_file),
        "canonical_sunspot_file_modified": False,
    }
    provenance_file.write_text(
        json.dumps(provenance, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return {"data_file": output_file, "provenance_file": provenance_file, "metadata": provenance}


if __name__ == "__main__":
    result = main()
    print(f"Synthetic Lorenz benchmark written to {result['data_file']}")
    print(f"Provenance written to {result['provenance_file']}")
