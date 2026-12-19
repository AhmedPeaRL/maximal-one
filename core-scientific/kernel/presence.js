// Fail-closed compatibility surface. No browser listeners, speech output, or inferred presence.
export async function delegatePresenceSignal(_signal, _source) {
  return {
    status: "DISABLED_NO_VALIDATED_PRESENCE_GATE",
    accepted: false,
    emitted: false,
    scientific_verdict: "NOT_AVAILABLE"
  };
}
