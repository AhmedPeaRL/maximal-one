#!/usr/bin/env python3
"""Bounded browser-entry/dependency inventory. Lexical, not a semantic JS call graph."""
from __future__ import annotations
import argparse, html.parser, json, os, re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'.git', 'node_modules', '.venv', '__pycache__'}
NODE_BUILTINS = set('''_http_agent _http_client _http_common _http_incoming _http_outgoing _http_server _stream_duplex _stream_passthrough _stream_readable _stream_transform _stream_wrap _stream_writable _tls_common _tls_wrap assert assert/strict async_hooks buffer child_process cluster console constants crypto dgram diagnostics_channel dns dns/promises domain events fs fs/promises http http2 https module net os path path/posix path/win32 perf_hooks process punycode querystring readline readline/promises repl stream stream/consumers stream/promises stream/web string_decoder sys timers timers/promises tls trace_events tty url util util/types v8 vm wasi worker_threads zlib test test/reporters test/mock'''.split())

class HTMLRefs(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.edges=[]; self.inline=[]; self.script=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); line=self.getpos()[0]
        if tag.lower()=='script':
            typ=(a.get('type') or '').lower(); self.script={'src':a.get('src'),'type':typ,'line':line,'parts':[]}
            if a.get('src'): self.edges.append((line,'script-src',a['src']))
        for attr in ('href','src','poster','data','action','formaction','manifest','cite'):
            if attr in a and not (tag.lower()=='script' and attr=='src') and a[attr]:
                self.edges.append((line,f'{tag.lower()}-{attr}',a[attr]))
    def handle_data(self, data):
        if self.script is not None and not self.script['src']: self.script['parts'].append(data)
    def handle_endtag(self, tag):
        if tag.lower()=='script' and self.script is not None:
            s=self.script
            if not s['src'] and s['type'] in {'','module','text/javascript','application/javascript'} and ''.join(s['parts']).strip():
                self.inline.append((s['line'],s['type'],''.join(s['parts'])))
            self.script=None

def edge(source,line,kind,target,status,reason):
    try: src=source.relative_to(ROOT).as_posix()
    except ValueError: src=str(source)
    return {'source':src,'line':line,'kind':kind,'target':target,'classification':status,'reason':reason}

def line_at(text, offset): return text.count('\n',0,offset)+1

def classify_local(source: Path, spec: str, line: int, kind: str, dynamic=False):
    raw=spec.strip(); u=urlsplit(raw)
    if dynamic:
        out=edge(source,line,kind,raw,'DYNAMIC','Computed or deferred target; runtime selection is not statically known.')
        if not u.scheme and not u.netloc and u.path.startswith(('./','../','/')):
            path=unquote(u.path)
            if path.startswith('/maximal-one/'): path=path[len('/maximal-one/'):]
            elif path.startswith('/'): path=path.lstrip('/')
            candidate=(ROOT/path).resolve() if u.path.startswith('/') else (source.parent/path).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
                if candidate.is_file(): out['resolved_target']=candidate.relative_to(ROOT).as_posix()
                elif candidate.is_dir() and (candidate/'index.html').is_file(): out['resolved_target']=(candidate/'index.html').relative_to(ROOT).as_posix()
            except ValueError: pass
        return out
    if raw.startswith(('data:','mailto:','tel:','javascript:','blob:')) or raw.startswith('#'): return None
    if u.scheme or u.netloc:
        return edge(source,line,kind,raw,'UNRESOLVED','External URL; not a repository-local file. No network request was made by this inventory.')
    path=unquote(u.path)
    if not path: return None
    if path.startswith('/maximal-one/'): path=path[len('/maximal-one/'):]
    if path.startswith('/'): candidate=(ROOT/path.lstrip('/')).resolve()
    else: candidate=(source.parent/path).resolve()
    try: candidate.relative_to(ROOT.resolve())
    except ValueError: return edge(source,line,kind,raw,'UNRESOLVED','Resolved path escapes repository root.')
    options=[candidate]
    if candidate.is_dir(): options.append(candidate/'index.html')
    elif candidate.suffix=='':
        options.extend(candidate.with_suffix(ext) for ext in ('.js','.mjs','.cjs','.json','.css','.html'))
        options.append(candidate/'index.html')
    found=next((p for p in options if p.is_file()),None)
    if found:
        out=edge(source,line,kind,raw,'RESOLVED',f'Repository target exists: {found.relative_to(ROOT).as_posix()}.')
        out['resolved_target']=found.relative_to(ROOT).as_posix(); return out
    out=edge(source,line,kind,raw,'UNRESOLVED','Local target does not exist at this exact commit.')
    out['resolved_target']=None; return out

