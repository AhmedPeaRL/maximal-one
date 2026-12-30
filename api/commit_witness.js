export const COMMIT_WITNESS_STATUS =
  "DISABLED_NO_NETWORK";

export async function commitWitness() {
  // Preserve the historical boolean contract.
  // No POST, credential, or external write is performed.
  return false;
}
