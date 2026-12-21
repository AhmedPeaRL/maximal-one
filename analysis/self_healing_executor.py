import json
import os

INPUT_PATH = "artifacts/self_healing.json"
CONFIG_PATH = "analysis/runtime_config.json"
OUTPUT_PATH = "artifacts/runtime_config_candidate.json"

ALLOWED_ACTIONS = {
    "increase_sample_size_or_filter_noise",
    "re-evaluate spectral window or scaling",
}


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    if not os.path.isfile(INPUT_PATH):
        print("No healing signal; runtime config unchanged.")
        return

    try:
        data = load_json(INPUT_PATH)
    except (OSError, ValueError, TypeError) as exc:
        raise SystemExit(
            "Invalid healing input; runtime config unchanged."
        ) from exc

    if not isinstance(data, dict):
        print("Invalid healing payload; runtime config unchanged.")
        return

    healing_signal = data.get("healing_signal")
    if not isinstance(healing_signal, dict):
        print("No valid healing signal; runtime config unchanged.")
        return

    action = healing_signal.get("action")
    if not isinstance(action, str) or action not in ALLOWED_ACTIONS:
        print("No recognized proposal; runtime config unchanged.")
        return

    config_exists = os.path.isfile(CONFIG_PATH)

    if config_exists:
        try:
            config = load_json(CONFIG_PATH)
        except (OSError, ValueError, TypeError) as exc:
            raise SystemExit(
                "Invalid runtime config; no proposal written."
            ) from exc

        if not isinstance(config, dict):
            print("Runtime config must be a JSON object; no proposal written.")
            return
    else:
        config = {}

    candidate = dict(config)

    if action == "increase_sample_size_or_filter_noise":
        min_samples = candidate.get("min_samples", 1000)

        if (
            not isinstance(min_samples, int)
            or isinstance(min_samples, bool)
            or min_samples < 1
        ):
            print("Invalid min_samples; no proposal written.")
            return

        candidate["noise_filter"] = True
        candidate["min_samples"] = min_samples + 500

    elif action == "re-evaluate spectral window or scaling":
        candidate["spectral_window"] = "adaptive"

    output = {
        "schema": "SELF_HEALING_PROPOSAL_V1",
        "status": "PROPOSAL_ONLY",
        "applied": False,
        "execution_disabled": True,
        "source_action": action,
        "base_config_present": config_exists,
        "candidate_config": candidate,
    }

    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print("Proposal written; runtime config was not modified.")


if __name__ == "__main__":
    main()
