/**
 * Static local state resolver.
 *
 * No API endpoint is contacted.
 * No remote verdict is inferred.
 * Missing remote state is not converted into PASS or FAIL.
 */

export async function resolveState() {
  return {
    field: "under_verification",
    layer: "local_only",
    event: null,

    source: "LOCAL_STATIC_FALLBACK",
    endpoint_access: "NOT_ATTEMPTED",
    scientific_verdict: "NOT_AVAILABLE"
  };
}
