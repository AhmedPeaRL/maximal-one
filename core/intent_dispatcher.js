export async function dispatchIntent() {
  return {
    status: "DISABLED_NO_SIDE_EFFECTS",
    skipped: true,
    dispatched: [],
    external_dispatch_performed: false,
    reason:
      "Intent dispatch is retired. No log, external, or public target was executed."
  };
}
