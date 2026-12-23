export function decisionEngine() {
  return {
    action: "HOLD",
    decision_authorized: false,
    epistemic_policy: {
      execution_disabled: true,
      market_recommendation_authorized: false,
      scientific_claim_promotion_authorized: false,
      external_dispatch_authorized: false
    },
    status: "NOT_A_SCIENTIFIC_VERDICT"
  };
}
