import { anchorTruth } from "./truth_anchor.js";
import { externalTruthAnchor } from "./external_truth_anchor.js";

const REQUIRED_MODULES = [
  "bindReality",
  "unifiedField",
  "buildEnvelope",
  "decisionEngine",
  "externalAnchor",
  "selfCorrect"
];

function requireFailClosedDecision(decision) {
  if (
    !decision ||
    typeof decision !== "object" ||
    Array.isArray(decision)
  ) {
    throw new TypeError("INVALID_DECISION_RESULT");
  }

  const policy = decision.epistemic_policy;

  if (
    decision.action !== "HOLD" ||
    decision.decision_authorized !== false ||
    !policy ||
    typeof policy !== "object" ||
    Array.isArray(policy) ||
    policy.execution_disabled !== true ||
    policy.market_recommendation_authorized !== false
  ) {
    throw new TypeError("UNSAFE_DECISION_RESULT");
  }

  return decision;
}

export async function systemSpine(input, modules) {
  if (typeof input !== "string") {
    throw new TypeError("INVALID_SYSTEM_INPUT");
  }

  if (!modules || typeof modules !== "object") {
    throw new TypeError("INVALID_MODULE_CONTRACT");
  }

  const missing_modules = REQUIRED_MODULES.filter(
    name => typeof modules[name] !== "function"
  );

  if (missing_modules.length > 0) {
    throw new TypeError(
      "MISSING_REQUIRED_MODULES: " +
      missing_modules.join(",")
    );
  }

  const {
    bindReality,
    unifiedField,
    buildEnvelope,
    decisionEngine,
    externalAnchor,
    selfCorrect
  } = modules;

  const reality = await bindReality();

  const field = await unifiedField({
    input,
    reality_anchor: reality
  });

  if (
    !field ||
    typeof field !== "object" ||
    Array.isArray(field)
  ) {
    throw new TypeError("INVALID_FIELD_RESULT");
  }

  const envelope = await buildEnvelope({
    ...field,
    reality_anchor: reality
  });

  if (
    !envelope ||
    typeof envelope !== "object" ||
    Array.isArray(envelope)
  ) {
    throw new TypeError("INVALID_ENVELOPE_RESULT");
  }

  // The witness envelope wraps the field object under payload.input.
  const envelopePayload = envelope.payload;

  if (
    !envelopePayload ||
    typeof envelopePayload !== "object" ||
    Array.isArray(envelopePayload)
  ) {
    throw new TypeError("INVALID_ENVELOPE_PAYLOAD");
  }

  const fieldPayload = envelopePayload.input;

  if (
    !fieldPayload ||
    typeof fieldPayload !== "object" ||
    Array.isArray(fieldPayload)
  ) {
    throw new TypeError("INVALID_ENVELOPE_INPUT");
  }

  // Decisions consume the validated field object inside the envelope.
  const decision = requireFailClosedDecision(
    decisionEngine({
      alpha: fieldPayload.alpha,
      sigma: fieldPayload.sigma,
      confidence: fieldPayload.confidence,
      drift: fieldPayload.drift
    })
  );

  // Preserve the full envelope for local hash-only anchoring.
  const external = await externalAnchor(envelope);

  // Correction consumes the same validated field object.
  const correction = await selfCorrect(fieldPayload);

  const result = {
    reality,
    field,
    envelope,
    decision,
    external,
    correction,
    timestamp: Date.now()
  };

  result.truth = anchorTruth(
    result,
    JSON.stringify(result)
  );

  result.external_truth = await externalTruthAnchor(result);

  return result;
}

export function validateMarketSignal(signal) {
  const required = ["confidence", "drift"];

  const missing_fields = required.filter(
    key => !Number.isFinite(signal?.[key])
  );

  if (missing_fields.length > 0) {
    return {
      ok: false,
      status: "INSUFFICIENT_INPUT",
      missing_fields,
      execution_authorized: false
    };
  }

  if (signal.confidence < 0.75) {
    return {
      ok: false,
      reason: "low confidence",
      execution_authorized: false
    };
  }

  if (Math.abs(signal.drift) > 0.5) {
    return {
      ok: false,
      reason: "high drift",
      execution_authorized: false
    };
  }

  return {
    ok: true,
    status: "VALIDATION_ONLY",
    execution_authorized: false
  };
}
