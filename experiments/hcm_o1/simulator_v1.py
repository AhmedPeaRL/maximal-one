#!/usr/bin/env python3
"""Deterministic, synthetic-only Stage 0 feasibility simulator for HCM-O1.

This program generates synthetic data only. It does not access human data,
network resources, participant identifiers, or external services.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
import copy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SIMULATOR_VERSION = "HCM_O1_SYNTHETIC_SIMULATOR_V1"
SCENARIOS = (
    "S0_NULL_NO_REPORT_TO_ACTION_EFFECT",
    "S1_ACTION_MEDIATED_REPORT_EFFECT",
    "S2_COMMON_DRIVER_ONLY",
    "S3_ENVIRONMENT_TO_REPORT_ONLY",
    "S4_MEASUREMENT_NOISE_AND_MISSINGNESS",
)


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def sha256_hex(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def rounded(value: float) -> float:
    return round(float(value), 6)


def _event_digest(event_without_digest: dict[str, Any]) -> str:
    return sha256_hex(canonical_json(event_without_digest))


def _make_event(
    *,
    run_id: str,
    scenario_id: str,
    tick: int,
    c_sim: float,
    report_value: float | None,
    action: int,
    r_before: float,
    perturbation: float,
    r_after: float,
    z: float,
    timestamp_ms: int,
    quality: str,
    action_policy_inputs: list[str],
    event_type: str = "SYNTHETIC_TICK",
    duplicate_of: str | None = None,
) -> dict[str, Any]:
    event: dict[str, Any] = {
        "event_id": f"{run_id}:{tick:06d}",
        "run_id": run_id,
        "scenario_id": scenario_id,
        "tick": tick,
        "event_type": event_type,
        "synthetic_agent_id": "synthetic-agent-001",
        "synthetic_latent_state": rounded(c_sim),
        "synthetic_common_driver": rounded(z),
        "environment_state_before": rounded(r_before),
        "action_payload": {"action": int(action)},
        "exogenous_perturbation": rounded(perturbation),
        "environment_state_after": rounded(r_after),
        "report_value": (
            None if report_value is None else rounded(report_value)
        ),
        "measurement_quality": quality,
        "source_component": "hcm_o1.synthetic_simulator_v1",
        "timestamp_ms": int(timestamp_ms),
        "action_policy_inputs": list(action_policy_inputs),
    }

    if duplicate_of is not None:
        event["duplicate_of"] = duplicate_of

    action_state_after = rounded(
        r_before + (0.10 * action)
    )

    event["transition_components"] = [
        {
            "component_id": f"{run_id}:{tick:06d}:action",
            "event_type": "ACTION_TRANSITION",
            "state_before": rounded(r_before),
            "action": int(action),
            "state_after": action_state_after,
        },
        {
            "component_id": f"{run_id}:{tick:06d}:exogenous",
            "event_type": "EXOGENOUS_PERTURBATION",
            "state_before": action_state_after,
            "perturbation": rounded(perturbation),
            "state_after": rounded(
                action_state_after + perturbation
            ),
        },
    ]
    
    event["event_digest"] = _event_digest(event)
    return event


def detect_timestamp_perturbations(
    events: list[dict[str, Any]],
    expected_interval_ms: int = 1000,
    tolerance_ms: int = 250,
) -> list[dict[str, Any]]:
    detected = []

    for event in events:
        expected = (
            int(event["tick"]) * expected_interval_ms
        )
        actual = int(event["timestamp_ms"])
        offset = actual - expected

        if abs(offset) > tolerance_ms:
            detected.append({
                "event_id": event["event_id"],
                "expected_timestamp_ms": expected,
                "actual_timestamp_ms": actual,
                "offset_ms": offset,
            })

    return detected


def validate_transition_components(
    events: list[dict[str, Any]],
) -> int:
    seen_component_ids = set()

    for event in events:
        components = event.get("transition_components")

        if not isinstance(components, list) or len(components) != 2:
            raise ValueError("INVALID_TRANSITION_COMPONENT_COUNT")

        action_component, exogenous_component = components

        if action_component.get("event_type") != "ACTION_TRANSITION":
            raise ValueError("INVALID_ACTION_TRANSITION_TYPE")

        if exogenous_component.get("event_type") != "EXOGENOUS_PERTURBATION":
            raise ValueError("INVALID_EXOGENOUS_TRANSITION_TYPE")

        for component in components:
            component_id = component.get("component_id")

            if not isinstance(component_id, str) or not component_id:
                raise ValueError("INVALID_TRANSITION_COMPONENT_ID")

            # Replay markers reference the original component identities.
            # They do not create new transition components.
            if event.get("event_type") != "REPLAYED_EVENT_MARKER":
                if component_id in seen_component_ids:
                    raise ValueError("DUPLICATE_TRANSITION_COMPONENT_ID")

                seen_component_ids.add(component_id)

        action_payload = event.get("action_payload")

        if not isinstance(action_payload, dict):
            raise ValueError("INVALID_ACTION_PAYLOAD")

        action = action_payload.get("action")
        r_before = event.get("environment_state_before")
        perturbation = event.get("exogenous_perturbation")
        r_after = event.get("environment_state_after")

        expected_action_after = rounded(
            float(r_before) + (0.10 * int(action))
        )

        if action_component.get("state_before") != rounded(r_before):
            raise ValueError("ACTION_STATE_BEFORE_MISMATCH")

        if action_component.get("action") != int(action):
            raise ValueError("ACTION_PAYLOAD_MISMATCH")

        if action_component.get("state_after") != expected_action_after:
            raise ValueError("ACTION_STATE_AFTER_MISMATCH")

        if (
            exogenous_component.get("state_before")
            != action_component.get("state_after")
        ):
            raise ValueError("TRANSITION_STATE_CONTINUITY_FAILURE")

        if (
            exogenous_component.get("perturbation")
            != rounded(perturbation)
        ):
            raise ValueError("EXOGENOUS_PERTURBATION_MISMATCH")

        expected_final_state = rounded(
            expected_action_after + float(perturbation)
        )

        if exogenous_component.get("state_after") != expected_final_state:
            raise ValueError("EXOGENOUS_STATE_AFTER_MISMATCH")

        if rounded(r_after) != expected_final_state:
            raise ValueError("EVENT_ENVIRONMENT_STATE_MISMATCH")

    return len(events)


def validate_replay_markers(
    events: list[dict[str, Any]],
) -> int:
    by_id = {}

    for event in events:
        event_id = event.get("event_id")

        if not isinstance(event_id, str) or not event_id:
            raise ValueError("INVALID_EVENT_ID")

        if event_id in by_id:
            raise ValueError("DUPLICATE_EVENT_ID")

        by_id[event_id] = event

    comparable_fields = (
        "run_id",
        "scenario_id",
        "synthetic_agent_id",
        "synthetic_latent_state",
        "synthetic_common_driver",
        "environment_state_before",
        "action_payload",
        "exogenous_perturbation",
        "environment_state_after",
        "report_value",
        "source_component",
        "action_policy_inputs",
        "transition_components",
    )

    markers = [
        event for event in events
        if event.get("event_type") == "REPLAYED_EVENT_MARKER"
    ]

    for marker in markers:
        marker_id = marker["event_id"]
        original_id = marker.get("duplicate_of")

        if original_id == marker_id:
            raise ValueError("REPLAY_MARKER_SELF_REFERENCE")

        original = by_id.get(original_id)

        if original is None:
            raise ValueError("REPLAY_MARKER_ORIGINAL_NOT_FOUND")

        if original.get("event_type") == "REPLAYED_EVENT_MARKER":
            raise ValueError("REPLAY_MARKER_CHAIN_NOT_ALLOWED")

        if int(original["tick"]) >= int(marker["tick"]):
            raise ValueError("REPLAY_MARKER_ORDER_INVALID")

        for field in comparable_fields:
            if marker.get(field) != original.get(field):
                raise ValueError(
                    f"REPLAY_MARKER_PAYLOAD_MISMATCH:{field}"
                )

    return len(markers)


def _simulate_scenario(
    scenario_id: str,
    seed: int,
    ticks: int,
) -> dict[str, Any]:
    rng = random.Random(f"{seed}:{scenario_id}")
    run_id = f"{scenario_id.lower()}-{seed}-{ticks}"

    events: list[dict[str, Any]] = []
    r_state = 0.0
    previous_action = 0

    duplicate_count = 0
    missing_count = 0
    timestamp_perturbation_count = 0

    action_inputs = {
        "S0_NULL_NO_REPORT_TO_ACTION_EFFECT": [
            "previous_action",
            "environment_state",
            "common_driver",
        ],
        "S1_ACTION_MEDIATED_REPORT_EFFECT": [
            "previous_action",
            "environment_state",
            "report_value",
            "common_driver",
        ],
        "S2_COMMON_DRIVER_ONLY": [
            "previous_action",
            "environment_state",
            "common_driver",
        ],
        "S3_ENVIRONMENT_TO_REPORT_ONLY": [
            "previous_action",
            "environment_state",
            "common_driver",
        ],
        "S4_MEASUREMENT_NOISE_AND_MISSINGNESS": [
            "previous_action",
            "environment_state",
            "common_driver",
        ],
    }[scenario_id]

    for tick in range(1, ticks + 1):
        c_sim = rng.uniform(-1.0, 1.0)
        z = rng.uniform(-1.0, 1.0)
        u = rng.uniform(-0.05, 0.05)

        report_noise = rng.gauss(0.0, 0.08)
        action_noise = rng.gauss(0.0, 0.08)

        # Reports are synthetic indicators, never observations of consciousness.
        if scenario_id == "S2_COMMON_DRIVER_ONLY":
            y = 0.35 * c_sim + 0.55 * z + report_noise
        elif scenario_id == "S3_ENVIRONMENT_TO_REPORT_ONLY":
            y = 0.25 * c_sim + 0.65 * r_state + report_noise
        elif scenario_id == "S4_MEASUREMENT_NOISE_AND_MISSINGNESS":
            y = (
                0.30 * c_sim
                + 0.35 * r_state
                + 0.25 * z
                + rng.gauss(0.0, 0.35)
            )
        else:
            y = (
                0.45 * c_sim
                + 0.25 * r_state
                + 0.20 * z
                + report_noise
            )

        if scenario_id == "S1_ACTION_MEDIATED_REPORT_EFFECT":
            action_signal = 0.45 * y + 0.20 * r_state + 0.15 * z
        elif scenario_id == "S2_COMMON_DRIVER_ONLY":
            action_signal = 0.20 * r_state + 0.60 * z
        else:
            action_signal = 0.25 * r_state + 0.20 * z

        action_signal += 0.25 * previous_action + action_noise
        action = (
            1 if action_signal > 0.12
            else (-1 if action_signal < -0.12 else 0)
        )

        # Only action and exogenous U can change the virtual environment.
        r_after_action = rounded(r_state + (0.10 * action))
        r_after = rounded(r_after_action + u)

        timestamp_offset = 0
        quality = "VALID"
        report_observed: float | None = rounded(y)

        if scenario_id == "S4_MEASUREMENT_NOISE_AND_MISSINGNESS":
            if tick % 11 == 0:
                report_observed = None
                quality = "MISSING_REPORT"
                missing_count += 1

            if tick % 13 == 0:
                timestamp_offset = 1800 if tick % 2 else -1800
                quality = (
                    "TIMESTAMP_PERTURBATION"
                    if quality == "VALID"
                    else quality + "+TIMESTAMP_PERTURBATION"
                )
                timestamp_perturbation_count += 1

        event = _make_event(
            run_id=run_id,
            scenario_id=scenario_id,
            tick=tick,
            c_sim=c_sim,
            report_value=report_observed,
            action=action,
            r_before=r_state,
            perturbation=u,
            r_after=r_after,
            z=z,
            timestamp_ms=(tick * 1000) + timestamp_offset,
            quality=quality,
            action_policy_inputs=action_inputs,
        )
        events.append(event)

        # A replay marker creates a detectable duplicate reference without
        # duplicating a tick or silently double-counting the original event.
        if (
            scenario_id == "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
            and tick % 17 == 0
        ):
            replay = _make_event(
                run_id=run_id,
                scenario_id=scenario_id,
                tick=tick + ticks,
                c_sim=c_sim,
                report_value=report_observed,
                action=action,
                r_before=r_state,
                perturbation=u,
                r_after=r_after,
                z=z,
                timestamp_ms=(tick + ticks) * 1000,
                quality="REPLAYED_DUPLICATE_DETECTED",
                action_policy_inputs=action_inputs,
                event_type="REPLAYED_EVENT_MARKER",
                duplicate_of=event["event_id"],
            )
            replay["transition_components"] = copy.deepcopy(
                event["transition_components"]
            )

            replay["event_digest"] = _event_digest({
                key: value
                for key, value in replay.items()
                if key != "event_digest"
            })
            events.append(replay)
            duplicate_count += 1

        previous_action = action
        r_state = r_after

    # Replay markers occupy later ticks, preserving strict tick ordering.
    events.sort(key=lambda item: item["tick"])
    event_sequence_digest = sha256_hex(canonical_json(events))

    return {
        "scenario_id": scenario_id,
        "run_id": run_id,
        "seed": seed,
        "ticks_requested": ticks,
        "event_count": len(events),
        "event_sequence_digest": event_sequence_digest,
        "duplicate_markers_detected": duplicate_count,
        "missing_reports": missing_count,
        "timestamp_perturbations": timestamp_perturbation_count,
        "action_policy_inputs": action_inputs,
        "events": events,
    }


def generate_evidence(
    seed: int = 42,
    ticks: int = 128,
    source_commit: str = "UNSET",
) -> dict[str, Any]:
    if ticks < 20 or ticks > 10000:
        raise ValueError("ticks must be between 20 and 10000")

    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")

    if source_commit != "UNSET" and (
        len(source_commit) != 40
        or any(c not in "0123456789abcdef" for c in source_commit)
    ):
        raise ValueError(
            "source_commit must be a 40-character lowercase Git SHA or UNSET"
        )

    config = {
        "simulator_version": SIMULATOR_VERSION,
        "seed": seed,
        "ticks_per_scenario": ticks,
        "scenarios": list(SCENARIOS),
    }

    config_digest = sha256_hex(canonical_json(config))
    scenario_results = [
        _simulate_scenario(scenario, seed, ticks)
        for scenario in SCENARIOS
    ]

    for result in scenario_results:
        ticks_seen = [
            event["tick"] for event in result["events"]
        ]
        
        validate_transition_components(result["events"])

        marker_count = validate_replay_markers(result["events"])

        if marker_count != result["duplicate_markers_detected"]:
            raise RuntimeError("REPLAY_MARKER_COUNT_MISMATCH")

        detected = detect_timestamp_perturbations(
            result["events"]
        )

        detected_ids = {
            item["event_id"] for item in detected
        }

        flagged_ids = {
            event["event_id"]
            for event in result["events"]
            if "TIMESTAMP_PERTURBATION"
            in event.get("measurement_quality", "")
        }

        if detected_ids != flagged_ids:
            raise RuntimeError(
                "TIMESTAMP_PERTURBATION_DETECTION_MISMATCH"
            )

        if (
            ticks_seen != sorted(ticks_seen)
            or len(ticks_seen) != len(set(ticks_seen))
        ):
            raise RuntimeError(
                f"non-monotonic or duplicate tick sequence "
                f"in {result['scenario_id']}"
            )

        for event in result["events"]:
            digest = event.pop("event_digest")

            if _event_digest(event) != digest:
                raise RuntimeError(
                    f"event digest mismatch: {event['event_id']}"
                )

            event["event_digest"] = digest

    return {
        "schema": "HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1",
        "simulator_version": SIMULATOR_VERSION,
        "source_commit": source_commit,
        "synthetic_only": True,
        "human_participants": 0,
        "human_data_collection": False,
        "confirmatory_analysis_authorized": False,
        "scientific_claim_promotion_authorized": False,
        "seed": seed,
        "configuration": config,
        "configuration_digest_sha256": config_digest,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(
            timespec="seconds"
        ),
        "scenario_results": scenario_results,
        "limitations": [
            "Synthetic software-feasibility evidence only; "
            "not evidence about human consciousness.",
            "No human data, participant identifiers, network access, "
            "or external services are used.",
            "No p-values, inferential claims, power estimates, "
            "or confirmatory conclusions are produced.",
            "The simulator does not validate any real-world report "
            "instrument or measurement device.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--ticks", type=int, default=128)
    parser.add_argument("--source-commit", default="UNSET")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "artifacts/hcm_o1_synthetic_feasibility_v1.json"
        ),
    )

    args = parser.parse_args(argv)

    try:
        evidence = generate_evidence(
            args.seed,
            args.ticks,
            args.source_commit,
        )

        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(
                evidence,
                indent=2,
                sort_keys=True,
                ensure_ascii=False,
            ) + "\n",
            encoding="utf-8",
        )

        print(json.dumps({
            "schema": evidence["schema"],
            "source_commit": evidence["source_commit"],
            "scenario_count": len(evidence["scenario_results"]),
            "event_count": sum(
                item["event_count"]
                for item in evidence["scenario_results"]
            ),
            "configuration_digest_sha256":
                evidence["configuration_digest_sha256"],
            "output": str(args.output),
            "synthetic_only": evidence["synthetic_only"],
        }, sort_keys=True))

        return 0

    except (ValueError, RuntimeError, OSError) as exc:
        print(f"STAGE0_BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
