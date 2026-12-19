export default function handler(_req, res) {
  res.setHeader("Cache-Control", "no-store");

  return res.status(410).json({
    ok: false,
    retired: true,
    route_status: "NOT_AVAILABLE",
    authorization_status: "NOT_ESTABLISHED",
    reason:
      "This API route is retired. No state is exposed."
  });
}
