import test from "node:test";
import assert from "node:assert/strict";

import { collectiveProcess } from "../../core/collective_brain.js";
import { delegatePresenceSignal } from "../../core-scientific/kernel/presence.js";

test("orphaned kernel contracts fail closed without timers or network", async () => {
  const originalFetch = globalThis.fetch;
  const originalSetInterval = globalThis.setInterval;
  let fetchCalls = 0;
  let timerCalls = 0;

  globalThis.fetch = async () => {
    fetchCalls += 1;
    throw new Error("NETWORK_FORBIDDEN");
  };
  globalThis.setInterval = () => {
    timerCalls += 1;
    return 1;
  };

  try {
    const collective = await collectiveProcess({ sample: "synthetic-test-only" });
    assert.equal(collective.event, null);
    assert.equal(collective.raw.status, "DISABLED_NO_VALIDATED_WITNESS_MODEL");
    assert.equal(collective.raw.execution_performed, false);
    assert.equal(collective.raw.scientific_verdict, "NOT_AVAILABLE");

    const presence = await delegatePresenceSignal("synthetic-test-only", "test");
    assert.equal(presence.status, "DISABLED_NO_VALIDATED_PRESENCE_GATE");
    assert.equal(presence.accepted, false);
    assert.equal(presence.emitted, false);
    assert.equal(presence.scientific_verdict, "NOT_AVAILABLE");

    assert.equal(fetchCalls, 0);
    assert.equal(timerCalls, 0);
  } finally {
    globalThis.fetch = originalFetch;
    globalThis.setInterval = originalSetInterval;
  }
});
