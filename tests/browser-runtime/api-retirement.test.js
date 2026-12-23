import test from "node:test";
import assert from "node:assert/strict";

import challenge from "../../api/challenge.js";
import dispatch from "../../api/dispatch.js";
import liveState from "../../api/live-state.js";
import publicVerify from "../../api/public_verify.js";
import publicWitnessDefault, { handler as publicWitness } from "../../api/public_witness_endpoint.js";
import realitySync from "../../api/reality-sync.js";
import reproduce, { onRequest, onRequestPost } from "../../api/reproduce.js";
import verifyTruth, { onRequestGet } from "../../api/verify-truth.js";
import { commitWitness, COMMIT_WITNESS_STATUS } from "../../api/commit_witness.js";
import thndrDispatch from "../../api/thndr-dispatch.js";
import updateProofChain from "../../api/update-proof-chain.js";
import { handler as netlifyWitness } from "../../netlify/functions/witness.js";
import { handler as netlifyAttack } from "../../netlify/functions/attack.js";
import worker from "../../worker.js";
import { autonomousOrchestrator } from "../../core/autonomous_orchestrator.js";
import { networkProbe } from "../../core/network_probe.js";
import { computeTemporalPresence } from "../../core-scientific/kernel/state-evolution.js";

function recorder() {
  const record = { statusCode: null, headers: {}, body: null };
  const res = {
    setHeader(name, value) { record.headers[name] = value; },
    status(code) { record.statusCode = code; return this; },
    json(body) { record.body = body; return this; }
  };
  return { record, res };
}

const apiHandlers = [
  ["challenge", challenge],
  ["dispatch", dispatch],
  ["live-state", liveState],
  ["public-verify", publicVerify],
  ["public-witness named handler", publicWitness],
  ["public-witness default handler", publicWitnessDefault],
  ["reality-sync", realitySync],
  ["reproduce default adapter", reproduce],
  ["verify-truth default adapter", verifyTruth],
  ["THNDR dispatch", thndrDispatch],
  ["proof-chain update", updateProofChain]
];

test("retired API handlers reject every HTTP method", async () => {
  const methods = ["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"];

  for (const method of methods) {
    for (const [name, handler] of apiHandlers) {
      const { record, res } = recorder();

      await handler({
        method,
        headers: {},
        body: { unauthorized: true }
      }, res);

      assert.equal(record.statusCode, 410, `${name} / ${method}`);
      assert.equal(
        record.headers["Cache-Control"],
        "no-store",
        `${name} / ${method}`
      );
    }
  }
});

test("all retired API handlers fail closed without external fetch", async () => {
  const originalFetch = globalThis.fetch;
  let fetchCalls = 0;
  globalThis.fetch = async () => { fetchCalls += 1; throw new Error("NETWORK_FORBIDDEN"); };
  try {
    for (const [name, handler] of apiHandlers) {
      const { record, res } = recorder();
      await handler({ method: "POST", headers: { origin: "https://ahmedpearl.github.io" }, body: {} }, res);
      assert.equal(record.statusCode, 410, name);
      assert.equal(record.headers["Cache-Control"], "no-store", name);
      if (name !== "THNDR dispatch" && name !== "proof-chain update") {
        assert.equal(record.body.retired, true, name);
      }
    }

    assert.equal(COMMIT_WITNESS_STATUS, "DISABLED_NO_NETWORK");
    assert.equal(await commitWitness({ sample: true }), false);

    for (const fn of [onRequest, onRequestPost, onRequestGet]) {
      const response = await fn();
      assert.equal(response.status, 410);
      assert.equal(response.headers.get("cache-control"), "no-store");
      const body = await response.json();
      assert.equal(body.retired, true);
    }

    {
      const { record, res } = recorder();
      await thndrDispatch({ method: "POST", headers: { origin: "https://ahmedpearl.github.io" } }, res);
      assert.equal(record.statusCode, 410);
      assert.equal(record.body.error, "market_execution_disabled");
    }
    {
      const { record, res } = recorder();
      await updateProofChain({ method: "POST", headers: { origin: "https://ahmedpearl.github.io" } }, res);
      assert.equal(record.statusCode, 410);
      assert.equal(record.body.error, "proof_chain_mutation_disabled");
    }
    assert.equal(fetchCalls, 0);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("retired Netlify functions do not accept, evaluate, or dispatch", async () => {
  const witness = await netlifyWitness({ body: JSON.stringify({ sample: true }) });
  assert.equal(witness.statusCode, 410);
  assert.equal(JSON.parse(witness.body).external_dispatch_enabled, false);

  const attack = await netlifyAttack({ body: JSON.stringify({ attack: { kind: "test" } }) });
  const payload = JSON.parse(attack.body);
  assert.equal(attack.statusCode, 410);
  assert.equal(payload.accepted, false);
  assert.equal(payload.evaluation_performed, false);
  assert.equal(payload.external_dispatch_enabled, false);
});

test("legacy Worker dispatch returns 410 without parsing or forwarding requests", async () => {
  const originalFetch = globalThis.fetch;
  let calls = 0;
  globalThis.fetch = async () => { calls += 1; throw new Error("NETWORK_FORBIDDEN"); };
  try {
    const response = await worker.fetch(new Request("https://worker.invalid/", {
      method: "POST", body: "{\"sample\":true}"
    }));
    assert.equal(response.status, 410);
    assert.equal(response.headers.get("cache-control"), "no-store");
    assert.equal((await response.json()).external_dispatch_enabled, false);
    assert.equal(calls, 0);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("autonomous orchestration and periodic network probe remain disabled", async () => {
  const originalFetch = globalThis.fetch;
  const originalSetInterval = globalThis.setInterval;
  let fetchCalls = 0;
  let schedules = 0;
  globalThis.fetch = async () => { fetchCalls += 1; throw new Error("NETWORK_FORBIDDEN"); };
  globalThis.setInterval = () => { schedules += 1; return 1; };
  try {
    const decision = await autonomousOrchestrator();
    assert.equal(decision.action, "hold");
    assert.equal(decision.status, "DISABLED_NO_EXTERNAL_SIDE_EFFECTS");
    const probe = networkProbe();
    assert.equal(probe.status, "DISABLED_NO_NETWORK_REQUEST");
    assert.equal(probe.request_performed, false);
    assert.equal(probe.scheduling_enabled, false);
    assert.equal(fetchCalls, 0);
    assert.equal(schedules, 0);
  } finally {
    globalThis.fetch = originalFetch;
    globalThis.setInterval = originalSetInterval;
  }
});

test("state evolution exports the deterministic local model without network access", () => {
  const result = computeTemporalPresence([
    { timestamp: 1000, weight: 1 },
    { timestamp: 2000, weight: 1 }
  ], 0.001);
  assert.ok(Number.isFinite(result));
  assert.ok(result > 1.9 && result < 2.1);
});
