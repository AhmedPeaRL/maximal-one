export async function appendProof() {
  return {
    ok: false,
    disabled: true,
    reason:
      "Persistent proof-chain mutation is disabled; no API request was made",
    entry_recorded: false
  };
}
