export default function handler(_req, res) {
  res.setHeader("Cache-Control", "no-store");
  return res.status(410).json({
    ok: false,
    retired: true,
    error: "market_execution_disabled",
    reason: "maximal-one scientific outputs do not authorize financial execution."
  });
}
