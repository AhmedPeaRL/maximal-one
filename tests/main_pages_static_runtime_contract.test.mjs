import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

async function read(path) {
  return readFile(new URL(path, import.meta.url), "utf8");
}

test("Main page is static, read-only, and project-relative", async () => {
  const html = await read("../index.html");

  assert.doesNotMatch(html, /<script\b/i);
  assert.doesNotMatch(html, /\b(fetch|XMLHttpRequest|WebSocket|EventSource)\s*\(/i);
  assert.doesNotMatch(html, /\/api\//i);
  assert.doesNotMatch(html, /\bon[a-z]+\s*=/i);

  assert.match(html, /href=["']\.\/orientation\/["']/);
  assert.doesNotMatch(html, /href=["']\/orientation\/["']/);

  assert.match(html, /Scientific status: UNDER INVESTIGATION/i);
  assert.match(html, /static, read-only/i);
});

test("Dashboard is descriptive and does not issue a scientific verdict", async () => {
  const js = await read("../docs/dashboard.js");

  assert.doesNotMatch(js, /extendedMetrics/);
  assert.doesNotMatch(js, /ACCEPTED|REJECTED/);
  assert.doesNotMatch(js, /\bsetInterval\s*\(/);
  assert.doesNotMatch(js, /\bsetTimeout\s*\(/);
  assert.doesNotMatch(js, /XMLHttpRequest|WebSocket|EventSource/);
  assert.doesNotMatch(js, /https?:\/\//i);
  assert.doesNotMatch(js, /method\s*:\s*["']POST["']/i);

  assert.match(js, /DESCRIPTIVE ONLY/);
  assert.match(js, /NOT AVAILABLE/);
});

test("Simulation archive has no executable or external runtime", async () => {
  const html = await read("../core-scientific/simulation/index.html");

  assert.doesNotMatch(html, /<script\b/i);
  assert.doesNotMatch(html, /cdn\.jsdelivr\.net/i);
  assert.doesNotMatch(html, /\bonclick\s*=/i);
  assert.doesNotMatch(html, /\bwitness\s*\(/i);
  assert.doesNotMatch(html, /recomputeStateFromWitness/i);

  assert.match(html, /SIMULATION_NOT_EXECUTABLE/);
});
