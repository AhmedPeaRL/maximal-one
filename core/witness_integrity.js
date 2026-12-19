import { sha256LocalDigest } from "./local_digest.js";

/**
 * Builds an asynchronous witness envelope.
 *
 * The digest is local and reproducible only for the exact
 * serialized payload. It is not a signature or attestation.
 */

export async function buildWitnessEnvelope(input) {
  const payload = {
    input,
    timestamp: new Date().toISOString()
  };

  const serialized = JSON.stringify(payload);
  const localDigest = await sha256LocalDigest(serialized);

  return {
    payload,

    // Retained for compatibility with existing consumers.
    hash: localDigest,

    local_digest: localDigest,
    digest_algorithm: "SHA-256",
    digest_scope: "LOCAL_PAYLOAD_ONLY",
    external_attestation: false,
    digital_signature: false
  };
}
