import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {parse} from 'acorn';
import {version as acornVersion} from 'acorn';

const REQUIRED='8.19.0';
const hash=x=>createHash('sha256').update(x).digest('hex');
const ext=new Set(['.js','.mjs','.cjs']);
function parseFile(source,file){
  try{
    const ast=parse(source,{ecmaVersion:'latest',sourceType:'module',locations:true,allowHashBang:true});
    const imports=[],exports=[],stars=[],cjs=[],dynamic=[];
    function walk(n){if(!n||typeof n!=='object')return;
      if(n.type==='ImportDeclaration')imports.push({kind:'import',specifier:n.source.value,names:n.specifiers.map(s=>s.type==='ImportDefaultSpecifier'?'default':s.type==='ImportNamespaceSpecifier'?'*':s.imported.name),line:n.loc.start.line});
      if(n.type==='ExportNamedDeclaration'){
        if(n.source)imports.push({kind:'reexport',specifier:n.source.value,names:n.specifiers.map(s=>s.local.name),exported:n.specifiers.map(s=>s.exported.name),line:n.loc.start.line});
        else if(n.declaration){if(n.declaration.id?.name)exports.push({name:n.declaration.id.name,kind:'local',line:n.loc.start.line});for(const d of n.declaration.declarations??[])if(d.id.type==='Identifier')exports.push({name:d.id.name,kind:'local',line:n.loc.start.line});}
        else for(const s of n.specifiers)exports.push({name:s.exported.name,kind:'local-binding',local:s.local.name,line:n.loc.start.line});
      }
      if(n.type==='ExportDefaultDeclaration')exports.push({name:'default',kind:'default',line:n.loc.start.line});
      if(n.type==='ExportAllDeclaration'){if(n.exported)exports.push({name:n.exported.name,kind:'namespace-reexport',specifier:n.source.value,line:n.loc.start.line});else stars.push({specifier:n.source.value,line:n.loc.start.line});imports.push({kind:'star',specifier:n.source.value,names:['*'],line:n.loc.start.line});}
      if(n.type==='ImportExpression')dynamic.push({specifier:typeof n.source.value==='string'?n.source.value:null,line:n.loc.start.line});
      if(n.type==='CallExpression'&&n.callee.type==='Identifier'&&n.callee.name==='require')cjs.push({specifier:n.arguments[0]?.type==='Literal'&&typeof n.arguments[0].value==='string'?n.arguments[0].value:null,line:n.loc.start.line});
      for(const [k,v] of Object.entries(n)){if(['loc','start','end'].includes(k))continue;if(Array.isArray(v))v.forEach(walk);else if(v&&typeof v==='object')walk(v);}
    }walk(ast);return {parse_status:'PARSED',imports,exports,stars,cjs,dynamic};
  }catch(e){return {parse_status:'PARSE_FAILED',parse_error:`${e.name}: ${e.message}`,imports:[],exports:[],stars:[],cjs:[],dynamic:[]};}
}
function resolve(root,from,spec){if(!spec?.startsWith('.'))return {status:'UNSUPPORTED',target:null};const b=path.posix.normalize(path.posix.join(path.posix.dirname(from),spec));const cs=[b,...(!path.posix.extname(b)?[b+'.js',b+'.mjs',b+'.cjs',b+'/index.js']:[])];for(const c of cs){const a=path.resolve(root,c);if(a.startsWith(path.resolve(root)+path.sep)&&fs.existsSync(a)&&fs.statSync(a).isFile())return {status:'RESOLVED',target:c};}return {status:'UNRESOLVED',target:null};}
function main(){if(acornVersion!==REQUIRED)throw Error(`Acorn ${REQUIRED} required; found ${acornVersion}`);const a=process.argv.slice(2),v=k=>{const i=a.indexOf(k);return i<0?null:a[i+1]};const root=path.resolve(v('--root')??'.'),expected=v('--expected-commit');const commit=execFileSync('git',['-C',root,'rev-parse','HEAD'],{encoding:'utf8'}).trim();if(expected&&commit!==expected)throw Error(`Commit mismatch: ${commit}`);const tracked=execFileSync('git',['-C',root,'ls-files','-z'],{encoding:'utf8'}).split('\0').filter(Boolean).filter(f=>ext.has(path.posix.extname(f)));const modules={},edges=[],issues=[];for(const f of tracked){const src=fs.readFileSync(path.join(root,f),'utf8'),m=parseFile(src,f);m.source_sha256=hash(src);modules[f]=m;if(m.parse_status!=='PARSED')issues.push({file:f,status:'UNSUPPORTED',detail:m.parse_error});for(const x of [...m.imports,...m.cjs.map(z=>({...z,kind:'commonjs'})),...m.dynamic.map(z=>({...z,kind:'dynamic'}))]){const r=resolve(root,f,x.specifier);edges.push({from:f,line:x.line,kind:x.kind,specifier:x.specifier,...r});}}
const report={schema:'HCM_JS_MODULE_GRAPH_AUDIT_V2_DRAFT',source_commit:commit,acorn_version:acornVersion,files_scanned:tracked.length,modules,edges,issues,status:issues.length?'REVIEW_REQUIRED':'STATIC_SCAN_COMPLETED_WITH_LIMITATIONS',status_vocabulary:['RESOLVED','UNRESOLVED','AMBIGUOUS','UNSUPPORTED'],limitations:['Export graph propagation and semantic ambiguity analysis are not yet implemented in this draft.','Namespace member usage, CommonJS export-object contracts, package exports maps, TypeScript, JSX and bundler transforms are unsupported.','Static AST only; no module execution or runtime reachability claim.']};const out=path.resolve(root,v('--json-out')??'artifacts/javascript_module_graph_audit_v2.json');fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify({source_commit:commit,status:report.status,files:tracked.length,issues:issues.length},null,2));}
if(import.meta.url===`file://${process.argv[1]}`)main();
export {parseFile,resolve};
