import test from "node:test";
import assert from "node:assert/strict";
import { webcrypto } from "node:crypto";

import { decisionEngine } from "../core/decision_engine.js";
import { selfCorrectionLoop } from "../core/self_correction_loop.js";
import { systemSpine } from "../core/system_spine.js";

if (!globalThis.crypto?.subtle) {
  Object.defineProperty(globalThis, "crypto", {
    value: webcrypto,
    configurable: true
  });
}

test("missing decision inputs never become authorization", () => {
  const result = decisionEngine({});

  assert.equal(result.action, "HOLD");
  assert.equal(result.status, "INSUFFICIENT_INPUT");
  assert.equal(result.decision_authorized, false);
  assert.equal(result.epistemic_policy.execution_disabled, true);
  assert.deepEqual(result.missing_fields, [
    "alpha",
    "sigma",
    "confidence",
    "drift"
  ]);

  assert.equal("asset" in result, false);
});

test("missing correction inputs return explicit HOLD", async () => {
  const result = await selfCorrectionLoop({
    confidence: null,
    drift: undefined
  });

  assert.equal(result.action, "HOLD");
  assert.equal(result.status, "INSUFFICIENT_INPUT");
  assert.deepEqual(result.missing_fields, [
    "confidence",
    "drift"
  ]);
  assert.equal(result.execution_disabled, true);
});

test("missing signal cannot produce implicit correction", async () => {
  const result = await selfCorrectionLoop(null);

  assert.equal(result.action, "HOLD");
  assert.equal(result.status, "INSUFFICIENT_INPUT");
});

test("missing modules fail before any execution", async () => {
  let calls = 0;

  await assert.rejects(
    systemSpine("test", {
      bindReality: async () => {
        calls++;
        return {};
      }
    }),
    /MISSING_REQUIRED_MODULES/
  );

  assert.equal(calls, 0);
});

test("null scientific metrics remain null through the spine", async () => {
  const result = await systemSpine("test", {
    bindReality: async () => ({ source: "test" }),

    unifiedField: async ({ input }) => ({
      input,
      alpha: null,
      sigma: null
    }),

    buildEnvelope: async () => ({
      alpha: null,
      sigma: null,
      confidence: null,
      drift: null
    }),

    decisionEngine,

    externalAnchor: async () => ({
      status: "NOT_INDEPENDENTLY_VERIFIED",
      external_verification: false
    }),

    selfCorrect: selfCorrectionLoop
  });

  assert.equal(result.decision.action, "HOLD");
  assert.equal(result.decision.status, "INSUFFICIENT_INPUT");
  assert.equal(result.correction.status, "INSUFFICIENT_INPUT");

  assert.equal(result.envelope.alpha, null);
  assert.equal(result.envelope.sigma, null);

  assert.equal(result.external.external_verification, false);
  assert.equal(result.external_truth.external_verification, false);
});
