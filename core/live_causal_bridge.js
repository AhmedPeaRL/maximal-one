export async function sendWitnessToSystem() {
  return {
    status: "disabled",
    reason:
      "Client-side dispatch is disabled; no credential or network request is used",
    network_request_made: false
  };
}
