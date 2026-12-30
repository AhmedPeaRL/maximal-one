export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");

  return res.status(410).json({
    ok: false,
    retired: true,
    independent: false,
    verification_status: "NOT_AVAILABLE",
    reason:
      "No source-bound verification artifact is published. Independent verification is not established."
  });
}
