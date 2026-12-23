export function applyCausalFeedback() {
  const stateEl = document.getElementById("state");

  document.body.style.background = "#0b0b0b";

  if (stateEl) {
    stateEl.innerText = "under verification";
  }

  return {
    applied: false,
    status: "NEUTRAL_DISPLAY_ONLY",
    scientific_verdict: false
  };
}
