import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {parse} from 'acorn';
import {version as acornVersion} from 'acorn';

const EXT = new Set(['.js', '.mjs', '.cjs']);
const sha256 = value => createHash('sha256').update(value).digest('hex');
const id = node => node?.type === 'Identifier' ? node.name : null;
const staticKey = node => node?.type === 'Identifier' ? node.name : node?.type === 'Literal' ? String(node.value) : null;

function walk(node, visit, parent = null) {
  if (!node || typeof node !== 'object') return;
  if (typeof node.type === 'string') visit(node, parent);
  for (const [key, value] of Object.entries(node)) {
    if (['loc', 'start', 'end'].includes(key)) continue;
    if (Array.isArray(value)) for (const child of value) walk(child, visit, node);
    else if (value && typeof value === 'object') walk(value, visit, node);
  }
}

function parseSource(source, file) {
  const options = {
    ecmaVersion: 'latest',
    locations: true,
    allowHashBang: true,
    allowReturnOutsideFunction: true
  };

  try {
    return {
      status: 'PARSED',
      ast: parse(source, {
        ...options,
        sourceType: 'module'
      })
    };
  } catch (moduleError) {
    try {
      return {
        status: 'PARSED',
        ast: parse(source, {
          ...options,
          sourceType: 'script'
        })
      };
    } catch (scriptError) {
      return {
        status: 'PARSE_FAILED',
        error: `module: ${moduleError.name}: ${moduleError.message}; script: ${scriptError.name}: ${scriptError.message}`,
        file
      };
    }
  }
}

function resolveLocal(root, from, specifier) {
  if (typeof specifier !== 'string' || !specifier.startsWith('.')) return { status: 'UNSUPPORTED', target: null };
  const base = path.posix.normalize(path.posix.join(path.posix.dirname(from), specifier));
  const candidates = [base, ...(!path.posix.extname(base) ? [`${base}.js`, `${base}.mjs`, `${base}.cjs`, `${base}/index.js`] : [])];
  for (const candidate of candidates) {
    const absolute = path.resolve(root, candidate);
    if (!absolute.startsWith(path.resolve(root) + path.sep)) continue;
    try { if (fs.statSync(absolute).isFile()) return { status: 'RESOLVED', target: candidate }; } catch {}
  }
  return { status: 'UNRESOLVED', target: null };
}

function patternNames(pattern, out = []) {
  if (!pattern) return out;
  if (pattern.type === 'Identifier') out.push(pattern.name);
  else if (pattern.type === 'RestElement') patternNames(pattern.argument, out);
  else if (pattern.type === 'AssignmentPattern') patternNames(pattern.left, out);
  else if (pattern.type === 'ArrayPattern') pattern.elements.forEach(x => patternNames(x, out));
  else if (pattern.type === 'ObjectPattern') pattern.properties.forEach(p => patternNames(p.type === 'RestElement' ? p.argument : p.value, out));
  return out;
}

