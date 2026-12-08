import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

test("proof status page remains an honest unavailable-status notice", () => {
  const html = readFileSync(
    "public/one-click-proof.html",
    "utf8"
  );

  assert.match(
    html,
    /PROOF NOT AVAILABLE/i,
    "The page must explicitly state that proof is unavailable."
  );

  assert.match(
    html,
    /No hash is independently verified\./i
  );

  assert.match(
    html,
    /No digital signature is established\./i
  );

  assert.match(
    html,
    /No external timestamp is established\./i
  );

  assert.match(
    html,
    /Verification status:\s*NOT PERFORMED/i
  );

  assert.match(
    html,
    /Claim support:\s*NONE ESTABLISHED/i
  );

  assert.match(
    html,
    /Promotion authority:\s*NONE/i
  );

  const forbiddenPositiveClaims = [
    /\bProof\s*:\s*(?:VERIFIED|AVAILABLE|PASSED|CONFIRMED)\b/i,
    /\bIndependent verification\s*:\s*(?:PASS|VERIFIED|COMPLETE)\b/i,
    /\bDigital signature\s*:\s*(?:VALID|VERIFIED|SIGNED|ESTABLISHED)\b/i,
    /\b(?:External\s+|Trusted\s+)?Timestamp\s*:\s*(?:VALID|VERIFIED|CONFIRMED|ESTABLISHED)\b/i,
    /\bScientific validation\s*:\s*(?:PASS|VALIDATED|CONFIRMED)\b/i,
    /\bReplication\s*:\s*(?:PASS|CONFIRMED|REPRODUCED)\b/i
  ];

  for (const pattern of forbiddenPositiveClaims) {
    assert.doesNotMatch(
      html,
      pattern,
      `Unsupported positive proof claim detected: ${pattern}`
    );
  }

  assert.doesNotMatch(
    html,
    /<script\b/i,
    "The proof-status notice must remain static."
  );
});
