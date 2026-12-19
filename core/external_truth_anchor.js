import { sha256LocalDigest } from "./local_digest.js";

/**
 * Compatibility-preserving export.
 *
 * This function computes a local digest.
 * It does not establish external truth or external attestation.
 */

export async function externalTruthAnchor(result) {
  const serialized = JSON.stringify(result);
  const localDigest = await sha256LocalDigest(serialized);

  const timestamp = new Date().toISOString();

  return {
    hash: localDigest,
    local_digest: localDigest,

    digest_algorithm: "SHA-256",
    digest_scope: "LOCAL_PAYLOAD_ONLY",

    // Compatibility field; the prefix makes its local nature explicit.
    anchor: `LOCAL-DIGEST-${localDigest.slice(0, 16)}`,

    timestamp,

    classification: "LOCAL_DIGEST_ONLY",
    external_attestation: false,
    digital_signature: false
  };
}
