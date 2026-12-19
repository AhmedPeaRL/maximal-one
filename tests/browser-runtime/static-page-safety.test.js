import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const read = path => readFile(
  new URL(path, import.meta.url),
  "utf8"
);

test("scientific interface is read-only", async () => {
  const html = await read("../../scientific/index.html");

  assert.doesNotMatch(html, /<script\b/i);
  assert.doesNotMatch(html, /\bonclick\s*=/i);
  assert.doesNotMatch(html, /\/api\/dispatch/i);
  assert.doesNotMatch(html, /\bfetch\s*\(/i);
  assert.doesNotMatch(html, /\bsetInterval\s*\(/i);
  assert.doesNotMatch(html, /\bsetTimeout\s*\(/i);

  assert.match(html, /INTERACTIVE_BACKEND_DISABLED/);
});

test("simulation page has no missing or external runtime scripts", async () => {
  const html = await read(
    "../../core-scientific/simulation/index.html"
  );

  assert.doesNotMatch(html, /<script\b/i);
  assert.doesNotMatch(html, /cdn\.jsdelivr\.net/i);
  assert.doesNotMatch(html, /\bonclick\s*=/i);
  assert.doesNotMatch(html, /\bwitness\s*\(/i);
  assert.doesNotMatch(html, /recomputeStateFromWitness/i);

  assert.match(html, /SIMULATION_NOT_EXECUTABLE/);
});

test("verification page makes no automatic network request", async () => {
  const html = await read("../../public/verify.html");

  assert.doesNotMatch(html, /<script\b/i);
  assert.doesNotMatch(html, /\bfetch\s*\(/i);
  assert.doesNotMatch(html, /XMLHttpRequest/i);
  assert.doesNotMatch(html, /WebSocket/i);
  assert.doesNotMatch(html, /<button\b/i);

  assert.match(html, /CANONICAL_REPORT_NOT_PRESENT/);
});

test("dashboard has descriptive output and no scientific verdict", async () => {
  const js = await read("../../docs/dashboard.js");

  assert.doesNotMatch(js, /extendedMetrics/);
  assert.doesNotMatch(js, /ACCEPTED|REJECTED/);
  assert.doesNotMatch(js, /\bsetInterval\s*\(/);
  assert.doesNotMatch(js, /\bsetTimeout\s*\(/);
  assert.doesNotMatch(js, /requestAnimationFrame/);
  assert.doesNotMatch(js, /XMLHttpRequest|WebSocket|EventSource/);
  assert.doesNotMatch(js, /method\s*:\s*["']POST["']/i);

  assert.match(js, /DESCRIPTIVE ONLY/);
  assert.match(js, /NOT AVAILABLE/);
});

test("dashboard only requests the declared local data files", async () => {
  const js = await read("../../docs/dashboard.js");

  assert.match(
    js,
    /attractor-field\/raw-history\.json/
  );

  assert.match(
    js,
    /attractor-field\/statistical-state\.json/
  );

  assert.doesNotMatch(js, /https?:\/\//i);
});
