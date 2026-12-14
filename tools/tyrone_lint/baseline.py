"""Phase 7: full-snapshot regression comparison. Standard library only."""
from __future__ import annotations
import argparse, collections, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from bisect import bisect_right
from .core import tokens, definitions

SCHEMA = 1
GAME_DIRS = ('common','events','gui','localization','data_binding','map_data','gfx','music','sound','audio','fonts','interface','tutorial','dlc','shaders','pdxmesh','clausewitz','jomini')
PROTECTED_DIRS = ('.codex/lint','tools/tyrone_lint','tools/tiger_updater','tools/tiger','tests/lint','.agents/skills','docs/guides','docs/golden_dataset','docs/vanilla_patterns','docs/evaluation','tools/tyrone_mcp','tests/mcp')
PROTECTED_FILES = ('AGENTS.md','.codex/conventions.md','.codex/verified_modifiers.md','.codex/AGENTS.router.md','.codex/AGENTS.detailed.md','.codex/config.toml','.codex/tyrone-mcp.toml.example','tools/README_TYRONE_MCP.md','tools/README_TYRONE_LINT.md','tools/README_TYRONE_BASELINE.md','docs/ROADMAP.md','docs/MASTER_IMPLEMENTATION_PROMPT.md','docs/INSTALLATION.md','vic3-tiger.conf')
BASELINE = '.codex/lint/baseline.json'
RANK = {'tips':0,'untidy':1,'warning':2,'error':3,'fatal':4}
CONF = {'weak':0,'reasonable':1,'strong':2}

class Incomplete(Exception): pass

def canonical(x): return json.dumps(x,ensure_ascii=True,sort_keys=True,separators=(',',':'))
def digest(x): return hashlib.sha256(canonical(x).encode()).hexdigest()
def file_hash(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def path_key(x): return x.replace('\\','/')

def git(root,*args,env=None):
    r=subprocess.run(['git','-C',str(root),*map(str,args)],capture_output=True,env=env,check=False)
    if r.returncode: raise Incomplete('Git '+str(args[0])+': '+r.stderr.decode('utf-8','replace').strip())
    return r.stdout

def resolve(root,ref):
    if not ref or ref.startswith('-'): raise Incomplete('Invalid Git reference')
    return git(root,'rev-parse','--verify',ref+'^{commit}').decode().strip()

def trusted_commit(root,ref):
    if not ref or not re.fullmatch(r'[0-9a-fA-F]{40}|[0-9a-fA-F]{64}',ref):
        raise Incomplete('Supply an administrator-approved immutable --trusted-ref commit SHA (or TYRONE_TRUSTED_REF).')
    return resolve(root,ref)

def git_env(index):
    e=os.environ.copy(); e['GIT_INDEX_FILE']=str(index); return e

def materialize(root,dest,index,ref=None,staged=False):
    """Use isolated index; never reset/checkout the user's checkout or stage changes."""
    env=git_env(index)
    if staged:
        src=Path(git(root,'rev-parse','--path-format=absolute','--git-path','index').decode().strip())
        shutil.copyfile(src,index)
        tree=git(root,'write-tree',env=env).decode().strip()
    else:
        tree=git(root,'rev-parse',ref+'^{tree}').decode().strip()
        git(root,'read-tree',tree,env=env)
    entries=git(root,'ls-files','--stage','-z',env=env).split(b'\0')
    for row in entries:
        if not row: continue
        head,_,name=row.partition(b'\t'); mode,_,stage=head.split()
        if stage!=b'0' or mode not in (b'100644',b'100755'):
            raise Incomplete('Unsupported index entry (symlink/submodule/conflict): '+name.decode('utf-8','replace'))
    dest.mkdir()
    git(root,'checkout-index','--all','--force','--ignore-skip-worktree-bits','--prefix='+dest.as_posix()+'/',env=env)
    return tree

def walk_files(root,sub):
    p=root/sub
    if p.is_symlink(): raise Incomplete('Symlink not supported in scan input: '+sub)
    if p.is_file(): yield p; return
    if not p.exists(): return
    for cur,dirs,files in os.walk(p,followlinks=False):
        dirs.sort(); files.sort(); cur=Path(cur)
        dirs[:]=[d for d in dirs if d not in ('__pycache__','.git') and not (d=='target' and cur.relative_to(root).as_posix()=='tools/tiger')]
        for d in dirs:
            if (cur/d).is_symlink(): raise Incomplete('Symlink in scan input: '+str(cur/d))
        for name in files:
            f=cur/name
            if f.is_symlink(): raise Incomplete('Symlink in scan input: '+str(f))
            if not f.is_file(): raise Incomplete('Non-regular scan input: '+str(f))
            if f.suffix not in ('.pyc','.pyo'): yield f

def manifest(root,paths,skip=()):
    result={}
    for sub in paths:
        for f in walk_files(root,sub):
            name=f.relative_to(root).as_posix()
            if name in skip: continue
            result[name]=file_hash(f)
    return result

def protected(root):
    # The binary is not checked in; it is independently pinned by the baseline metadata.
    return manifest(root,PROTECTED_DIRS+PROTECTED_FILES,skip=('tools/tiger/TYRONE_BUILD.json',))

def enforce_policy(candidate,trusted):
    a,b=protected(candidate),protected(trusted)
    changed=sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k))
    if changed: raise Incomplete('Protected policy differs from trusted commit: '+', '.join(changed[:25]))
    return digest({k:v for k,v in b.items() if k!=BASELINE})

