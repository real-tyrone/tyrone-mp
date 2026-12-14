import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from tools.tyrone_mcp.index import Index,ROOT,parse_entries,blob_sha,VERSION
from tools.tyrone_mcp.__main__ import Service,args_for
from tools.tyrone_lint.baseline import protected

class Fixtures(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.base=Path(self.tmp.name)
        self.root=self.base/'mod';self.game=self.base/'vic3';self.cache=self.base/'cache'
        self.put(self.root,'.metadata/metadata.json','{}');self.put(self.game,'game/events/titanic_events.txt','# signature\n')
        self.put(self.game,'launcher/launcher-settings.json',json.dumps({'rawVersion':VERSION}))
        self.put(self.root,'common/scripted_effects/tyrone_test_scripted_effects.txt','REPLACE:shared_effect = {\n  log = "hello }" # }\n}\nnew_effect = { shared_effect = yes }\n')
        self.put(self.game,'game/common/scripted_effects/00_test.txt','shared_effect = { log = "vanilla" }\n')
        self.put(self.root,'common/script_values/tyrone_test_script_values.txt','test_scalar = 12\ntest_block = { value = 5 }\n')
        self.put(self.root,'localization/english/tyr_test_l_english.yml','l_english:\n test_key:0 "Test"\n')
        self.put(self.root,'gfx/interface/test.dds','fake image')
        self.put(self.root,'docs/golden_dataset/dataset.jsonl',json.dumps({'id':'GD-TEST-001','title':'Secondary hover','category':'bars','owner_decision':'golden','technical_status':'pending','golden':'factor only','rules':['BAR-LOC-002'],'acceptance_checks':['verify formula']})+'\n')
        self.put(self.root,'docs/guides/test.md','### BAR-LOC-002: Secondary tooltip\nAlways explain non-obvious factors.\n### Next\nOther content.\n')
        self.i=Index(self.root,self.game,self.cache);self.addCleanup(self.i.db.close)
    def put(self,root,p,s):
        f=root/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s,encoding='utf-8');return f
    def test_definition_and_override(self):
        self.i.refresh();rows=self.i.lookup('shared_effect')['results'];self.assertEqual(len(rows),2);self.assertEqual(rows[0]['mode'],'REPLACE');self.assertEqual(rows[0]['end'],3);self.assertEqual(rows[1]['source'],'vanilla')
    def test_scalar_values(self):
        self.i.refresh();self.assertEqual(self.i.lookup('test_scalar')['results'][0]['kind'],'script_values');self.assertEqual(len(self.i.lookup('test_block')['results']),1)
    def test_localization(self):
        self.i.refresh();self.assertIn('Test',self.i.lookup('test_key',kind='localization')['results'][0]['excerpt'])
    def test_references(self):
        self.i.refresh();r=self.i.references('shared_effect',limit=1);self.assertEqual(r['next_offset'],1);self.assertEqual(len(self.i.references('shared_effect',offset=1)['results']),1)
    def test_refresh_and_delete(self):
        self.i.refresh();self.assertEqual(self.i.refresh()['changed_files'],0);f=self.put(self.root,'common/scripted_effects/tyrone_test_scripted_effects.txt','different = { }\n');self.i.refresh();self.assertEqual(len(self.i.lookup('shared_effect')['results']),1);self.assertEqual(len(self.i.lookup('different')['results']),1);f.unlink();self.i.refresh();self.assertFalse(self.i.lookup('different')['results'])
    def test_version_invalidates(self):
        self.i.refresh();self.put(self.game,'launcher/launcher-settings.json','{"rawVersion":"1.16.0"}');r=self.i.refresh();self.assertTrue(any('differs' in x for x in r['notes']));self.assertFalse(self.i.lookup('shared_effect',source='vanilla')['results'])
    def test_golden_and_rule(self):
        self.i.refresh();r=self.i.examples('secondary hover',collection='golden')['results'][0];self.assertEqual(r['id'],'GD-TEST-001');self.assertEqual(r['status'],'pending');self.assertEqual(self.i.examples('BAR-LOC-002',collection='rule')['results'][0]['id'],'BAR-LOC-002')
    def test_asset_and_read_bounds(self):
        self.i.refresh();self.assertEqual(self.i.assets('test.dds')['results'][0]['source'],'tyrone');r=self.i.read('tyrone','common/scripted_effects/tyrone_test_scripted_effects.txt',1,2);self.assertEqual(r['end'],2);self.assertRaises(ValueError,self.i.read,'tyrone','../secret')
    def test_unverified_api(self):
        self.put(self.cache,'api/effects.log','## enact_law\n**Supported Scopes**: country\n');r=self.i.refresh();self.assertTrue(any('Unverified' in x for x in r['notes']));self.assertFalse(self.i.lookup('enact_law',source='api')['results'])
    def test_verified_api(self):
        raw=b'## enact_law\n**Supported Scopes**: country\n';f=self.put(self.cache,'api/effects.log',raw.decode());f.write_bytes(raw);expected=blob_sha(raw)
        with patch.dict('tools.tyrone_mcp.index.MANIFEST',{'blobs':{'effects.log':expected}}):
            self.i.refresh();r=self.i.lookup('enact_law',source='api')['results'][0];self.assertEqual(r['kind'],'effect');self.assertIn('country',r['excerpt'])
    def test_no_trusted_ref(self):
        with patch.dict(os.environ,{'TYRONE_TRUSTED_REF':''}):
            s=Service(self.i,self.game);self.assertEqual(s.validate()['status'],'incomplete');self.assertEqual(s.page()['status'],'unavailable')
    def test_validation_contract(self):
        with patch.dict(os.environ,{'TYRONE_TRUSTED_REF':'a'*40}):
            s=Service(self.i,self.game);report={'status':'fail','diagnostics':[{'rule':'NAM-001','path':'x','message':'bad','severity':'error'}]}
            fake=subprocess.CompletedProcess([],1,json.dumps(report),'')
            with patch('tools.tyrone_mcp.__main__.subprocess.run',return_value=fake) as call:
                self.assertEqual(s.validate()['results'][0]['rule'],'NAM-001');cmd=call.call_args.args[0];self.assertIn('--diff',cmd);self.assertIn('a'*40,cmd);self.assertNotIn('--approve-baseline',cmd)
            with patch('tools.tyrone_mcp.__main__.subprocess.run',return_value=subprocess.CompletedProcess([],0,json.dumps(report),'')):
                self.assertEqual(s.validate()['status'],'incomplete');self.assertEqual(s.page()['status'],'unavailable')
    def test_protocol_real_process(self):
        req=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'fixture','version':'1'}}},{'jsonrpc':'2.0','method':'notifications/initialized'},{'jsonrpc':'2.0','id':2,'method':'tools/list'},{'jsonrpc':'2.0','id':3,'method':'tools/call','params':{'name':'lookup_definition','arguments':{'key':'shared_effect'}}},{'jsonrpc':'2.0','id':4,'method':'tools/call','params':{'name':'read_source','arguments':{'source':'tyrone','path':'../secret'}}},{'jsonrpc':'2.0','id':5,'method':'ping'}]
        cmd=[sys.executable,'-B','-m','tools.tyrone_mcp','--root',str(self.root),'--game',str(self.game),'--cache',str(self.cache)]
        r=subprocess.run(cmd,cwd=ROOT,input='\n'.join(map(json.dumps,req))+'\n',text=True,capture_output=True,timeout=20);self.assertEqual(r.returncode,0,r.stderr);resp={x['id']:x for x in map(json.loads,r.stdout.splitlines())};self.assertEqual(len(resp),5);self.assertEqual(len(resp[2]['result']['tools']),9);self.assertEqual(len(json.loads(resp[3]['result']['content'][0]['text'])['results']),2);self.assertTrue(resp[4]['result']['isError'])
    def test_router_preserves_policy(self):
        from tools.tyrone_mcp.install import activate
        old=self.put(self.root,"AGENTS.md","old detailed policy\n");self.put(self.root,".codex/AGENTS.router.md","new router\n");activate(self.root);self.assertEqual(old.read_text(),"new router\n");self.assertEqual((self.root/".codex/AGENTS.detailed.md").read_text(),"old detailed policy\n");self.assertIn("already",activate(self.root))
        old.write_text("new independent work");self.assertRaises(ValueError,activate,self.root);self.assertEqual(old.read_text(),"new independent work")
    def test_protected_framework(self):
        self.put(self.root,'.agents/skills/test/SKILL.md','policy');self.put(self.root,'tools/tyrone_mcp/test.py','policy');p=protected(self.root);self.assertIn('.agents/skills/test/SKILL.md',p);self.assertIn('tools/tyrone_mcp/test.py',p);self.assertIn('docs/golden_dataset/dataset.jsonl',p)

