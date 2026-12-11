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
  schema: "HCM_CHROMIUM_BROWSER_E2E_V2",
  source_commit: process.env.GITHUB_SHA ?? "LOCAL_UNPINNED",
  mode: "REAL_CHROMIUM_BROWSER",
  status: "NOT_RUN",
  routes_declared: manifest.routes,
  routes_visited: [],
  route_results: [],
  external_requests: [],
  non_get_requests: [],
  failed_requests: [],
  bad_responses: [],
  console_errors: [],
  page_errors: [],
  assertions: []
};

test.before(async () => {
  server = createServer(async (req, res) => {
    if (req.method !== "GET" && req.method !== "HEAD") {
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

  await mkdir("artifacts", {
    recursive: true
  });

  await writeFile(
    "artifacts/chromium_browser_e2e_v2.json",
    JSON.stringify(report, null, 2) + "\n",
    "utf8"
  );
});

test(
  "real Chromium visits every declared local route and exercises the local interface",
  async () => {
    const page = await browser.newPage();

    try {
      page.on("request", request => {
        const url = new URL(request.url());

        if (url.origin !== origin) {
          report.external_requests.push(request.url());
        }

        if (request.method() !== "GET") {
          report.non_get_requests.push(
            `${request.method()} ${request.url()}`
          );
        }
      });

      page.on("requestfailed", request => {
        report.failed_requests.push({
          url: request.url(),
          error: request.failure()?.errorText ?? "UNKNOWN"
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

      for (const route of manifest.routes) {
        const response = await page.goto(
          `${origin}${route}`,
          { waitUntil: "domcontentloaded" }
        );

        assert.ok(response, `No HTTP response for ${route}`);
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

        const bodyText = await page.locator("body").innerText();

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

      assert.deepEqual(report.external_requests, []);
      assert.deepEqual(report.non_get_requests, []);
      assert.deepEqual(report.failed_requests, []);
      assert.deepEqual(report.bad_responses, []);
      assert.deepEqual(report.console_errors, []);
      assert.deepEqual(report.page_errors, []);

      report.status = "PASS";

      report.assertions = [
        "All manifest routes visited in declared order",
        "Every route returned HTTP 200",
        "Every route returned HTML",
        "Every route had a nonempty body",
        "Root interface loaded",
        "Browser module execution completed",
        "Local-only computation completed",
        "No external requests observed",
        "No non-GET requests observed",
        "No failed requests observed",
        "No HTTP error responses observed",
        "No console errors observed",
        "No uncaught browser page errors",
        "External verification remained false",
        "Decision remained HOLD"
      ];
    } catch (error) {
      report.status = "FAIL";
      report.failure = `${error.name}: ${error.message}`;
      throw error;
    } finally {
      await page.close();
    }
  }
);
