export async function appendProof() {
  return {
    ok: false,
    disabled: true,
    reason: "Persistent proof-chain mutation is disabled",
    entry_recorded: false,
    request_sent: false
  };
}
