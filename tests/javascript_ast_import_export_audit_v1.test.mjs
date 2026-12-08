CodeBlock language="javascript" editable>
import test from "node:test";
import assert from "node:assert/strict";
import {
  mkdtempSync,
  mkdirSync,
  writeFileSync,
  rmSync
} from "node:fs";
import os from "node:os";
import path from "node:path";
import { version as acornVersion } from "acorn";

import {
  analyzeSource,
  analyzeFiles,
  resolveLocal
} from "../scripts/javascript_ast_import_export_audit_v1.mjs";

function fixture(files, callback) {
  const root = mkdtempSync(path.join(os.tmpdir(), "hcm-js-ast-"));

try {
    for (const [name, content] of Object.entries(files)) {
      const destination = path.join(root, name);
      mkdirSync(path.dirname(destination), { recursive: true });
      writeFileSync(destination, content);
    }

callback(root);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
}

test("uses the pinned Acorn parser version", () => {
  assert.equal(acornVersion, "8.19.0");
});

test("parses named and default imports", () => {
  const result = analyzeSource(
    'import main, { alpha as beta } from "./target.js";',
    "source.js"
  );

assert.equal(result.imports.length, 1);
  assert.deepEqual(
    result.imports[0].importedNames.sort(),
    ["alpha", "default"]
  );
});

test("detects a missing named export", () => {
  fixture({
    "source.js": 'import { absent } from "./target.js";',
    "target.js": "export const present = 1;"
  }, (root) => {
    const result = analyzeFiles(root, ["source.js", "target.js"]);
    assert.equal(result.missing_named_exports.length, 1);
    assert.equal(result.missing_named_exports[0].imported, "absent");
  });
});

test("detects an unresolved relative import", () => {
  fixture({
    "source.js": 'import value from "./missing.js";'
  }, (root) => {
    const result = analyzeFiles(root, ["source.js"]);
    assert.equal(result.unresolved_local_references.length, 1);
    assert.equal(
      result.unresolved_local_references[0].specifier,
      "./missing.js"
    );
  });
});

test("records export-star relationships", () => {
  const result = analyzeSource(
    'export * from "./other.js";',
    "index.js"
  );

assert.deepEqual(result.exportStars, ["./other.js"]);
});

test("records named re-exports", () => {
  const result = analyzeSource(
    'export { item as renamed } from "./other.js";',
    "index.js"
  );

assert.equal(result.imports[0].kind, "named_re_export");
  assert.deepEqual(result.imports[0].importedNames, ["item"]);
  assert.ok(result.exports.includes("renamed"));
});

test("detects literal and non-literal dynamic imports", () => {
  const result = analyzeSource(
    'const a = import("./local.js"); const b = import(name);',
    "dynamic.js"
  );

assert.equal(result.dynamicImports.length, 2);
  assert.equal(result.dynamicImports[0].specifier, "./local.js");
  assert.equal(result.dynamicImports[0].dynamic, false);
  assert.equal(result.dynamicImports[1].dynamic, true);
});

test("reports JavaScript parse failures", () => {
  fixture({
    "broken.js": "export const = ;"
  }, (root) => {
    const result = analyzeFiles(root, ["broken.js"]);
    assert.equal(result.parse_failures.length, 1);
    assert.equal(result.parse_failures[0].file, "broken.js");
  });
});

test("detects literal CommonJS require calls", () => {
  const result = analyzeSource(
    'const dependency = require("./dependency.js");',
    "legacy.cjs"
  );

assert.equal(result.commonJsRequires.length, 1);
  assert.equal(
    result.commonJsRequires[0].specifier,
    "./dependency.js"
  );
  assert.equal(result.commonJsRequires[0].dynamic, false);
});

test("resolves parent-directory imports using normalized paths", () => {
  const known = new Set([
    "core/rhythm.js",
    "core/kernel/presence.js"
  ]);

assert.equal(
    resolveLocal("./../rhythm.js", "core/kernel/presence.js", known),
    "core/rhythm.js"
  );
});
</CodeBlock>
