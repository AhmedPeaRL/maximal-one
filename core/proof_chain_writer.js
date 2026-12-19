/**
 * Public proof-chain mutation is disabled.
 *
 * This browser-facing module performs no network request,
 * no file write, and no proof-chain mutation.
 *
 * Repository artifacts must be produced by a separately
 * reviewed and authorized validation process.
 */

export async function appendProof(_entry) {
  return {
    status: "DISABLED",
    reason: "PUBLIC_PROOF_CHAIN_MUTATION_DISABLED",
    network_requests_sent: 0,
    mutations_performed: 0
  };
}
