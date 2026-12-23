export async function bindIrreducibleReality() {
  const anchors = [
    {
      type: "local_wall_clock",
      value: new Date().toISOString()
    }
  ];

  if (
    globalThis.performance &&
    typeof globalThis.performance.now === "function"
  ) {
    anchors.push({
      type: "local_monotonic_clock_ms",
      value: globalThis.performance.now()
    });
  }

  const subtle = globalThis.crypto?.subtle;

  if (!subtle) {
    throw new Error("Web Crypto unavailable; local anchor not created");
  }

  const bytes = new TextEncoder().encode(JSON.stringify(anchors));
  const digest = await subtle.digest("SHA-256", bytes);
  const hash = Array.from(
    new Uint8Array(digest),
    byte => byte.toString(16).padStart(2, "0")
  ).join("");

  return {
    anchors,
    hash,
    timestamp: Date.now(),
    provenance: {
      scope: "LOCAL_BROWSER_OBSERVATION_ONLY",
      external_source: false,
      signature_status: "UNSIGNED_HASH_ONLY"
    }
  };
}
