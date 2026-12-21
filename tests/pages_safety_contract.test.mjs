import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { decisionEngine } from "../core/decision_engine.js";

const read = (path) =>
  readFile(new URL(path, import.meta.url), "utf8");

test("decision engine remains fail-closed", () => {
  const result = decisionEngine({});

  assert.equal(result.action, "HOLD");
  assert.equal(result.decision_authorized, false);
  assert.equal(result.risk.max_position, 0);
  assert.equal("asset" in result, false);
  assert.deepEqual(
    result.missing_fields,
    ["alpha", "sigma", "confidence", "drift"]
  );
});

test("root interface contains no mutating API handlers", async () => {
  const html = await read("../index.html");

  const forbidden = [
    "/api/dispatch",
    "/api/reproduce",
    "/api/challenge",
    "/api/public-reproduce",
    "/api/collision",
    "/api/external-attack"
  ];

  for (const route of forbidden) {
    assert.equal(
      html.includes(route),
      false,
      `Mutating route reference remains: ${route}`
    );
  }

  assert.doesNotMatch(
    html,
    /method\s*:\s*["']POST["']/i
  );
});

test("proof page makes no proof or bundle claim", async () => {
  const html = await read("../public/one-click-proof.html");

  assert.match(html, /PROOF NOT AVAILABLE/i);
  assert.doesNotMatch(html, /repro_bundle/i);
  assert.doesNotMatch(html, /fetch\s*\(/i);
});

test("verification page does not claim independent verification", async () => {
  const html = await read("../public/verify.html");

  assert.match(
    html,
    /INDEPENDENT VERIFICATION NOT AVAILABLE/i
  );

  assert.doesNotMatch(html, /fetch\s*\(/i);
  assert.doesNotMatch(html, /HASH MATCH/i);
});

test("browser state resolver remains local-only", async () => {
  const source = await read("../core/state_resolver.js");

  assert.doesNotMatch(
    source,
    /\bfetch\s*\(/i,
    "Browser state resolver must not perform network requests"
  );

  assert.match(
    source,
    /layer:\s*["']local_only["']/,
    "Browser state resolver must explicitly identify local-only state"
  );

  assert.match(
    source,
    /field:\s*["']under_verification["']/,
    "Browser state resolver must preserve the unverified status"
  );
});

test("retired API handlers perform no external fetch", async () => {
  const paths = [
    "../api/commit_witness.js",
    "../api/live-state.js",
    "../api/reality-sync.js",
    "../api/verify-truth.js"
  ];

  for (const path of paths) {
    const source = await read(path);

    assert.doesNotMatch(
      source,
      /fetch\s*\(/i,
      `${path} still contains fetch`
    );

    assert.doesNotMatch(
      source,
      /method\s*:\s*["']POST["']/i,
      `${path} still contains POST`
    );
  }
});

test(
  "deployed Pages GET smoke test refuses redirects",
  async () => {
    const source = await read(
      "../scripts/pages_get_only_smoke.py"
    );

    assert.match(
      source,
      /class NoRedirect\(HTTPRedirectHandler\)/
    );

    assert.match(
      source,
      /def redirect_request\(/
    );

    assert.match(
      source,
      /build_opener\(NoRedirect\)/
    );

    assert.match(
      source,
      /response\.geturl\(\)/
    );

    assert.match(
      source,
      /final_url != url/
    );

    assert.match(
      source,
      /redirect_attempts_blocked/
    );

    assert.doesNotMatch(
      source,
      /\burlopen\s*\(/,
      "Redirect-following urlopen must not be used"
    );
  }
);

test(
  "root Orientation link remains project-relative",
  async () => {
    const html = await read("../index.html");

    assert.match(
      html,
      /href=["']\.\/orientation\/["']/
    );

    assert.doesNotMatch(
      html,
      /href=["']\/orientation\/["']/
    );
  }
);
