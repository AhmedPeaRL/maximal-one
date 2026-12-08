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

let server;
let browser;
let origin;

const report = {
  schema: "HCM_CHROMIUM_BROWSER_E2E_V1",
  source_commit: process.env.GITHUB_SHA ?? "LOCAL_UNPINNED",
  mode: "REAL_CHROMIUM_BROWSER",
  status: "NOT_RUN",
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

    const relative =
      pathname === "/"
        ? "index.html"
        : pathname.replace(/^\/+/, "");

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
    "artifacts/chromium_browser_e2e_v1.json",
    JSON.stringify(report, null, 2) + "\n",
    "utf8"
  );
});

test("real Chromium loads and executes the local-only interface", async () => {
  const page = await browser.newPage();

  const externalRequests = [];
  const nonGetRequests = [];
  const failedRequests = [];
  const badResponses = [];
  const pageErrors = [];

  page.on("request", request => {
    const url = new URL(request.url());

    if (url.origin !== origin) {
      externalRequests.push(request.url());
    }

    if (request.method() !== "GET") {
      nonGetRequests.push(
        `${request.method()} ${request.url()}`
      );
    }
  });

  page.on("requestfailed", request => {
    failedRequests.push(request.url());
  });

  page.on("response", response => {
    if (response.status() >= 400) {
      badResponses.push({
        url: response.url(),
        status: response.status()
      });
    }
  });

  page.on("pageerror", error => {
    pageErrors.push(error.message);
  });

  const response = await page.goto(
    `${origin}/`,
    { waitUntil: "networkidle" }
  );

  assert.ok(response);
  assert.equal(response.status(), 200);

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

  assert.deepEqual(externalRequests, []);
  assert.deepEqual(nonGetRequests, []);
  assert.deepEqual(failedRequests, []);
  assert.deepEqual(badResponses, []);
  assert.deepEqual(pageErrors, []);

  report.status = "PASS";

  report.assertions = [
    "HTTP entry page loaded",
    "Browser module execution completed",
    "Local-only computation completed",
    "No external requests observed",
    "No non-GET requests observed",
    "No failed requests observed",
    "No HTTP error responses observed",
    "No uncaught browser page errors",
    "External verification remained false",
    "Decision remained HOLD"
  ];

  await page.close();
});
