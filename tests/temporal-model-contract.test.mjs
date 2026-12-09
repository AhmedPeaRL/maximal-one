import test from "node:test";
import assert from "node:assert/strict";

import {
  computeTemporalPresence
} from "../core-scientific/kernel/temporal-model.js";

import {
  runMonteCarlo
} from "../core-scientific/simulation/monte-carlo.js";

import {
  sensitivityScan
} from "../core-scientific/validation/sensitivity.js";

import {
  stabilityMap
} from "../core-scientific/validation/stability-map.js";

import {
  runFalsification
} from "../core-scientific/validation/falsification.js";

test("preserves the established recurrence for valid chronological events", () => {
  const events = [
    { timestamp: 0, weight: 1 },
    { timestamp: 1000, weight: 1 }
  ];

  const expected = 1 + Math.exp(-0.001);

  assert.ok(
    Math.abs(
      computeTemporalPresence(events, 0.001) - expected
    ) < 1e-12
  );
});


test("returns zero for an empty array", () => {
  assert.equal(computeTemporalPresence([]), 0);
});


test("allows duplicate timestamps without decay", () => {
  assert.equal(
    computeTemporalPresence([
      { timestamp: 10, weight: 2 },
      { timestamp: 10, weight: 3 }
    ], 0.5),
    5
  );
});


test("allows a zero decay rate", () => {
  assert.equal(
    computeTemporalPresence([
      { timestamp: 0, weight: 2 },
      { timestamp: 1000, weight: 3 }
    ], 0),
    5
  );
});


test("rejects non-array input", () => {
  assert.throws(
    () => computeTemporalPresence(null),
    TypeError
  );
});


test("rejects invalid lambda values", () => {
  for (const lambda of [
    -1,
    NaN,
    Infinity,
    -Infinity,
    "0.1",
    null
  ]) {
    assert.throws(
      () => computeTemporalPresence([], lambda),
      TypeError
    );
  }
});


test("rejects malformed event records", () => {
  for (const event of [null, [], "event", 1]) {
    assert.throws(
      () => computeTemporalPresence([event]),
      TypeError
    );
  }
});


test("rejects missing, nonnumeric, and nonfinite timestamps", () => {
  const invalidEvents = [
    { weight: 1 },
    { timestamp: "0", weight: 1 },
    { timestamp: NaN, weight: 1 },
    { timestamp: Infinity, weight: 1 }
  ];

  for (const event of invalidEvents) {
    assert.throws(
      () => computeTemporalPresence([event]),
      TypeError
    );
  }
});


test("rejects nonnumeric and nonfinite weights", () => {
  for (const weight of [
    undefined,
    "1",
    NaN,
    Infinity,
    -Infinity
  ]) {
    assert.throws(
      () => computeTemporalPresence([
        { timestamp: 0, weight }
      ]),
      TypeError
    );
  }
});


test("rejects decreasing timestamps rather than amplifying the recurrence", () => {
  assert.throws(
    () => computeTemporalPresence([
      { timestamp: 1000, weight: 1 },
      { timestamp: 0, weight: 1 }
    ]),
    RangeError
  );
});


test("rejects timestamp subtraction overflow", () => {
  assert.throws(
    () => computeTemporalPresence([
      { timestamp: -Number.MAX_VALUE, weight: 1 },
      { timestamp: Number.MAX_VALUE, weight: 1 }
    ]),
    RangeError
  );
});


test("rejects accumulated result overflow", () => {
  assert.throws(
    () => computeTemporalPresence([
      { timestamp: 0, weight: Number.MAX_VALUE },
      { timestamp: 0, weight: Number.MAX_VALUE }
    ]),
    RangeError
  );
});


test("Monte Carlo rejects zero lambda", () => {
  assert.throws(
    () => runMonteCarlo(1, 0),
    /Monte Carlo lambda must be a finite positive number/
  );
});


test("Monte Carlo rejects nonfinite lambda", () => {
  assert.throws(
    () => runMonteCarlo(1, Infinity),
    /Monte Carlo lambda must be a finite positive number/
  );
});


const descendingEvents = () => [
  { timestamp: 1000, weight: 1 },
  { timestamp: 0, weight: 1 }
];

test("sensitivityScan rejects nonchronological events", () => {
  assert.throws(
    () => sensitivityScan(descendingEvents()),
    RangeError
  );
});

test("stabilityMap rejects nonchronological events", () => {
  assert.throws(
    () => stabilityMap(descendingEvents()),
    RangeError
  );
});

test("runFalsification rejects nonchronological events", () => {
  assert.throws(
    () => runFalsification(descendingEvents()),
    RangeError
  );
});

test("Monte Carlo uses the same lambda for generation and recurrence", () => {
  const originalRandom = Math.random;

  Math.random = () => Math.exp(-1);

  try {
    const [result] = runMonteCarlo(1, 0.002);

    const expected =
      (1 - Math.exp(-500)) /
      (1 - Math.exp(-1));

    assert.ok(
      Math.abs(result.simulated - expected) < 1e-12
    );

    assert.ok(Number.isFinite(result.theoretical));
    assert.ok(Number.isFinite(result.error));
  } finally {
    Math.random = originalRandom;
  }
});
