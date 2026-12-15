import test from "node:test";
import assert from "node:assert/strict";

import handler from "../api/public_verify.js";

test("public verification fails closed without fetching or claiming independence", async () => {
  const originalFetch = globalThis.fetch;
  let fetchCalls = 0;

  globalThis.fetch = async () => {
    fetchCalls += 1;
    throw new Error("Unexpected external fetch");
  };

  const response = {
    headers: {},
    statusCode: null,
    body: null,

    setHeader(name, value) {
      this.headers[name] = value;
    },

    status(code) {
      this.statusCode = code;
      return this;
    },

    json(body) {
      this.body = body;
      return this;
    }
  };

  try {
    await handler({ method: "GET" }, response);
  } finally {
    globalThis.fetch = originalFetch;
  }

  assert.equal(response.statusCode, 410);
  assert.equal(response.headers["Cache-Control"], "no-store");

  assert.deepEqual(response.body, {
    ok: false,
    retired: true,
    independent: false,
    verification_status: "NOT_AVAILABLE",
    reason:
      "No source-bound verification artifact is published. Independent verification is not established."
  });

  assert.equal(fetchCalls, 0);
});
