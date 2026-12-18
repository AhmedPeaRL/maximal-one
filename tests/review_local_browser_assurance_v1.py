import json
import os
import threading
from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import (
    sync_playwright,
    TimeoutError as PlaywrightTimeoutError,
)

ROOT = Path.cwd().resolve()
HOST = "127.0.0.1"
ROUTES = [
    "",
    "public/one-click-proof.html",
    "public/verify.html",
    "orientation/",
    "scientific/",
    "docs/",
    "core-scientific/simulation/",
]

server_mutation_attempts = []


class ReadOnlyHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(
            *args,
            directory=str(ROOT),
            **kwargs,
        )

    def log_message(self, format, *args):
        pass

    def do_GET(self):
        if self.path.partition("?")[0] == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

    def reject_mutation(self):
        server_mutation_attempts.append({
            "method": self.command,
            "path": self.path,
        })
        self.send_error(405, "Read-only Review test server")

    def do_POST(self):
        self.reject_mutation()

    def do_PUT(self):
        self.reject_mutation()

    def do_PATCH(self):
        self.reject_mutation()

    def do_DELETE(self):
        self.reject_mutation()


expected_sha = os.environ.get("EXPECTED_SHA", "")

if (
    len(expected_sha) != 40
    or any(char not in "0123456789abcdef" for char in expected_sha)
):
    raise SystemExit("EXPECTED_SHA is not a valid 40-character commit SHA")


server = ThreadingHTTPServer(
    (HOST, 0),
    partial(ReadOnlyHandler),
)
server.daemon_threads = True
port = server.server_port
base_url = f"http://{HOST}:{port}/"

server_thread = threading.Thread(
    target=server.serve_forever,
    daemon=True,
)
server_thread.start()

blocked_signatures = set()

report = {
    "schema": "HCM_REVIEW_LOCAL_BROWSER_ASSURANCE_V1",
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "source_commit": expected_sha,
    "base_url": base_url,
    "browser": {},
    "routes": [],
    "requests_observed": [],
    "requests_allowed": [],
    "blocked_requests": [],
    "responses": [],
    "failed_requests": [],
    "bad_responses": [],
    "console_errors": [],
    "page_errors": [],
    "api_requests_observed": [],
    "server_mutation_attempts": server_mutation_attempts,
    "controls_clicked": 0,
    "browser_interaction_performed": False,
    "mutating_requests_sent": 0,
    "external_requests_sent": 0,
    "local_only_interaction": {
        "status": "NOT_RUN",
        "clicked": False,
        "result_summary": None,
        "checks": {},
        "error": None,
    },
    "status": "NOT_RUN",
}

browser = None

try:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)

        report["browser"] = {
            "name": "chromium",
            "version": browser.version,
        }

        context = browser.new_context()

        def route_guard(route):
            request = route.request
            parsed = urlparse(request.url)
            method = request.method.upper()

            reason = None

            if (
                parsed.scheme != "http"
                or parsed.hostname != HOST
                or parsed.port != port
            ):
                reason = "EXTERNAL_OR_NON_LOCAL_REQUEST"

            elif method not in {"GET", "HEAD"}:
                reason = "NON_GET_METHOD"

            if reason is not None:
                blocked_signatures.add((method, request.url))

                report["blocked_requests"].append({
                    "url": request.url,
                    "method": method,
                    "reason": reason,
                })

                route.abort("blockedbyclient")
                return

            report["requests_allowed"].append({
                "url": request.url,
                "method": method,
            })

            route.continue_()

        context.route("**/*", route_guard)

        for route_name in ROUTES:
            page = context.new_page()

            page.on(
                "request",
                lambda request, route_name=route_name: report[
                    "requests_observed"
                ].append({
                    "page_route": route_name or "/",
                    "url": request.url,
                    "method": request.method,
                    "resource_type": request.resource_type,
                }),
            )

            page.on(
                "response",
                lambda response, route_name=route_name: report[
                    "responses"
                ].append({
                    "page_route": route_name or "/",
                    "url": response.url,
                    "status": response.status,
                    "content_type": response.headers.get(
                        "content-type", ""
                    ),
                }),
            )

            def on_failed(request, route_name=route_name):
                signature = (
                    request.method.upper(),
                    request.url,
                )

                if signature in blocked_signatures:
                    return

                report["failed_requests"].append({
                    "page_route": route_name or "/",
                    "url": request.url,
                    "method": request.method,
                    "failure": request.failure,
                })

            page.on("requestfailed", on_failed)

            page.on(
                "console",
                lambda message, route_name=route_name: report[
                    "console_errors"
                ].append({
                    "page_route": route_name or "/",
                    "text": message.text,
                })
                if message.type == "error"
                else None,
            )

            page.on(
                "pageerror",
                lambda error, route_name=route_name: report[
                    "page_errors"
                ].append({
                    "page_route": route_name or "/",
                    "error": str(error),
                }),
            )

            navigation = {
                "route": route_name or "/",
                "url": base_url + route_name,
                "status": None,
                "content_type": None,
                "title": None,
                "navigation_error": None,
            }

            try:
                response = page.goto(
                    navigation["url"],
                    wait_until="domcontentloaded",
                    timeout=20000,
                )

                if response is not None:
                    navigation["status"] = response.status
                    navigation["content_type"] = (
                        response.headers.get("content-type", "")
                    )

                navigation["title"] = page.title()

                try:
                    page.wait_for_load_state(
                        "networkidle",
                        timeout=5000,
                    )
                except PlaywrightTimeoutError:
                    pass

                page.wait_for_timeout(300)

                if route_name == "":
                    interaction = report["local_only_interaction"]

                    try:
                        page.locator("#witness-input").fill(
                            "Review-only local browser assurance test"
                        )

                        page.locator("#witness-submit").click()

                        report["controls_clicked"] += 1
                        report["browser_interaction_performed"] = True
                        interaction["clicked"] = True

                        page.wait_for_function(
                            """() => document
                              .querySelector("#state")
                              ?.textContent.includes(
                                "Local computation completed."
                              )""",
                            timeout=10000,
                        )

                        summary = json.loads(
                            page.locator("#event").inner_text()
                        )

                        interaction["result_summary"] = summary

                        checks = {
                            "local_browser_scope": (
                                summary.get("computation_scope")
                                == "LOCAL_BROWSER_ONLY"
                            ),
                            "decision_is_hold": (
                                summary.get("decision_action") == "HOLD"
                            ),
                            "external_verification_false": (
                                summary.get("external_verification")
                                is False
                            ),
                            "no_scientific_estimator": (
                                summary.get("field", {}).get(
                                    "measurement_status"
                                )
                                == "NOT_COMPUTED_NO_SCIENTIFIC_ESTIMATOR"
                            ),
                            "unsigned_hash_only": (
                                summary.get("envelope", {}).get(
                                    "signature_status"
                                )
                                == "UNSIGNED_HASH_ONLY"
                            ),
                            "no_external_anchor": (
                                summary.get("external_anchor_status")
                                == "LOCAL_HASH_ONLY_NOT_EXTERNAL_ANCHOR"
                            ),
                        }

                        interaction["checks"] = checks
                        interaction["status"] = (
                            "PASS"
                            if all(checks.values())
                            else "REVIEW_REQUIRED"
                        )

                    except Exception as error:
                        interaction["status"] = "REVIEW_REQUIRED"
                        interaction["error"] = str(error)

            except Exception as error:
                navigation["navigation_error"] = str(error)

            report["routes"].append(navigation)
            page.close()

        context.close()
        browser.close()
        browser = None

