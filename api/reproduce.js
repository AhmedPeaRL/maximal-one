const retiredResponse = () => new Response(
  JSON.stringify({ ok: false, retired: true }),
  {
    status: 410,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "no-store"
    }
  }
);

// Retire both generic and POST-specific Pages Function entrypoints.
export async function onRequest() {
  return retiredResponse();
}

export async function onRequestPost() {
  return retiredResponse();
}

// Retired Vercel-style adapter retained for compatibility.
export default async function handler(_req, res) {
  res.setHeader("Cache-Control", "no-store");
  return res.status(410).json({ ok: false, retired: true });
}
