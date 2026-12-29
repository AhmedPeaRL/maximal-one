#!/usr/bin/env python3
"""Synthetic-only HCM C* DGP generator preflight.

This module creates synthetic fixtures for software/schema testing only.
It does not estimate consciousness, fit a C* measurement model, establish
identifiability, perform parameter recovery, or authorize human research.
All coefficient values are arbitrary engineering fixtures pending review.
"""
from __future__ import annotations

import math
import random
from typing import Any

SCENARIOS = tuple(f"DGP-{i}" for i in range(1, 11))
CHANNELS = ("report", "behavior", "performance", "neural_a", "neural_b", "autonomic")

# Arbitrary fixture coefficients. They are not empirical estimates or
# proposed HCM acceptance thresholds.
E_LOADINGS = (0.65, 0.45, 0.30, 0.80, 0.72, 0.25)
I_LOADINGS = (0.75, 0.35, 0.55, 0.60, 0.50, 0.20)
D_LOADINGS = ((0.25, -0.10), (0.10, 0.20), (0.15, 0.25), (0.35, 0.15), (-0.10, 0.40), (0.05, 0.10))


def _sigmoid(x: float) -> float:
    if x >= 0:
        z = math.exp(-x)
        return 1.0 / (1.0 + z)
    z = math.exp(x)
    return z / (1.0 + z)


def _normal(rng: random.Random, sd: float = 1.0) -> float:
    return rng.gauss(0.0, sd)


