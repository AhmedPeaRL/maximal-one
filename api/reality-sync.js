export default async function handler(_req, res) {
  res.setHeader("Cache-Control", "no-store");

  return res.status(410).json({
    ok: false,
    retired: true,
    route_status: "NOT_AVAILABLE",
    external_fetch_performed: false,
    authorization_status: "NOT_ESTABLISHED",
    reason:
      "This synchronization route is retired. No external fetch is performed."
  });
}
