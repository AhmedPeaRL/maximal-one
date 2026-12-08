const RETIRED_MESSAGE =
  "DISABLED: legacy witness integration is retired pending a reviewed implementation.";

export async function witness(_input) {
  throw new Error(RETIRED_MESSAGE);
}
