import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

async function read(path) {
  return readFile(new URL(path, import.meta.url), "utf8");
}

test("All public status routes remain read-only", async () => {
  const pages = [
    ["../index.html", "home"],
    ["../scientific/index.html", "scientific"],
    ["../public/one-click-proof.html", "proof"],
    ["../public/verify.html", "verification"],
    ["../orientation/index.html", "orientation"],
    ["../core-scientific/simulation/index.html", "simulation"]
  ];

  for (const [path, label] of pages) {
    const html = await read(path);

    assert.doesNotMatch(
      html,
      /<script\b|<button\b|<form\b|\bon[a-z]+\s*=|\bfetch\s*\(|XMLHttpRequest|WebSocket|EventSource|\/api\//i,
      `${label} must not execute scripts or initiate requests`
    );

    assert.doesNotMatch(
      html,
      /https?:\/\//i,
      `${label} must not contain external URLs`
    );
  }
});

test("Home links resolve through project-relative paths", async () => {
  const html = await read("../index.html");

  for (const href of [
    "./orientation/",
    "./scientific/",
    "./docs/",
    "./public/one-click-proof.html",
    "./public/verify.html",
    "./core-scientific/simulation/"
  ]) {
    assert.ok(
      html.includes(`href="${href}"`),
      `Missing project-relative link: ${href}`
    );
  }
});

test("Scientific interface is explicitly disabled", async () => {
  const html = await read("../scientific/index.html");

  assert.match(html, /SCIENTIFIC_INTERFACE_DISABLED/);
  assert.match(html, /UNDER INVESTIGATION/);
  assert.match(html, /UNKNOWN — NOT VERIFIED/);
});

test("Proof page does not claim an unavailable proof", async () => {
  const html = await read("../public/one-click-proof.html");

  assert.match(html, /PROOF_NOT_VERIFIED/);
  assert.match(html, /canonical_report\.json/);
  assert.doesNotMatch(html, /Live Irreducible Proof/i);
});

test("Verifier reports unavailable inputs without executing", async () => {
  const html = await read("../public/verify.html");

  assert.match(html, /VERIFICATION_NOT_AVAILABLE/);
  assert.match(html, /artifacts\/canonical_report\.json/);
  assert.match(html, /artifacts\/report\.hash/);
});

test("Documentation dashboard uses only local descriptive data", async () => {
  const html = await read("../docs/index.html");
  const js = await read("../docs/dashboard.js");

  assert.match(html, /src=["']dashboard\.js["']/i);
  assert.doesNotMatch(html, /https?:\/\//i);

  assert.doesNotMatch(js, /extendedMetrics/);
  assert.doesNotMatch(js, /ACCEPTED|REJECTED/);
  assert.doesNotMatch(js, /setInterval|setTimeout/);
  assert.doesNotMatch(js, /XMLHttpRequest|WebSocket|EventSource/);
  assert.doesNotMatch(js, /https?:\/\//i);
  assert.doesNotMatch(js, /\/api\//i);
  assert.doesNotMatch(js, /method\s*:\s*["']POST["']/i);

  assert.match(js, /DESCRIPTIVE ONLY/);
  assert.match(js, /NOT AVAILABLE/);
  assert.match(js, /raw-history\.json/);
  assert.match(js, /statistical-state\.json/);
});

test("Simulation archive remains explicitly non-executable", async () => {
  const html = await read("../core-scientific/simulation/index.html");

  assert.doesNotMatch(html, /<script\b/i);
  assert.doesNotMatch(html, /cdn\.jsdelivr\.net/i);
  assert.doesNotMatch(html, /\bonclick\s*=/i);
  assert.match(html, /SIMULATION_NOT_EXECUTABLE/);
});

test("Static runtime workflow watches every public route input", async () => {
  const workflow = await read(
    "../.github/workflows/main-pages-static-runtime-contract.yml"
  );

  const requiredPatterns = [
    '"index.html"',
    '"scientific/**"',
    '"public/**"',
    '"orientation/**"',
    '"docs/index.html"',
    '"docs/dashboard.js"',
    '"core-scientific/simulation/**"',
    '"tests/main_pages_static_runtime_contract.test.mjs"',
    '".github/workflows/main-pages-static-runtime-contract.yml"'
  ];

  for (const pattern of requiredPatterns) {
    assert.ok(
      workflow.includes(`- ${pattern}`),
      `Workflow path filter is missing: ${pattern}`
    );
  }
});
