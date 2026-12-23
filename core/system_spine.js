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
  const policy = decision?.epistemic_policy;

  if (
    !decision ||
    typeof decision !== "object" ||
    Array.isArray(decision) ||
    decision.action !== "HOLD" ||
    decision.decision_authorized !== false ||
    !policy ||
    policy.execution_disabled !== true ||
    policy.market_recommendation_authorized !== false
  ) {
    throw new TypeError("UNSAFE_OR_INVALID_DECISION");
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

  const missing = REQUIRED_MODULES.filter(
    name => typeof modules[name] !== "function"
  );

  if (missing.length) {
    throw new TypeError("MISSING_MODULES: " + missing.join(","));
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

  if (!field || typeof field !== "object" || Array.isArray(field)) {
    throw new TypeError("INVALID_FIELD_RESULT");
  }

  const envelope = await buildEnvelope({
    ...field,
    reality_anchor: reality
  });

  if (
    !envelope ||
    typeof envelope !== "object" ||
    Array.isArray(envelope) ||
    !envelope.payload ||
    typeof envelope.payload !== "object"
  ) {
    throw new TypeError("INVALID_ENVELOPE_RESULT");
  }

  const decision = requireFailClosedDecision(
    decisionEngine({
      alpha: envelope.payload.alpha,
      sigma: envelope.payload.sigma,
      confidence: envelope.payload.confidence,
      drift: envelope.payload.drift
    })
  );

  const external = await externalAnchor(envelope);
  const correction = await selfCorrect(envelope.payload);

  const result = {
    reality,
    field,
    envelope,
    decision,
    external,
    correction,
    timestamp: Date.now()
  };

  result.truth = anchorTruth(result, JSON.stringify(result));
  result.external_truth = await externalTruthAnchor(result);

  return result;
}

export function validateMarketSignal() {
  return {
    ok: false,
    status: "VALIDATION_ONLY_DISABLED",
    execution_authorized: false
  };
}
