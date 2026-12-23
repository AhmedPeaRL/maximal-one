export default function handler(_req, res) {
  res.setHeader("Cache-Control", "no-store");
  return res.status(410).json({
    ok: false,
    retired: true,
    error: "proof_chain_mutation_disabled",
    reason: "Public proof-chain mutation is disabled. Scientific artifacts are produced only by the controlled validation pipeline."
  });
}
