export const COMMIT_WITNESS_STATUS = "DISABLED_NO_NETWORK";

export async function commitWitness(_entry) {
  // Preserve the historical boolean contract. No POST or external write occurs.
  return false;
}