def vanilla_fingerprint(game):
    # Content hash, not timestamp or version label. Full game content plus launcher version.
    m=manifest(game,('game','launcher/launcher-settings.json'))
    if 'game/events/titanic_events.txt' not in m: raise Incomplete('Vanilla manifest is incomplete')
    return digest(m)

def worktree_manifest(root):
    # Include every non-tool top-level input, including untracked files. Exclude developer-only directories.
    dirs=tuple(p.name for p in root.iterdir() if p.name not in ('.git','.codex','tools','docs','tests','.github','.venv','venv','__pycache__') and not p.name.startswith('.tiger-stage-'))
    return manifest(root,tuple(sorted(dirs)))

def normalize_space(s):
    # Preserve whitespace inside literal strings; only collapse whitespace outside them.
    pieces=re.split(r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')',str(s or ''))
    return ''.join(p if i%2 else re.sub(r'\s+',' ',p) for i,p in enumerate(pieces)).strip()

class Anchors:
    def __init__(self,root): self.root=root; self.cache={}
    def get(self,path,line):
        if not isinstance(line,int) or line<1 or '..' in Path(path).parts or not path.startswith(('common/','events/')) or not path.endswith('.txt'): return ''
        if path not in self.cache:
            p=self.root/path
            try:
                s=p.read_text(encoding='utf-8-sig'); defs=list(definitions(list(tokens(s))))
                self.cache[path]=[(s.count('\n',0,pos)+1,key) for key,mode,pos in defs]
            except (OSError,UnicodeError): self.cache[path]=[]
        ds=self.cache[path]; i=bisect_right([x[0] for x in ds],line)-1
        return ds[i][1] if i>=0 else ''

def identities(records,root):
    anchors=Anchors(root); out=[]
    for raw in records:
        if not isinstance(raw,dict) or not all(k in raw for k in ('source','rule','path','message','severity')): raise Incomplete('Invalid diagnostic record')
        d=dict(raw); d['path']=path_key(d['path']); d['native_severity']=d.get('native_severity') or d['severity']; d['confidence']=d.get('confidence') or 'strong'
        if d['severity'] not in RANK or d['native_severity'] not in RANK or d['confidence'] not in CONF: raise Incomplete('Unrecognized diagnostic ranking')
        d['definition']=anchors.get(d['path'],d.get('line'))
        # Do not let an external absolute path become part of the stable fingerprint.
        fields=[d['source'],d['rule'],d['path'],d['definition'],normalize_space(d['message']),normalize_space(d.get('anchor',''))]
        d['fingerprint_v2']=digest(fields)
        out.append(d)
    return sorted(out,key=lambda x:(x['fingerprint_v2'],rank(x),x.get('line') or 0,canonical(x)))

def rank(d): return (RANK[d['severity']],RANK[d.get('native_severity') or d['severity']],CONF[d.get('confidence') or 'strong'])
def blocking(d): return RANK[d['severity']]>=RANK['error']

def compare(before,after):
    """Ranked multiset comparison: no line matching, no count collapse, no cross-file credits."""
    a=collections.defaultdict(list); b=collections.defaultdict(list)
    for d in before: a[d['fingerprint_v2']].append(d)
    for d in after: b[d['fingerprint_v2']].append(d)
    out={k:[] for k in ('new','worsened','legacy','improved','fixed')}
    for fp in sorted(a.keys()|b.keys()):
        old=sorted(a[fp],key=rank,reverse=True); new=sorted(b[fp],key=rank,reverse=True)
        # Pair highest severities first; equal or lower-ranked replacements are not regressions.
        # Unpaired occurrences are always new or fixed. This is intentionally conservative.
        for x,y in zip(old,new):
            label='worsened' if rank(y)>rank(x) else 'improved' if rank(y)<rank(x) else 'legacy'
            out[label].append({'before':x,'after':y})
        out['new'].extend({'after':y} for y in new[len(old):]);out['fixed'].extend({'before':x} for x in old[len(new):])
    out['blocking']=sum(blocking(x['after']) for k in ('new','worsened') for x in out[k])
    return out

