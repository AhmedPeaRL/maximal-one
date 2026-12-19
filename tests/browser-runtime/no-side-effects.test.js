import test from "node:test";
import assert from "node:assert/strict";

import { appendProof } from "../../core/proof_chain_writer.js";
import { liveStream } from "../../core/live_stream.js";
import { resolveState } from "../../core/state_resolver.js";
import { sendWitnessToSystem } from "../../core/live_causal_bridge.js";

test("proof writer performs no network mutation", async () => {
  const originalFetch = globalThis.fetch;
  let requests = 0;

  globalThis.fetch = async () => {
    requests += 1;
    throw new Error("NETWORK_ACCESS_FORBIDDEN_IN_TEST");
  };

  try {
    const result = await appendProof({ sample: "test" });

    assert.equal(result.status, "DISABLED");
    assert.equal(result.network_requests_sent, 0);
    assert.equal(result.mutations_performed, 0);
    assert.equal(requests, 0);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("live stream performs no polling or callback", async () => {
  const originalFetch = globalThis.fetch;
  const originalRAF = globalThis.requestAnimationFrame;

  let requests = 0;
  let frames = 0;
  let callbacks = 0;

  globalThis.fetch = async () => {
    requests += 1;
    throw new Error("NETWORK_ACCESS_FORBIDDEN_IN_TEST");
  };

  globalThis.requestAnimationFrame = () => {
    frames += 1;
  };

  try {
    const result = await liveStream(() => {
      callbacks += 1;
    });

    assert.equal(result.status, "DISABLED");
    assert.equal(requests, 0);
    assert.equal(frames, 0);
    assert.equal(callbacks, 0);
  } finally {
    globalThis.fetch = originalFetch;

    if (originalRAF === undefined) {
      delete globalThis.requestAnimationFrame;
    } else {
      globalThis.requestAnimationFrame = originalRAF;
    }
  }
});

test("state resolver uses local fallback only", async () => {
  const originalFetch = globalThis.fetch;
  let requests = 0;

  globalThis.fetch = async () => {
    requests += 1;
    throw new Error("NETWORK_ACCESS_FORBIDDEN_IN_TEST");
  };

  try {
    const result = await resolveState();

    assert.equal(result.field, "under_verification");
    assert.equal(result.layer, "local_only");
    assert.equal(result.event, null);
    assert.equal(result.endpoint_access, "NOT_ATTEMPTED");
    assert.equal(result.scientific_verdict, "NOT_AVAILABLE");
    assert.equal(requests, 0);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("causal bridge performs no GitHub dispatch", async () => {
  const originalFetch = globalThis.fetch;
  let requests = 0;

  globalThis.fetch = async () => {
    requests += 1;
    throw new Error("NETWORK_ACCESS_FORBIDDEN_IN_TEST");
  };

  try {
    const result = await sendWitnessToSystem({
      sample: "test"
    });

    assert.equal(result.status, "DISABLED");
    assert.equal(result.network_requests_sent, 0);
    assert.equal(result.credentials_used, false);
    assert.equal(requests, 0);
  } finally {
    globalThis.fetch = originalFetch;
  }
});
