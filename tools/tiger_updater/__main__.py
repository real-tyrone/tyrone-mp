"""Import pinned Tiger, update generated tables, and build in an isolated staging directory."""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile, urllib.request, re
from pathlib import Path
from tools.tyrone_lint.__main__ import game_root
from .semantics import apply as apply_semantics, apply_scopes, apply_targets
ROOT=Path(__file__).resolve().parents[2]
LOGS=('effects.log','triggers.log','event_targets.log','event_scopes.log','modifiers.log','on_actions.log','custom_localization.log','data_types_common.txt','data_types_gui.txt','data_types_internalclausewitzgui.txt','data_types_script.txt','data_types_uncategorized.txt')

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def command(args,cwd):
    print('+',subprocess.list2cmdline([str(x) for x in args]),flush=True)
    env=dict(os.environ)
    if args[0]=='cargo': env['CARGO_TARGET_DIR']=str(cwd/'target')
    subprocess.run([str(x) for x in args],cwd=cwd,env=env,check=True)

def fetch_logs(dest,cfg,local):
    dest.mkdir()
    for name in LOGS:
        dst=dest/name
        if local: shutil.copyfile(local/name,dst)
        else:
            url=f'https://raw.githubusercontent.com/Victoria-3-Modding-Co-op/Modding-Digests/{cfg["digest_commit"]}/{cfg["target"]}/docs/{name}'
            with urllib.request.urlopen(url,timeout=60) as f: dst.write_bytes(f.read())
        if dst.stat().st_size==0: raise ValueError(f'Empty dump: {name}')
        manifest=json.loads((ROOT/'tools/tyrone_mcp/api_manifest.json').read_text(encoding='utf-8'))
        raw=dst.read_bytes(); expected=manifest['blobs'].get(name)
        if manifest['commit']!=cfg['digest_commit'] or manifest['version']!=cfg['target'] or not expected or hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()!=expected:
            raise ValueError(f'Unverified API dump: {name}')
    for name in ('effects.log','triggers.log'):
        content=(dest/name).read_text(encoding='utf-8-sig',errors='replace')
        if content.count('**Supported Scopes**:')<100 or content.count('\n## ')<100: raise ValueError(f'Unexpected script dump format: {name}')

def snapshot(src):
    paths=list((src/'src/vic3/tables').glob('*.rs'))+list((src/'tiger-tables/src/vic3/include').glob('*.rs'))+[src/'src/scopes.rs',src/'utils/src/bin/munch-script-docs.rs']
    return {p.relative_to(src).as_posix():sha(p) for p in paths}

