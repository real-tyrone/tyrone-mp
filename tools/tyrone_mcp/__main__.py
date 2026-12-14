"""Small MCP stdio server with bounded read-only tools and fixed validation command."""
from __future__ import annotations
import argparse, json, os, re, subprocess, sys
from pathlib import Path
from .index import Index,ROOT,cache_root,fetch_api,clip,VERSION

PROTOCOLS={'2024-11-05','2025-03-26','2025-06-18','2025-11-25'}
MAX_INPUT=1_000_000
S=lambda desc,**kw: {'type':'string','description':desc,**kw}
N=lambda desc,maxi=20,default=5: {'type':'integer','description':desc,'minimum':1,'maximum':maxi,'default':default}
source=S('Indexed source',enum=['tyrone','vanilla','docs','api',''],default='')
key=S('Exact identifier (no expression)')
kind=S('Category such as scripted_effects, journal_entries, localization, or leave empty',default='')

def spec(name,desc,props,required=()):
    return {'name':name,'description':desc,'inputSchema':{'type':'object','properties':props,'required':list(required),'additionalProperties':False},'annotations':{'readOnlyHint':True,'destructiveHint':False,'openWorldHint':False}}
TOOLS=[
 spec('refresh_index','Refresh the incremental index at task start and after edits; returns version and coverage.',{'force':{'type':'boolean','default':False,'description':'Re-read all indexed files only when cache freshness is in doubt.'}}),
 spec('lookup_definition','Exact definition or localization key lookup; preserves vanilla and mod candidates. Use kind to narrow or compare.',{'key':key,'kind':kind,'source':source,'limit':N('Maximum results',10)},['key']),
 spec('lookup_api','Exact trigger, effect, modifier, event target, scope, on_action, custom localization or getter in pinned API documentation.',{'key':key,'kind':S('API kind',enum=['effect','trigger','modifier','event_target','scope','on_action','custom_localization','datatype',''],default=''),'limit':N('Maximum results',8)},['key']),
 spec('find_references','Find lexical references or vanilla usage examples. Results may include declarations/comments.',{'key':key,'source':S('Source',enum=['tyrone','vanilla','docs','api'],default='tyrone'),'limit':N('Maximum hits',20,10),'offset':{'type':'integer','minimum':0,'maximum':100000,'default':0}},['key']),
 spec('search_examples','Retrieve relevant approved Golden Dataset, guide rules or vanilla pattern records, with evidence status.',{'query':S('Keywords or rule/example ID'),'category':S('Exact dataset category or empty',default=''),'collection':S('Record type',enum=['all','golden','pattern','rule'],default='all'),'limit':N('Maximum examples',6,4)},['query']),
 spec('read_source','Expand a bounded excerpt from a path returned by this index. No arbitrary filesystem access.',{'source':S('Indexed source',enum=['tyrone','vanilla','docs','api']),'path':S('Exact indexed relative path'),'start':N('First line',1000000,1),'count':N('Number of lines',60,30)},['source','path']),
 spec('lookup_asset','Find static asset paths by partial path or filename.',{'query':S('Path substring'),'limit':N('Maximum paths',20,10)},['query']),
 spec('validate_repository','Run unified full-snapshot regression validator once at completion. Uses owner-pinned trusted SHA; never creates or updates baseline.',{'mode':S('Snapshot',enum=['diff','staged','full'],default='diff')}),
 spec('get_validation_report','Read a page of the last report in this MCP session. New/worsened findings first.',{'offset':{'type':'integer','minimum':0,'maximum':1000000,'default':0},'limit':N('Maximum diagnostics',20,10)})]
SCHEMAS={s['name']:s['inputSchema'] for s in TOOLS}

