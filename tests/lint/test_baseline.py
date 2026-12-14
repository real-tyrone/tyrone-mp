import contextlib, io, json, os, subprocess, tempfile, unittest, sys
from pathlib import Path
from unittest.mock import patch
from tools.tyrone_lint import baseline as b
from tools.tyrone_lint.core import Diagnostic


def diagnostic(root, path='common/scripted_effects/tyrone_demo_scripted_effects.txt',line=2,sev='error',anchor='missing',confidence='strong',native=None):
    return b.identities([Diagnostic('tiger','TIG:missing-item',path,line,sev,'Missing reference',anchor,confidence,native_severity=native).record()],root)[0]

class CompareTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.path='common/scripted_effects/tyrone_demo_scripted_effects.txt'; self.p=self.root/self.path;self.p.parent.mkdir(parents=True);self.p.write_text('foo = {\n missing = yes\n}\nbar = {\n missing = yes\n}\n')
    def tearDown(self): self.tmp.cleanup()
    def d(self,**kwargs): return diagnostic(self.root,**kwargs)
    def test_line_shift(self):
        a=self.d();self.p.write_text('# inserted\n\n'+self.p.read_text());z=self.d(line=4)
        self.assertEqual(a['fingerprint_v2'],z['fingerprint_v2']);self.assertEqual(b.compare([a],[z])['blocking'],0)
    def test_definition_distinct(self): self.assertNotEqual(self.d()['fingerprint_v2'],self.d(line=5)['fingerprint_v2'])
    def test_duplicate_multiset(self):
        a=self.d();c=b.compare([a],[a,a,a]);self.assertEqual(len(c['new']),2);self.assertEqual(c['blocking'],2)
    def test_worsened(self): self.assertEqual(b.compare([self.d(sev='warning')],[self.d(sev='error')])['blocking'],1)
    def test_fixed(self): self.assertEqual(len(b.compare([self.d()],[])['fixed']),1)
    def test_improved(self): self.assertEqual(len(b.compare([self.d()],[self.d(sev='warning')])['improved']),1)
    def test_weak_warning(self): self.assertEqual(b.compare([],[self.d(sev='warning',confidence='weak',native='error')])['blocking'],0)
    def test_confidence_escalates(self): self.assertEqual(b.compare([self.d(confidence='reasonable')],[self.d(confidence='strong')])['blocking'],1)
    def test_fatal_always_blocks(self): self.assertEqual(b.compare([],[self.d(sev='fatal',confidence='weak')])['blocking'],1)
    def test_no_credit_for_other_file(self): self.assertEqual(b.compare([self.d()],[self.d(path='common/other.txt')])['blocking'],1)
    def test_ratchet(self):
        a=self.d(); self.assertEqual(b.compare([a],[a])['blocking'],0);self.assertEqual(b.compare([],[a])['blocking'],1)
    def test_baseline_hash(self):
        p=self.root/'baseline.json';d={'schema':1,'environment':{},'diagnostics':[self.d()]};d['content_sha256']=b.digest(d);p.write_text(json.dumps(d));self.assertEqual(b.read_baseline(p),d);d['diagnostics']=[];p.write_text(json.dumps(d));self.assertRaises(b.Incomplete,b.read_baseline,p)
    def test_environment(self): self.assertRaises(b.Incomplete,b.check_env,{'game_version':'1.15.3'},{'game_version':'1.16.0'})
    def test_literal_normalization(self): self.assertEqual(b.normalize_space('  a   =  "a  b" '),'a = "a  b"')

class GitTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.r=Path(self.tmp.name)/'repo';self.r.mkdir();self.game=self.r.parent/'game-install';self.game.mkdir()
        self.g('init','-q'); self.g('config','user.email','test@example.invalid');self.g('config','user.name','Test');self.g('config','core.autocrlf','false')
        self.write('.metadata/metadata.json','{}');self.write('.codex/lint/rules.json','{}');self.write('.codex/lint/vic3-tiger.conf','languages = {}');self.write('tools/tyrone_lint/core.py','# protected');self.write('common/scripted_effects/tyrone_demo_scripted_effects.txt','foo = {\n missing = yes\n}\n');self.write('events/masked.txt','# masked');self.write('events/caller.txt','caller = yes');self.commit('initial')
        (self.game/'game/events').mkdir(parents=True);(self.game/'game/events/titanic_events.txt').touch();(self.game/'game/events/masked.txt').touch();(self.game/'launcher').mkdir();(self.game/'launcher/launcher-settings.json').write_text('{"rawVersion":"1.15.3"}')
    def tearDown(self):self.tmp.cleanup()
    def g(self,*a): return b.git(self.r,*a).decode().strip()
    def write(self,p,s):f=self.r/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s);return f
    def commit(self,msg):self.g('add','-A');self.g('commit','-qm',msg);return self.g('rev-parse','HEAD')
    def test_staged_not_worktree(self):
        f=self.write('events/caller.txt','staged');self.g('add','events/caller.txt');f.write_text('unstaged');self.write('events/untracked.txt','new');before=self.g('status','--porcelain');idx=self.r.parent/'idx';out=self.r.parent/'out';b.materialize(self.r,out,idx,staged=True);self.assertEqual((out/'events/caller.txt').read_text(),'staged');self.assertFalse((out/'events/untracked.txt').exists());self.assertEqual(before,self.g('status','--porcelain'));self.assertEqual(f.read_text(),'unstaged')
    def test_reference_snapshot(self):
        sha=self.g('rev-parse','HEAD');self.write('events/caller.txt','new');out=self.r.parent/'out';b.materialize(self.r,out,self.r.parent/'idx',sha);self.assertEqual((out/'events/caller.txt').read_text(),'caller = yes')
    def test_policy_change(self):
        out=self.r.parent/'out';b.materialize(self.r,out,self.r.parent/'idx',self.g('rev-parse','HEAD'));self.write('.codex/lint/rules.json','{"disable":true}');self.assertRaises(b.Incomplete,b.enforce_policy,self.r,out)
    def test_untracked_policy_change(self):
        out=self.r.parent/'out';b.materialize(self.r,out,self.r.parent/'idx',self.g('rev-parse','HEAD'));self.write('tools/tyrone_lint/override.py','pass');self.assertRaises(b.Incomplete,b.enforce_policy,self.r,out)
    def test_protect_installation_and_evaluation(self):
        paths=('docs/MASTER_IMPLEMENTATION_PROMPT.md','docs/INSTALLATION.md','docs/ROADMAP.md','docs/evaluation/initial_acceptance.md','tools/README_TYRONE_LINT.md','tools/README_TYRONE_BASELINE.md')
        for path in paths: self.write(path,'approved')
        sha=self.commit('approved documentation'); out=self.r.parent/'out'; b.materialize(self.r,out,self.r.parent/'idx',sha)
        for path in paths:
            with self.subTest(path=path):
                f=self.write(path,'unapproved'); self.assertRaises(b.Incomplete,b.enforce_policy,self.r,out); f.write_text('approved')
        self.assertEqual(b.enforce_policy(self.r,out), b.enforce_policy(out,out))
    def test_mask_removed(self):
        out=self.r.parent/'out';b.materialize(self.r,out,self.r.parent/'idx',self.g('rev-parse','HEAD'));(self.r/'events/masked.txt').unlink();self.assertEqual(b.masks_removed(out,self.r,self.game)[0]['rule'],'MASK-001')
    def test_vanilla_hash(self):
        a=b.vanilla_fingerprint(self.game);(self.game/'game/events/masked.txt').write_text('new content');self.assertNotEqual(a,b.vanilla_fingerprint(self.game))
    def test_reject_moving_ref(self): self.assertRaises(b.Incomplete,b.trusted_commit,self.r,'HEAD')
    def fake_scan(self,root,vendor,game,timeout):
        path='common/scripted_effects/tyrone_demo_scripted_effects.txt';p=root/path;ds=[]
        if 'missing = yes' in p.read_text():ds.append(Diagnostic('tyrone','REF-001',path,2,'error','Missing reference','missing').record())
        if 'remove_caller' in p.read_text():ds.append(Diagnostic('tiger','TIG:missing-item','events/caller.txt',1,'error','Missing effect','caller = yes').record())
        return {'status':'fail' if ds else 'pass','metadata':{'game_version':'1.15.3','rules_sha256':'test-rules','tiger_config_sha256':'test-config','tiger':{'upstream':'test','binary_sha256':'test-bin','target':'1.15.3','coverage':'verified'}},'diagnostics':ds}
    def cli(self,*args,ref=None):
        ref=ref or self.g('rev-parse','HEAD');o=io.StringIO()
        with patch.object(b,'scan',side_effect=self.fake_scan),contextlib.redirect_stdout(o): rc=b.main(['--root',str(self.r),'--game',str(self.game),'--trusted-ref',ref,'--json',*args])
        return rc,json.loads(o.getvalue())
    def make_baseline(self):
        rc,d=self.cli('--create-baseline','--approve-baseline','--output',str(self.r/b.BASELINE));self.assertEqual(rc,0,d);self.assertEqual(d['count'],1);return self.commit('approved baseline')
    def test_no_implicit_creation(self):
        rc,d=self.cli('--create-baseline','--output',str(self.r/b.BASELINE));self.assertEqual(rc,2);self.assertFalse((self.r/b.BASELINE).exists())
    def test_no_overwrite(self):
        self.make_baseline();rc,d=self.cli('--create-baseline','--approve-baseline','--output',str(self.r/b.BASELINE));self.assertEqual(rc,2)
    def test_end_to_end_and_indirect(self):
        sha=self.make_baseline();rc,d=self.cli('--diff',ref=sha);self.assertEqual(rc,0,d);self.assertEqual(len(d['ratchet_comparison']['legacy']),1)
        self.write('common/scripted_effects/tyrone_demo_scripted_effects.txt','foo = {\n remove_caller = yes\n}\n');rc,d=self.cli('--diff',ref=sha);self.assertEqual(rc,1,d);self.assertEqual(d['ratchet_comparison']['new'][0]['after']['path'],'events/caller.txt');self.assertEqual(len(d['ratchet_comparison']['fixed']),1)
    def test_ratchet_after_approved_fix(self):
        self.make_baseline();p='common/scripted_effects/tyrone_demo_scripted_effects.txt';self.write(p,'foo = {}\n');sha=self.commit('approved fix');self.write(p,'foo = {\n missing = yes\n}\n');rc,d=self.cli('--diff',ref=sha);self.assertEqual(rc,1,d);self.assertEqual(d['baseline_comparison']['blocking'],0);self.assertEqual(d['ratchet_comparison']['blocking'],1)
    def test_staged_cli(self):
        sha=self.make_baseline();p='common/scripted_effects/tyrone_demo_scripted_effects.txt';self.write(p,'foo = {\n remove_caller = yes\n}\n');self.g('add',p);self.write(p,'foo = {}\n');rc,d=self.cli('--staged',ref=sha);self.assertEqual(rc,1,d);self.assertEqual(d['ratchet_comparison']['new'][0]['after']['path'],'events/caller.txt');self.assertEqual(self.cli('--diff',ref=sha)[0],0)
    def test_base_cli(self):
        sha=self.make_baseline();self.write('common/scripted_effects/tyrone_demo_scripted_effects.txt','foo = {}\n');self.assertEqual(self.cli('--base',sha,ref=sha)[0],0)
    def test_baseline_tamper(self):
        sha=self.make_baseline();self.write(b.BASELINE,'{}');self.assertEqual(self.cli('--diff',ref=sha)[0],2)
    def test_incomplete_scan(self):
        sha=self.make_baseline();o=io.StringIO()
        with patch.object(b,'scan',side_effect=b.Incomplete('Tiger unavailable')),contextlib.redirect_stdout(o):rc=b.main(['--diff','--root',str(self.r),'--game',str(self.game),'--trusted-ref',sha,'--json'])
        self.assertEqual(rc,2);self.assertEqual(json.loads(o.getvalue())['status'],'incomplete')

