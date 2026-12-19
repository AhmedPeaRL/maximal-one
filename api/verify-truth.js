const RETIRED_PAYLOAD = Object.freeze({
  ok: false,
  retired: true,
  verification_status: "NOT_AVAILABLE",
  independent: false,
  external_fetch_performed: false,
  reason: "No source-bound verification service is currently authorized or deployed."
});

function retiredResponse() {
  return new Response(JSON.stringify(RETIRED_PAYLOAD), {
    status: 410,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store"
    }
  });
}

// Cloudflare Pages Functions-compatible export; retired, not a deployment claim.
export async function onRequestGet() {
  return retiredResponse();
}

// Vercel-style handler-compatible export; no external fetch is performed.
export default async function handler(_req, res) {
  res.setHeader("Cache-Control", "no-store");
  return res.status(410).json(RETIRED_PAYLOAD);
}
