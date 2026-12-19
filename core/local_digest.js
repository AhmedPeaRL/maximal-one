/**
 * Local SHA-256 digest helper.
 *
 * This is a local integrity digest only.
 * It is NOT a digital signature, external attestation,
 * proof of origin, or proof of scientific validity.
 */

export async function sha256LocalDigest(text) {
  if (typeof text !== "string") {
    throw new TypeError("sha256LocalDigest expects a string");
  }

  const cryptoProvider = globalThis.crypto;

  if (
    !cryptoProvider ||
    !cryptoProvider.subtle ||
    typeof cryptoProvider.subtle.digest !== "function"
  ) {
    throw new Error("WEB_CRYPTO_UNAVAILABLE");
  }

  if (typeof TextEncoder !== "function") {
    throw new Error("TEXT_ENCODER_UNAVAILABLE");
  }

  const bytes = new TextEncoder().encode(text);

  const digestBuffer = await cryptoProvider.subtle.digest(
    "SHA-256",
    bytes
  );

  return Array.from(new Uint8Array(digestBuffer))
    .map(byte => byte.toString(16).padStart(2, "0"))
    .join("");
}
