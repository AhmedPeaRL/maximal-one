export async function externalTruthAnchor(result) {
  const subtle = globalThis.crypto?.subtle;

  if (!subtle) {
    throw new Error("Web Crypto unavailable");
  }

  const bytes = new TextEncoder().encode(JSON.stringify(result));
  const digest = await subtle.digest("SHA-256", bytes);

  const hash = Array.from(
    new Uint8Array(digest),
    byte => byte.toString(16).padStart(2, "0")
  ).join("");

  return {
    hash,
    timestamp: new Date().toISOString(),
    anchor: `LOCAL-${hash.slice(0, 16)}`,
    provenance: "LOCAL_HASH_ONLY",
    external_verification: false,
    signature_status: "UNSIGNED_HASH_ONLY"
  };
}
