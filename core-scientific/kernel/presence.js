const RETIRED_MESSAGE =
  "DISABLED: legacy presence integration is retired pending a reviewed implementation.";

export function delegatePresenceSignal(_signal, _source) {
  throw new Error(RETIRED_MESSAGE);
}
