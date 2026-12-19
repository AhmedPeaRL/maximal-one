/**
 * Automatic live polling is disabled.
 *
 * This module intentionally performs no fetch,
 * no timer scheduling, and no animation-frame loop.
 */

export async function liveStream(_updateFn) {
  return {
    status: "DISABLED",
    reason: "AUTOMATIC_LIVE_POLLING_DISABLED",
    requests_sent: 0,
    callbacks_invoked: 0
  };
}
