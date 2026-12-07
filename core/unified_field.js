import { resolveState } from "./state_resolver.js";
import { bindSystemLayers } from "./system_binding.js";

export async function unifiedField(context) {
  const normalized =
    typeof context === "string"
      ? { input: context }
      : context && typeof context === "object"
        ? context
        : {};

  const input =
    typeof normalized.input === "string"
      ? normalized.input
      : "";

  const realityAnchor =
    normalized.reality_anchor ?? null;

  const state = await resolveState();

  const base = {
    input,
    reality_anchor: realityAnchor,
    layer: state.layer || "unknown",
    field: state.field || "unstable"
  };

  const signature = await generateSignature(base);

  const field = {
    ...base,
    timestamp: Date.now(),
    signature
  };

  const bound = bindSystemLayers(
    input,
    field.layer,
    input.length
  );

  field.event = synthesizeEvent(field, bound);

  return {
    ...field,

    // No scientific estimator is connected here.
    alpha: null,
    sigma: null,
    confidence: null,
    drift: null,

    measurement_status:
      "NOT_COMPUTED_NO_SCIENTIFIC_ESTIMATOR"
  };
}

async function generateSignature(payload) {
  const subtle = globalThis.crypto?.subtle;

  if (!subtle) {
    throw new Error(
      "Web Crypto unavailable; local signature was not created"
    );
  }

  const bytes = new TextEncoder().encode(
    JSON.stringify(payload)
  );

  const digest = await subtle.digest(
    "SHA-256",
    bytes
  );

  return Array.from(
    new Uint8Array(digest),
    byte => byte.toString(16).padStart(2, "0")
  ).join("");
}

function synthesizeEvent(field, bound) {
  const base = field.signature.slice(0, 8);

  return {
    state: field.field,
    score: parseInt(base, 16) % 1000,
    signature: field.signature,
    event: JSON.stringify(bound, null, 2)
  };
}