def audit(src,logs,before):
    after=snapshot(src)
    pending={}
    for name in ('effects','triggers','iterators'):
        p=src/f'src/vic3/tables/{name}.rs'; s=p.read_text(encoding='utf-8')
        pending[name]={'unchecked_todo_occurrences':len(re.findall(r'\bUncheckedTodo\b',s)),'removed_review_markers':s.count('TODO: REMOVED')}
    return {'changed_files':sorted(k for k in after if before.get(k)!=after[k]),'table_hashes':after,'pending_review':pending,'not_automatically_migrated':['remaining event target scope transitions','new scope data type mapping and removed scope review','existing changed trigger/effect parameter validators','new/changed database validators','modifier semantics','localization rendering','engine runtime checks'],'logs':{p.name:sha(p) for p in sorted(logs.iterdir())}}

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,default=ROOT);ap.add_argument('--game',default=os.getenv('TYRONE_GAME',r'F:\SteamLibrary\steamapps\common\Victoria 3'));ap.add_argument('--logs',type=Path,help='Optional full dump folder; use only known target-version logs');ap.add_argument('--source',type=Path,help='Optional local git checkout at pinned upstream commit');a=ap.parse_args(argv)
    root=a.root.resolve();cfg=json.loads((root/'.codex/lint/rules.json').read_text());game,version=game_root(a.game)
    if version!=cfg['target']: raise SystemExit(f'Expected game {cfg["target"]}, got {version}')
    for tool in ('git','cargo','rustc'):
        if not shutil.which(tool): raise SystemExit(f'Missing dependency: {tool}. Install Rust via https://rustup.rs/ and Git first.')
    target=root/'tools/tiger';root.joinpath('tools').mkdir(exist_ok=True)
    if target.exists(): raise SystemExit('tools/tiger already exists. Refusing to overwrite local source. Preserve it and move it aside explicitly before a new import.')
    stage=Path(tempfile.mkdtemp(prefix='.tiger-stage-',dir=root/'tools'));src=stage/'source'; logs=stage/'logs'
    try:
        origin=str(a.source.resolve()) if a.source else 'https://github.com/amtep/tiger.git'
        command(['git','init',src],stage); command(['git','-C',src,'fetch','--depth','1',origin,cfg['tiger_upstream']],stage);command(['git','-C',src,'checkout','--detach','FETCH_HEAD'],stage)
        actual=subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip()
        if actual!=cfg['tiger_upstream']: raise ValueError('Upstream SHA mismatch')
        fetch_logs(logs,cfg,a.logs)
        before=snapshot(src)
        new_scopes=apply_scopes(src,logs)
        new_targets=apply_targets(src,logs)
        command(['cargo','run','--locked','--release','-p','utils','--bin','munch-script-docs','--','--game','vic3','--gamefiles',game/'game','--logs',logs,'--out',src/'src/vic3/tables'],src)
        command(['cargo','run','--locked','--release','-p','utils','--bin','munch-data-types','--','--game','vic3','--logs',logs,'--out',src/'tiger-tables/src/vic3/include'],src)
        migrated=apply_semantics(src,logs)
        # Do not fake the target version in upstream GameConsts: it signals incomplete compatibility.
        command(['cargo','fmt','--all'],src)
        report=audit(src,logs,before)
        report['explicit_effect_migrations']=migrated
        report['explicit_scope_migrations']=new_scopes
        report['explicit_target_migrations']=new_targets
        report['upstream']=actual;report['target']=version;report['coverage']='provisional';report['dump_origin']='local supplied logs' if a.logs else cfg['digest_commit']
        patch=subprocess.check_output(['git','-C',str(src),'diff','--binary'],text=True,encoding='utf-8',errors='replace')
        (src/'TYRONE_TABLE_UPDATE.patch').write_text(patch,encoding='utf-8')
        (src/'TYRONE_UPDATE_REPORT.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
        command(['cargo','build','--locked','--release','-p','vic3-tiger','--bin','vic3-tiger'],src)
        command(['cargo','test','--locked','-p','vic3-tiger'],src)
        binary=src/'target/release'/('vic3-tiger.exe' if os.name=='nt' else 'vic3-tiger')
        stamp={'upstream':actual,'target':version,'coverage':'provisional','binary_sha256':sha(binary),'build_version':subprocess.check_output([str(binary),'--version'],text=True).strip()}
        (src/'TYRONE_BUILD.json').write_text(json.dumps(stamp,indent=2),encoding='utf-8')
        (src/'TYRONE_CHANGES.md').write_text('# Tyrone local distribution\n\nModified Tiger from amtep/tiger, upstream commit '+actual+'. GPL-3.0-or-later; original LICENSE and notices retained. Generated tables updated against '+version+' dumps. Semantic coverage is provisional. See TYRONE_UPDATE_REPORT.json and TYRONE_TABLE_UPDATE.patch.\n',encoding='utf-8')
        shutil.rmtree(src/'.git');src.rename(target)
        print('Imported and built Tiger at',target,'; semantic migration still requires review.')
        shutil.rmtree(stage)
    except (OSError,ValueError,subprocess.CalledProcessError) as e:
        print(f'Build/update incomplete: {e}\nPreserved staging directory: {stage}',file=sys.stderr);return 2
    return 0
if __name__=='__main__': sys.exit(main())