function analyzeModule(file, source, ast, root, knownFiles) {
  const scopes = new WeakMap();
  const functionOwners = new WeakMap();
  const scopeInfo = [];
  const functionNodes = new Map();
  const definitions = new Map();
  const imports = new Map();
  const exports = new Map();
  const edges = [];
  const issues = [];

  const makeScope = (node, parent, kind) => {
    const scope = { node, parent, kind, bindings: new Map() };
    scopes.set(node, scope); scopeInfo.push(scope); return scope;
  };
  const bind = (scope, name, value) => {
    if (!name) return;
    const previous = scope.bindings.get(name);
    if (!previous) scope.bindings.set(name, value);
    else if (!Array.isArray(previous) && previous.node === value.node && previous.kind === value.kind) return;
    else if (Array.isArray(previous)) previous.push(value);
    else scope.bindings.set(name, [previous, value]);
  };
  const functionLike = n => ['FunctionDeclaration','FunctionExpression','ArrowFunctionExpression'].includes(n.type);

  function build(node, parentScope, parentFunction = null) {
    if (!node || typeof node !== 'object' || !node.type) return;
    let scope = parentScope;
    if (node.type === 'Program') scope = makeScope(node, parentScope, 'module');
    else if (functionLike(node)) {
      scope = makeScope(node, parentScope, 'function');
      functionNodes.set(node.start, node);
      if (node.id) bind(parentScope, node.id.name, { kind: 'function', node, name: node.id.name });
      for (const p of node.params) for (const name of patternNames(p)) bind(scope, name, { kind: 'parameter', node: p, name });
    } else if (node.type === 'BlockStatement' || node.type === 'CatchClause') {
      scope = makeScope(node, parentScope, 'block');
      if (node.type === 'CatchClause') for (const name of patternNames(node.param)) bind(scope, name, { kind: 'parameter', node: node.param, name });
    } else if (node.type === 'ClassDeclaration' || node.type === 'ClassExpression') {
      scope = makeScope(node, parentScope, 'class');
      if (node.id) bind(parentScope, node.id.name, { kind: 'class', node, name: node.id.name });
    }
    scopes.set(node, scope);
    functionOwners.set(node, functionLike(node) ? node : parentFunction);
    if (node.type === 'Program' || node.type === 'BlockStatement') {
      for (const statement of node.body ?? []) {
        if (statement.type === 'FunctionDeclaration' && statement.id) bind(scope, statement.id.name, { kind: 'function', node: statement, name: statement.id.name });
        if (statement.type === 'ClassDeclaration' && statement.id) bind(scope, statement.id.name, { kind: 'class', node: statement, name: statement.id.name });
      }
    }
    if (node.type === 'VariableDeclarator') {
      const kind = parentScope?.kind === 'module' || parentScope?.kind === 'block' ? 'variable' : 'variable';
      for (const name of patternNames(node.id)) bind(scope, name, { kind, node: node.init, name });
    }    
    if (node.type === 'ImportDeclaration') {
      const resolved = resolveLocal(root, file, node.source.value);
      for (const spec of node.specifiers) {
        imports.set(spec.local.name, {
          source: node.source.value,
          imported:
            spec.type === 'ImportDefaultSpecifier'
              ? 'default'
              : spec.type === 'ImportNamespaceSpecifier'
                ? '*'
                : spec.imported.name,
          ...resolved
        });
        bind(scope, spec.local.name, {
          kind: 'import',
          node: spec,
          name: spec.local.name
        });
      }
    }
    if (node.type === 'ExportNamedDeclaration') {
      if (node.declaration) {
        const d = node.declaration;
        if (d.id?.name) exports.set(d.id.name, d.id.name);
        for (const dec of d.declarations ?? []) for (const name of patternNames(dec.id)) exports.set(name, name);
      }
      for (const spec of node.specifiers ?? []) exports.set(spec.exported.name, spec.local.name);
    }
    if (node.type === 'ExportDefaultDeclaration') exports.set('default', node.declaration?.id?.name ?? 'default');
    const nextFunction = functionLike(node) ? node : parentFunction;
    for (const [key, value] of Object.entries(node)) {
      if (['loc','start','end'].includes(key)) continue;
      if (Array.isArray(value)) for (const child of value) build(child, scope, nextFunction);
      else if (value && typeof value === 'object' && value.type) build(value, scope, nextFunction);
    }
  }
  build(ast, null, null);

  function lookup(scope, name) {
    for (let s = scope; s; s = s.parent) if (s.bindings.has(name)) return s.bindings.get(name);
    return null;
  }
  function describeCallee(node, scope) {
    if (node?.type === 'Identifier') {
      const binding = lookup(scope, node.name);
      if (Array.isArray(binding)) return { status: 'DYNAMIC', target: null, reason: 'AMBIGUOUS_BINDING', symbol: node.name };
      if (binding?.kind === 'function') return { status: 'RESOLVED', target: file, symbol: node.name, reason: 'LOCAL_FUNCTION' };
      if (binding?.kind === 'class') return { status: 'RESOLVED', target: file, symbol: node.name, reason: 'LOCAL_CLASS' };
      if (binding?.kind === 'variable' && binding.node) {
        if (functionLike(binding.node)) return { status: 'RESOLVED', target: file, symbol: node.name, reason: 'FUNCTION_VALUE' };
        if (binding.node.type === 'Identifier') return describeCallee(binding.node, scope);
      }  
      if (binding?.kind === 'import') {
        const imported = imports.get(node.name);
        if (imported) {
          return imported.status === 'RESOLVED'
            ? {
                status: 'RESOLVED',
                target: imported.target,
                symbol: imported.imported,
                reason: 'LOCAL_IMPORT'
              }
            : {
                ...imported,
                symbol: imported.imported,
                reason: 'IMPORT_TARGET_NOT_RESOLVED'
              };
        }
      }
      return {
        status: 'UNRESOLVED',
        target: null,
        symbol: node.name,
        reason: binding
          ? `NON_CALLABLE_${binding.kind.toUpperCase()}`
          : 'NO_STATIC_BINDING'
      };
    }
    if (node?.type === 'MemberExpression') {
      if (node.computed && node.property.type !== 'Literal') return { status: 'DYNAMIC', target: null, reason: 'COMPUTED_MEMBER', symbol: null };
      const key = staticKey(node.property);
      if (node.object.type === 'Identifier') {
        const objectBinding = lookup(scope, node.object.name);
        if (objectBinding?.kind === 'import') {
          const imported = imports.get(node.object.name);
          if (imported?.imported === '*' && imported.status === 'RESOLVED') return { status: 'RESOLVED', target: imported.target, symbol: key, reason: 'NAMESPACE_IMPORT_MEMBER' };
        }
      }
      if (node.object.type === 'ThisExpression') return { status: 'DYNAMIC', target: null, reason: 'THIS_MEMBER_REQUIRES_CLASS_DISPATCH', symbol: key };
      return { status: 'DYNAMIC', target: null, reason: 'MEMBER_DISPATCH_NOT_PROVEN', symbol: key };
    }
    if (node?.type === 'FunctionExpression' || node?.type === 'ArrowFunctionExpression') return { status: 'RESOLVED', target: file, symbol: `<anonymous@${node.loc.start.line}>`, reason: 'INLINE_FUNCTION' };
    return { status: 'DYNAMIC', target: null, reason: 'NON_STATIC_CALLEE', symbol: null };
  }

  walk(ast, (node, parent) => {
    const scope = scopes.get(node) ?? scopes.get(parent) ?? null;
    if (node.type === 'CallExpression' || node.type === 'NewExpression') {
      const effectiveScope = scope;
      const callee = describeCallee(node.callee, effectiveScope);
      const line = node.loc?.start.line ?? null;
      const owner = functionOwners.get(node) ?? functionOwners.get(parent);
      const caller = owner ? (owner.id?.name ?? `<anonymous@${owner.loc?.start.line ?? '?' }>` ) : '<module>';
      const isDynamicImport = node.callee.type === 'Import';
      const isEval = node.callee.type === 'Identifier' && ['eval','Function'].includes(node.callee.name);
      const isUnshadowedRequire =
        node.type === 'CallExpression' &&
        node.callee.type === 'Identifier' &&
        node.callee.name === 'require' &&
        !lookup(effectiveScope, 'require');
      if (isUnshadowedRequire) {
        const specifier = node.arguments[0]?.type === 'Literal' && typeof node.arguments[0].value === 'string' ? node.arguments[0].value : null;
        const resolution = resolveLocal(root, file, specifier);
        const status = specifier === null ? 'DYNAMIC' : resolution.status;
        edges.push({ caller, callee: specifier, from: file, line, kind: 'COMMONJS_REQUIRE', status, target: status === 'RESOLVED' ? resolution.target : null, reason: specifier === null ? 'NON_LITERAL_REQUIRE' : 'COMMONJS_LOCAL_RESOLUTION' });
      } else {
        const status = isDynamicImport || isEval ? 'DYNAMIC' : callee.status;
        edges.push({ caller, callee: callee.symbol ?? null, from: file, line, kind: node.type === 'NewExpression' ? 'CONSTRUCT' : 'CALL', status, target: status === 'RESOLVED' ? callee.target : null, reason: isDynamicImport ? 'DYNAMIC_IMPORT_CALL' : isEval ? 'EVAL_OR_FUNCTION_CONSTRUCTOR' : callee.reason });
      }
    }
    if (node.type === 'ImportExpression') {
      const spec = node.source.type === 'Literal' ? node.source.value : null;
      const resolved = resolveLocal(root, file, spec);
      edges.push({ caller: '<module>', callee: spec, from: file, line: node.loc.start.line, kind: 'DYNAMIC_IMPORT', status: spec === null ? 'DYNAMIC' : resolved.status, target: resolved.target, reason: spec === null ? 'NON_LITERAL_DYNAMIC_IMPORT' : 'LITERAL_DYNAMIC_IMPORT' });
    }
    if (node.type === 'CallExpression' && node.callee.type === 'MemberExpression') {
      const method = staticKey(node.callee.property);
      if (['addEventListener','removeEventListener','on','once','then','catch','finally','setTimeout','setInterval','queueMicrotask'].includes(method)) {
        const callback = node.arguments[method === 'then' || method === 'catch' || method === 'finally' ? 0 : method === 'addEventListener' ? 1 : 0];
        if (callback) {
          const cb = callback.type === 'Identifier' ? describeCallee(callback, scope) : callback.type === 'ArrowFunctionExpression' || callback.type === 'FunctionExpression' ? { status: 'RESOLVED', target: file, symbol: `<callback@${callback.loc.start.line}>`, reason: 'INLINE_CALLBACK' } : { status: 'DYNAMIC', target: null, symbol: null, reason: 'CALLBACK_VALUE_NOT_STATIC' };
          edges.push({ caller: '<event-or-callback-registration>', callee: cb.symbol ?? null, from: file, line: node.loc.start.line, kind: 'CALLBACK_REGISTRATION', status: cb.status, target: cb.status === 'RESOLVED' ? cb.target : null, reason: cb.reason });
        }
      }
    }
  });
  for (const edge of edges) {
    if (edge.status !== 'RESOLVED') {
      issues.push({
        file,
        line: edge.line,
        status: edge.status,
        reason: edge.reason,
        callee: edge.callee
      });
    }
  }
  return { file, source_sha256: sha256(source), parse_status: 'PARSED', imports: Object.fromEntries(imports), exports: Object.fromEntries(exports), edges, issues };
}