def scan(root,vendor,game,timeout):
    from .__main__ import collect
    report=collect(root,game,timeout=timeout,vendor_root=vendor)
    if report['status']=='incomplete': raise Incomplete('Full scan incomplete: '+'; '.join(report['blockers']))
    return report

def environment(report,vanilla,policy):
    m=report['metadata']; t=m['tiger']
    return {'game_version':m['game_version'],'vanilla_sha256':vanilla,'policy_sha256':policy,
            'rules_sha256':m['rules_sha256'],'tiger_config_sha256':m['tiger_config_sha256'],
            'tiger_upstream':t['upstream'],'tiger_binary_sha256':t['binary_sha256'],
            'tiger_target':t['target'],'tiger_coverage':t['coverage'],'fingerprint_schema':2}

def check_env(a,b):
    if a!=b: raise Incomplete('Baseline/environment mismatch: '+', '.join(sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k))))

def read_baseline(path):
    data=json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(data,dict) or data.get('schema')!=SCHEMA or not isinstance(data.get('diagnostics'),list) or not isinstance(data.get('environment'),dict): raise Incomplete('Invalid baseline schema')
    if data.get('content_sha256')!=digest({k:v for k,v in data.items() if k!='content_sha256'}): raise Incomplete('Baseline content hash mismatch')
    for d in data['diagnostics']:
        if not isinstance(d,dict) or not re.fullmatch(r'[a-f0-9]{64}',d.get('fingerprint_v2','')): raise Incomplete('Invalid baseline fingerprint')
        rank(d)
    return data

def masks_removed(before,after,game):
    out=[]
    # A same-path vanilla file is masked. Any removal/rename may restore vanilla definitions.
    for prefix in ('common','events'):
        for f in walk_files(before,prefix):
            if f.suffix!='.txt': continue
            rel=f.relative_to(before)
            if (game/'game'/rel).is_file() and not (after/rel).is_file():
                out.append({'path':rel.as_posix(),'rule':'MASK-001','message':'Removal/rename may restore previously masked vanilla content; review explicitly.'})
    # A removed replace_path can also restore vanilla content. Compare explicit metadata entries.
    def replace_paths(root):
        data=json.loads((root/'.metadata/metadata.json').read_text(encoding='utf-8-sig'))
        custom=data.get('game_custom_data',{})
        paths=data.get('replace_paths',[]) or custom.get('replace_paths',[]) or []
        if not isinstance(paths,list) or not all(isinstance(p,str) for p in paths): raise Incomplete('Unrecognized metadata replace_paths structure')
        return set(paths)
    for path in sorted(replace_paths(before)-replace_paths(after)):
        out.append({'path':'.metadata/metadata.json','rule':'MASK-002','message':'Removed replace_paths entry '+path+'; review potential restoration of vanilla content.'})
    return out

