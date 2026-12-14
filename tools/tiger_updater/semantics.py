"""Small, reviewed migrations using existing Tiger validators. Not a complete 1.15 port."""
import re
from pathlib import Path
# Evidence: Modding Digests 1.15.3/docs/effects.log at d77a1c0.
# Each mapping has exact scope and a documented argument type or literal form.
EFFECTS = {
    'add_decree': ('Scopes::Country.union(Scopes::State)', 'Item(Item::Decree)', 'country, state'),
    'remove_decree': ('Scopes::Country.union(Scopes::State)', 'Item(Item::Decree)', 'country, state'),
    'destroy_power_bloc': ('Scopes::PowerBloc', 'Boolean', 'power_bloc'),
    'leave_power_bloc': ('Scopes::Country', 'Boolean', 'country'),
    'change_power_bloc_name': ('Scopes::PowerBloc', 'Item(Item::Localization)', 'power_bloc'),
    'enact_law': ('Scopes::Country', 'Scope(Scopes::LawType)', 'country'),
    'establish_cossack_host': ('Scopes::State', 'Boolean', 'state'),
    'remove_cossack_host': ('Scopes::State', 'Boolean', 'state'),
}

def apply(src: Path, logs: Path):
    file=src/'src/vic3/tables/effects.rs'; s=file.read_text(encoding='utf-8'); doc=(logs/'effects.log').read_text(encoding='utf-8-sig',errors='replace')
    sections={m.group(1):m.group(2) for m in re.finditer(r'^## ([^\r\n]+)\r?\n(.*?)(?=^## |\Z)',doc,re.M|re.S)}
    updated=[]
    for key,(scope,validator,expected) in EFFECTS.items():
        section=sections.get(key,''); found=re.search(r'^\*\*Supported Scopes\*\*:\s*([^\r\n]+)',section,re.M)
        if not found or found.group(1).strip()!=expected: raise ValueError(f'Unexpected target scope docs: {key}')
        # Upstream generator emits these rows before rustfmt, one line per entry.
        pat=r'^\s*\(Scopes::[^\n]*?, "'+re.escape(key)+r'", UncheckedTodo\),[ \t]*$'
        repl=f'    ({scope}, "{key}", {validator}),' 
        s,count=re.subn(pat,repl,s,flags=re.M)
        if count!=1: raise ValueError(f'Expected exactly one generated unchecked row for {key}; found {count}. Review upstream changes.')
        updated.append(key)
    file.write_text(s,encoding='utf-8');return updated

NEW_SCOPES={
    'political_movement_category':'PoliticalMovementCategory',
    'container':'Container',
    'harvest_condition_area':'HarvestConditionArea',
    'ai_regional_objective':'AiRegionalObjective',
    'ai_strategic_region_stance_type':'AiStrategicRegionStanceType',
    'ai_regional_objective_type':'AiRegionalObjectiveType',
}

def apply_scopes(src: Path,logs: Path):
    file=src/'src/scopes.rs'; s=file.read_text(encoding='utf-8'); doc=(logs/'event_scopes.log').read_text(encoding='utf-8-sig',errors='replace')
    anchor='        #[cfg(feature = "vic3")] const StraitType = 1<<103;'
    if s.count(anchor)!=1: raise ValueError('Unexpected upstream scope layout')
    additions=[]
    for i,(name,ident) in enumerate(NEW_SCOPES.items(),104):
        if not re.search(r'^'+re.escape(name)+r':\s*$',doc,re.M): raise ValueError(f'Scope absent in target docs: {name}')
        if re.search(r'const\s+'+ident+r'\s*=',s): raise ValueError(f'Scope already exists: {ident}')
        if re.search(r'#\[cfg\(feature = "vic3"\)\] const \w+ = 1<<'+str(i)+r';',s): raise ValueError('Scope bit occupied')
        additions.append(f'        #[cfg(feature = "vic3")] const {ident} = 1<<{i};')
    s=s.replace(anchor,anchor+'\n'+'\n'.join(additions));file.write_text(s,encoding='utf-8')
    # The upstream utility mechanically converts boolean to Boolean; Tiger's bitflag is Bool.
    gen=src/'utils/src/bin/munch-script-docs.rs'; text=gen.read_text(encoding='utf-8'); a='fn from_snake_case(s: &str) -> String {'
    if text.count(a)!=1: raise ValueError('Unexpected upstream utility layout')
    gen.write_text(text.replace(a,a+'\n    if s.trim() == "boolean" { return "Bool".to_string(); }'),encoding='utf-8')
    return list(NEW_SCOPES)

def apply_targets(src: Path,logs: Path):
    path=src/'src/vic3/tables/targets.rs'; s=path.read_text(encoding='utf-8'); doc=(logs/'event_targets.log').read_text(encoding='utf-8-sig',errors='replace')
    sections={m.group(1):m.group(2) for m in re.finditer(r'^### ([^\r\n]+)\r?\n(.*?)(?=^### |\Z)',doc,re.M|re.S)}
    checks={'region':['Input Scopes: building, diplomatic_play, hq, interest_marker, province, state, state_region, ai_regional_objective','Output Scopes: strategic_region'], 'ai_become_subject_value':['Requires Data: yes','Input Scopes: country','Output Scopes: value','ai_become_subject_value:root']}
    for k,required in checks.items():
        if any(x not in sections.get(k,'') for x in required):raise ValueError(f'Unexpected target docs: {k}')
    a='.union(Scopes::StateRegion),\n        "region",';b='.union(Scopes::StateRegion)\n            .union(Scopes::AiRegionalObjective),\n        "region",'
    if s.count(a)!=1:raise ValueError('Unexpected region row')
    s=s.replace(a,b)
    a='        (Scopes::Country, "ai_gdp_comparison", Scopes::Value, Scope(Scopes::Country)),'
    if s.count(a)!=1 or '"ai_become_subject_value"' in s:raise ValueError('Unexpected AI comparison table')
    s=s.replace(a,'        (Scopes::Country, "ai_become_subject_value", Scopes::Value, Scope(Scopes::Country)),\n'+a)
    path.write_text(s,encoding='utf-8');return list(checks)
