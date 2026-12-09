/**
 * Computes temporal presence using chronological events.
 *
 * Contract:
 * - timestamps are finite numbers expressed in milliseconds.
 * - weights are finite numbers.
 * - timestamps must be nondecreasing.
 * - lambda is a finite, non-negative number.
 * - duplicate timestamps are allowed.
 * - an empty event array returns zero.
 * - invalid inputs and non-finite intermediate results are rejected.
 */
export function computeTemporalPresence(events, lambda = 0.001) {
  if (!Array.isArray(events)) {
    throw new TypeError("events must be an array");
  }

  if (
    typeof lambda !== "number" ||
    !Number.isFinite(lambda) ||
    lambda < 0
  ) {
    throw new TypeError(
      "lambda must be a finite non-negative number"
    );
  }

  if (events.length === 0) {
    return 0;
  }

  let presence = 0;
  let lastTimestamp = null;

  for (let index = 0; index < events.length; index += 1) {
    const event = events[index];

    if (
      event === null ||
      typeof event !== "object" ||
      Array.isArray(event)
    ) {
      throw new TypeError(
        `events[${index}] must be an event object`
      );
    }

    const { timestamp, weight } = event;

    if (
      typeof timestamp !== "number" ||
      !Number.isFinite(timestamp)
    ) {
      throw new TypeError(
        `events[${index}].timestamp must be a finite number in milliseconds`
      );
    }

    if (
      typeof weight !== "number" ||
      !Number.isFinite(weight)
    ) {
      throw new TypeError(
        `events[${index}].weight must be a finite number`
      );
    }

    if (
      lastTimestamp !== null &&
      timestamp < lastTimestamp
    ) {
      throw new RangeError(
        `events[${index}].timestamp must not decrease`
      );
    }

    if (lastTimestamp !== null) {
      const deltaMilliseconds = timestamp - lastTimestamp;

      if (!Number.isFinite(deltaMilliseconds)) {
        throw new RangeError(
          "timestamp difference overflowed the finite number range"
        );
      }

      const deltaSeconds = deltaMilliseconds / 1000;
      const exponent = lambda * deltaSeconds;

      if (!Number.isFinite(exponent)) {
        throw new RangeError(
          "decay exponent overflowed the finite number range"
        );
      }

      const decay = Math.exp(-exponent);

      presence = presence * decay + weight;
    } else {
      presence = weight;
    }

    if (!Number.isFinite(presence)) {
      throw new RangeError(
        "temporal presence result is not finite"
      );
    }

    lastTimestamp = timestamp;
  }

  return presence;
}
