import test from "node:test";
import assert from "node:assert/strict";

import { createServer } from "node:http";
import { readFile, mkdir, writeFile } from "node:fs/promises";
import { extname, resolve, sep } from "node:path";

import { chromium } from "playwright";

const ROOT = process.cwd();

const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".mjs": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".md": "text/markdown; charset=utf-8",
  ".css": "text/css; charset=utf-8"
};

const MANIFEST_PATH = resolve(
  ROOT,
  "tests/browser_route_manifest_v1.json"
);

const manifest = JSON.parse(
  await readFile(MANIFEST_PATH, "utf8")
);

assert.equal(
  manifest.schema,
  "HCM_BROWSER_ROUTE_MANIFEST_V1"
);

assert.ok(Array.isArray(manifest.routes));
assert.ok(manifest.routes.length > 0);

assert.equal(
  new Set(manifest.routes).size,
  manifest.routes.length,
  "Browser route manifest contains duplicate routes"
);

for (const route of manifest.routes) {
  assert.equal(typeof route, "string");
  assert.ok(route.startsWith("/"));
}

let server;
let browser;
let origin;

const report = {
  schema: "HCM_CHROMIUM_BROWSER_E2E_V3",
  source_commit: process.env.GITHUB_SHA ?? "LOCAL_UNPINNED",
  mode: "REAL_CHROMIUM_BROWSER_WITH_PRE_NETWORK_GUARD",
  status: "NOT_RUN",

  routes_declared: manifest.routes,
  routes_visited: [],
  route_results: [],

  requests_observed: [],
  requests_allowed: [],

  external_requests_blocked: [],
  api_requests_blocked: [],
  non_get_requests_blocked: [],

  failed_requests: [],
  bad_responses: [],
  console_errors: [],
  page_errors: [],

  controls_clicked: 0,
  browser_interaction_performed: false,

  api_requests_sent: 0,
  mutating_requests_sent: 0,
  external_requests_sent: 0,

  assertions: []
};

test.before(async () => {
  server = createServer(async (req, res) => {
    if (
      req.method !== "GET" &&
      req.method !== "HEAD"
    ) {
      res.writeHead(405);
      res.end();
      return;
    }

    let pathname;

    try {
      pathname = decodeURIComponent(
        new URL(
          req.url ?? "/",
          "http://127.0.0.1"
        ).pathname
      );
    } catch {
      res.writeHead(400);
      res.end();
      return;
    }

    if (pathname === "/favicon.ico") {
      res.writeHead(204);
      res.end();
      return;
    }

    let relative;

    if (pathname === "/") {
      relative = "index.html";
    } else {
      relative = pathname.replace(/^\/+/, "");

      if (pathname.endsWith("/")) {
        relative += "index.html";
      }
    }

    const target = resolve(ROOT, relative);

    if (
      target !== ROOT &&
      !target.startsWith(ROOT + sep)
    ) {
      res.writeHead(403);
      res.end();
      return;
    }

    try {
      const bytes = await readFile(target);

      res.writeHead(200, {
        "Content-Type":
          MIME_TYPES[extname(target)] ??
          "application/octet-stream",
        "Cache-Control": "no-store"
      });

      res.end(
        req.method === "HEAD"
          ? undefined
          : bytes
      );
    } catch {
      res.writeHead(404);
      res.end("Not found");
    }
  });

  await new Promise((resolvePromise, reject) => {
    server.once("error", reject);

    server.listen(
      0,
      "127.0.0.1",
      resolvePromise
    );
  });

  const address = server.address();

  origin = `http://127.0.0.1:${address.port}`;

  browser = await chromium.launch({
    headless: true
  });
});

test.after(async () => {
  if (browser) {
    await browser.close();
  }

  if (server) {
    await new Promise(resolvePromise => {
      server.close(resolvePromise);
    });
  }

  report.api_requests_sent =
    report.requests_allowed.filter(item =>
      new URL(item.url).pathname.startsWith("/api/")
    ).length;

  report.mutating_requests_sent =
    report.requests_allowed.filter(item =>
      !["GET", "HEAD"].includes(item.method)
    ).length;

  report.external_requests_sent =
    report.requests_allowed.filter(item =>
      new URL(item.url).origin !== origin
    ).length;

  await mkdir("artifacts", {
    recursive: true
  });

  await writeFile(
    "artifacts/chromium_browser_e2e_v3.json",
    JSON.stringify(report, null, 2) + "\n",
    "utf8"
  );
});

