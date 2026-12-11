import test from 'node:test';import assert from 'node:assert/strict';import {parseFile} from '../scripts/javascript_module_graph_audit_v2.mjs';
test('export-star relationship is recorded',()=>assert.equal(parseFile('export * from "./x.js"','a.js').stars[0].specifier,'./x.js'));
test('named re-export relationship is recorded',()=>assert.equal(parseFile('export {x as y} from "./x.js"','a.js').imports[0].kind,'reexport'));
test('namespace re-export is recorded',()=>assert.equal(parseFile('export * as ns from "./x.js"','a.js').exports[0].kind,'namespace-reexport'));
test('dynamic import is recorded',()=>assert.equal(parseFile('import("./x.js")','a.js').dynamic[0].specifier,'./x.js'));
test('CommonJS require is recorded',()=>assert.equal(parseFile('const x=require("./x.cjs")','a.cjs').cjs[0].specifier,'./x.cjs'));
test('parse failures remain explicit',()=>assert.equal(parseFile('export const = ;','broken.js').parse_status,'PARSE_FAILED'));
