import test from "node:test";
import assert from "node:assert/strict";

test("retired measurement engine has no import-time side effects", async () => {
  const originalFetch = globalThis.fetch;
  const originalSetInterval = globalThis.setInterval;
  const originalSetTimeout = globalThis.setTimeout;
  const hadWindow = Object.prototype.hasOwnProperty.call(globalThis, "window");
  const originalWindow = globalThis.window;

  let fetchCalls = 0;
  let intervalCalls = 0;
  let timeoutCalls = 0;
  let sampleCalls = 0;

  globalThis.fetch = async () => {
    fetchCalls += 1;
    throw new Error("NETWORK_FORBIDDEN");
  };
  globalThis.setInterval = () => {
    intervalCalls += 1;
    return 1;
  };
  globalThis.setTimeout = () => {
    timeoutCalls += 1;
    return 1;
  };
  globalThis.window = {
    TimeProbe: {
      sample() {
        sampleCalls += 1;
        return 0;
      }
    }
  };

  try {
    const module = await import(
      `../../infrastructure/measurement_engine.js?disabled-test=${Date.now()}`
    );

    assert.deepEqual(Object.keys(module), []);
    assert.equal(fetchCalls, 0);
    assert.equal(intervalCalls, 0);
    assert.equal(timeoutCalls, 0);
    assert.equal(sampleCalls, 0);
  } finally {
    globalThis.fetch = originalFetch;
    globalThis.setInterval = originalSetInterval;
    globalThis.setTimeout = originalSetTimeout;
    if (hadWindow) globalThis.window = originalWindow;
    else delete globalThis.window;
  }
});