test(
  "real Chromium exercises the local interface with all external and mutating requests blocked before dispatch",
  async () => {
    const page = await browser.newPage();

    const blockedSignatures = new Set();

    try {
      page.on("request", request => {
        report.requests_observed.push({
          url: request.url(),
          method: request.method(),
          resource_type: request.resourceType()
        });
      });

      page.on("requestfailed", request => {
        const signature =
          `${request.method()} ${request.url()}`;

        if (blockedSignatures.has(signature)) {
          return;
        }

        report.failed_requests.push({
          url: request.url(),
          method: request.method(),
          error:
            request.failure()?.errorText ??
            "UNKNOWN"
        });
      });

      page.on("response", response => {
        if (response.status() >= 400) {
          report.bad_responses.push({
            url: response.url(),
            status: response.status()
          });
        }
      });

      page.on("console", message => {
        if (message.type() === "error") {
          report.console_errors.push(message.text());
        }
      });

      page.on("pageerror", error => {
        report.page_errors.push(error.message);
      });

      // All guards run before network dispatch.
      await page.route("**/*", async route => {
        const request = route.request();
        const url = new URL(request.url());
        const method = request.method().toUpperCase();

        const signature =
          `${method} ${request.url()}`;

        if (url.origin !== origin) {
          report.external_requests_blocked.push({
            url: request.url(),
            method,
            reason: "EXTERNAL_ORIGIN"
          });

          blockedSignatures.add(signature);

          await route.abort("blockedbyclient");
          return;
        }

        if (url.pathname.startsWith("/api/")) {
          report.api_requests_blocked.push({
            url: request.url(),
            method,
            reason: "API_PATH_NOT_AUTHORIZED"
          });

          blockedSignatures.add(signature);

          await route.abort("blockedbyclient");
          return;
        }

        if (
          method !== "GET" &&
          method !== "HEAD"
        ) {
          report.non_get_requests_blocked.push({
            url: request.url(),
            method,
            reason: "NON_READ_ONLY_METHOD"
          });

          blockedSignatures.add(signature);

          await route.abort("blockedbyclient");
          return;
        }

        report.requests_allowed.push({
          url: request.url(),
          method
        });

        await route.continue();
      });

      for (const route of manifest.routes) {
        const response = await page.goto(
          `${origin}${route}`,
          { waitUntil: "domcontentloaded" }
        );

        assert.ok(
          response,
          `No HTTP response for ${route}`
        );

        assert.equal(
          response.status(),
          200,
          `Unexpected HTTP status for ${route}`
        );

        const contentType =
          response.headers()["content-type"] ?? "";

        assert.ok(
          contentType.includes("text/html"),
          `Route did not return HTML: ${route}`
        );

        await page.locator("body").waitFor();

        const bodyText =
          await page.locator("body").innerText();

        assert.ok(
          bodyText.trim().length > 0,
          `Empty page body for ${route}`
        );

        report.routes_visited.push(route);

        report.route_results.push({
          route,
          status: response.status(),
          content_type: contentType,
          body_nonempty: true
        });
      }

      assert.deepEqual(
        report.routes_visited,
        manifest.routes,
        "Not all declared routes were visited in manifest order"
      );

      await page.goto(
        `${origin}/`,
        { waitUntil: "domcontentloaded" }
      );

      assert.equal(
        await page.locator("h1").textContent(),
        "MAXIMAL-ONE"
      );

      await page.locator("#snapshot-status").waitFor();

      await page.locator("#witness-input").fill(
        "chromium-local-only-e2e"
      );

      await page.locator("#witness-submit").click();

      report.controls_clicked = 1;
      report.browser_interaction_performed = true;

      await page.waitForFunction(
        () =>
          document
            .querySelector("#state")
            ?.textContent
            ?.includes("Local computation completed."),
        null,
        { timeout: 15000 }
      );

      const output = JSON.parse(
        await page.locator("#event").textContent()
      );

      assert.equal(
        output.computation_scope,
        "LOCAL_BROWSER_ONLY"
      );

      assert.equal(
        output.external_verification,
        false
      );

      assert.equal(
        output.decision_action,
        "HOLD"
      );
 
      // Recompute request counters before asserting them.
      report.api_requests_sent =
        report.requests_allowed.filter(item =>
          new URL(item.url).pathname.startsWith("/api/")
        ).length;

      report.mutating_requests_sent =
        report.requests_allowed.filter(item =>
          !["GET", "HEAD"].includes(item.method)
        ).length;

      report.external_requests_sent =
        report.requests_allowed.filter(item =>
          new URL(item.url).origin !== origin
        ).length;

      assert.equal(report.controls_clicked, 1);
      assert.equal(report.browser_interaction_performed, true);

      assert.equal(report.api_requests_sent, 0);
      assert.equal(report.mutating_requests_sent, 0);
      assert.equal(report.external_requests_sent, 0);

      // Any attempted external, API, or mutating request
      // is a failure, even though the guard blocks it safely.
      assert.deepEqual(
        report.external_requests_blocked,
        []
      );

      assert.deepEqual(
        report.api_requests_blocked,
        []
      );

      assert.deepEqual(
        report.non_get_requests_blocked,
        []
      );

      assert.deepEqual(
        report.failed_requests,
        []
      );

      assert.deepEqual(
        report.bad_responses,
        []
      );

      assert.deepEqual(
        report.console_errors,
        []
      );

      assert.deepEqual(
        report.page_errors,
        []
      );

      assert.equal(
        report.api_requests_sent,
        0
      );

      assert.equal(
        report.mutating_requests_sent,
        0
      );

      assert.equal(
        report.external_requests_sent,
        0
      );

      report.status = "PASS";

      report.assertions = [
        "All manifest routes visited in declared order",
        "Every route returned HTTP 200",
        "Every route returned HTML",
        "Every route had a nonempty body",
        "Root interface loaded",
        "Browser module execution completed",
        "Local-only computation completed",
        "Exactly one local computation control clicked",
        "External verification remained false",
        "Decision remained HOLD",
        "External requests blocked before network dispatch",
        "API requests blocked before network dispatch",
        "Non-GET requests blocked before network dispatch",
        "No blocked request attempts observed",
        "No external requests sent",
        "No API requests sent",
        "No mutating requests sent",
        "No failed requests observed",
        "No HTTP error responses observed",
        "No console errors observed",
        "No uncaught browser page errors"
      ];
    } catch (error) {
      report.status = "FAIL";
      report.failure =
        `${error.name}: ${error.message}`;

      throw error;
    } finally {
      await page.close();
    }
  }
);
