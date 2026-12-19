import { sha256LocalDigest } from "./local_digest.js";

/**
 * Compatibility-preserving export.
 *
 * No external service is contacted.
 * The result is explicitly a local payload digest.
 */

export async function externalWitnessAnchor(payload) {
  const serialized = JSON.stringify(payload);
  const localDigest = await sha256LocalDigest(serialized);

  return {
    hash: localDigest,
    local_digest: localDigest,

    digest_algorithm: "SHA-256",
    digest_scope: "LOCAL_PAYLOAD_ONLY",

    source: "local_web_crypto",
    classification: "LOCAL_DIGEST_ONLY",

    external_time: null,
    external_attestation: false,
    digital_signature: false
  };
}
