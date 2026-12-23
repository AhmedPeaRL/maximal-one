export async function externalWitnessAnchor(payload) {
  const subtle = globalThis.crypto?.subtle;

  if (!subtle) {
    throw new Error("Web Crypto unavailable");
  }

  const bytes = new TextEncoder().encode(JSON.stringify(payload));
  const digest = await subtle.digest("SHA-256", bytes);

  const hash = Array.from(
    new Uint8Array(digest),
    byte => byte.toString(16).padStart(2, "0")
  ).join("");

  return {
    hash,
    timestamp: new Date().toISOString(),
    source: "LOCAL_BROWSER_ONLY",
    external_anchor: false,
    signature_status: "UNSIGNED_HASH_ONLY"
  };
}
