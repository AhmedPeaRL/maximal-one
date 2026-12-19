#!/usr/bin/env python3
"""Read-only Chromium traversal; only local GET/HEAD requests are dispatched."""
from __future__ import annotations
import json, os, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from playwright.sync_api import sync_playwright
from link_crawl import collect_links, canonical_url

ROOT=Path(__file__).resolve().parents[2]
BASE_PATH='/maximal-one/'
ROUTES=['','public/one-click-proof.html','public/verify.html','orientation/','scientific/','docs/','core-scientific/simulation/']
ALLOWED_METHODS={'GET','HEAD'}

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT),**kwargs)
    def translate_path(self,path):
        parsed=urlsplit(path); raw=unquote(parsed.path)
        if raw.startswith(BASE_PATH): raw=raw[len(BASE_PATH):]
        elif raw=='/': raw=''
        candidate=(ROOT/raw.lstrip('/')).resolve()
        try: candidate.relative_to(ROOT.resolve())
        except ValueError: return str(ROOT/'__blocked_path__')
        return str(candidate)
    def do_GET(self):
        if urlsplit(self.path).path.endswith('/favicon.ico'):
            self.send_response(204); self.end_headers(); return
        super().do_GET()
    def do_HEAD(self):
        if urlsplit(self.path).path.endswith('/favicon.ico'):
            self.send_response(204); self.end_headers(); return
        super().do_HEAD()
    def log_message(self,*args): pass

def main():
    outdir=ROOT/'artifacts'/'browser-runtime'; outdir.mkdir(parents=True,exist_ok=True)
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler); threading.Thread(target=server.serve_forever,daemon=True).start()
    port=server.server_address[1]; origin=f'http://127.0.0.1:{port}'; base=origin+BASE_PATH
    report={'schema':'HCM_RUNTIME_LOCAL_CHROMIUM_READONLY_V2','source_commit':os.environ.get('GITHUB_SHA','LOCAL_UNCOMMITTED'),'branch':os.environ.get('GITHUB_REF_NAME','LOCAL'),'origin':origin,'policy':{'allowed_origin':origin,'allowed_methods':['GET','HEAD'],'external_requests':'blocked before dispatch','api_paths':'blocked before dispatch','writes':'not permitted'},'visited_routes':[],'seed_routes':[],'local_links_discovered':[],'local_links_followed':[],'external_links_discovered':[],'requests_allowed':[],'blocked_requests':[],'http_failures':[],'failed_requests':[],'console_errors':[],'page_errors':[],'controls_clicked':0,'api_requests_sent':0,'mutating_requests_sent':0,'external_requests_sent':0}
    errors=[]; browser=None
    try:
      with sync_playwright() as p:
        browser=p.chromium.launch(headless=True); context=browser.new_context()
        def guard(route):
          req=route.request; u=urlsplit(req.url); method=req.method.upper()
          local=(u.scheme=='http' and u.hostname=='127.0.0.1' and u.port==port)
          api=u.path.lower().startswith('/api/') or u.path.lower().endswith('/api')
          if not local or method not in ALLOWED_METHODS or api:
            reason='EXTERNAL_ORIGIN' if not local else ('API_PATH' if api else 'METHOD_NOT_ALLOWED')
            report['blocked_requests'].append({'url':req.url,'method':method,'reason':reason}); route.abort(); return
          report['requests_allowed'].append({'url':req.url,'method':method}); route.continue_()
        context.route('**/*',guard); page=context.new_page()
        page.on('console',lambda msg: report['console_errors'].append(msg.text) if msg.type=='error' else None)
        page.on('pageerror',lambda exc: report['page_errors'].append(str(exc)))
        page.on('requestfailed',lambda req: report['failed_requests'].append({'url':req.url,'method':req.method,'failure':req.failure}))
        page.on('response',lambda res: report['http_failures'].append({'url':res.url,'status':res.status}) if res.status>=400 else None)
        queue=[canonical_url(urljoin(base,r)) for r in ROUTES]; report['seed_routes']=list(queue); seen=set(); discovered=set(); external=set()
        while queue and len(seen)<200:
          url=queue.pop(0)
          if url in seen: continue
          seen.add(url)
          try:
            response=page.goto(url,wait_until='networkidle',timeout=20000); status=response.status if response else None
            report['visited_routes'].append({'url':url,'status':status,'title':page.title()})
            if status!=200: errors.append(f'Navigation did not return HTTP 200: {url} status={status}')
            if urlsplit(url).path.rstrip('/').endswith('/docs'):
              dashboard=page.locator('#status').inner_text(timeout=5000); report['dashboard_status_text']=dashboard
              if 'NOT AVAILABLE' not in dashboard or not ('Observations: 0' in dashboard or 'no observations' in dashboard.lower()): errors.append('Dashboard did not display expected no-observations / NOT AVAILABLE state.')
            hrefs=page.locator('a[href]').evaluate_all('(els)=>els.map(a=>a.href)')
            local,remote=collect_links(hrefs,origin,BASE_PATH,seen,queue); discovered.update(local); external.update(remote)
          except Exception as exc: errors.append(f'{url}: {exc}')
        report['local_links_discovered']=sorted(discovered)
        report['local_links_followed']=sorted(discovered.intersection(seen))
        report['external_links_discovered']=sorted(external)
        unvisited=sorted(discovered-seen)
        if unvisited: errors.append('Discovered same-origin links were not visited: '+', '.join(unvisited))
        if len(seen)>=200 and queue: errors.append('Traversal safety limit reached with queued routes remaining.')
        browser.close()
    finally: server.shutdown(); server.server_close()
    report['browser_version']=browser.version if browser else 'UNKNOWN'
    report['summary']={'visited_count':len(report['visited_routes']),'seed_route_count':len(report['seed_routes']),'local_link_discovered_count':len(report['local_links_discovered']),'local_link_followed_count':len(report['local_links_followed']),'allowed_request_count':len(report['requests_allowed']),'blocked_count':len(report['blocked_requests']),'http_failure_count':len(report['http_failures']),'failed_request_count':len(report['failed_requests']),'console_error_count':len(report['console_errors']),'page_error_count':len(report['page_errors']),'controls_clicked':0,'api_requests_sent':0,'mutating_requests_sent':0,'external_requests_sent':0}
    report['status']='PASS' if not errors and not report['http_failures'] and not report['failed_requests'] and not report['console_errors'] and not report['page_errors'] and not report['blocked_requests'] else 'REVIEW_REQUIRED'
    report['test_errors']=errors; (outdir/'browser-runtime-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report['summary']|{'status':report['status'],'test_errors':errors},indent=2)); return 0 if report['status']=='PASS' else 1
if __name__=='__main__': raise SystemExit(main())
