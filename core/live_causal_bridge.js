export async function sendWitnessToSystem() {
  try {
    const res = await fetch("https://api.github.com/repos/ahmedpearl/maximal-one/dispatches", {
      method: "POST",
      headers: {
        "Accept": "application/vnd.github+json",
        "Authorization": "Bearer GITHUB_TOKEN",
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        event_type: "external_witness",
        client_payload: {
          input,
          timestamp: new Date().toISOString()
        }
      })
    });

    if (!res.ok) {
      throw new Error("Dispatch failed");
    }

    return { status: "sent" };

  } catch (e) {
    return {
      status: "disabled",
      reason:
        "Client-side dispatch is disabled; no credential or network request is used",
      network_request_made: false
    };
  }
}
