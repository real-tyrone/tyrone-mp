"""Conservative project checks. Tiger owns engine semantics."""
import re, json, hashlib
from pathlib import Path
from dataclasses import dataclass, asdict

@dataclass
class Diagnostic:
    source: str
    rule: str
    path: str
    line: int | None
    severity: str
    message: str
    anchor: str = ""
    confidence: str = "strong"
    locations: list | None = None
    info: str | None = None
    native_severity: str | None = None
    def record(self):
        d = asdict(self)
        # Candidate identity for phase 7; multiplicity must be retained.
        fields = [self.source,self.rule,self.path,self.message,self.anchor]
        d['fingerprint'] = hashlib.sha256(json.dumps(fields,ensure_ascii=False).encode()).hexdigest()
        return d

# Comments and quoted strings are atomic; parameter/math syntax is not interpreted.
TOKEN = re.compile(r'#[^\n]*|"(?:\\.|[^"\\])*"|[{}]|[<>!?=]=|[=<>]|[^\s{}=<>"#]+',re.S)
DECIMAL = re.compile(r'^[+-]?\.\d+$')
DIRECTIVE = re.compile(r'^(REPLACE|INJECT|REPLACE_OR_CREATE|INJECT_OR_CREATE|CREATE):(.+)$')

def tokens(s):
    for m in TOKEN.finditer(s):
        if not m.group().startswith('#'):
            yield m.group(),m.start()

def definitions(ts):
    depth=0
    for i,(v,pos) in enumerate(ts):
        if depth==0 and i+2<len(ts) and ts[i+1][0]=='=' and ts[i+2][0]=='{' and v not in ('{','}'):
            mode=DIRECTIVE.match(v)
            yield (mode.group(2) if mode else v,mode.group(1) if mode else '',pos)
        if v=='{': depth+=1
        elif v=='}': depth-=1

def name_ok(cat,name,cfg):
    if cat in cfg['exact']: return name in cfg['exact'][cat]
    if cat in cfg['power_bloc_single']: return name==f'tyrone_{cat}.txt'
    if cat in cfg['regional']: return bool(re.fullmatch(r'(?:vanilla|tyrone)_'+cfg['regional'][cat]+r'_[a-z0-9_]+\.txt',name))
    if cat=='state_traits': return name=='00_tyrone_state_traits.txt' or bool(re.fullmatch(r'vanilla_[a-z0-9_]+\.txt',name))
    if cat in cfg['national_suffix']:
        prefix='00_' if cat in ('scripted_buttons','scripted_effects','scripted_guis','scripted_progress_bars','scripted_triggers') else ''
        if name==prefix+'vanilla_'+cat+'.txt': return True
        if cat=='on_actions' and name=='00_on_actions_yearly.txt': return True
        if name=='00_tyrone_'+cat+'.txt' and cat not in ('customizable_localization','decisions','diplomatic_actions','diplomatic_plays'): return True
        return bool(re.fullmatch((r'(?:entry_)?' if cat=='decisions' else '')+r'tyrone_[a-z0-9_]+_'+cat+r'\.txt',name))
    # General categories: only enforce custom filename form; vanilla file overrides require exact inventory.
    if name.startswith('tyrone_'): return bool(re.fullmatch(r'tyrone_[a-z0-9_]+\.txt',name))
    return True

def vanilla_index(game, categories):
    """Positive membership only; a missing key does not prove a custom definition."""
    index={}
    for cat in categories:
        base=game/'game/common'/cat
        keys={}
        if not base.is_dir(): continue
        for f in sorted(base.rglob('*.txt')):
            try: ts=list(tokens(f.read_text(encoding='utf-8-sig')))
            except (OSError,UnicodeError): continue
            for key,mode,pos in definitions(ts):
                if not key.startswith('@'): keys.setdefault(key,set()).add(f.relative_to(base).as_posix())
        index[cat]=keys
    return index

