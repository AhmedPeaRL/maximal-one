import { anchorTruth } from './truth_anchor.js';
import { externalTruthAnchor } from './external_truth_anchor.js';

export async function systemSpine(input, modules) {
  const {
    bindReality,
    unifiedField,
    buildEnvelope,
    decisionEngine,
    externalAnchor,
    selfCorrect
  } = modules;

  // 1. Reality anchor
  const reality = await bindReality();

  // 2. Field computation
  const field = await unifiedField({
    input,
    reality_anchor: reality
  });

  // 3. Envelope integrity
  const envelope = await buildEnvelope({
    ...field,
    reality_anchor: reality
  });

  // 4. Decision
  const decision = decisionEngine({
    alpha: envelope.alpha,
    sigma: envelope.sigma,
    confidence: envelope.confidence,
    drift: envelope.drift
  });

  // 5. External anchoring
  const external = await externalAnchor(envelope);

  // 6. Self correction
  const correction = await selfCorrect(envelope);

  // 7. Truth anchoring
  const result = {
    reality,
    field,
    envelope,
    decision,
    external,
    correction,
    timestamp: Date.now()
  };

  const truth = anchorTruth(result, JSON.stringify(result));
  result.truth = truth;

  const externalTruth = await externalTruthAnchor(result);
  result.external_truth = externalTruth;

  return result;
}

export function validateMarketSignal(signal) {
  if (!signal || signal.confidence < 0.75) {
    return { ok: false, reason: "low confidence" };
  }

  if (Math.abs(signal.drift) > 0.5) {
    return { ok: false, reason: "high drift" };
  }

  return { ok: true };
}
