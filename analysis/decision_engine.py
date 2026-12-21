import json
import math
import os

REPORT_PATH = "artifacts/canonical_report.json"
HISTORY_PATH = "data/decision_history.json"
OUTPUT_PATH = "artifacts/decision.json"
PRESSURE_PATH = "artifacts/external_pressure.json"
CONTRACT_PATH = "core-scientific/decision_contract/decision_contract.json"

with open(CONTRACT_PATH, encoding="utf-8") as f:
    CONTRACT = json.load(f)


def load_json(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def is_finite_number(value):
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def load_pressure():
    try:
        pressure = load_json(PRESSURE_PATH)
    except (OSError, ValueError, TypeError):
        return {"status": "corrupted", "score": None, "valid": False}

    if pressure is None:
        return {"status": "absent", "score": None, "valid": False}
    if not isinstance(pressure, dict):
        return {"status": "invalid", "score": None, "valid": False}

    evaluation = pressure.get("evaluation")
    if not isinstance(evaluation, dict):
        return {"status": "unknown", "score": None, "valid": False}

    status = evaluation.get("status")
    if not isinstance(status, str):
        return {"status": "invalid", "score": None, "valid": False}

    score_map = {"stable": 0, "warning": 1, "critical": 2}
    if status not in score_map:
        return {"status": "unknown", "score": None, "valid": False}

    return {"status": status, "score": score_map[status], "valid": True}


def compute_signal(report):
    if not isinstance(report, dict):
        return {"valid": False, "reason": "invalid_report"}

    profile = report.get("spectral_profile")
    if not isinstance(profile, dict):
        return {"valid": False, "reason": "missing_spectral_profile"}

    alpha = profile.get("estimated_alpha")
    std = profile.get("bootstrap_std")
    if (
        not is_finite_number(alpha)
        or not is_finite_number(std)
        or float(std) <= 0
    ):
        return {"valid": False, "reason": "invalid_alpha_or_uncertainty"}

    alpha = float(alpha)
    std = float(std)
    z_score = abs(alpha - 1.0) / (std + 1e-9)

    if not is_finite_number(z_score):
        return {"valid": False, "reason": "invalid_derived_score"}

    return {
        "valid": True,
        "alpha": alpha,
        "std": std,
        "z_score": z_score,
    }


def diagnostic_score(z_score):
    if not is_finite_number(z_score) or float(z_score) < 0:
        return None
    return 1 - math.exp(-float(z_score))


def load_history():
    try:
        history = load_json(HISTORY_PATH)
    except (OSError, ValueError, TypeError):
        return []
    return history if isinstance(history, list) else []


def update_history(entry):
    history = load_history()
    history.append(entry)
    save_json(HISTORY_PATH, history[-100:])


def detect_persistence(z_score, history):
    if len(history) < 5:
        return False

    recent = history[-5:]
    return all(
        isinstance(item, dict)
        and is_finite_number(item.get("z"))
        and float(item["z"]) > 2
        for item in recent
    )


def build_decision(signal, pressure):
    if not isinstance(signal, dict) or signal.get("valid") is not True:
        return "INSUFFICIENT_SIGNAL", "HOLD", None

    z_score = signal.get("z_score")
    if not is_finite_number(z_score):
        return "INSUFFICIENT_SIGNAL", "HOLD", None

    score = diagnostic_score(z_score)

    if not isinstance(pressure, dict) or pressure.get("valid") is not True:
        return "INSUFFICIENT_PRESSURE_EVIDENCE", "HOLD", score

    if not is_finite_number(pressure.get("score")):
        return "INSUFFICIENT_PRESSURE_EVIDENCE", "HOLD", score

    if pressure["score"] >= 2:
        return "UNSTABLE_UNDER_PRESSURE", "HOLD", score

    persistent = detect_persistence(z_score, load_history())

    if z_score > 5 and persistent:
        return "STRONG_PERSISTENT_CANDIDATE", "HOLD", score

    if z_score > 3:
        return "STRONG_CANDIDATE", "HOLD", score

    if z_score > 2:
        return "WEAK_CANDIDATE", "HOLD", score

    return "NO_SIGNAL", "HOLD", score


def enforce_decision(decision, signals):
    rules = CONTRACT.get("binding_rules", {})
    if not isinstance(rules, dict):
        return "rejected"

    signals = signals if isinstance(signals, dict) else {}

    required = (
        ("reproducibility_required", "reproducible"),
        ("falsifiability_required", "falsifiable"),
        ("external_anchor_required", "externally_anchored"),
        ("anti_triviality_required", "non_trivial"),
    )

    for rule_key, signal_key in required:
        if (
            rules.get(rule_key) is True
            and signals.get(signal_key) is not True
        ):
            return "rejected"

    return decision


def main():
    try:
        report = load_json(REPORT_PATH)
    except (OSError, ValueError, TypeError):
        print("Invalid report; no decision artifact written.")
        return

    if report is None:
        print("No report; no decision artifact written.")
        return

    signal = compute_signal(report)
    pressure = load_pressure()

    candidate_label, _candidate_action, score = build_decision(
        signal,
        pressure,
    )

    # This local engine has no independent authorization evidence.
    # It must never promote a candidate to an authorized decision.
    evidence = {
        "reproducible": False,
        "falsifiable": False,
        "externally_anchored": False,
        "non_trivial": False,
    }

    enforcement = enforce_decision(candidate_label, evidence)

    decision_status = (
        "REJECTED"
        if enforcement == "rejected"
        else "HOLD"
    )

    decision = {
        "decision": decision_status,
        "candidate_label": candidate_label,
        "action": "HOLD",
        "decision_authorized": False,
        "execution_disabled": True,
        "market_recommendation_authorized": False,
        "claim_support": False,
        "promotion_authority": False,
        "contract_enforcement": enforcement,
        "authorization_evidence": evidence,
        "pressure": pressure,
        "signal": signal,
        "diagnostic_score": (
            round(score, 4) if score is not None else None
        ),
        "confidence": None,
        "confidence_status": "NOT_CALIBRATED",
    }

    if signal.get("valid") is True:
        update_history({"z": signal["z_score"]})

    save_json(OUTPUT_PATH, decision)

    print("Decision recorded as diagnostic-only; action remains HOLD.")


if __name__ == "__main__":
    main()
