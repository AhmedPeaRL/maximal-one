#!/usr/bin/env python3
"""Bounded HTML/JavaScript entrypoint and dependency inventory for HCM review.

This is an auditable lexical inventory, not a complete ECMAScript semantic analyzer.
Every emitted dependency edge includes a source file, line, classification, and reason.
"""
from __future__ import annotations
import argparse, html.parser, json, re, sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {'.git', 'node_modules', '.venv', '__pycache__'}
NODE_BUILTINS = set('''_http_agent _http_client _http_common _http_incoming _http_outgoing _http_server _stream_duplex _stream_passthrough _stream_readable _stream_transform _stream_wrap _stream_writable _tls_common _tls_wrap assert assert/strict async_hooks buffer child_process cluster console constants crypto dgram diagnostics_channel dns dns/promises domain events fs fs/promises http http2 https module net os path path/posix path/win32 perf_hooks process punycode querystring readline readline/promises repl stream stream/consumers stream/promises stream/web string_decoder sys timers timers/promises tls trace_events tty url util util/types v8 vm wasi worker_threads zlib'''.split())

class HTMLRefs(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.edges=[]; self.inline=[]; self._script=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); line=self.getpos()[0]
        if tag.lower() == 'script':
            typ=(a.get('type') or '').lower()
            self._script={'src':a.get('src'),'type':typ,'line':line,'parts':[]}
            if a.get('src'):
                self.edges.append((line,'script-src',a['src']))
        for attr in ('href','src','poster','data','action','formaction','manifest','cite'):
            if attr in a and not (tag.lower()=='script' and attr=='src'):
                val=a[attr]
                if val: self.edges.append((line,f'{tag.lower()}-{attr}',val))
    def handle_data(self, data):
        if self._script is not None and not self._script['src']:
            self._script['parts'].append(data)
    def handle_endtag(self, tag):
        if tag.lower()=='script' and self._script is not None:
            s=self._script
            js_types={'','module','text/javascript','application/javascript'}
            if not s['src'] and s['type'] in js_types and ''.join(s['parts']).strip():
                self.inline.append((s['line'],s['type'],''.join(s['parts'])))
            self._script=None

def classify_local(source: Path, spec: str, line: int, kind: str, *, dynamic=False):
    raw=spec.strip()
    if dynamic:
        result=edge(source,line,kind,raw,'DYNAMIC','Runtime-computed or deferred loading expression; execution timing or target selection is dynamic.')
        u=urlsplit(raw)
        if not u.scheme and not u.netloc and (u.path.startswith(('./','../','/'))):
            dyn_path=unquote(u.path)
            if dyn_path.startswith('/maximal-one/'): dyn_path=dyn_path[len('/maximal-one/'):]
            elif dyn_path.startswith('/'): dyn_path=dyn_path.lstrip('/')
            candidate=(ROOT/dyn_path).resolve() if raw.startswith('/') else (source.parent/dyn_path).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
                if candidate.is_file(): result['resolved_target']=candidate.relative_to(ROOT).as_posix()
                elif candidate.is_dir() and (candidate/'index.html').is_file(): result['resolved_target']=(candidate/'index.html').relative_to(ROOT).as_posix()
            except ValueError: pass
        return result
    if raw.startswith(('data:','mailto:','tel:','javascript:')) or raw.startswith('#'):
        return None
    u=urlsplit(raw)
    if u.scheme or u.netloc:
        return edge(source,line,kind,raw,'UNRESOLVED','External URL is outside the repository-local dependency graph.')
    path=unquote(u.path)
    if not path:
        return None
    if path == '/':
        path = ''
    elif path.startswith('/maximal-one/'):
        path = path[len('/maximal-one/'): ]
    if path.startswith('/'):
        candidate=(ROOT / path.lstrip('/')).resolve()
    else:
        candidate=(source.parent / path).resolve()
    try: candidate.relative_to(ROOT.resolve())
    except ValueError:
        return edge(source,line,kind,raw,'UNRESOLVED','Resolved path escapes repository root.')
    options=[candidate]
    if candidate.is_dir(): options.append(candidate/'index.html')
    elif candidate.suffix=='':
        options.extend(candidate.with_suffix(ext) for ext in ('.js','.mjs','.cjs','.json','.css','.html'))
        options.append(candidate/'index.html')
    found=next((p for p in options if p.is_file()),None)
    if found:
        result=edge(source,line,kind,raw,'RESOLVED',f'Repository target exists: {found.relative_to(ROOT).as_posix()}.')
        result['resolved_target']=found.relative_to(ROOT).as_posix()
        return result
    result=edge(source,line,kind,raw,'UNRESOLVED','Local target does not exist at this exact commit.')
    result['resolved_target']=None
    return result

