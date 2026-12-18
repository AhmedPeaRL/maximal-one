export function networkProbe() {
  return {
    status: "DISABLED_NO_NETWORK_REQUEST",
    request_performed: false,
    scheduling_enabled: false,
    reason:
      "Periodic network probing is disabled in the Review candidate."
  };
}
