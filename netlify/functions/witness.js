export async function handler() {
  return {
    statusCode: 410,

    headers: {
      "Cache-Control": "no-store",
      "Content-Type": "application/json; charset=utf-8"
    },

    body: JSON.stringify({
      ok: false,
      retired: true,
      external_dispatch_enabled: false,
      reason:
        "External witness dispatch is not part of the current authorized interface."
    })
  };
}