IMPORT_RE=re.compile(r'''\b(?:import\s+(?:[^;\n]*?\s+from\s*)?|export\s+[^;\n]*?\s+from\s*)['"]([^'"]+)['"]''')
SIDE_IMPORT_RE=re.compile(r'''\bimport\s*['"]([^'"]+)['"]''')
DYNAMIC_RE=re.compile(r'''\bimport\s*\((.*?)\)''',re.S)
CALLS=[(re.compile(r'''\brequire\s*\((.*?)\)''',re.S),'commonjs-require',False),(re.compile(r'''\bnew\s+(?:Worker|SharedWorker)\s*\((.*?)\)''',re.S),'worker-or-shared-worker',False),(re.compile(r'''\bserviceWorker\s*\.\s*register\s*\((.*?)\)''',re.S),'service-worker-register',False),(re.compile(r'''\bimportScripts\s*\((.*?)\)''',re.S),'importScripts',False),(re.compile(r'''\bfetch\s*\((.*?)\)''',re.S),'fetch-local-resource',False),(re.compile(r'''\bloadLocalJSON\s*\((.*?)\)''',re.S),'local-data-loader',False)]
LITERAL=re.compile(r'''^\s*(['"])(.*?)\1\s*(?:,.*)?$''',re.S)

def js_edge(source,text,offset,kind,expr,force_dynamic=False,base_line=1):
    ln=line_at(text,offset)+base_line-1; m=LITERAL.match(expr)
    if not m: return edge(source,ln,kind,expr.strip(),'DYNAMIC','Specifier is computed or is not a single string literal.')
    spec=m.group(2); u=urlsplit(spec)
    if kind in {'fetch-local-resource','local-data-loader'}:
        return classify_local(source,spec,ln,kind,dynamic=force_dynamic)
    if spec.startswith('node:') or spec in NODE_BUILTINS:
        name=spec.removeprefix('node:')
        out=edge(source,ln,kind,spec,'RESOLVED','Recognized Node.js built-in; resolution in Node does not imply browser compatibility.')
        out['resolved_target']='node:'+name; return out
    if spec.startswith(('./','../','/')): return classify_local(source,spec,ln,kind,dynamic=force_dynamic)
    if u.scheme or u.netloc: return edge(source,ln,kind,spec,'UNRESOLVED','External URL; not a repository-local module.')
    return edge(source,ln,kind,spec,'UNRESOLVED','Bare package specifier; no package-resolution manifest was established.')