export function buildReport({ root = process.cwd(), expectedCommit = null } = {}) {
  root = path.resolve(root);
  const commit = execFileSync('git', ['-C', root, 'rev-parse', 'HEAD'], { encoding: 'utf8' }).trim();
  if (expectedCommit && commit !== expectedCommit) throw new Error(`Commit mismatch: expected ${expectedCommit}, found ${commit}`);
  const tracked = execFileSync('git', ['-C', root, 'ls-files', '-z'], { encoding: 'utf8' }).split('\0').filter(Boolean).filter(f => EXT.has(path.posix.extname(f)));
  const modules = {}; const allEdges = []; const issues = [];
  for (const file of tracked) {
    const source = fs.readFileSync(path.join(root, file), 'utf8');
    const parsed = parseSource(source, file);
    if (parsed.status !== 'PARSED') { modules[file] = { file, parse_status: parsed.status, parse_error: parsed.error, edges: [], issues: [{ file, status: 'UNSUPPORTED', reason: 'PARSE_FAILURE' }] }; issues.push(...modules[file].issues); continue; }
    const result = analyzeModule(file, source, parsed.ast, root, tracked);
    modules[file] = result; allEdges.push(...result.edges); issues.push(...result.issues);
  }
  const counts = Object.fromEntries(['RESOLVED','UNRESOLVED','DYNAMIC','UNSUPPORTED'].map(s => [s, allEdges.filter(e => e.status === s).length]));
  return { schema: 'HCM_JAVASCRIPT_CALLER_GRAPH_V3', source_commit: commit, parser: { name: 'Acorn', version: acornVersion }, files_scanned: tracked.length, edge_count: allEdges.length, status_counts: counts, status: issues.length ? 'REVIEW_REQUIRED' : 'STATIC_SCAN_COMPLETED_WITH_LIMITATIONS', modules, edges: allEdges, issues, limitations: [
    'Static AST approximation only; not a complete runtime call graph or proof of reachability.',
    'Member dispatch through objects, prototypes, this/super, proxies, reflection, computed properties and monkey-patching is not resolved; such cases remain DYNAMIC.',
    'Callbacks are recorded at recognized registration sites; actual event dispatch/order and callback execution are not established.',
    'Import bindings identify local module targets, but exported-symbol compatibility and re-export propagation are not fully validated.',
    'External packages, built-ins, generated code, bundler transforms, TypeScript, JSX, eval strings and runtime-loaded modules are outside scope.',
    'UNRESOLVED means no supported static target was found; it does not prove a missing implementation.'
  ] };
}

function main() {
  const args = process.argv.slice(2); const value = key => { const i = args.indexOf(key); return i < 0 ? null : args[i + 1]; };
  const root = path.resolve(value('--root') ?? '.');
  const report = buildReport({ root, expectedCommit: value('--expected-commit') });
  const output = path.resolve(root, value('--json-out') ?? 'artifacts/javascript_caller_graph_audit_v3.json');
  fs.mkdirSync(path.dirname(output), { recursive: true });
  fs.writeFileSync(output, JSON.stringify(report, null, 2) + '\n');
  console.log(JSON.stringify({ source_commit: report.source_commit, status: report.status, files_scanned: report.files_scanned, edge_count: report.edge_count, status_counts: report.status_counts, issue_count: report.issues.length }, null, 2));
}
if (process.argv[1] && import.meta.url === new URL(`file://${path.resolve(process.argv[1])}`).href) main();