def _make_latent_rows(rng: random.Random, n_subjects: int, sessions: int, timepoints: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    subject_effects = [_normal(rng, 0.35) for _ in range(n_subjects)]
    for i in range(n_subjects):
        for s in range(sessions):
            session_effect = _normal(rng, 0.20)
            for t in range(timepoints):
                z = _normal(rng)
                wake = _normal(rng)
                arousal = 0.35 * wake + _normal(rng, 0.8)
                attention = 0.25 * wake + _normal(rng, 0.9)
                performance = 0.45 * attention + _normal(rng, 0.7)
                report_capacity = 0.30 * attention + _normal(rng, 0.8)
                memory = 0.25 * report_capacity + _normal(rng, 0.9)
                phase = 2.0 * math.pi * t / max(2, timepoints)
                p_e = _sigmoid(-0.15 + 0.35 * z + subject_effects[i] + session_effect + 0.15 * math.sin(phase))
                e = 1 if rng.random() < p_e else 0
                intensity = math.exp(0.15 + 0.30 * z + _normal(rng, 0.45)) if e else None
                content = (0.30 * z + _normal(rng, 0.8), -0.20 * z + _normal(rng, 0.8)) if e else None
                rows.append({
                    "subject": i, "session": s, "time": t,
                    "Z": z, "W": wake, "AR": arousal, "ATT": attention,
                    "P": performance, "REP": report_capacity, "MEM": memory,
                    "E_truth": e, "I_truth": intensity, "D_truth": content,
                    "I_g": intensity if e else 0.0,
                    "D_g": list(content) if e else [0.0, 0.0],
                })
    return rows


def _channel_values(rng: random.Random, row: dict[str, Any], scenario: str, method: float, factor: float, factor2: float, channel_index: int) -> float:
    m = channel_index
    noise = _normal(rng, 0.35)
    if scenario in {"DGP-1", "DGP-3", "DGP-7", "DGP-9", "DGP-10"}:
        e = float(row["E_truth"])
        i_g = float(row["I_g"])
        d_g = row["D_g"]
        value = (E_LOADINGS[m] * e + I_LOADINGS[m] * i_g
                 + D_LOADINGS[m][0] * d_g[0] + D_LOADINGS[m][1] * d_g[1]
                 + 0.12 * row["Z"] + noise)
        if scenario == "DGP-3":
            value += (0.55 + 0.04 * m) * method
        if scenario == "DGP-7":
            value += 0.25 * math.sin(1.4 * value) + 0.20 * factor2 * factor2
        return value
    if scenario == "DGP-2":
        return (0.75 + 0.05 * m) * factor + 0.15 * row["Z"] + noise
    if scenario == "DGP-4":
        if m == 0:
            return 1.0 * row["REP"] + 0.8 * row["MEM"] + noise
        return 0.10 * row["Z"] + noise
    if scenario == "DGP-5":
        return 0.85 * row["W"] + 0.65 * row["AR"] + 0.10 * row["Z"] + noise
    if scenario == "DGP-6":
        return 0.85 * row["ATT"] + 0.65 * row["P"] + noise
    if scenario == "DGP-8":
        return _normal(rng, 0.9) + 0.10 * row["Z"]
    raise ValueError(f"Unsupported scenario: {scenario}")


def generate_dataset(
    scenario: str,
    *,
    seed: int = 42,
    n_subjects: int = 12,
    sessions: int = 2,
    timepoints: int = 12,
    missingness: str = "mcar",
) -> dict[str, Any]:
    """Generate a deterministic synthetic dataset and its known generating truth.

    `missingness` is used only by DGP-9 and accepts mcar, mar, or mnar.
    Returned missing observations are `None`; they are never zero-imputed.
    """
    for name, value in (
        ("n_subjects", n_subjects),
        ("sessions", sessions),
        ("timepoints", timepoints),
    ):
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError(f"{name} must be a positive integer")

    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    if scenario not in SCENARIOS:
        raise ValueError(f"scenario must be one of {SCENARIOS}")
    if min(n_subjects, sessions, timepoints) < 1:
        raise ValueError("n_subjects, sessions, and timepoints must be positive")
    if missingness not in {"mcar", "mar", "mnar"}:
        raise ValueError("missingness must be mcar, mar, or mnar")

    rng = random.Random(seed)
    rows = _make_latent_rows(rng, n_subjects, sessions, timepoints)
    has_target_latent = scenario in {"DGP-1", "DGP-3", "DGP-7", "DGP-9", "DGP-10"}
    if not has_target_latent:
        for row in rows:
            row["E_truth"] = None
            row["I_truth"] = None
            row["D_truth"] = None
            row["I_g"] = None
            row["D_g"] = None

    records: list[dict[str, Any]] = []
    by_session: dict[tuple[int, int], list[dict[str, Any]]] = {}
    for row in rows:
        by_session.setdefault((row["subject"], row["session"]), []).append(row)

    for row in rows:
        method = _normal(rng)
        factor = _normal(rng)
        factor2 = _normal(rng)
        x_values: list[float] = []
        for m in range(len(CHANNELS)):
            source = row
            lag = (m % 3) if scenario == "DGP-10" else 0
            if lag:
                series = by_session[(row["subject"], row["session"])]
                source = series[max(0, row["time"] - lag)]
            x_values.append(_channel_values(rng, source, scenario, method, factor, factor2, m))

        q_values: list[float] = [0.2 + 0.8 * rng.random() for _ in CHANNELS]
        observed: list[bool] = [True] * len(CHANNELS)
        if scenario == "DGP-9":
            for m in range(len(CHANNELS)):
                if missingness == "mcar":
                    p_missing = 0.10
                elif missingness == "mar":
                    p_missing = _sigmoid(-2.0 + 1.0 * (1.0 - q_values[m]) + 0.35 * abs(row["Z"]))
                else:  # MNAR: depends on the unobserved generating E state and channel value.
                    latent_term = 0.65 * int(row["E_truth"] or 0) if has_target_latent else 0.25 * abs(x_values[m])
                    p_missing = _sigmoid(-2.0 + 1.0 * (1.0 - q_values[m]) + latent_term)
                observed[m] = rng.random() >= p_missing
        x_observed = [x_values[m] if observed[m] else None for m in range(len(CHANNELS))]
        records.append({
            **row,
            "X": x_observed,
            "Q": q_values,
            "O": observed,
            "M": [not flag for flag in observed],
            "channel_names": list(CHANNELS),
            "channel_lags": [(m % 3) if scenario == "DGP-10" else 0 for m in range(len(CHANNELS))],
        })

    return {
        "schema": "HCM_CSTAR_SYNTHETIC_DGP_PREFLIGHT_V0_1",
        "synthetic_only": True,
        "human_data": False,
        "clinical_use": False,
        "consciousness_estimate": False,
        "scenario": scenario,
        "seed": seed,
        "dimensions": {"subjects": n_subjects, "sessions": sessions, "timepoints": timepoints, "channels": len(CHANNELS)},
        "target_latent_generated": has_target_latent,
        "missingness_mechanism": missingness if scenario == "DGP-9" else "not_applied",
        "fixture_coefficients_are_empirical": False,
        "estimator_selected": False,
        "parameter_recovery_performed": False,
        "records": records,
        "limitations": [
            "Engineering fixture generator only; not an empirically justified DGP specification.",
            "No C* estimator, parameter recovery, model recovery, or identifiability test is implemented.",
            "Successful generator tests establish schema and deterministic code behavior only.",
            "All coefficients and distributions require independent methodological review before scientific simulation.",
        ],
    }


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", choices=SCENARIOS, required=True)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--subjects", type=int, default=12)
    parser.add_argument("--sessions", type=int, default=2)
    parser.add_argument("--timepoints", type=int, default=12)
    parser.add_argument("--missingness", choices=("mcar", "mar", "mnar"), default="mcar")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = generate_dataset(args.scenario, seed=args.seed, n_subjects=args.subjects,
                              sessions=args.sessions, timepoints=args.timepoints,
                              missingness=args.missingness)
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(payload, encoding="utf-8")
    else:
        print(payload)
