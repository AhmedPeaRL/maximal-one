import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { decisionEngine } from "../core/decision_engine.js";
import reproduceHandler, {
  onRequest as reproduceEdgeHandler
} from "../api/reproduce.js";

import challengeHandler from "../api/challenge.js";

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

function createResponseRecorder() {
  const result = {
    statusCode: null,
    headers: {},
    body: null
  };

  const response = {
    setHeader(name, value) {
      result.headers[name] = value;
      return this;
    },

    status(code) {
      result.statusCode = code;
      return this;
    },

    json(body) {
      result.body = body;
      return this;
    }
  };

  return { result, response };
}

test(
  "retired reproduce handlers return 410 without dispatch",
  async () => {
    for (const method of ["GET", "POST"]) {
      const edge = await reproduceEdgeHandler({
        request: new Request(
          "https://example.test/api/reproduce",
          { method }
        )
      });

      assert.equal(edge.status, 410);
      assert.deepEqual(
        await edge.json(),
        { ok: false, retired: true }
      );

      const recorder = createResponseRecorder();

      await reproduceHandler(
        { method },
        recorder.response
      );

      assert.equal(recorder.result.statusCode, 410);
      assert.deepEqual(
        recorder.result.body,
        { ok: false, retired: true }
      );

      assert.equal(
        recorder.result.headers["Cache-Control"],
        "no-store"
      );
    }

    const source = await read("../api/reproduce.js");

    assert.doesNotMatch(source, /\bfetch\s*\(/i);
    assert.doesNotMatch(source, /GH_TOKEN|\/dispatches/i);
  }
);

test(
  "retired challenge handler returns 410 without dispatch",
  async () => {
    for (const method of ["GET", "POST"]) {
      const recorder = createResponseRecorder();

      await challengeHandler(
        { method },
        recorder.response
      );

      assert.equal(recorder.result.statusCode, 410);
      assert.deepEqual(
        recorder.result.body,
        { ok: false, retired: true }
      );

      assert.equal(
        recorder.result.headers["Cache-Control"],
        "no-store"
      );
    }

    const source = await read("../api/challenge.js");

    assert.doesNotMatch(source, /\bfetch\s*\(/i);
    assert.doesNotMatch(source, /GH_TOKEN|\/dispatches/i);
  }
);
