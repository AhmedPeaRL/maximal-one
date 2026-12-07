const REQUIRED_FIELDS = [
  "alpha",
  "sigma",
  "confidence",
  "drift"
];

export function decisionEngine({
  alpha,
  sigma,
  confidence,
  drift
} = {}) {

  const values = {
    alpha,
    sigma,
    confidence,
    drift
  };

  const missing_fields = REQUIRED_FIELDS.filter(
    key => !Number.isFinite(values[key])
  );

  return {
    action: "HOLD",

    status: missing_fields.length
      ? "INSUFFICIENT_INPUT"
      : "ENGINE_DISABLED",

    input_status: missing_fields.length
      ? "INCOMPLETE"
      : "PRESENT",

    missing_fields,

    confidence: Number.isFinite(confidence)
      ? confidence
      : null,

    risk: {
      max_position: 0,
      stop_loss: null,
      take_profit: null
    },

    decision_authorized: false,

    epistemic_policy: {
      scientific_outputs_are_not_trading_authorization: true,
      execution_disabled: true,
      market_recommendation_authorized: false
    }
  };
}
