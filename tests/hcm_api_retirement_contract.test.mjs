import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

import challengeHandler from "../api/challenge.js";
import dispatchHandler from "../api/dispatch.js";
import liveStateHandler from "../api/live-state.js";
import publicVerifyHandler from "../api/public_verify.js";
import publicWitnessHandler from "../api/public_witness_endpoint.js";
import realitySyncHandler from "../api/reality-sync.js";
import reproduceHandler, {
  onRequest as reproduceEdgeHandler
} from "../api/reproduce.js";
import thndrDispatchHandler from "../api/thndr-dispatch.js";
import updateProofChainHandler from "../api/update-proof-chain.js";
import verifyTruthHandler, {
  onRequestGet as verifyTruthEdgeHandler
} from "../api/verify-truth.js";

import {
  commitWitness,
  COMMIT_WITNESS_STATUS
} from "../api/commit_witness.js";

const read = (path) =>
  readFile(new URL(path, import.meta.url), "utf8");

function responseRecorder() {
  const result = {
    statusCode: null,
    headers: {},
    body: null
  };

  const response = {
    setHeader(name, value) {
      result.headers[name] = value;
      return this;
    },

    status(code) {
      result.statusCode = code;
      return this;
    },

    json(body) {
      result.body = body;
      return this;
    }
  };

  return { result, response };
}

const retiredHandlers = [
  ["challenge", challengeHandler],
  ["dispatch", dispatchHandler],
  ["live-state", liveStateHandler],
  ["public-verify", publicVerifyHandler],
  ["public-witness", publicWitnessHandler],
  ["reality-sync", realitySyncHandler],
  ["reproduce", reproduceHandler],
  ["verify-truth", verifyTruthHandler]
];

test(
  "all ordinary retired API handlers return 410 and no-store",
  async () => {
    for (const [name, handler] of retiredHandlers) {
      const recorder = responseRecorder();

      await handler(
        {
          method: "POST",
          headers: {}
        },
        recorder.response
      );

      assert.equal(
        recorder.result.statusCode,
        410,
        `${name} must return HTTP 410`
      );

      assert.equal(
        recorder.result.headers["Cache-Control"],
        "no-store",
        `${name} must set no-store`
      );

      assert.equal(
        recorder.result.body.ok,
        false,
        `${name} must fail closed`
      );
    }
  }
);

test(
  "financial dispatch and proof mutation routes remain retired",
  async () => {
    for (const [name, handler] of [
      ["thndr-dispatch", thndrDispatchHandler],
      ["update-proof-chain", updateProofChainHandler]
    ]) {
      const recorder = responseRecorder();

      await handler(
        {
          method: "POST",
          headers: {
            origin: "https://ahmedpearl.github.io"
          }
        },
        recorder.response
      );

      assert.equal(
        recorder.result.statusCode,
        410,
        `${name} must return HTTP 410`
      );

      assert.equal(
        recorder.result.headers["Cache-Control"],
        "no-store",
        `${name} must set no-store`
      );
    }
  }
);

test(
  "edge-compatible retired handlers return 410 and no-store",
  async () => {
    const reproduce = await reproduceEdgeHandler({
      request: new Request(
        "https://example.test/api/reproduce",
        { method: "POST" }
      )
    });

    assert.equal(reproduce.status, 410);
    assert.equal(
      reproduce.headers.get("cache-control"),
      "no-store"
    );

    const verifyTruth = await verifyTruthEdgeHandler();

    assert.equal(verifyTruth.status, 410);
    assert.equal(
      verifyTruth.headers.get("cache-control"),
      "no-store"
    );
  }
);

test(
  "commit witness helper remains disabled without network",
  async () => {
    assert.equal(
      COMMIT_WITNESS_STATUS,
      "DISABLED_NO_NETWORK"
    );

    assert.equal(
      await commitWitness(),
      false
    );
  }
);

test(
  "all API/helper source files contain no network or dispatch path",
  async () => {
    const paths = [
      "../api/challenge.js",
      "../api/commit_witness.js",
      "../api/dispatch.js",
      "../api/live-state.js",
      "../api/public_reproduce_endpoint.py",
      "../api/public_verify.js",
      "../api/public_witness_endpoint.js",
      "../api/reality-sync.js",
      "../api/reproduce.js",
      "../api/thndr-dispatch.js",
      "../api/update-proof-chain.js",
      "../api/verify-truth.js"
    ];

    for (const path of paths) {
      const source = await read(path);

      assert.doesNotMatch(
        source,
        /\bfetch\s*\(/i,
        `${path} contains fetch`
      );

      assert.doesNotMatch(
        source,
        /GH_TOKEN|GITHUB_TOKEN/i,
        `${path} contains a privileged token reference`
      );

      assert.doesNotMatch(
        source,
        /\/dispatches|repository_dispatch/i,
        `${path} contains a dispatch path`
      );
    }
  }
);

test(
  "public attack interface declares submission retired",
  async () => {
    const source = await read(
      "../public/attack_interface.json"
    );

    const data = JSON.parse(source);

    assert.equal(data.status, "retired");
    assert.equal(
      data.challenge_protocol.submission.method,
      "disabled"
    );

    assert.equal(
      data.challenge_protocol.submission.payload_limit,
      0
    );
  }
);


test(
  "legacy scientific-validation workflow is absent from executable workflows",
  async () => {
    await assert.rejects(
      readFile(
        new URL(
          "../.github/workflows/scientific-validation.yml",
          import.meta.url
        )
      ),
      { code: "ENOENT" }
    );
  }
);
