import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

BASE = "https://ahmedpearl.github.io/maximal-one/"

ROUTES = [
    "/",
    "/orientation/",
    "/scientific/",
    "/docs/",
    "/core-scientific/simulation/",
    "/public/one-click-proof.html",
    "/public/verify.html",
]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(
        self, req, fp, code, msg, headers, newurl
    ):
        return None


OPENER = build_opener(NoRedirect)

results = []
failed = False
redirect_attempts_blocked = 0

for route in ROUTES:
    url = BASE + route.lstrip("/")
    started = time.monotonic()

    record = {
        "route": route,
        "url": url,
        "method": "GET",
    }

    try:
        request = Request(
            url,
            headers={
                "User-Agent": "HCM-Pages-GET-Only-Assurance/2.0"
            },
            method="GET",
        )

        with OPENER.open(request, timeout=25) as response:
            body = response.read()
            final_url = response.geturl()
            content_type = response.headers.get(
                "Content-Type", ""
            )

            parsed = urlsplit(final_url)

            same_origin = (
                parsed.scheme == "https"
                and parsed.netloc == "ahmedpearl.github.io"
            )

            record.update({
                "status": response.status,
                "content_type": content_type,
                "body_bytes": len(body),
                "body_sha256": hashlib.sha256(
                    body
                ).hexdigest(),
                "final_url": final_url,
                "redirect_blocked": False,
                "exact_url_match": final_url == url,
                "same_origin_https": same_origin,
            })

            if (
                response.status != 200
                or not body
                or not content_type.lower().startswith(
                    "text/html"
                )
                or final_url != url
                or not same_origin
            ):
                failed = True

    except HTTPError as exc:
        is_redirect = 300 <= exc.code < 400

        if is_redirect:
            redirect_attempts_blocked += 1

        body = exc.read()

        record.update({
            "status": exc.code,
            "content_type": exc.headers.get(
                "Content-Type"
            ),
            "body_bytes": len(body),
            "body_sha256": hashlib.sha256(
                body
            ).hexdigest(),
            "final_url": exc.geturl(),
            "redirect_location": exc.headers.get(
                "Location"
            ),
            "redirect_blocked": is_redirect,
            "error": type(exc).__name__,
            "message": str(exc),
        })

        failed = True

    except (URLError, TimeoutError, OSError) as exc:
        record.update({
            "status": None,
            "error": type(exc).__name__,
            "message": str(exc),
            "redirect_blocked": False,
        })

        failed = True

    record["elapsed_seconds"] = round(
        time.monotonic() - started, 3
    )

    results.append(record)


output = {
    "schema": "HCM_PAGES_GET_ONLY_SMOKE_V2",
    "generated_at_utc": datetime.now(
        timezone.utc
    ).isoformat(),

    "source_commit": os.environ.get(
        "EXPECTED_SOURCE_SHA"
    ),

    "source_commit_semantics": (
        "Review workflow source commit; "
        "not proof of deployed Pages source commit."
    ),

    "deployment_source": "main /(root)",
    "deployed_source_commit": None,
    "deployed_source_commit_status": (
        "NOT_ESTABLISHED_BY_THIS_SMOKE_TEST"
    ),

    "base_url": BASE,
    "method_policy": "GET_ONLY_NO_REDIRECTS",
    "redirects_followed": 0,
    "redirect_attempts_blocked": redirect_attempts_blocked,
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