def main(argv=None):
    from .__main__ import game_root,ROOT
    ap=argparse.ArgumentParser(description=__doc__)
    m=ap.add_mutually_exclusive_group(required=True);m.add_argument('--diff',action='store_true');m.add_argument('--staged',action='store_true');m.add_argument('--base');m.add_argument('--create-baseline',action='store_true')
    ap.add_argument('--root',type=Path,default=ROOT);ap.add_argument('--game',default=os.getenv('TYRONE_GAME',r'F:\SteamLibrary\steamapps\common\Victoria 3'));ap.add_argument('--trusted-ref',default=os.getenv('TYRONE_TRUSTED_REF'));ap.add_argument('--approve-baseline',action='store_true');ap.add_argument('--output',type=Path);ap.add_argument('--json',action='store_true');ap.add_argument('--timeout',type=int,default=900)
    a=ap.parse_args(argv); root=a.root.resolve(); result={'schema':SCHEMA,'status':'incomplete','blockers':[]}
    try:
        root_git=Path(git(root,'rev-parse','--show-toplevel').decode().strip()).resolve()
        if root_git!=root: raise Incomplete('--root must be the repository root')
        if not a.create_baseline and (a.output or a.approve_baseline): raise Incomplete('Approval/output flags apply only to initial baseline creation')
        sha=trusted_commit(root,a.trusted_ref);game,version=game_root(a.game);vendor=root/'tools/tiger'
        with tempfile.TemporaryDirectory(prefix='tyrone-baseline-') as td:
            tmp=Path(td); trusted=tmp/'trusted'; tree=materialize(root,trusted,tmp/'trusted.index',sha)
            policy=enforce_policy(root,trusted); vanilla=vanilla_fingerprint(game)
            baseline_path=trusted/BASELINE
            if a.create_baseline:
                if not a.approve_baseline or not a.output: raise Incomplete('Initial baseline requires --approve-baseline and explicit --output (owner only).')
                if baseline_path.exists(): raise Incomplete('Trusted commit already contains a baseline; migration requires a separately approved procedure.')
                dest=a.output.resolve()
                if dest.exists(): raise Incomplete('Refusing to overwrite an existing baseline.')
                report=scan(trusted,vendor,game,a.timeout); records=identities(report['diagnostics'],trusted)
                data={'schema':SCHEMA,'approved_commit':sha,'approved_tree':tree,'environment':environment(report,vanilla,policy),'diagnostics':records}
                data['content_sha256']=digest(data)
                if vanilla_fingerprint(game)!=vanilla or enforce_policy(root,trusted)!=policy: raise Incomplete('Inputs changed during baseline generation')
                dest.parent.mkdir(parents=True,exist_ok=True)
                with dest.open('x',encoding='utf-8') as f: json.dump(data,f,ensure_ascii=True,indent=2);f.write('\n')
                result.update(status='baseline-created',path=str(dest),count=len(records),critical=sum(d['severity']=='fatal' for d in records),blocking_legacy=sum(blocking(d) for d in records),approved_commit=sha)
            else:
                base=read_baseline(baseline_path)
                if git(root,'merge-base',base['approved_commit'],sha).decode().strip()!=base['approved_commit']: raise Incomplete('Trusted commit is not descended from baseline approval commit')
                ref=resolve(root,a.base) if a.base else sha
                if ref==sha: reference=trusted
                else:
                    reference=tmp/'reference';materialize(root,reference,tmp/'reference.index',ref);enforce_policy(reference,trusted)
                if a.staged:
                    candidate=tmp/'staged'; candidate_id=materialize(root,candidate,tmp/'staged.index',staged=True)
                else:
                    candidate=root;candidate_id='working-tree'; initial=worktree_manifest(root)
                enforce_policy(candidate,trusted)
                trusted_report=scan(trusted,vendor,game,a.timeout); env=environment(trusted_report,vanilla,policy);check_env(base['environment'],env)
                approved_records=identities(trusted_report['diagnostics'],trusted)
                if reference==trusted: reference_records=approved_records
                else:
                    ref_report=scan(reference,vendor,game,a.timeout);check_env(env,environment(ref_report,vanilla,policy));reference_records=identities(ref_report['diagnostics'],reference)
                cand_report=scan(candidate,vendor,game,a.timeout);check_env(env,environment(cand_report,vanilla,policy)); cand=identities(cand_report['diagnostics'],candidate)
                if not a.staged and initial!=worktree_manifest(root): raise Incomplete('Working tree changed during scan')
                if vanilla_fingerprint(game)!=vanilla or enforce_policy(root,trusted)!=policy: raise Incomplete('Inputs changed during comparison')
                c0=compare(base['diagnostics'],cand); c1=compare(approved_records,cand); c2=compare(reference_records,cand)
                trusted_regression=compare(base['diagnostics'],approved_records)
                masks=masks_removed(trusted,candidate,game)
                if reference!=trusted: masks.extend(x for x in masks_removed(reference,candidate,game) if x not in masks)
                fail=bool(c0['blocking'] or c1['blocking'] or c2['blocking'] or trusted_regression['blocking'] or masks)
                result.update(status='fail' if fail else 'pass',trusted_commit=sha,reference_commit=ref,candidate=candidate_id,environment=env,baseline_comparison=c0,ratchet_comparison=c1,reference_comparison=c2,approved_ref_regressions=trusted_regression['blocking'],mask_regressions=masks,diagnostics=cand)
    except (Incomplete,OSError,ValueError,TypeError,KeyError,subprocess.SubprocessError) as e: result['blockers'].append(str(e))
    if a.json: print(json.dumps(result,ensure_ascii=True,indent=2))
    else:
        print(result['status'].upper())
        for x in result['blockers']: print('BLOCKER:',x)
        if 'ratchet_comparison' in result:
            for k in ('new','worsened','fixed','legacy','improved'): print(k+':',len(result['ratchet_comparison'][k]))
            shown=set()
            for c in ('baseline_comparison','ratchet_comparison','reference_comparison'):
                for k in ('new','worsened'):
                    for d in result[c][k]:
                        x=d['after']; key=(x['fingerprint_v2'],x.get('line'),k)
                        if key in shown: continue
                        shown.add(key);print(f"{k.upper()} {x['severity']} {x['path']}:{x.get('line') or '-'} {x['rule']} {x['message']}")
            for x in result['mask_regressions']: print(x['rule'],x['path'],x['message'])
        if 'count' in result: print(f"{result['count']} diagnostics; {result['critical']} fatal; {result['blocking_legacy']} blocking legacy")
    return 2 if result['status']=='incomplete' else 1 if result['status']=='fail' else 0
