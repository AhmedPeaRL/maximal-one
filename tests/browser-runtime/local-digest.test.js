import test from "node:test";
import assert from "node:assert/strict";
import { webcrypto } from "node:crypto";

if (!globalThis.crypto) {
  Object.defineProperty(globalThis, "crypto", {
    value: webcrypto,
    configurable: true
  });
}

import { sha256LocalDigest } from "../../core/local_digest.js";
import { buildWitnessEnvelope } from "../../core/witness_integrity.js";
import { bindIrreducibleReality } from "../../core/irreducible_anchor.js";
import { externalWitnessAnchor } from "../../core/external_witness_anchor.js";
import { externalTruthAnchor } from "../../core/external_truth_anchor.js";

test("SHA-256 known-answer test", async () => {
  const digest = await sha256LocalDigest("abc");

  assert.equal(
    digest,
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
  );
});

test("digest rejects non-string input", async () => {
  await assert.rejects(
    () => sha256LocalDigest({ value: 1 }),
    TypeError
  );
});

test("witness envelope uses asynchronous local digest", async () => {
  const pending = buildWitnessEnvelope({
    sample: "test"
  });

  assert.equal(typeof pending.then, "function");

  const envelope = await pending;

  assert.equal(envelope.digest_algorithm, "SHA-256");
  assert.equal(envelope.digest_scope, "LOCAL_PAYLOAD_ONLY");
  assert.equal(envelope.external_attestation, false);
  assert.equal(envelope.digital_signature, false);

  assert.equal(
    envelope.hash,
    await sha256LocalDigest(JSON.stringify(envelope.payload))
  );
});

test("local anchor does not require an external network", async () => {
  const originalFetch = globalThis.fetch;

  globalThis.fetch = async () => {
    throw new Error("NETWORK_ACCESS_FORBIDDEN_IN_TEST");
  };

  try {
    const result = await bindIrreducibleReality();

    assert.equal(
      result.classification,
      "LOCAL_ENVIRONMENT_SNAPSHOT"
    );

    assert.equal(result.external_attestation, false);
    assert.equal(result.external_entropy, false);
    assert.equal(typeof result.local_digest, "string");
    assert.equal(result.local_digest.length, 64);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("witness anchor is local-only", async () => {
  const originalFetch = globalThis.fetch;

  globalThis.fetch = async () => {
    throw new Error("NETWORK_ACCESS_FORBIDDEN_IN_TEST");
  };

  try {
    const result = await externalWitnessAnchor({
      sample: "local"
    });

    assert.equal(result.classification, "LOCAL_DIGEST_ONLY");
    assert.equal(result.external_attestation, false);
    assert.equal(result.external_time, null);
    assert.equal(result.local_digest.length, 64);
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("truth anchor is a local digest, not external attestation", async () => {
  const originalFetch = globalThis.fetch;

  globalThis.fetch = async () => {
    throw new Error("NETWORK_ACCESS_FORBIDDEN_IN_TEST");
  };

  try {
    const result = await externalTruthAnchor({
      sample: "local"
    });

    assert.equal(result.classification, "LOCAL_DIGEST_ONLY");
    assert.equal(result.external_attestation, false);
    assert.ok(result.anchor.startsWith("LOCAL-DIGEST-"));
    assert.equal(result.local_digest.length, 64);
  } finally {
    globalThis.fetch = originalFetch;
  }
});