def args_for(name,args):
    if name not in SCHEMAS:raise ValueError('Unknown tool')
    if not isinstance(args,dict):raise ValueError('Arguments must be an object')
    schema=SCHEMAS[name];props=schema['properties']
    if set(args)-set(props):raise ValueError('Unexpected argument')
    if set(schema['required'])-set(args):raise ValueError('Missing required argument')
    out={}
    for k,p in props.items():
        if k not in args and 'default' not in p:continue
        v=args.get(k,p.get('default'));t=p['type']
        if type(v) is not {'integer':int,'string':str,'boolean':bool}[t]:raise ValueError('Invalid type: '+k)
        if t=='integer' and not p['minimum']<=v<=p['maximum']:raise ValueError('Out of bounds: '+k)
        if t=='string' and (len(v)>500 or '\x00' in v):raise ValueError('String too long or invalid')
        if 'enum' in p and v not in p['enum']:raise ValueError('Invalid option: '+k)
        if k in schema['required'] and not v:raise ValueError('Empty required argument')
        out[k]=v
    return out

class Service:
    def __init__(self,index,game,timeout=900):
        self.idx=index;self.game=game;self.timeout=timeout;self.trusted=os.getenv('TYRONE_TRUSTED_REF','');self.status=None;self.report=None
    def refresh(self,force=False):self.status=self.idx.refresh(force);return self.status
    def call(self,name,args):
        a=args_for(name,args)
        if name=='refresh_index':return self.refresh(**a)
        if name=='validate_repository':return self.validate(**a)
        if name=='get_validation_report':return self.page(**a)
        if self.status is None:self.refresh()
        if name=='lookup_definition':result=self.idx.lookup(**a)
        elif name=='lookup_api':result=self.idx.lookup(source='api',**a)
        elif name=='find_references':result=self.idx.references(**a)
        elif name=='search_examples':result=self.idx.examples(**a)
        elif name=='read_source':result=self.idx.read(**a)
        elif name=='lookup_asset':result=self.idx.assets(**a)
        else:raise ValueError('Unknown tool')
        result['index_notes']=self.status['notes'];result['indexed_game_version']=self.status['version'];return result
    def validate(self,mode='diff'):
        self.report=None
        # No tool parameter can set paths, executable, trusted ref or suppressions.
        if mode!='full' and not re.fullmatch(r'[0-9a-fA-F]{40}|[0-9a-fA-F]{64}',self.trusted):return {'status':'incomplete','blockers':['Owner must supply immutable TYRONE_TRUSTED_REF before comparison.'],'note':'Do not choose or update the baseline yourself.'}
        cmd=[sys.executable,'-B','-m','tools.tyrone_lint','--'+mode,'--root',str(self.idx.root),'--game',str(self.game),'--timeout',str(self.timeout),'--json']
        if mode!='full':cmd.extend(['--trusted-ref',self.trusted])
        try:
            r=subprocess.run(cmd,cwd=ROOT,capture_output=True,encoding='utf-8',errors='replace',timeout=self.timeout*4+120,check=False)
            report=json.loads(r.stdout)
            if not isinstance(report,dict) or report.get('status') not in ('pass','fail','incomplete'):raise ValueError('Invalid validator report')
            if r.returncode!={'pass':0,'fail':1,'incomplete':2}[report['status']]:raise ValueError('Validator exit and report status disagree')
            self.report=report
        except (OSError,ValueError,subprocess.SubprocessError) as e:return {'status':'incomplete','blockers':[str(e)]}
        return self.page(0,10)
    def page(self,offset=0,limit=10):
        if self.report is None:return {'status':'unavailable','note':'No completed validation report in this session.'}
        r=self.report;rows=[];seen=set()
        if 'ratchet_comparison' in r:
            for k in ('baseline_comparison','ratchet_comparison','reference_comparison'):
                for state in ('new','worsened'):
                    for d in r.get(k,{}).get(state,[]):
                        x=d['after'];ident=(x.get('fingerprint_v2'),x.get('path'),x.get('line'),state)
                        if ident not in seen:seen.add(ident);rows.append({'change':state,**x})
            rows.extend(r.get('approved_ref_regressions',[]));rows.extend(r.get('mask_regressions',[]))
        else:rows=r.get('diagnostics',[])
        def short(x):
            return {k:clip(v,800) if isinstance(v,str) else v for k,v in x.items() if k in ('change','rule','path','line','severity','confidence','message','anchor','fingerprint','fingerprint_v2','info')}
        return {'status':r['status'],'blockers':r.get('blockers',[]),'trusted_commit':r.get('trusted_commit'),'total_diagnostics':len(r.get('diagnostics',[])),'total_reported':len(rows),'counts':{k:len(v) for k,v in r.get('ratchet_comparison',{}).items() if isinstance(v,list)},'results':[short(x) for x in rows[offset:offset+limit]],'next_offset':offset+limit if offset+limit<len(rows) else None,'note':'Full CLI JSON is authoritative; this view is bounded. Validation is static only.'}

