const RETIRED_RESPONSE = Object.freeze({
  ok: false,
  retired: true,
  external_dispatch_enabled: false,
  reason: "This legacy Worker dispatch entrypoint is retired. No external request is authorized."
});

export default {
  async fetch(_request) {
    return new Response(JSON.stringify(RETIRED_RESPONSE), {
      status: 410,
      headers: {
        "Content-Type": "application/json; charset=utf-8",
        "Cache-Control": "no-store"
      }
    });
  }
};