def project_scan(root,cfg,game=None):
    out=[]; index={}
    vanilla=vanilla_index(game,cfg.get('explicit_replace_categories',[])) if game else {}
    def add(rule,path,line,msg,anchor='',severity='error'):
        out.append(Diagnostic('tyrone',rule,path,line,severity,msg,anchor))
    files=[]
    for folder in ('common','events','gui','localization','data_binding','map_data'):
        base=root/folder
        if base.exists(): files.extend(p for p in base.rglob('*') if p.is_file() and p.suffix.lower() in ('.txt','.gui','.yml'))
    for p in sorted(files):
        path=p.relative_to(root).as_posix(); parts=path.split('/'); cat=parts[1] if parts[0]=='common' and len(parts)>2 else parts[0]
        try: raw=p.read_bytes(); s=raw.decode('utf-8-sig')
        except (OSError,UnicodeError) as e:
            add('FMT-005',path,None,'Cannot read UTF-8 text',severity='warning'); continue
        if parts[0]=='common' and p.suffix=='.txt' and cat!='history' and not name_ok(cat,p.name,cfg):
            add('NAM-001',path,None,'Filename violates category policy',p.name)
        custom=p.name.startswith(('tyrone_','00_tyrone_','tyr_','entry_tyrone_'))
        for n,line in enumerate(s.splitlines(),1):
            if line.endswith((' ','\t')): add('FMT-003',path,n,'Trailing whitespace',line.strip(),'warning')
            if custom and '\u2014' in line: add('FMT-007',path,n,'Em dash in custom file',line.strip())
            if re.search(r'^\s*#\s*tiger-ignore\b',line): add('POL-001',path,n,'Tiger suppression requires explicit approval',line.strip())
            if custom and re.search(r'^\s*#.*\b(?:TODO|FIXME)\b',line): add('ARC-003',path,n,'Review TODO/FIXME marker',line.strip(),'warning')
        if path.startswith('localization/english/') and p.suffix=='.yml':
            if not raw.startswith(b'\xef\xbb\xbf'): add('FMT-005',path,1,'English localization lacks UTF-8 BOM',severity='warning')
            # Tiger owns localization parsing, concepts, icons and reference checking.
            continue
        if p.suffix!='.txt' or parts[0] not in ('common','events'): continue
        ts=list(tokens(s)); depth=0; maxdepth=0; deepest=0
        for i,(v,pos) in enumerate(ts):
            if v=='{':
                depth+=1
                if depth>maxdepth: maxdepth=depth; deepest=pos
            elif v=='}': depth-=1
            elif v=='=' and custom and i>0 and i+1<len(ts):
                if (pos>0 and not s[pos-1].isspace()) or (pos+1<len(s) and not s[pos+1].isspace()):
                    add('FMT-002',path,s.count('\n',0,pos)+1,'Use whitespace around assignment operator',ts[i-1][0],'warning')
            elif DECIMAL.fullmatch(v) and i>0 and ts[i-1][0] in ('=','>','<','>=','<='):
                add('FMT-004',path,s.count('\n',0,pos)+1,'Decimal literal requires leading zero',v)
        if maxdepth>cfg['nesting_warning'] and custom: add('ARC-002',path,s.count('\n',0,deepest)+1,f'Nesting depth {maxdepth} exceeds review threshold',str(maxdepth),'warning')
        if depth!=0: continue # Tiger parses invalid syntax; do not infer definitions.
        if path=='common/on_actions/00_on_actions_yearly.txt' and ts: add('DB-008',path,1,'Intentional vanilla mask must contain comments only')
        for key,mode,pos in definitions(ts):
            line=s.count('\n',0,pos)+1
            if not mode and key in vanilla.get(cat,{}) and path.startswith('common/'):
                # A whole-file mask is a native override mechanism. Preserve it; phase 7 checks accidental restoration.
                relative='/'.join(parts[2:])
                if relative not in vanilla[cat][key]:
                    add('DB-001',path,line,'Vanilla definition has no explicit replacement directive',key)
            if mode and cat in ('events','defines','on_actions','named_colors'): add('DB-002',path,line,'Database entry mode prohibited by project policy',mode+':'+key)
            if mode.startswith('INJECT') and cat in ('scripted_effects','scripted_triggers'): add('DB-003' if cat=='scripted_effects' else 'DB-004',path,line,'INJECT prohibited for this category',key)
            # Multiple plain definitions in selected unambiguous databases only.
            if cat in ('scripted_effects','scripted_triggers','scripted_buttons','scripted_progress_bars','script_values','journal_entries','static_modifiers','game_concepts') and not key.startswith('@'):
                index.setdefault((cat,key),[]).append((path,line,mode))
    for (cat,key),entries in sorted(index.items()):
        plain=[e for e in entries if not e[2]]
        if len(plain)>1 and key not in cfg['intentional_duplicate_keys'].get(cat,[]):
            for path,line,_ in plain: add('DB-005',path,line,'Multiple plain definitions in '+cat,key)
    return out
