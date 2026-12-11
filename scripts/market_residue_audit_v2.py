from __future__ import annotations
import argparse, ast, hashlib, json, subprocess
from pathlib import Path
TERMS=('market_executor','EGX30','execution_enabled','market_executor.py')
EXCLUDED={'.git','.venv','venv','node_modules','__pycache__','artifacts'}
def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def py_refs(src:str):
 try:t=ast.parse(src)
 except SyntaxError as e:return None,f'SyntaxError:{e.lineno}:{e.msg}'
 out=[]
 for n in ast.walk(t):
  if isinstance(n,ast.Import):out += [{'line':n.lineno,'kind':'import','target':a.name} for a in n.names]
  elif isinstance(n,ast.ImportFrom):out.append({'line':n.lineno,'kind':'from','target':n.module or ''})
  elif isinstance(n,ast.Call):
   name=ast.unparse(n.func)
   if name in {'__import__','importlib.import_module','subprocess.run','subprocess.Popen','subprocess.call','subprocess.check_call','subprocess.check_output','os.system'}:out.append({'line':n.lineno,'kind':'call','target':name,'args':ast.unparse(n.args)})
 return out,None
def main():
 p=argparse.ArgumentParser();p.add_argument('--expected-sha',required=True);p.add_argument('--root',default='.');p.add_argument('--json-out',default='artifacts/market_residue_audit_v2.json');a=p.parse_args();root=Path(a.root).resolve();commit=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
 if commit!=a.expected_sha:raise SystemExit(f'commit mismatch: {commit}')
 tracked=subprocess.check_output(['git','-C',str(root),'ls-files','-z']).split(b'\0');records=[];errors=[]
 for raw in tracked:
  if not raw:continue
  rel=raw.decode();f=root/rel
  if not f.is_file() or any(x in EXCLUDED for x in Path(rel).parts):continue
  data=f.read_bytes()
  try:src=data.decode('utf-8')
  except UnicodeDecodeError:continue
  refs=[]
  if rel.endswith('.py'):
   refs,err=py_refs(src)
   if err:errors.append({'path':rel,'error':err});refs=[]
  lines=src.splitlines();hits=[]
  for term in TERMS:
   for i,line in enumerate(lines,1):
    if term.lower() in line.lower():
     if rel.startswith(('review/','docs/')):cls='HISTORICAL_ONLY'
     elif rel.endswith(('.json','.csv','.txt')):cls='SERIALIZED_EVIDENCE_ONLY'
     elif rel.endswith('market_executor.py') and ('disabled' in src.lower() or 'sys.exit(2)' in src):cls='PRESENT_FAIL_CLOSED'
     elif any(r.get('kind')=='call' for r in refs):cls='UNRESOLVED'
     else:cls='UNRESOLVED' # absence requires complete caller-resolution proof
     hits.append({'term':term,'line':i,'line_sha256':sha(line.encode()),'semantic_class':cls})
  if hits:
   for h in hits:h['hit_id']=sha(f'{commit}\0{rel}\0{h["line"]}\0{h["term"]}\0{h["line_sha256"]}'.encode())
   records.append({'path':rel,'file_sha256':sha(data),'hits':hits,'python_reference_scan':refs if rel.endswith('.py') else None})
 counts={}
 for r in records:
  for h in r['hits']:counts[h['semantic_class']]=counts.get(h['semantic_class'],0)+1
 report={'schema':'HCM_MARKET_RESIDUE_AUDIT_V2_DRAFT','source_commit':commit,'status':'REVIEW_REQUIRED' if records or errors else 'NO_MATCHES_WITHIN_SCANNED_SCOPE','hit_count':sum(len(r['hits']) for r in records),'classification_counts':counts,'parse_errors':errors,'records':records,'limitations':['Python AST reference inventory is not complete interprocedural call resolution.','JavaScript and workflow caller resolution are not implemented in this draft.','No absence or active-caller claim is inferred from a filename or text match.','No source code is executed.']}
 out=root/a.json_out;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:report[k] for k in ('source_commit','status','hit_count','classification_counts')},indent=2))
if __name__=='__main__':main()
