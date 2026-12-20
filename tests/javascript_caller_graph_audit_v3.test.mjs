import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { buildReport } from '../scripts/javascript_caller_graph_audit_v3.mjs';

function fixture(files) {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'hcm-js-caller-v3-'));
  execFileSync('git', ['init', '-q', root]);
  execFileSync('git', ['-C', root, 'config', 'user.email', 'test@example.invalid']);
  execFileSync('git', ['-C', root, 'config', 'user.name', 'Fixture']);
  for (const [name, content] of Object.entries(files)) {
    const target = path.join(root, name); fs.mkdirSync(path.dirname(target), { recursive: true }); fs.writeFileSync(target, content);
  }
  execFileSync('git', ['-C', root, 'add', '.']);
  execFileSync('git', ['-C', root, 'commit', '-qm', 'fixture']);
  return root;
}

test('resolves a same-module function call', () => {
  const root = fixture({ 'a.js': 'function target() {}\ntarget();\n' });
  const report = buildReport({ root });
  assert.ok(report.edges.some(e => e.callee === 'target' && e.status === 'RESOLVED' && e.reason === 'LOCAL_FUNCTION'));
});

test('keeps unresolved identifiers explicit', () => {
  const root = fixture({ 'a.js': 'unknownService();\n' });
  const report = buildReport({ root });
  assert.ok(report.edges.some(e => e.callee === 'unknownService' && e.status === 'UNRESOLVED'));
});

test('marks computed member dispatch as dynamic', () => {
  const root = fixture({ 'a.js': 'const key = getKey();\nservice[key]();\n' });
  const report = buildReport({ root });
  assert.ok(report.edges.some(e => e.kind === 'CALL' && e.status === 'DYNAMIC' && e.reason === 'COMPUTED_MEMBER'));
});

test('records inline callback registration', () => {
  const root = fixture({ 'a.js': 'button.addEventListener("click", () => runTask());\n' });
  const report = buildReport({ root });
  assert.ok(report.edges.some(e => e.kind === 'CALLBACK_REGISTRATION' && e.status === 'RESOLVED'));
});

test('records a literal dynamic import without treating it as a direct call', () => {
  const root = fixture({ 'a.js': 'import("./b.js");\n', 'b.js': 'export function run() {}\n' });
  const report = buildReport({ root });
  assert.ok(report.edges.some(e => e.kind === 'DYNAMIC_IMPORT' && e.status === 'RESOLVED' && e.target === 'b.js'));
});

test('pins the report to the exact checked-out commit', () => {
  const root = fixture({ 'a.js': 'function f() {}\nf();\n' });
  const head = execFileSync('git', ['-C', root, 'rev-parse', 'HEAD'], { encoding: 'utf8' }).trim();
  assert.equal(buildReport({ root, expectedCommit: head }).source_commit, head);
  assert.throws(() => buildReport({ root, expectedCommit: '0'.repeat(40) }), /Commit mismatch/);
});

test('resolves a function declaration before its textual definition', () => {
  const root = fixture({ 'a.js': 'target();\nfunction target() {}\n' });
  const report = buildReport({ root });
  assert.ok(report.edges.some(e => e.callee === 'target' && e.status === 'RESOLVED'));
});

test('respects a nested lexical binding instead of a same-named outer function', () => {
  const root = fixture({ 'a.js': 'function run() {}\nfunction outer() { const run = () => {}; run(); }\n' });
  const report = buildReport({ root });
  const call = report.edges.find(e => e.callee === 'run' && e.kind === 'CALL');
  assert.equal(call.status, 'RESOLVED');
  assert.equal(call.reason, 'FUNCTION_VALUE');
});

test('resolves a literal CommonJS require edge', () => {
  const root = fixture({ 'a.cjs': 'const dependency = require("./b.cjs");\n', 'b.cjs': 'module.exports = function run() {};\n' });
  const report = buildReport({ root });
  assert.ok(report.edges.some(e => e.kind === 'COMMONJS_REQUIRE' && e.status === 'RESOLVED' && e.target === 'b.cjs'));
});

test('marks a non-literal CommonJS require as dynamic', () => {
  const root = fixture({ 'a.cjs': 'const dependency = require(resolveName());\n' });
  const report = buildReport({ root });
  assert.ok(report.edges.some(e => e.kind === 'COMMONJS_REQUIRE' && e.status === 'DYNAMIC'));
});

test('parses static ES module imports and resolves imported calls', () => {
  const root = fixture({
    'a.js': 'import { helper } from "./b.js";\nhelper();\n',
    'b.js': 'export function helper() {}\n'
  });
  const report = buildReport({ root });
  assert.equal(report.modules['a.js'].parse_status, 'PARSED');
  assert.ok(report.edges.some(e =>
    e.from === 'a.js' && e.callee === 'helper' &&
    e.status === 'RESOLVED' && e.reason === 'LOCAL_IMPORT'
  ));
});

test('does not let a parameter shadowing an import resolve to the imported symbol', () => {
  const root = fixture({
    'a.js': 'import { helper } from "./b.js";\nfunction invoke(helper) { helper(); }\n',
    'b.js': 'export function helper() {}\n'
  });
  const report = buildReport({ root });
  const call = report.edges.find(e => e.from === 'a.js' && e.callee === 'helper' && e.kind === 'CALL');
  assert.equal(call.status, 'UNRESOLVED');
  assert.equal(call.reason, 'NON_CALLABLE_PARAMETER');
});

test('includes unsupported edges in the issue register', () => {
  const root = fixture({ 'a.cjs': 'require("node:fs");\n' });
  const report = buildReport({ root });
  const edge = report.edges.find(e => e.kind === 'COMMONJS_REQUIRE');
  assert.equal(edge.status, 'UNSUPPORTED');
  assert.ok(report.issues.some(i => i.file === 'a.cjs' && i.status === 'UNSUPPORTED'));
});

test('does not resolve a namespace import when a parameter shadows it', () => {
  const root = fixture({
    'a.js': 'import * as helpers from "./b.js";\nfunction invoke(helpers) { helpers.run(); }\n',
    'b.js': 'export function run() {}\n'
  });
  const report = buildReport({ root });
  const call = report.edges.find(e => e.from === 'a.js' && e.kind === 'CALL' && e.callee === 'run');
  assert.equal(call.status, 'DYNAMIC');
  assert.equal(call.reason, 'MEMBER_DISPATCH_NOT_PROVEN');
  assert.notEqual(call.target, 'b.js');
});

test('does not treat a locally declared require function as CommonJS loading', () => {
  const root = fixture({
    'a.cjs': 'function require(value) { return value; }\nrequire("./b.cjs");\n',
    'b.cjs': 'module.exports = {};\n'
  });
  const report = buildReport({ root });
  const call = report.edges.find(e => e.from === 'a.cjs' && e.kind === 'CALL' && e.callee === 'require');
  assert.equal(call.status, 'RESOLVED');
  assert.equal(call.reason, 'LOCAL_FUNCTION');
  assert.equal(report.edges.some(e => e.from === 'a.cjs' && e.kind === 'COMMONJS_REQUIRE'), false);
});
