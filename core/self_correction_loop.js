const REQUIRED_FIELDS = [
  "confidence",
  "drift"
];

export async function selfCorrectionLoop(signal) {

  if (
    !signal ||
    typeof signal !== "object" ||
    Array.isArray(signal)
  ) {
    return {
      action: "HOLD",
      status: "INSUFFICIENT_INPUT",
      missing_fields: ["signal"],
      execution_disabled: true
    };
  }

  const missing_fields = REQUIRED_FIELDS.filter(
    key => !Number.isFinite(signal[key])
  );

  if (missing_fields.length > 0) {
    return {
      action: "HOLD",
      status: "INSUFFICIENT_INPUT",
      missing_fields,
      confidence: Number.isFinite(signal.confidence)
        ? signal.confidence
        : null,
      drift: Number.isFinite(signal.drift)
        ? signal.drift
        : null,
      execution_disabled: true
    };
  }

  const { confidence, drift } = signal;

  let action = "hold";

  if (confidence < 0.5) {
    action = "re-evaluate";
  } else if (drift > 0.3) {
    action = "realign";
  } else if (confidence > 0.8 && drift < 0.1) {
    action = "reinforce";
  }

  return {
    action,
    status: "EVALUATED_NON_EXECUTING",
    confidence,
    drift,
    timestamp: Date.now(),
    execution_disabled: true
  };
}
