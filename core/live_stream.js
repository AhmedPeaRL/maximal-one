export async function liveStream(updateFn) {
  if (typeof updateFn !== "function") {
    throw new TypeError("updateFn must be a function");
  }

  try {
    const response = await fetch("./data/live_field_state.json", {
      cache: "no-store"
    });

    if (!response.ok) {
      throw new Error(`Snapshot failed: HTTP ${response.status}`);
    }

    const data = await response.json();
    await updateFn(data);

    return {
      status: "loaded",
      continuous: false,
      attempts: 1
    };
  } catch (error) {
    return {
      status: "failed",
      continuous: false,
      attempts: 1,
      error: String(error?.message ?? error)
    };
  }
}