class RealProcessTests(unittest.TestCase):
    @unittest.skipIf(os.name=='nt','POSIX executable fixture; Windows Tiger needs a real executable')
    def test_unified_cli_with_tiger_protocol_fixture(self):
        fixture=GitTests();fixture.setUp()
        try:
            r=fixture.r; pkg=Path(__file__).resolve().parents[2];cfg=json.loads((pkg/'.codex/lint/rules.json').read_text())
            fixture.write('.codex/lint/rules.json',json.dumps(cfg));fixture.write('.gitignore','tools/tiger/target/\ntools/tiger/TYRONE_BUILD.json\n')
            binary=fixture.write('tools/tiger/target/release/vic3-tiger', '#!/usr/bin/env python3\nimport sys,json,pathlib\nr=pathlib.Path(sys.argv[-1]); p=r/"common/scripted_effects/tyrone_demo_scripted_effects.txt"\nprint(json.dumps([dict(key="missing-item",message="Missing effect",severity="error",confidence="strong",locations=[dict(path="events/caller.txt", **{"from":"MOD"}, linenr=1,line="caller = yes")])] if "remove_caller" in p.read_text() else []))\n');binary.chmod(0o755)
            fixture.write('tools/tiger/TYRONE_BUILD.json',json.dumps({'upstream':cfg['tiger_upstream'],'target':'1.15.3','coverage':'verified','binary_sha256':b.file_hash(binary)}))
            sha=fixture.commit('protocol fixture')
            def run(*args,ref=sha):
                env=os.environ.copy();env['PYTHONPATH']=str(pkg)
                x=subprocess.run([sys.executable,'-m','tools.tyrone_lint','--root',str(r),'--game',str(fixture.game),'--trusted-ref',ref,'--json',*args],cwd=pkg,env=env,capture_output=True,text=True)
                return x.returncode,json.loads(x.stdout)
            code,data=run('--create-baseline','--approve-baseline','--output',str(r/b.BASELINE));self.assertEqual(code,0,data)
            sha=fixture.commit('approved fixture baseline');code,data=run('--diff',ref=sha);self.assertEqual(code,0,data)
            fixture.write('common/scripted_effects/tyrone_demo_scripted_effects.txt','foo = {\n remove_caller = yes\n}\n');code,data=run('--diff',ref=sha);self.assertEqual(code,1,data);self.assertEqual(data['ratchet_comparison']['new'][0]['after']['path'],'events/caller.txt')
        finally:fixture.tearDown()