class Contracts(unittest.TestCase):
    def test_argument_validation(self):
        for a in ({'mode':'--create-baseline'},{'mode':'diff','trusted_ref':'x'}):self.assertRaises(ValueError,args_for,'validate_repository',a)
        self.assertRaises(ValueError,args_for,'lookup_definition',{'key':'x','limit':True});self.assertRaises(ValueError,args_for,'read_source',{'source':'vanilla','path':'x','count':10000})
    def test_api_formats(self):
        for path,kind in [('modifiers.log','modifier'),('custom_localization.log','custom_localization'),('on_actions.log','on_action')]:
            p=list(parse_entries(path,'some_key:\n  Mask: state\nnext_key:\n  Scope: country\n','api'));self.assertEqual(p[0][:3],(kind,'some_key',1));self.assertEqual(len(p),2)
        p=list(parse_entries('data_types_common.txt','GetVariableSystem\nDescription: Access global\nDefinition type: Global promote\nReturn type: VariableSystem\n','api'));self.assertEqual(p[0][:3],('datatype','GetVariableSystem',1))
    def test_api_parse(self):
        p=list(parse_entries('data_types_common.txt','Scope.ScriptValue(Arg0)\nDefinition type: Function\nReturn type: CFixedPoint\n\n-----------------------\n\nOther\nDefinition type: Type\n','api'));self.assertEqual(p[0][:3],('datatype','Scope.ScriptValue',1))
        p=list(parse_entries('event_targets.log','### region\nInput Scopes: state\nOutput Scopes: strategic_region\n','api'));self.assertEqual(p[0][:3],('event_target','region',1))
if __name__=='__main__':unittest.main()
