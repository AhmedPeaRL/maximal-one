export async function sendWitnessToSystem() {
  return {
    status: "DISABLED",
    reason: "External dispatch is not authorized",
    request_sent: false,
    credential_used: false
  };
}
