/**
 * Remote GitHub dispatch from the browser is disabled.
 *
 * No token, secret, endpoint, or dispatch request
 * is used by this browser-facing module.
 */

export async function sendWitnessToSystem(_input) {
  return {
    status: "DISABLED",
    reason: "REMOTE_GITHUB_DISPATCH_DISABLED",
    network_requests_sent: 0,
    credentials_used: false
  };
}
