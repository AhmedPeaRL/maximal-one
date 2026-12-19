export async function externalWitnessAnchor(payload) {
  const subtle = globalThis.crypto?.subtle;

  if (!subtle) {
    throw new Error(
      "Web Crypto unavailable; local witness hash was not created"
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
    hash,
    timestamp: new Date().toISOString(),
    source: "local_web_crypto",
    external_verification: false,
    status: "LOCAL_HASH_ONLY_NOT_EXTERNAL_ANCHOR"
  };
}
