import hashlib
import json
import os
import re
import time
from urllib.parse import urlsplit

import requests


EXPECTED_SOURCE_HOST = "raw.githubusercontent.com"
EXPECTED_SOURCE_PATH = (
    "/ahmedpearl/maximal-one/main/artifacts/fingerprint.txt"
)


def load_report(path="artifacts/canonical_report.json"):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def compute_fingerprint(report):
    sp = report["spectral_profile"]

    payload = {
        "alpha": round(float(sp["estimated_alpha"]), 6),
        "sigma": round(float(sp["bootstrap_std"]), 6),
        "ci_low": round(float(sp["ci_low"]), 6),
        "ci_high": round(float(sp["ci_high"]), 6),
        "noise_alpha": round(float(sp["noise_alpha"]), 6),
    }

    blob = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")

    return hashlib.sha256(blob).hexdigest()


def validate_source_url(url):
    parsed = urlsplit(url)

    if (
        parsed.scheme != "https"
        or parsed.netloc != EXPECTED_SOURCE_HOST
        or parsed.path != EXPECTED_SOURCE_PATH
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError(
            "BLOCKED: external fingerprint source identity mismatch"
        )

    return url


def fetch_external_fingerprint(url, retries=10, delay=15):
    url = validate_source_url(url)

    last_error = None

    for attempt in range(retries):
        try:
            print(f"Attempt {attempt + 1}/{retries}")

            response = requests.get(
                url,
                timeout=(5, 10),
                headers={"Cache-Control": "no-cache"},
                allow_redirects=False,
            )

            if response.status_code != 200:
                raise RuntimeError(
                    f"Unexpected HTTP status: {response.status_code}"
                )

            response.raise_for_status()

            value = response.text.strip()

            if not re.fullmatch(r"[0-9a-fA-F]{64}", value):
                raise RuntimeError(
                    "External fingerprint is not a 64-character SHA-256 value"
                )

            return value

        except (requests.RequestException, RuntimeError) as exc:
            last_error = f"{type(exc).__name__}: {exc}"
            print("External fingerprint fetch failed:", last_error)

            if attempt + 1 < retries:
                time.sleep(delay)

    raise RuntimeError(
        f"Unable to fetch stable external fingerprint: {last_error}"
    )


def validate(local_fp, external_fp):
    if not re.fullmatch(r"[0-9a-fA-F]{64}", local_fp):
        raise SystemExit("Invalid local SHA-256 fingerprint")

    if not re.fullmatch(r"[0-9a-fA-F]{64}", external_fp):
        raise SystemExit("Invalid external SHA-256 fingerprint")

    if local_fp != external_fp:
        raise SystemExit("External reproduction fingerprint mismatch")

    print("External fingerprint comparison: MATCH")


def main():
    url = os.getenv("EXTERNAL_SOURCE_URL", "").strip()

    if not url:
        raise SystemExit("EXTERNAL_SOURCE_URL is missing")

    report = load_report()
    local_fp = compute_fingerprint(report)
    external_fp = fetch_external_fingerprint(url)

    validate(local_fp, external_fp)


if __name__ == "__main__":
    main()
