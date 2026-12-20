import test from "node:test";
import assert from "node:assert/strict";

import challenge from "../api/challenge.js";
import dispatch from "../api/dispatch.js";
import liveState from "../api/live-state.js";
import publicVerify from "../api/public_verify.js";
import publicWitness from "../api/public_witness_endpoint.js";
import realitySync from "../api/reality-sync.js";
import reproduce, { onRequest as reproduceOnRequest } from "../api/reproduce.js";
import verifyTruth, { onRequestGet as verifyTruthOnRequest } from "../api/verify-truth.js";
import thndrDispatch from "../api/thndr-dispatch.js";
import updateProofChain from "../api/update-proof-chain.js";
import { handler as netlifyAttack } from "../netlify/functions/attack.js";
import { handler as netlifyWitness } from "../netlify/functions/witness.js";
import { commitWitness } from "../api/commit_witness.js";

function responseFixture() {
  return {
    headers: {},
    statusCode: null,
    body: null,
    setHeader(name, value) { this.headers[name] = value; return this; },
    status(code) { this.statusCode = code; return this; },
    json(body) { this.body = body; return this; }
  };
}

async function withFetchBlocked(fn) {
  const original = globalThis.fetch;
  let calls = 0;
  globalThis.fetch = async () => {
    calls += 1;
    throw new Error("Unexpected network fetch in fail-closed handler test");
  };
  try {
    const value = await fn();
    assert.equal(calls, 0, "handler must not call fetch");
    return value;
  } finally {
    globalThis.fetch = original;
  }
}

const retiredHandlers = [
  ["api/challenge.js", challenge],
  ["api/dispatch.js", dispatch],
  ["api/live-state.js", liveState],
  ["api/public_verify.js", publicVerify],
  ["api/public_witness_endpoint.js", publicWitness],
  ["api/reality-sync.js", realitySync],
  ["api/reproduce.js default adapter", reproduce],
  ["api/verify-truth.js default adapter", verifyTruth]
];

for (const [name, handler] of retiredHandlers) {
  test(`${name} returns a non-cacheable retired response without network access`, async () => {
    await withFetchBlocked(async () => {
      const res = responseFixture();
      await handler({ method: "GET", headers: {} }, res);
      assert.equal(res.statusCode, 410);
      assert.equal(res.headers["Cache-Control"], "no-store");
      assert.equal(res.body?.ok, false);
      assert.equal(res.body?.retired, true);
    });
  });
}

test("api/reproduce.js framework adapter returns HTTP 410", async () => {
  await withFetchBlocked(async () => {
    const response = await reproduceOnRequest({ method: "GET" });
    assert.equal(response.status, 410);
    assert.match(response.headers.get("cache-control"), /no-store/i);
    const body = await response.json();
    assert.equal(body.retired, true);
    assert.equal(body.ok, false);
  });
});

test("api/verify-truth.js framework adapter returns HTTP 410", async () => {
  await withFetchBlocked(async () => {
    const response = await verifyTruthOnRequest({ method: "GET" });
    assert.equal(response.status, 410);
    assert.match(response.headers.get("cache-control"), /no-store/i);
    const body = await response.json();
    assert.equal(body.retired, true);
    assert.equal(body.independent, false);
  });
});

for (const [name, handler] of [
  ["api/thndr-dispatch.js", thndrDispatch],
  ["api/update-proof-chain.js", updateProofChain]
]) {
  test(`${name} rejects non-POST methods`, async () => {
    const res = responseFixture();
    await handler({ method: "GET", headers: {} }, res);
    assert.equal(res.statusCode, 405);
    assert.equal(res.body?.error, "method_not_allowed");
  });

  test(`${name} rejects an unapproved origin without network access`, async () => {
    await withFetchBlocked(async () => {
      const res = responseFixture();
      await handler({ method: "POST", headers: { origin: "https://attacker.invalid" }, body: { action: "mutate" } }, res);
      assert.equal(res.statusCode, 403);
      assert.equal(res.body?.error, "forbidden_origin");
    });
  });

  test(`${name} remains disabled even for the allowed browser origin`, async () => {
    await withFetchBlocked(async () => {
      const res = responseFixture();
      await handler({ method: "POST", headers: { origin: "https://ahmedpearl.github.io" }, body: { action: "mutate" } }, res);
      assert.equal(res.statusCode, 410);
      assert.equal(res.body?.ok, false);
      assert.match(res.body?.error ?? "", /disabled/);
    });
  });
}

for (const [name, handler] of [
  ["netlify/functions/attack.js", netlifyAttack],
  ["netlify/functions/witness.js", netlifyWitness]
]) {
  test(`${name} returns a retired Netlify response without network access`, async () => {
    await withFetchBlocked(async () => {
      const result = await handler({ httpMethod: "POST", body: "{}", headers: {} });
      assert.equal(result.statusCode, 410);
      assert.match(result.headers["Cache-Control"], /no-store/i);
      const body = JSON.parse(result.body);
      assert.equal(body.ok, false);
      assert.equal(body.retired, true);
    });
  });
}

test("commitWitness helper is disabled and performs no network request", async () => {
  await withFetchBlocked(async () => {
    assert.equal(await commitWitness({ arbitrary: "payload" }), false);
  });
});