def serve(service,inp=sys.stdin,out=sys.stdout):
    initialized=False;negotiated=False
    def send(d):out.write(json.dumps(d,ensure_ascii=True,separators=(',',':'))+'\n');out.flush()
    def err(id,code,msg):send({'jsonrpc':'2.0','id':id,'error':{'code':code,'message':msg}})
    for line in inp:
        if len(line)>MAX_INPUT:err(None,-32600,'Request too large');continue
        try:r=json.loads(line)
        except ValueError:err(None,-32700,'Parse error');continue
        if not isinstance(r,dict) or r.get('jsonrpc')!='2.0' or not isinstance(r.get('method'),str):err(None,-32600,'Invalid request');continue
        method=r['method'];rid=r.get('id');p=r.get('params',{});notification='id' not in r
        if notification:
            if method=='notifications/initialized' and negotiated:initialized=True
            continue
        try:
            if not isinstance(p,dict):raise ValueError('Params must be object')
            if method=='initialize':
                version=p.get('protocolVersion');negotiated=True
                result={'protocolVersion':version if version in PROTOCOLS else '2025-11-25','capabilities':{'tools':{'listChanged':False}},'serverInfo':{'name':'tyrone','version':'0.3.0'},'instructions':'Local source retrieval only. Refresh once at task start/after edits. Use bounded excerpts and verify target sources. Run final validation once after work. Never change baseline or policies.'}
            elif method=='ping':result={}
            elif not initialized:err(rid,-32002,'Initialize session first');continue
            elif method=='tools/list':result={'tools':TOOLS}
            elif method=='tools/call':
                try:
                    value=service.call(p.get('name'),p.get('arguments',{}));result={'content':[{'type':'text','text':json.dumps(value,ensure_ascii=False,separators=(',',':'))}],'isError':False}
                except Exception as e:result={'content':[{'type':'text','text':clip(str(e),800)}],'isError':True}
            else:err(rid,-32601,'Method not found');continue
            send({'jsonrpc':'2.0','id':rid,'result':result})
        except (ValueError,TypeError) as e:err(rid,-32602,str(e))

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--game',default=os.getenv('TYRONE_GAME',r'F:\SteamLibrary\steamapps\common\Victoria 3'));p.add_argument('--cache',type=Path);p.add_argument('--fetch-api',action='store_true');p.add_argument('--index',action='store_true');p.add_argument('--force',action='store_true');p.add_argument('--timeout',type=int,default=900)
    a=p.parse_args(argv);root=a.root.resolve();game=Path(a.game).expanduser().resolve();cache=a.cache or cache_root(root,game)
    if not (root/'.metadata/metadata.json').is_file():p.error('Expected AIDOCS mod root containing .metadata/metadata.json')
    if a.fetch_api:fetch_api(cache/'api')
    idx=Index(root,game,cache);service=Service(idx,game,a.timeout)
    if a.index or a.fetch_api:print(json.dumps(service.refresh(a.force),indent=2));return 0
    serve(service);return 0
if __name__=='__main__':sys.exit(main())
