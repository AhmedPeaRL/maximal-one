export async function buildWitnessEnvelope(input) {
  const payload = {
    input,
    timestamp: new Date().toISOString()
  };

  const subtle = globalThis.crypto?.subtle;

  if (!subtle) {
    throw new Error(
      "Web Crypto unavailable; witness envelope was not hashed"
    );
  }

  const bytes = new TextEncoder().encode(
    JSON.stringify(payload)
  );

  const digest = await subtle.digest("SHA-256", bytes);

  const hash = Array.from(
    new Uint8Array(digest),
    byte => byte.toString(16).padStart(2, "0")
  ).join("");

  return {
    payload,
    hash,
    algorithm: "SHA-256",
    signature_status: "UNSIGNED_HASH_ONLY"
  };
}
