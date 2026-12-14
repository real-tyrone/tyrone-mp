import json,tempfile,unittest
from pathlib import Path
from tools.tyrone_lint.core import project_scan,name_ok,tokens,definitions
from tools.tyrone_lint.__main__ import normalize,game_root,main
ROOT=Path(__file__).resolve().parents[2]; CFG=json.loads((ROOT/'.codex/lint/rules.json').read_text())
class Tests(unittest.TestCase):
    def test_names(self):
        for cat,name,ok in [('scripted_triggers','tyrone_india.txt',False),('scripted_triggers','tyrone_india_scripted_triggers.txt',True),('on_actions','00_on_actions_yearly.txt',True),('script_values','vanilla_script_values.txt',True),('scripted_effects','00_vanilla_scripted_effects.txt',True),('decisions','entry_tyrone_germany_decisions.txt',True),('buildings','random.txt',False),('journal_entries','00_vanilla.txt',True)]:
            self.assertEqual(name_ok(cat,name,CFG),ok)
    def test_parser(self):
        s='# fake = {\nREPLACE:key = { text = "} # x" child = { foo = yes } }\n@x = 5'
        self.assertEqual([(k,m) for k,m,p in definitions(list(tokens(s)))],[('key','REPLACE')])
    def test_scan(self):
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);p=r/'common/scripted_effects/tyrone_india.txt';p.parent.mkdir(parents=True);p.write_text('INJECT:abc = { x = -.1 # .5\n text = ".5" }\n#tiger-ignore\n')
            ds=project_scan(r,CFG);self.assertEqual({x.rule for x in ds},{'NAM-001','FMT-004','DB-003','POL-001'})
    def test_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);p=r/'common/scripted_triggers/tyrone_india_scripted_triggers.txt';p.parent.mkdir(parents=True);p.write_text('foo = {}\nfoo = {}\ncountry_can_form_power_bloc = {}\ncountry_can_form_power_bloc = {}')
            self.assertEqual([x.anchor for x in project_scan(r,CFG) if x.rule=='DB-005'],['foo','foo'])
    def test_tiger(self):
        raw=[dict(key='missing-item',message='missing x',severity='error',confidence='weak',locations=[{'path':'game/a','from':'Vic3','linenr':1},{'path':'common\\a.txt','from':'MOD','linenr':7,'line':'x = yes','fullpath':'private'}])];d=normalize(raw)[0];self.assertEqual(d.path,'common/a.txt');self.assertEqual(d.severity,'warning');self.assertNotIn('fullpath',d.locations[1]);f=d.record()['fingerprint'];d.line=40;self.assertEqual(f,d.record()['fingerprint'])
    def test_bad_output(self):
        for v in ({},[{}],[dict(key='x',message='x',severity='error',confidence='strong',locations=[])]):
            with self.assertRaises(ValueError):normalize(v)
    def test_game(self):
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);(r/'game/events').mkdir(parents=True);(r/'game/events/titanic_events.txt').touch();(r/'launcher').mkdir();(r/'launcher/launcher-settings.json').write_text('{"rawVersion":"1.15.3"}');self.assertEqual(game_root(r/'game'),(r,'1.15.3'))
if __name__=='__main__':unittest.main()

class SemanticTests(unittest.TestCase):
    def test_explicit_migration(self):
        from tools.tiger_updater.semantics import apply,EFFECTS
        with tempfile.TemporaryDirectory() as d:
            r=Path(d); p=r/'src/vic3/tables/effects.rs';p.parent.mkdir(parents=True);logs=r/'logs';logs.mkdir()
            p.write_text('\n'.join(f'    ({scope}, "{k}", UncheckedTodo),' for k,(scope,v,expected) in EFFECTS.items()))
            (logs/'effects.log').write_text('\n'.join(f'## {k}\n**Supported Scopes**: {e}  \n' for k,(s,v,e) in EFFECTS.items()))
            self.assertEqual(len(apply(r,logs)),8);self.assertNotIn('UncheckedTodo',p.read_text());self.assertIn('Item(Item::Decree)',p.read_text())
    def test_fail_closed_missing_evidence(self):
        from tools.tiger_updater.semantics import apply
        with tempfile.TemporaryDirectory() as d:
            r=Path(d); p=r/'src/vic3/tables/effects.rs';p.parent.mkdir(parents=True);p.write_text('');(r/'effects.log').write_text('')
            with self.assertRaises(ValueError):apply(r,r)

