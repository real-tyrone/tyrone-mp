import argparse,json,os,re,subprocess,sys,hashlib
from pathlib import Path
from .core import Diagnostic, project_scan

ROOT=Path(__file__).resolve().parents[2]
def run(cmd,timeout=900):
    return subprocess.run([str(x) for x in cmd],capture_output=True,encoding='utf-8',errors='replace',timeout=timeout,check=False)

def game_root(p):
    p=Path(p).expanduser().resolve()
    if p.name=='game' and (p/'events/titanic_events.txt').is_file(): p=p.parent
    if not (p/'game/events/titanic_events.txt').is_file(): raise ValueError('Invalid installed game root')
    data=json.loads((p/'launcher/launcher-settings.json').read_text(encoding='utf-8-sig'))
    return p,data['rawVersion']

def normalize(raw):
    if not isinstance(raw,list): raise ValueError('Tiger output must be an array')
    result=[]
    for x in raw:
        if not isinstance(x,dict) or not all(k in x for k in ('key','message','severity','confidence','locations')): raise ValueError('Invalid Tiger diagnostic schema')
        if not isinstance(x['locations'],list) or not x['locations']: raise ValueError('Tiger diagnostic without locations')
        if x['severity'] not in ('fatal','error','warning','untidy','tips') or x['confidence'] not in ('strong','reasonable','weak'): raise ValueError('Unknown Tiger classification')
        locs=[{k:v for k,v in a.items() if k!='fullpath'} for a in x['locations']]
        a=next((a for a in locs if a.get('from')=='MOD'),locs[0]); path=a['path'].replace('\\','/')
        sev=x['severity']
        if sev!='fatal' and x['confidence']=='weak' and sev=='error': sev='warning'
        result.append(Diagnostic('tiger','TIG:'+str(x['key']),path,a.get('linenr'),sev,x['message'],(a.get('line') or '').strip(),x['confidence'],locs,x.get('info'),x['severity']))
    return result

def collect(root,game_path,*,timeout=900,doctor=False,vendor_root=None):
    """Run both validators against one complete snapshot; keep executable external."""
    root=Path(root).resolve(); ds=[]; blockers=[]; notes=[]; meta={}
    try:
        cfg=json.loads((root/'.codex/lint/rules.json').read_text())
        if not (root/'.metadata/metadata.json').is_file(): raise ValueError('Not a Victoria 3 mod root')
        meta['rules_sha256']=hashlib.sha256((root/'.codex/lint/rules.json').read_bytes()).hexdigest()
        meta['tiger_config_sha256']=hashlib.sha256((root/'.codex/lint/vic3-tiger.conf').read_bytes()).hexdigest()
        game,version=game_root(game_path);meta['game_version']=version
        if version!=cfg['target']: blockers.append('Installed game version does not match target: '+version)
        vendor=Path(vendor_root).resolve() if vendor_root else root/'tools/tiger'; stamp=json.loads((vendor/'TYRONE_BUILD.json').read_text()); binary=vendor/'target/release'/('vic3-tiger.exe' if os.name=='nt' else 'vic3-tiger')
        if stamp['upstream']!=cfg['tiger_upstream'] or stamp['target']!=cfg['target']: raise ValueError('Vendor provenance mismatch')
        if hashlib.sha256(binary.read_bytes()).hexdigest()!=stamp['binary_sha256']: raise ValueError('Tiger binary hash mismatch')
        meta['tiger']=stamp
        if stamp.get('coverage')!='verified': blockers.append('Updated Tiger tables are provisional; semantic migration has not been certified')
        if not doctor:
            ds.extend(project_scan(root,cfg,game))
            r=run([binary,'--game',game,'--config',root/'.codex/lint/vic3-tiger.conf','--json','--no-color',root],timeout)
            meta['tiger_stderr']=r.stderr
            if r.returncode!=0: raise ValueError(f'Tiger failed (exit {r.returncode})')
            ds.extend(normalize(json.loads(r.stdout)))
            if re.search(r'PLEASE UPDATE|OLD GAME DETECTED|Comparing this to the game|JSON error|Invalid config',r.stderr,re.I): blockers.append('Tiger reported incompatible version or configuration')
    except (OSError,ValueError,KeyError,TypeError,AssertionError,subprocess.TimeoutExpired) as e:
        blockers.append(str(e))
        # Project scan remains useful if Tiger is absent.
        if not doctor and not ds and 'cfg' in locals(): ds.extend(project_scan(root,cfg,locals().get('game')))
    records=sorted((d.record() for d in ds),key=lambda d:(d['path'],d['line'] or 0,d['rule'],d['message'],d['anchor']))
    failures=sum(d['severity'] in ('error','fatal') for d in records)
    status='incomplete' if blockers else ('fail' if failures else 'pass')
    report={'schema':1,'status':status,'blockers':blockers,'metadata':meta,'diagnostics':records,'errors':failures,'notes':notes}
    return report

def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    if any(x in args or any(y.startswith(x+'=') for y in args) for x in ('--diff','--staged','--base','--create-baseline')):
        from .baseline import main as baseline_main
        return baseline_main(args)
    p=argparse.ArgumentParser(description='Tyrone + vendored Tiger (read-only full scan)')
    p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--game',default=os.getenv('TYRONE_GAME',r'F:\SteamLibrary\steamapps\common\Victoria 3'));p.add_argument('--json',action='store_true');p.add_argument('--doctor',action='store_true');p.add_argument('--timeout',type=int,default=900)
    p.add_argument('--full',action='store_true',help='Explicit full scan (default)')
    a=p.parse_args(args)
    report=collect(a.root,a.game,timeout=a.timeout,doctor=a.doctor)
    records=report['diagnostics']; blockers=report['blockers']; status=report['status']; failures=report['errors']
    if a.json: print(json.dumps(report,ensure_ascii=True,indent=2))
    else:
        for d in records: print(f"{d['path']}:{d['line'] or '-'} [{d['severity']}] {d['rule']} {d['message']} ({d['anchor']})")
        for b in blockers: print('BLOCKER: '+b)
        print(f'{status.upper()}: {failures} errors, {len(records)} diagnostics')
    return 2 if blockers else int(bool(failures))
if __name__=='__main__': sys.exit(main())
