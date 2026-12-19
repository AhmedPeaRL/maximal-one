import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = "https://ahmedpearl.github.io/maximal-one"

ROUTES = [
    "/",
    "/orientation/",
    "/scientific/",
    "/docs/",
    "/core-scientific/simulation/",
    "/public/one-click-proof.html",
    "/public/verify.html",
]

results = []
failed = False

for route in ROUTES:
    url = BASE + route
    started = time.monotonic()

    record = {
        "route": route,
        "url": url,
        "method": "GET",
    }

    try:
        request = Request(
            url,
            headers={"User-Agent": "HCM-Pages-GET-Only-Assurance/1.0"},
            method="GET",
        )

        with urlopen(request, timeout=25) as response:
            body = response.read()

            record.update({
                "status": response.status,
                "content_type": response.headers.get("Content-Type"),
                "body_bytes": len(body),
                "body_sha256": hashlib.sha256(body).hexdigest(),
                "final_url": response.geturl(),
            })

            if response.status != 200 or not body:
                failed = True

    except (HTTPError, URLError, TimeoutError, OSError) as exc:
        record.update({
            "status": None,
            "error": type(exc).__name__,
            "message": str(exc),
        })
        failed = True

    record["elapsed_seconds"] = round(
        time.monotonic() - started, 3
    )

    results.append(record)

output = {
    "schema": "HCM_PAGES_GET_ONLY_SMOKE_V1",
    "generated_at_utc": datetime.now(
        timezone.utc
    ).isoformat(),
    "source_commit": os.environ.get(
        "EXPECTED_SOURCE_SHA"
    ),
    "base_url": BASE,
    "method_policy": "GET_ONLY",
    "mutating_requests_performed": 0,
    "routes": results,
    "status": "FAIL" if failed else "PASS",
}

path = Path("artifacts/pages_get_only_smoke.json")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(
    json.dumps(output, indent=2, sort_keys=True) + "\n",
    encoding="utf-8",
)

print(json.dumps(output, indent=2))

if failed:
    sys.exit(1)
