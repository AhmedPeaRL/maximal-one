export const DISABLED_CONTROL_IDS = Object.freeze([
  "reproduce",
  "collision",
  "public-reproduce",
  "challenge-submit",
  "verify-public",
  "attack"
]);

const REASONS = {
  reproduce: "External reproduction endpoint is retired",
  collision: "No supported collision API route exists",
  "public-reproduce": "No supported public reproduction API route exists",
  "challenge-submit": "Challenge endpoint is retired",
  "verify-public": "Public API availability is not verified",
  attack: "No supported external-attack API route exists"
};

export function applyUiSafetyGuard(doc = globalThis.document) {
  if (!doc || typeof doc.getElementById !== "function") {
    return [];
  }

  const applied = [];

  for (const id of DISABLED_CONTROL_IDS) {
    const control = doc.getElementById(id);

    if (!control) continue;

    control.disabled = true;
    control.title = REASONS[id];
    control.setAttribute?.("aria-disabled", "true");

    applied.push(id);
  }

  return applied;
}