class IntegrationTests(unittest.TestCase):
    def test_vanilla_override_mask(self):
        with tempfile.TemporaryDirectory() as d:
            r=Path(d); game=r/'install'; vanilla=game/'game/common/scripted_effects/vanilla.txt'; vanilla.parent.mkdir(parents=True);vanilla.write_text('foo = {}\nbar = {}')
            root=r/'mod';p=root/'common/scripted_effects/00_vanilla_scripted_effects.txt';p.parent.mkdir(parents=True);p.write_text('foo = {}\nREPLACE:bar = {}')
            (p.parent/'vanilla.txt').write_text('bar = {}')
            self.assertEqual([x.anchor for x in project_scan(root,CFG,game) if x.rule=='DB-001'],['foo'])
    def test_cli_provisional_and_missing(self):
        import contextlib,io,hashlib,subprocess,os
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);root=r/'mod';game=r/'game_root';(game/'game/events').mkdir(parents=True);(game/'game/events/titanic_events.txt').touch();(game/'launcher').mkdir();(game/'launcher/launcher-settings.json').write_text('{"rawVersion":"1.15.3"}')
            (root/'.metadata').mkdir(parents=True);(root/'.metadata/metadata.json').write_text('{}');(root/'.codex/lint').mkdir(parents=True);(root/'.codex/lint/rules.json').write_text(json.dumps(CFG));(root/'.codex/lint/vic3-tiger.conf').write_text('languages = { check = "english" }')
            args=['--root',str(root),'--game',str(game),'--json']
            out=io.StringIO()
            with contextlib.redirect_stdout(out): self.assertEqual(main(args),2)
            self.assertEqual(json.loads(out.getvalue())['status'],'incomplete')
            vendor=root/'tools/tiger';binary=vendor/'target/release'/('vic3-tiger.exe' if os.name=='nt' else 'vic3-tiger');binary.parent.mkdir(parents=True);binary.write_bytes(b'fake')
            stamp={'target':CFG['target'],'upstream':CFG['tiger_upstream'],'coverage':'provisional','binary_sha256':hashlib.sha256(b'fake').hexdigest()};(vendor/'TYRONE_BUILD.json').write_text(json.dumps(stamp))
            raw=[dict(key='missing-item',message='missing x',severity='error',confidence='strong',locations=[{'path':'common/a.txt','from':'MOD','linenr':1,'line':'x'}])]
            out=io.StringIO()
            with patch('tools.tyrone_lint.__main__.run',return_value=subprocess.CompletedProcess([],0,json.dumps(raw),'')) as mock,contextlib.redirect_stdout(out): self.assertEqual(main(args),2)
            report=json.loads(out.getvalue());self.assertEqual(report['status'],'incomplete');self.assertEqual(report['errors'],1);self.assertEqual(report['diagnostics'][0]['rule'],'TIG:missing-item');self.assertIn('--json',mock.call_args.args[0])

class ScopeTests(unittest.TestCase):
    def test_scopes(self):
        from tools.tiger_updater.semantics import apply_scopes,NEW_SCOPES
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);f=r/'src/scopes.rs';f.parent.mkdir();f.write_text('        #[cfg(feature = "vic3")] const StraitType = 1<<103;');g=r/'utils/src/bin/munch-script-docs.rs';g.parent.mkdir(parents=True);g.write_text('fn from_snake_case(s: &str) -> String {\n}')
            (r/'event_scopes.log').write_text('\n'.join(k+':\nEvaluate Triggers: yes' for k in NEW_SCOPES));self.assertEqual(len(apply_scopes(r,r)),6);self.assertIn('AiRegionalObjectiveType = 1<<109;',f.read_text());self.assertIn('"Bool".to_string()',g.read_text())
    def test_targets(self):
        from tools.tiger_updater.semantics import apply_targets
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);f=r/'src/vic3/tables/targets.rs';f.parent.mkdir(parents=True);f.write_text('.union(Scopes::StateRegion),\n        "region",\n        (Scopes::Country, "ai_gdp_comparison", Scopes::Value, Scope(Scopes::Country)),')
            (r/'event_targets.log').write_text('### region\nInput Scopes: building, diplomatic_play, hq, interest_marker, province, state, state_region, ai_regional_objective\nOutput Scopes: strategic_region\n### ai_become_subject_value\nai_become_subject_value:root\nRequires Data: yes\nInput Scopes: country\nOutput Scopes: value\n');self.assertEqual(len(apply_targets(r,r)),2);self.assertIn('Scopes::AiRegionalObjective',f.read_text());self.assertIn('"ai_become_subject_value"',f.read_text())
