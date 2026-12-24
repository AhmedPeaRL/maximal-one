import test from "node:test";
import assert from "node:assert/strict";
import { webcrypto } from "node:crypto";

import { decisionEngine } from "../core/decision_engine.js";
import { selfCorrectionLoop } from "../core/self_correction_loop.js";
import { systemSpine } from "../core/system_spine.js";
import { buildWitnessEnvelope } from "../core/witness_integrity.js";

if (!globalThis.crypto?.subtle) {
  Object.defineProperty(globalThis, "crypto", {
    value: webcrypto,
    configurable: true
  });
}

function makeEnvelope(payload) {
  return {
    payload,
    hash: "a".repeat(64),
    algorithm: "SHA-256",
    signature_status: "UNSIGNED_HASH_ONLY"
  };
}

function makeModules(overrides = {}) {
  return {
    bindReality: async () => ({ source: "test" }),

    unifiedField: async ({ input }) => ({
      input,
      alpha: null,
      sigma: null,
      confidence: null,
      drift: null
    }),

    buildEnvelope: async field => makeEnvelope(field),

    decisionEngine,

    externalAnchor: async () => ({
      status: "NOT_INDEPENDENTLY_VERIFIED",
      external_verification: false
    }),

    selfCorrect: selfCorrectionLoop,

    ...overrides
  };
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
  assert.equal(result.execution_disabled, true);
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

test("system spine passes the actual envelope payload to consumers", async () => {
  let decisionInput;
  let correctionInput;
  let externalInput;

  const modules = makeModules({
    buildEnvelope: buildWitnessEnvelope,
    decisionEngine: input => {
      decisionInput = input;
      return decisionEngine(input);
    },

    selfCorrect: async payload => {
      correctionInput = payload;
      return selfCorrectionLoop(payload);
    },

    externalAnchor: async envelope => {
      externalInput = envelope;

      return {
        status: "NOT_INDEPENDENTLY_VERIFIED",
        external_verification: false
      };
    }
  });

  const result = await systemSpine("test", modules);

  const fieldPayload = result.envelope.payload.input;

  assert.equal(fieldPayload.input, "test");

  assert.equal(fieldPayload.alpha, null);
  assert.equal(fieldPayload.sigma, null);
  assert.equal(fieldPayload.confidence, null);
  assert.equal(fieldPayload.drift, null);

  assert.deepEqual(decisionInput, {
    alpha: fieldPayload.alpha,
    sigma: fieldPayload.sigma,
    confidence: fieldPayload.confidence,
    drift: fieldPayload.drift
  });

  assert.deepEqual(correctionInput, fieldPayload);

  assert.deepEqual(externalInput, result.envelope);

  assert.equal(result.decision.action, "HOLD");
  assert.equal(
    result.decision.status,
    "INSUFFICIENT_INPUT"
  );

  assert.equal(
    result.correction.status,
    "INSUFFICIENT_INPUT"
  );

  assert.equal(
    result.external.external_verification,
    false
  );

  assert.equal(
    result.external_truth.external_verification,
    false
  );
});

test("system spine rejects unsafe injected decisions", async () => {
  let externalCalls = 0;
  let correctionCalls = 0;

  const modules = makeModules({
    decisionEngine: () => ({
      action: "BUY",
      decision_authorized: true,
      epistemic_policy: {
        execution_disabled: false,
        market_recommendation_authorized: true
      }
    }),

    externalAnchor: async () => {
      externalCalls++;
      return {};
    },

    selfCorrect: async () => {
      correctionCalls++;
      return {};
    }
  });

  await assert.rejects(
    systemSpine("test", modules),
    /UNSAFE_DECISION_RESULT/
  );

  assert.equal(externalCalls, 0);
  assert.equal(correctionCalls, 0);
});

test("system spine rejects invalid decision result types", async () => {
  for (const invalid of [null, [], "BUY", undefined]) {
    const modules = makeModules({
      decisionEngine: () => invalid
    });

    await assert.rejects(
      systemSpine("test", modules),
      /INVALID_DECISION_RESULT/
    );
  }
});

test("missing envelope payload stops before decision or correction", async () => {
  let decisionCalls = 0;
  let externalCalls = 0;
  let correctionCalls = 0;

  const modules = makeModules({
    buildEnvelope: async () => ({
      hash: "a".repeat(64),
      algorithm: "SHA-256",
      signature_status: "UNSIGNED_HASH_ONLY"
    }),

    decisionEngine: () => {
      decisionCalls++;
      return decisionEngine({});
    },

    externalAnchor: async () => {
      externalCalls++;
      return {};
    },

    selfCorrect: async () => {
      correctionCalls++;
      return {};
    }
  });

  await assert.rejects(
    systemSpine("test", modules),
    /INVALID_ENVELOPE_PAYLOAD/
  );

  assert.equal(decisionCalls, 0);
  assert.equal(externalCalls, 0);
  assert.equal(correctionCalls, 0);
});

test("invalid envelope payload types fail before downstream consumers", async () => {
  for (const payload of [null, [], "invalid"]) {
    const calls = {
      decision: 0,
      external: 0,
      correction: 0
    };

    const modules = makeModules({
      buildEnvelope: async () => ({
        payload,
        hash: "a".repeat(64),
        algorithm: "SHA-256",
        signature_status: "UNSIGNED_HASH_ONLY"
      }),

      decisionEngine: () => {
        calls.decision++;
        return decisionEngine({});
      },

      externalAnchor: async () => {
        calls.external++;
        return {};
      },

      selfCorrect: async () => {
        calls.correction++;
        return {};
      }
    });

    await assert.rejects(
      systemSpine("test", modules),
      /INVALID_ENVELOPE_PAYLOAD/
    );

    assert.deepEqual(calls, {
      decision: 0,
      external: 0,
      correction: 0
    });
  }
});