except Exception as error:
    report["fatal_error"] = str(error)

finally:
    if browser is not None:
        browser.close()

    server.shutdown()
    server.server_close()

report["bad_responses"] = [
    item for item in report["responses"]
    if item["status"] >= 400
]

# Record every observed API attempt, including requests
# blocked by the browser guard before network dispatch.
report["api_requests_observed"] = [
    item for item in report["requests_observed"]
    if urlparse(item["url"]).path.startswith("/api/")
]

report["mutating_requests_sent"] = sum(
    item["method"] not in {"GET", "HEAD"}
    for item in report["requests_allowed"]
)

report["external_requests_sent"] = sum(
    (
        urlparse(item["url"]).hostname != HOST
        or urlparse(item["url"]).port != port
    )
    for item in report["requests_allowed"]
)

routes_ok = (
    len(report["routes"]) == len(ROUTES)
    and all(
        item["status"] == 200
        and "text/html" in (item["content_type"] or "")
        and item["navigation_error"] is None
        for item in report["routes"]
    )
)

runtime_ok = (
    not report["failed_requests"]
    and not report["bad_responses"]
    and not report["console_errors"]
    and not report["page_errors"]
)

network_boundary_ok = (
    not report["blocked_requests"]
    and not report["api_requests_observed"]
    and report["mutating_requests_sent"] == 0
    and report["external_requests_sent"] == 0
    and not report["server_mutation_attempts"]
)

interaction_ok = (
    report["local_only_interaction"]["status"] == "PASS"
    and report["local_only_interaction"]["clicked"] is True
)

report["route_availability"] = (
    "PASS" if routes_ok else "REVIEW_REQUIRED"
)

report["browser_runtime_status"] = (
    "PASS" if runtime_ok else "REVIEW_REQUIRED"
)

report["network_boundary_status"] = (
    "PASS" if network_boundary_ok else "REVIEW_REQUIRED"
)

report["local_only_interaction_status"] = (
    "PASS" if interaction_ok else "REVIEW_REQUIRED"
)

report["limitations"] = [
    "This test runs against the exact local Review checkout, not deployed Main.",
    "Only localhost GET and HEAD requests are allowed.",
    "External and non-GET/HEAD browser requests are blocked before dispatch.",
    "Exactly one local-only computation control is clicked on the Review page.",
    "No deployed controls are clicked.",
    "No API endpoint is invoked.",
    "No external or mutating request is sent.",
    "This is bounded software/runtime evidence, not scientific evidence.",
]

report["status"] = (
    "PASS"
    if routes_ok and runtime_ok and network_boundary_ok and interaction_ok
    else "REVIEW_REQUIRED"
)

artifact_dir = Path("artifacts")
artifact_dir.mkdir(parents=True, exist_ok=True)

artifact_path = artifact_dir / "review_local_browser_assurance_v1.json"
artifact_path.write_text(
    json.dumps(report, indent=2) + "\n",
    encoding="utf-8",
)

print(json.dumps(report, indent=2))

if report["status"] != "PASS":
    raise SystemExit(
        "Review local browser assurance requires investigation."
    )