def edge(source,line,kind,target,status,reason):
    return {'source':source.relative_to(ROOT).as_posix() if source.is_relative_to(ROOT) else str(source),
            'line':line,'kind':kind,'target':target,'classification':status,'reason':reason}

def strip_comments_preserve_lines(text):
    # Lightweight masking of comments and strings is deliberately not presented as a full JS parser.
    return text

IMPORT_RE=re.compile(r'''\b(?:import\s+(?:[^;\n]*?\s+from\s*)?|export\s+[^;\n]*?\s+from\s*)['"]([^'"]+)['"]''')
SIDE_IMPORT_RE=re.compile(r'''\bimport\s*['"]([^'"]+)['"]''')
DYNAMIC_IMPORT_RE=re.compile(r'''\bimport\s*\((.*?)\)''',re.S)
REQUIRE_RE=re.compile(r'''\brequire\s*\((.*?)\)''',re.S)
WORKER_RE=re.compile(r'''\bnew\s+(?:Worker|SharedWorker)\s*\((.*?)\)''',re.S)
SW_RE=re.compile(r'''\bserviceWorker\s*\.\s*register\s*\((.*?)\)''',re.S)
IMPORTSCRIPTS_RE=re.compile(r'''\bimportScripts\s*\((.*?)\)''',re.S)
LITERAL_RE=re.compile(r'''^\s*(['"])(.*?)\1\s*(?:,.*)?$''',re.S)

def line_at(text, offset): return text.count('\n',0,offset)+1

def is_node_builtin(spec):
    s=spec.removeprefix('node:')
    return s in NODE_BUILTINS

def js_spec_edge(source,text,offset,kind,expr,force_dynamic=False,base_line=1):
    m=LITERAL_RE.match(expr)
    if not m:
        return edge(source,line_at(text,offset)+base_line-1,kind,expr.strip(),'DYNAMIC','Specifier is computed or not a single string literal.')
    spec=m.group(2)
    if is_node_builtin(spec):
        result=edge(source,line_at(text,offset)+base_line-1,kind,spec,'RESOLVED','Recognized Node.js built-in; resolved in Node, not a browser module.')
        result['resolved_target']='node:'+spec.removeprefix('node:')
        return result
    if spec.startswith(('./','../','/')):
        e=classify_local(source,spec,line_at(text,offset)+base_line-1,kind,dynamic=force_dynamic)
        if force_dynamic and e and e['classification']=='DYNAMIC':
            e['reason']='Literal target is known, but loading occurs through a dynamic runtime import.'
        return e
    return edge(source,line_at(text,offset)+base_line-1,kind,spec,'UNRESOLVED','Bare package specifier is not a Node built-in and no package-resolution manifest was established.')

