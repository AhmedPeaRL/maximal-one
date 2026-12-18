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
      accepted: false,
      evaluation_performed: false,
      external_dispatch_enabled: false,
      reason:
        "This legacy attack handler is retired. No attack was evaluated, accepted, or dispatched."
    })
  };
}