def scan_js(source,text,base_line=1):
    out=[]
    for rx,kind in ((IMPORT_RE,'static-import-or-reexport'),(SIDE_IMPORT_RE,'side-effect-import')):
        for m in rx.finditer(text):
            if kind=='side-effect-import' and IMPORT_RE.search(m.group(0)): continue
            e=js_edge(source,text,m.start(),kind,"'"+m.group(1)+"'",base_line=base_line)
            if e: out.append(e)
    for m in DYNAMIC_RE.finditer(text):
        e = js_edge(
            source,
            text,
            m.start(),
            "dynamic-import",
            m.group(1),
            False,
            base_line
        )

        if e and e["classification"] == "RESOLVED":
            e["reason"] = (
                "Literal dynamic-import target exists: "
                f"{e.get('resolved_target')}; "
                "invocation/execution is not established."
            )

        if e:
            out.append(e)
    for rx,kind,dyn in CALLS:
        for m in rx.finditer(text):
            expr=m.group(1).split(',',1)[0].strip(); e=js_edge(source,text,m.start(),kind,expr,dyn,base_line)
            if e: out.append(e)
    return out

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',default='artifacts/browser-runtime/browser-entry-graph.json'); a=ap.parse_args()
    htmls=sorted(p for ext in ('*.html','*.htm') for p in ROOT.rglob(ext) if not any(x in SKIP for x in p.parts))
    jss=sorted(p for ext in ('*.js','*.mjs','*.cjs') for p in ROOT.rglob(ext) if not any(x in SKIP for x in p.parts))
    csss=sorted(p for p in ROOT.rglob('*.css') if not any(x in SKIP for x in p.parts))
    entries=[]; edges=[]; failures=[]
    for p in htmls:
        rel=p.relative_to(ROOT).as_posix(); entries.append({'path':rel,'type':'html-document'}); parser=HTMLRefs()
        try: parser.feed(p.read_text(encoding='utf-8',errors='replace'))
        except Exception as exc: failures.append({'path':rel,'error':str(exc)}); continue
        for ln,kind,target in parser.edges:
            e=classify_local(p,target,ln,kind)
            if e: edges.append(e)
        for ln,typ,body in parser.inline:
            label=f'{rel}#inline-script@{ln}'; entries.append({'path':label,'type':'inline-module' if typ=='module' else 'inline-script'})
            for e in scan_js(ROOT/rel,body,ln): e['source']=label; edges.append(e)
    for p in jss:
        entries.append({'path':p.relative_to(ROOT).as_posix(),'type':'javascript-file'})
        try: edges.extend(scan_js(p,p.read_text(encoding='utf-8',errors='replace')))
        except Exception as exc: failures.append({'path':str(p),'error':str(exc)})
    for p in csss:
        txt=p.read_text(encoding='utf-8',errors='replace')
        for rx,kind in ((re.compile(r'''@import\s+(?:url\()?\s*['"]([^'"]+)['"]''',re.I),'css-import'),(re.compile(r'''url\(\s*['"]?([^'")]+)''',re.I),'css-url')):
            for m in rx.finditer(txt):
                e=classify_local(p,m.group(1).strip(),line_at(txt,m.start()),kind)
                if e: edges.append(e)
    unique=[]; seen=set()
    for e in edges:
        k=(e['source'],e['line'],e['kind'],e['target'])
        if k not in seen: seen.add(k); unique.append(e)
    consumers={}; adjacency={}; roots=[]
    for e in unique:
        t=e.get('resolved_target')
        if t and not t.startswith('node:'):
            if t.endswith(('.js','.mjs','.cjs')): consumers.setdefault(t,[]).append({k:e[k] for k in ('source','line','kind','classification')})
            if e['source'].endswith(('.html','.htm')) and e['kind']=='script-src': roots.append(t)
            if '#inline-script@' in e['source'] or '#inline-module@' in e['source']: roots.append(t)
            if e['source'].endswith(('.js','.mjs','.cjs')): adjacency.setdefault(e['source'],[]).append(t)
    reachable=set(); todo=list(set(roots))
    while todo:
        cur=todo.pop()
        if cur in reachable: continue
        reachable.add(cur); todo.extend(adjacency.get(cur,[]))
    counts={s:sum(x['classification']==s for x in unique) for s in ('RESOLVED','UNRESOLVED','DYNAMIC')}
    auto=consumers.get('core/autonomous_orchestrator.js',[])
    report={'schema':'HCM_BROWSER_ENTRY_GRAPH_V2','analysis_mode':'bounded lexical inventory; not a complete semantic/runtime call graph','source_commit':os.environ.get('GITHUB_SHA','LOCAL_UNCOMMITTED'),'html_file_count':len(htmls),'javascript_file_count':len(jss),'css_file_count':len(csss),'entrypoint_count':len(entries),'edge_count':len(unique),'classification_counts':counts,'scan_failures':failures,'entrypoints':entries,'browser_script_roots':sorted(set(roots)),'browser_reachable_javascript_files':sorted(reachable),'javascript_consumer_index':consumers,'autonomous_orchestrator':{'status':'BROWSER_REACHABLE' if 'core/autonomous_orchestrator.js' in reachable else 'NOT_BROWSER_REACHABLE_IN_STATIC_GRAPH','consumers':auto},'edges':unique,'limitations':['Lexical/regex analysis, not a complete ECMAScript AST or semantic call graph.','Reflection, computed properties/paths, generated code, runtime injection, bundler aliases and environment-dependent loading may be missed.','RESOLVED means a repository target exists, not that it executes or is browser-compatible.','External fetch URLs are recorded as UNRESOLVED external references, not local files or bare packages.','A discovered edge is not proof that it executes at runtime.','All emitted UNRESOLVED and DYNAMIC edges require source-context review.']}
    out=ROOT/a.output; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    try: out_label=str(out.relative_to(ROOT))
    except ValueError: out_label=str(out)
    print(json.dumps({'output':out_label,'html':len(htmls),'javascript':len(jss),'css':len(csss),'edges':len(unique),'classification_counts':counts,'scan_failures':len(failures)},indent=2))
    return 1 if failures else 0
if __name__=='__main__': raise SystemExit(main())