def scan_js(source,text,base_line=1):
    out=[]
    for rx,kind in [(IMPORT_RE,'static-import-or-reexport'),(SIDE_IMPORT_RE,'side-effect-import')]:
        for m in rx.finditer(text):
            # Avoid duplicate side-effect import edges captured by the broader expression.
            if kind=='side-effect-import' and IMPORT_RE.search(m.group(0)): continue
            e=js_spec_edge(source,text,m.start(),kind,"'"+m.group(1)+"'",base_line=base_line)
            if e: out.append(e)
    for rx,kind,dyn in [(DYNAMIC_IMPORT_RE,'dynamic-import',True),(REQUIRE_RE,'commonjs-require',False),
                        (WORKER_RE,'worker-or-shared-worker',False),(SW_RE,'service-worker-register',False),
                        (IMPORTSCRIPTS_RE,'importScripts',False),(re.compile(r'''\bfetch\s*\((.*?)\)''',re.S),'fetch-local-resource',False),
                        (re.compile(r'''\bloadLocalJSON\s*\((.*?)\)''',re.S),'local-data-loader',False)]:
        for m in rx.finditer(text):
            expr=m.group(1).split(',',1)[0].strip()
            e=js_spec_edge(source,text,m.start(),kind,expr,force_dynamic=dyn,base_line=base_line)
            if e: out.append(e)
    return out

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',default='artifacts/browser-entry-graph.json'); args=ap.parse_args()
    html_files=sorted(p for pattern in ('*.html','*.htm') for p in ROOT.rglob(pattern) if not any(x in SKIP_DIRS for x in p.parts))
    js_files=sorted(p for pattern in ('*.js','*.mjs','*.cjs') for p in ROOT.rglob(pattern) if not any(x in SKIP_DIRS for x in p.parts))
    entries=[]; edges=[]; scan_failures=[]
    for p in html_files:
        rel=p.relative_to(ROOT).as_posix(); entries.append({'path':rel,'type':'html-document'})
        parser=HTMLRefs()
        try: parser.feed(p.read_text(encoding='utf-8',errors='replace'))
        except Exception as exc: scan_failures.append({'path':rel,'error':str(exc)}); continue
        for line,kind,target in parser.edges:
            e=classify_local(p,target,line,kind)
            if e: edges.append(e)
        for line,typ,body in parser.inline:
            label=f'{rel}#inline-script@{line}'
            entries.append({'path':label,'type':'inline-module' if typ=='module' else 'inline-script'})
            virtual=ROOT/rel
            for e in scan_js(virtual,body,base_line=line):
                e['source']=label; edges.append(e)
    for p in js_files:
        rel=p.relative_to(ROOT).as_posix()
        entries.append({'path':rel,'type':'javascript-file'})
        try: edges.extend(scan_js(p,p.read_text(encoding='utf-8',errors='replace')))
        except Exception as exc: scan_failures.append({'path':rel,'error':str(exc)})
    css_files=sorted(p for p in ROOT.rglob('*.css') if not any(x in SKIP_DIRS for x in p.parts))
    for p in css_files:
        text_css=p.read_text(encoding='utf-8',errors='replace')
        for rx,kind in [(re.compile(r'''@import\s+(?:url\()?\s*['\"]([^'\"]+)['\"]''',re.I),'css-import'),
                         (re.compile(r'''url\(\s*['\"]?([^'\")]+)''',re.I),'css-url')]:
            for m in rx.finditer(text_css):
                e=classify_local(p,m.group(1).strip(),line_at(text_css,m.start()),kind)
                if e: edges.append(e)
    # Deduplicate identical lexical edges while preserving source line.
    unique=[]; seen=set()
    for e in edges:
        key=(e['source'],e['line'],e['kind'],e['target'])
        if key not in seen: seen.add(key); unique.append(e)
    # Build a conservative browser-reachability closure from HTML script roots.
    adjacency={}
    consumers={}
    roots=[]
    for e in unique:
        target=e.get('resolved_target')
        if target and not target.startswith('node:'):
            if target.endswith(('.js','.mjs','.cjs')):
                consumers.setdefault(target,[]).append({'source':e['source'],'line':e['line'],'kind':e['kind'],'classification':e['classification']})
            if e['source'].endswith(('.html','.htm')) and e['kind']=='script-src': roots.append(target)
            elif '#inline-script@' in e['source'] or '#inline-module@' in e['source']:
                roots.append(target)
            if e['source'].endswith(('.js','.mjs','.cjs')):
                adjacency.setdefault(e['source'],[]).append(target)
    reachable=set(); pending=list(roots)
    while pending:
        current=pending.pop()
        if current in reachable: continue
        reachable.add(current)
        pending.extend(adjacency.get(current,[]))
    autonomous_consumers=consumers.get('core/autonomous_orchestrator.js',[])
    autonomous_status='BROWSER_REACHABLE' if 'core/autonomous_orchestrator.js' in reachable else 'NOT_BROWSER_REACHABLE_IN_STATIC_GRAPH'
    counts={s:sum(e['classification']==s for e in unique) for s in ('RESOLVED','UNRESOLVED','DYNAMIC')}
    report={'schema':'HCM_BROWSER_ENTRY_GRAPH_V1','analysis_mode':'bounded lexical inventory; not a complete semantic/runtime call graph',
      'source_commit':__import__('os').environ.get('GITHUB_SHA','LOCAL_UNCOMMITTED'),
      'html_file_count':len(html_files),'javascript_file_count':len(js_files),'css_file_count':len(css_files),'entrypoint_count':len(entries),
      'edge_count':len(unique),'classification_counts':counts,'scan_failures':scan_failures,
      'entrypoints':entries,'browser_script_roots':sorted(set(roots)),'browser_reachable_javascript_files':sorted(reachable),
      'javascript_consumer_index':consumers,'autonomous_orchestrator':{'status':autonomous_status,'consumers':autonomous_consumers},'edges':unique,
      'limitations':['JavaScript parsing is lexical/regex-based, not a complete ECMAScript AST.','Reflection, computed property access, generated code, bundler aliases, package exports, and environment-dependent resolution may remain unresolved.','A RESOLVED Node built-in is not browser-compatible merely because Node resolves it.','Reachability is a static closure from HTML script roots; computed loading and runtime injection can be missed.' ,'A discovered edge is not proof that the edge executes at runtime.','Lexical matching can over- or under-count references; inspect each emitted edge and source context.']}
    out=ROOT/args.output; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'output':str(out.relative_to(ROOT)),'html_files':len(html_files),'javascript_files':len(js_files),'entrypoints':len(entries),'edges':len(unique),'classification_counts':counts,'scan_failures':len(scan_failures)},indent=2))
    return 1 if scan_failures else 0
if __name__=='__main__': raise SystemExit(main())
