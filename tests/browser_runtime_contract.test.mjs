import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, mkdirSync, writeFileSync } from "node:fs";
import { webcrypto } from "node:crypto";

import { bindIrreducibleReality } from "../core/irreducible_anchor.js";
import { buildWitnessEnvelope } from "../core/witness_integrity.js";
import { externalWitnessAnchor } from "../core/external_witness_anchor.js";
import { systemSpine } from "../core/system_spine.js";
import { loadStateSnapshot } from "../core/live_stream.js";
import { autonomousOrchestrator } from "../core/autonomous_orchestrator.js";
import { appendProof } from "../core/proof_chain_writer.js";
import { sendWitnessToSystem } from "../core/live_causal_bridge.js";
import { applyUiSafetyGuard, DISABLED_CONTROL_IDS } from "../core/ui_safety_guard.js";
import { unifiedField } from "../core/unified_field.js";
import { decisionEngine } from "../core/decision_engine.js";
import { selfCorrectionLoop } from "../core/self_correction_loop.js";
import {
  handler as retiredWitnessHandler
} from "../netlify/functions/witness.js";

if (!globalThis.crypto?.subtle) {
  Object.defineProperty(globalThis, "crypto", {
    value: webcrypto,
    configurable: true
  });
}

test("browser entry and modules contain no Node-only imports or external endpoints", () => {
  const files = [
    "index.html",
    "core/irreducible_anchor.js",
    "core/witness_integrity.js",
    "core/external_witness_anchor.js",
    "core/external_truth_anchor.js",
    "core/system_spine.js",
    "core/unified_field.js",
    "core/state_resolver.js",
    "core/system_binding.js",
    "core/truth_anchor.js",
    "core/live_stream.js",
    "core/ui_safety_guard.js",
    "core/decision_engine.js",
    "core/self_correction_loop.js"
  ];

  const forbidden = /from\s+["'](?:node:)?(?:crypto|fs|fs\/promises|path)["']/;

  for (const file of files) {
    const source = readFileSync(file, "utf8");

    assert.doesNotMatch(source, forbidden, file);
    assert.doesNotMatch(source, /https?:\/\//, file);
    assert.doesNotMatch(source, /YOUR_GITHUB_TOKEN/, file);
  }

  const html = readFileSync("index.html", "utf8");

  assert.doesNotMatch(html, /method\s*:\s*["']POST["']/);
  assert.doesNotMatch(html, /requestAnimationFrame/);

  const stream = readFileSync("core/live_stream.js", "utf8");
  assert.doesNotMatch(stream, /requestAnimationFrame/);
});

test("Review candidate pages retire known missing deployed resources", () => {
  const root = readFileSync("index.html", "utf8");
  const proof = readFileSync("public/one-click-proof.html", "utf8");
  const simulation = readFileSync(
    "core-scientific/simulation/index.html",
    "utf8"
  );
  const dashboard = readFileSync("docs/dashboard.js", "utf8");
  const docsIndex = readFileSync("docs/index.html", "utf8");
  const scientific = readFileSync("scientific/index.html", "utf8");

  assert.doesNotMatch(
    root,
    /(?:\.\/css\/field\.css|\.\/data\/live_field_state\.json)/
  );

  assert.doesNotMatch(
    proof,
    /repro_bundle\/canonical_report\.json/
  );

  assert.doesNotMatch(
    simulation,
    /<script\b[^>]*\bsrc=["']\/(?:kernel|integrity)\//i
  );

  assert.doesNotMatch(simulation, /\bSTATE\./);
  assert.doesNotMatch(dashboard, /\bextendedMetrics\s*\(/);

  assert.doesNotMatch(
    dashboard,
    /https?:\/\//
  );

  assert.doesNotMatch(
    docsIndex,
    /https?:\/\//
  );

  assert.doesNotMatch(
    scientific,
    /\.\.\/data\/live_field_state\.json/
  );

  assert.doesNotMatch(
    scientific,
    /method\s*:\s*["']POST["']/
  );
});

test("Review branch Chromium assurance remains local and read-only", () => {
  const workflow = readFileSync(
    ".github/workflows/review-branch-chromium-static-e2e-v1.yml",
    "utf8"
  );

  assert.match(
    workflow,
    /review\/type1-v4-remediation/
  );

  assert.match(
    workflow,
    /HOST\s*=\s*["']127\.0\.0\.1["']/
  );

  assert.match(
    workflow,
    /PORT\s*=\s*8765\b/
  );

  assert.match(
    workflow,
    /BASE_URL\s*=\s*f["']http:\/\/\{HOST\}:\{PORT\}\/["']/
  );

  assert.match(
    workflow,
    /request\.method\.upper\(\)/
  );

  assert.match(
    workflow,
    /route\.abort\(\)/
  );

  assert.match(
    workflow,
    /mutating_requests_sent/
  );

  assert.match(
    workflow,
    /controls_clicked/
  );

  assert.doesNotMatch(
    workflow,
    /\bpage\.click\s*\(/
  );

  assert.doesNotMatch(
    workflow,
    /\bpage\.locator\([^)]*\)\.click\s*\(/
  );
});

test("local hash modules work without network", async () => {
  const originalFetch = globalThis.fetch;

  globalThis.fetch = async () => {
    throw new Error("Network blocked");
  };

  try {
    const anchor = await bindIrreducibleReality();
    const envelope = await buildWitnessEnvelope({ sample: 1 });
    const external = await externalWitnessAnchor({ sample: 1 });

    assert.match(anchor.hash, /^[a-f0-9]{64}$/);
    assert.match(envelope.hash, /^[a-f0-9]{64}$/);
    assert.match(external.hash, /^[a-f0-9]{64}$/);

    assert.equal(anchor.provenance.external_source, false);
    assert.equal(external.external_verification, false);
    assert.equal(envelope.signature_status, "UNSIGNED_HASH_ONLY");
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("system spine uses the real unified-field input contract", async () => {
  const result = await systemSpine("test", {
    bindReality: bindIrreducibleReality,
    unifiedField,
    buildEnvelope: buildWitnessEnvelope,
    decisionEngine,
    externalAnchor: externalWitnessAnchor,
    selfCorrect: selfCorrectionLoop
  });

  assert.equal(result.field.input, "test");

  assert.match(
    result.field.signature,
    /^[a-f0-9]{64}$/
  );

  assert.equal(
    result.field.measurement_status,
    "NOT_COMPUTED_NO_SCIENTIFIC_ESTIMATOR"
  );

  assert.equal(result.field.alpha, null);
  assert.equal(result.field.sigma, null);

  assert.match(
    result.envelope.hash,
    /^[a-f0-9]{64}$/
  );

  assert.equal(
    result.external.external_verification,
    false
  );

  assert.equal(
    result.external_truth.external_verification,
    false
  );

  assert.equal(
    result.decision.action,
    "HOLD"
  );
});

test("snapshot loader performs one successful fetch", async () => {
  const originalFetch = globalThis.fetch;
  let calls = 0;
  let received = null;

  globalThis.fetch = async () => {
    calls += 1;
    return {
      ok: true,
      status: 200,
      json: async () => ({ decision: { global: "pending" } })
    };
  };

  try {
    const handle = loadStateSnapshot(
      async data => { received = data; },
      { maxRetries: 0 }
    );

    const result = await handle.done;

    assert.equal(result.status, "loaded");
    assert.equal(calls, 1);
    assert.equal(received.decision.global, "pending");

    handle.stop();
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("snapshot retries are bounded", async () => {
  const originalFetch = globalThis.fetch;
  let calls = 0;
  const scheduled = [];

  globalThis.fetch = async () => {
    calls += 1;

    if (calls === 1) {
      throw new Error("Temporary failure");
    }

    return {
      ok: true,
      status: 200,
      json: async () => ({ ok: true })
    };
  };

  try {
    const handle = loadStateSnapshot(
      async () => {},
      {
        maxRetries: 1,
        retryDelayMs: 1,
        scheduleRetry: (fn, delay) => {
          scheduled.push({ fn, delay });
          return scheduled.length;
        },
        cancelRetry: () => {}
      }
    );

    await new Promise(resolve => setImmediate(resolve));

    assert.equal(calls, 1);
    assert.equal(scheduled.length, 1);

    scheduled[0].fn();

    const result = await handle.done;

    assert.equal(result.status, "loaded");
    assert.equal(calls, 2);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("disabled integrations make no network calls", async () => {
  const originalFetch = globalThis.fetch;

  globalThis.fetch = async () => {
    throw new Error("Unexpected network request");
  };

  try {
    assert.equal(
      (await autonomousOrchestrator()).status,
      "DISABLED_NO_EXTERNAL_SIDE_EFFECTS"
    );

    assert.equal((await appendProof()).disabled, true);

    assert.equal(
      (await sendWitnessToSystem()).network_request_made,
      false
    );
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("unsupported UI controls are disabled", () => {
  const controls = new Map(
    DISABLED_CONTROL_IDS.map(id => [
      id,
      { disabled: false, setAttribute() {} }
    ])
  );

  const applied = applyUiSafetyGuard({
    getElementById: id => controls.get(id) ?? null
  });

  assert.deepEqual(applied, [...DISABLED_CONTROL_IDS]);

  for (const control of controls.values()) {
    assert.equal(control.disabled, true);
  }
});

test("writes a bounded runtime-contract artifact", () => {
  mkdirSync("artifacts", { recursive: true });

  const report = {
    schema: "HCM_BROWSER_RUNTIME_CONTRACT_V1",
    source_commit: process.env.GITHUB_SHA ?? "LOCAL_UNPINNED",
    mode: "NODE_MOCKED_RUNTIME",
    scope: [
      "browser module compatibility checks",
      "Web Crypto hashing",
      "system spine async contract",
      "snapshot retry limits",
      "disabled integration behavior",
      "disabled UI controls"
    ],
    limitation:
      "Not a full browser engine trace or proof of absence of all dynamic behavior."
  };

  writeFileSync(
    "artifacts/browser_runtime_contract_v1.json",
    JSON.stringify(report, null, 2) + "\n"
  );
});

test("retired Netlify witness endpoint never dispatches externally", async () => {
  const originalFetch = globalThis.fetch;
  let calls = 0;

  globalThis.fetch = async () => {
    calls++;
    throw new Error("Unexpected external dispatch");
  };

  try {
    const response = await retiredWitnessHandler({
      httpMethod: "POST",
      body: JSON.stringify({ sample: true })
    });

    assert.equal(response.statusCode, 410);

    assert.equal(
      response.headers["Cache-Control"],
      "no-store"
    );

    assert.deepEqual(
      JSON.parse(response.body),
      {
        ok: false,
        retired: true,
        external_dispatch_enabled: false,
        reason:
          "External witness dispatch is not part of the current authorized interface."
      }
    );

    assert.equal(calls, 0);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("legacy Netlify attack handler is retired", async () => {
  const { handler } = await import(
    "../netlify/functions/attack.js"
  );

  const originalLog = console.log;
  let logCalls = 0;

  console.log = () => {
    logCalls += 1;
  };

  try {
    const response = await handler({
      body: JSON.stringify({
        attack: { kind: "test-only" }
      })
    });

    assert.equal(response.statusCode, 410);
    assert.equal(
      response.headers["Cache-Control"],
      "no-store"
    );

    const payload = JSON.parse(response.body);

    assert.equal(payload.retired, true);
    assert.equal(payload.accepted, false);
    assert.equal(payload.evaluation_performed, false);
    assert.equal(payload.external_dispatch_enabled, false);
    assert.equal(logCalls, 0);
  } finally {
    console.log = originalLog;
  }
});

test("irreversible decision module always fails closed", async () => {
  const { irreversibleDecisionEngine } = await import(
    "../core/irreversible_decision.js"
  );

  const result = irreversibleDecisionEngine({
    alpha: 0.9,
    sigma: 0.01,
    confidence: 0.99,
    drift: 0
  });

  assert.equal(result.decision, "HOLD");
  assert.equal(result.irreversible, false);
  assert.equal(result.decision_authorized, false);
  assert.equal(result.execution_disabled, true);
  assert.equal(result.status, "DISABLED_FAIL_CLOSED");
});

test("intent dispatcher cannot report fictional execution", async () => {
  const { dispatchIntent } = await import(
    "../core/intent_dispatcher.js"
  );

  const result = await dispatchIntent({
    signal: { value: 1 },
    hash: "test",
    timestamp: 1
  });

  assert.equal(result.status, "DISABLED_NO_SIDE_EFFECTS");
  assert.deepEqual(result.dispatched, []);
  assert.equal(result.external_dispatch_performed, false);
});

test("network probe performs no request or recurring schedule", async () => {
  const { networkProbe } = await import(
    "../core/network_probe.js"
  );

  const result = networkProbe();

  assert.equal(
    result.status,
    "DISABLED_NO_NETWORK_REQUEST"
  );
  assert.equal(result.request_performed, false);
  assert.equal(result.scheduling_enabled, false);

  const source = readFileSync(
    "core/network_probe.js",
    "utf8"
  );

  assert.doesNotMatch(source, /\bfetch\s*\(/);
  assert.doesNotMatch(source, /\bsetInterval\s*\(/);
  assert.doesNotMatch(source, /\bsetTimeout\s*\(/);
});

function createApiResponseRecorder() {
  const record = {
    statusCode: null,
    headers: {},
    body: null
  };

  const response = {
    setHeader(name, value) {
      record.headers[name] = value;
      return this;
    },

    status(code) {
      record.statusCode = code;
      return this;
    },

    json(body) {
      record.body = body;
      return body;
    }
  };

  return { record, response };
}

test("unhosted API handlers fail closed without I/O", async () => {
  const originalFetch = globalThis.fetch;
  let fetchCalls = 0;

  globalThis.fetch = async () => {
    fetchCalls += 1;
    throw new Error("Unexpected network request");
  };

  try {
    const { default: liveState } =
      await import("../api/live-state.js");

    const { default: realitySync } =
      await import("../api/reality-sync.js");

    const {
      commitWitness,
      COMMIT_WITNESS_STATUS
    } = await import("../api/commit_witness.js");

    for (const handler of [liveState, realitySync]) {
      const { record, response } =
        createApiResponseRecorder();

      await handler(
        { method: "GET", headers: {} },
        response
      );

      assert.equal(record.statusCode, 410);
      assert.equal(record.body.retired, true);
      assert.equal(
        record.body.authorization_status,
        "NOT_ESTABLISHED"
      );
    }

    assert.equal(
      COMMIT_WITNESS_STATUS,
      "DISABLED_NO_NETWORK"
    );

    assert.equal(
      await commitWitness({ sample: true }),
      false
    );

    assert.equal(fetchCalls, 0);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("verify-truth adapters are retired without network access", async () => {
  const originalFetch = globalThis.fetch;
  let fetchCalls = 0;

  globalThis.fetch = async () => {
    fetchCalls += 1;
    throw new Error("Unexpected network request");
  };

  try {
    const {
      default: verifyHandler,
      onRequestGet
    } = await import("../api/verify-truth.js");

    const { record, response } =
      createApiResponseRecorder();

    await verifyHandler(
      { method: "GET" },
      response
    );

    assert.equal(record.statusCode, 410);
    assert.equal(record.body.retired, true);
    assert.equal(
      record.body.verification_status,
      "NOT_AVAILABLE"
    );

    const workerResponse = await onRequestGet();

    assert.equal(workerResponse.status, 410);

    const payload = await workerResponse.json();

    assert.equal(payload.retired, true);
    assert.equal(payload.independent, false);
    assert.equal(
      payload.external_fetch_performed,
      false
    );

    assert.equal(fetchCalls, 0);
  } finally {
    globalThis.fetch = originalFetch;
  }
});
