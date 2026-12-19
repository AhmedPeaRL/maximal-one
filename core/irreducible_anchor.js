import { sha256LocalDigest } from "./local_digest.js";

/**
 * Compatibility-preserving function name.
 *
 * This implementation records local environment metadata only.
 * It does not establish irreducibility, external entropy,
 * external truth, or uncontrollable physical signals.
 */

export async function bindIrreducibleReality() {
  const timestamp = Date.now();

  const anchors = [
    {
      type: "local_wall_clock",
      value: timestamp
    },
    {
      type: "browser_user_agent",
      value: globalThis.navigator?.userAgent ?? null
    },
    {
      type: "browser_viewport",
      value: {
        width: globalThis.innerWidth ?? null,
        height: globalThis.innerHeight ?? null
      }
    }
  ];

  const serialized = JSON.stringify(anchors);
  const localDigest = await sha256LocalDigest(serialized);

  return {
    anchors,

    hash: localDigest,
    local_digest: localDigest,

    hash_type: "LOCAL_SHA256_DIGEST",
    classification: "LOCAL_ENVIRONMENT_SNAPSHOT",
    external_attestation: false,
    external_entropy: false,

    timestamp
  };
}
