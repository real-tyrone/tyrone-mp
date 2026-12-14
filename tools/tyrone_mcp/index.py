"""Incremental lexical index. Results are source candidates, never engine proofs."""
from __future__ import annotations
import hashlib, json, os, re, sqlite3, urllib.request
from pathlib import Path
from bisect import bisect_right
from tools.tyrone_lint.core import tokens, definitions
from tools.tyrone_lint.__main__ import game_root

ROOT=Path(__file__).resolve().parents[2]
MANIFEST=json.loads(Path(__file__).with_name('api_manifest.json').read_text())
VERSION=MANIFEST['version']
TEXT={'.txt','.gui','.yml','.log','.md','.jsonl'}
ASSETS={'.dds','.png','.tga','.jpg','.jpeg','.webp','.asset','.mesh','.anim','.mp4','.bk2','.ogg','.wav'}
LOC=re.compile(r'^\s*([\w.\-]+):(?:\d+)?\s+"',re.M)
IDENT=re.compile(r'^[A-Za-z0-9_@.\-:()]+$')

def cache_root(root,game):
    ident=hashlib.sha256((str(root)+'\0'+str(game)).encode()).hexdigest()[:20]
    return Path(os.getenv('LOCALAPPDATA') or os.getenv('XDG_CACHE_HOME') or Path.home()/'.cache')/'TyroneMCP'/ident

def blob_sha(raw): return hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()

def fetch_api(folder):
    folder.mkdir(parents=True,exist_ok=True)
    for name,expected in MANIFEST['blobs'].items():
        p=folder/name
        if p.is_file() and blob_sha(p.read_bytes())==expected: continue
        url=f'https://raw.githubusercontent.com/Victoria-3-Modding-Co-op/Modding-Digests/{MANIFEST["commit"]}/{VERSION}/docs/{name}'
        with urllib.request.urlopen(url,timeout=60) as f: raw=f.read(4_000_001)
        if blob_sha(raw)!=expected: raise ValueError('API dump blob mismatch: '+name)
        tmp=p.with_suffix(p.suffix+'.tmp'); tmp.write_bytes(raw); tmp.replace(p)

def safe_files(base,folders):
    for sub in folders:
        p=base/sub
        if not p.exists() or any((base.joinpath(*Path(sub).parts[:i])).is_symlink() for i in range(1,len(Path(sub).parts)+1)): continue
        if p.is_file(): yield p;continue
        for cur,dirs,files in os.walk(p,followlinks=False):
            cur=Path(cur); dirs[:]=sorted(d for d in dirs if not (cur/d).is_symlink() and d not in ('.git','__pycache__','target'))
            for name in sorted(files):
                f=cur/name
                if not f.is_symlink() and f.is_file(): yield f

def clip(s,n=1800): return s if len(s)<=n else s[:n]+'\n[truncated; use read_source]'

def parse_entries(path,s,source):
    """Yield kind,key,start line,end line; preserve multiple definitions and provenance."""
    lines=s.splitlines(); starts=[0]+[m.end() for m in re.finditer('\n',s)]
    line=lambda offset:bisect_right(starts,offset)
    if source=='api':
        if path.startswith('data_types_'):
            marks=[]
            for i,x in enumerate(lines):
                if not x.strip() or (i>0 and lines[i-1].strip()):continue
                if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.]*(?:\s*\(.*\))?',x.strip()):continue
                if any(y.startswith('Definition type:') for y in lines[i+1:i+5]):marks.append((i+1,x.strip().split('(')[0].strip()))
            kind='datatype'
        else:
            kind={'effects.log':'effect','triggers.log':'trigger','event_targets.log':'event_target','event_scopes.log':'scope','modifiers.log':'modifier','on_actions.log':'on_action','custom_localization.log':'custom_localization'}.get(path,'api')
            marks=[(i+1,m.group(1).strip()) for i,x in enumerate(lines) if (m:=re.match(r'^#{2,3}\s+(.+?)\s*$',x))]
            if not marks and path in ('event_scopes.log','modifiers.log','on_actions.log','custom_localization.log'): marks=[(i+1,x[:-1]) for i,x in enumerate(lines) if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*:',x)]
        for i,(start,key) in enumerate(marks): yield kind,key,start,marks[i+1][0]-1 if i+1<len(marks) else len(lines),''
    elif path.endswith('.yml'):
        for m in LOC.finditer(s): yield 'localization',m.group(1),line(m.start(1)),line(m.start(1)),''
    elif path.endswith('.jsonl') and source=='docs':
        for i,x in enumerate(lines,1):
            if x.strip():
                d=json.loads(x);yield 'golden' if 'owner_decision' in d else 'pattern',d['id'],i,i,''
    elif source=='docs' and path.endswith('.md'):
        marks=[(i+1,x) for i,x in enumerate(lines) if x.startswith('#')]
        for i,(start,title) in enumerate(marks):
            m=re.search(r'\b[A-Z]+-LOC-\d{3}\b',title)
            if m: yield 'rule',m.group(),start,marks[i+1][0]-1 if i+1<len(marks) else len(lines),''
    elif path.endswith('.txt') and path.startswith(('common/','events/')):
        ts=list(tokens(s)); depth=0; end={}; stack=[]
        for i,(v,pos) in enumerate(ts):
            if v=='{': stack.append(i);depth+=1
            elif v=='}':
                depth-=1
                if stack: end[stack.pop()]=pos
        positions={pos:i for i,(_,pos) in enumerate(ts)}
        cat=path.split('/')[1] if path.startswith('common/') else 'events'
        # Includes top-level scalar script values, not just block definitions.
        for key,mode,pos in definitions(ts):
            i=positions[pos]; yield cat,key,line(pos),line(end.get(i+2,pos)),mode
        if cat=='script_values':
            depth=0
            for i,(v,pos) in enumerate(ts):
                if depth==0 and i+2<len(ts) and ts[i+1][0]=='=' and ts[i+2][0]!='{' and v not in ('{','}','=') and not v.startswith('@'):
                    mode,key=(v.split(':',1) if ':' in v else ('',v));yield cat,key,line(pos),line(ts[i+2][1]),mode
                if v=='{':depth+=1
                elif v=='}':depth-=1

class Index:
    def __init__(self,root,game,cache):
        self.root=Path(root).resolve();self.game_input=Path(game).expanduser().resolve();self.cache=Path(cache).resolve();self.cache.mkdir(parents=True,exist_ok=True)
        self.db=sqlite3.connect(self.cache/'index.sqlite3',timeout=30);self.db.row_factory=sqlite3.Row
        self.db.executescript('''PRAGMA foreign_keys=ON; CREATE TABLE IF NOT EXISTS files(id INTEGER PRIMARY KEY, source TEXT,path TEXT,mtime INTEGER,size INTEGER,body TEXT,sha TEXT,UNIQUE(source,path));CREATE TABLE IF NOT EXISTS entries(file_id INTEGER REFERENCES files(id) ON DELETE CASCADE,kind TEXT,key TEXT,start INTEGER,end INTEGER,mode TEXT);CREATE INDEX IF NOT EXISTS lookup ON entries(key,kind);CREATE INDEX IF NOT EXISTS entry_file ON entries(file_id);CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY,value TEXT);''')
        self.notes=[];self.game=None;self.version=None;self.report=None
        with self.db:
            schema=self.db.execute("SELECT value FROM meta WHERE key='index_schema'").fetchone()
            if schema is None or schema['value']!='2':
                self.db.execute('DELETE FROM files');self.db.execute("INSERT OR REPLACE INTO meta VALUES('index_schema','2')")
    def refresh(self,force=False):
        self.notes=[];self.game=None;self.version=None
        try:
            game,v=game_root(self.game_input);self.version=v
            if v!=VERSION: self.notes.append(f'Vanilla version {v} differs from target {VERSION}; vanilla not indexed')
            else: self.game=game/'game'
        except (OSError,ValueError,KeyError,TypeError) as e: self.notes.append('Vanilla unavailable: '+str(e))
        bases={'tyrone':(self.root,('common','events','gui','localization','data_binding','map_data','gfx','sound','music','interface','dlc')),'docs':(self.root,('docs/guides','docs/golden_dataset','docs/vanilla_patterns','.codex/conventions.md','.codex/verified_modifiers.md')),'api':(self.cache/'api',tuple(MANIFEST['blobs']))}
        if self.game: bases['vanilla']=(self.game,('common','events','gui','localization','data_binding','map_data','gfx','sound','music','interface','dlc'))
        seen=set();changed=0;missing=[]
        with self.db:
            old={(r['source'],r['path']):r for r in self.db.execute('SELECT id,source,path,mtime,size,sha FROM files')}
            for source,(base,folders) in bases.items():
                for f in safe_files(base,folders):
                    path=f.relative_to(base).as_posix();suffix=f.suffix.lower()
                    if suffix not in TEXT|ASSETS:continue
                    k=(source,path);st=f.stat();prev=old.get(k)
                    if prev and not force and prev['mtime']==st.st_mtime_ns and prev['size']==st.st_size:seen.add(k);continue
                    if suffix in TEXT:
                        if st.st_size>16_000_000: self.notes.append('Skipped large file: '+source+'/'+path);continue
                        raw=f.read_bytes();sha=hashlib.sha256(raw).hexdigest()
                        if source=='api' and blob_sha(raw)!=MANIFEST['blobs'][path]: self.notes.append('Unverified API dump skipped: '+path);continue
                        try:s=raw.decode('utf-8-sig',errors='replace' if source=='api' else 'strict')
                        except UnicodeError:self.notes.append('Unreadable text: '+source+'/'+path);continue
                    else:s='';sha='asset-path-only'
                    if prev:self.db.execute('DELETE FROM files WHERE id=?',(prev['id'],))
                    cur=self.db.execute('INSERT INTO files(source,path,mtime,size,body,sha) VALUES(?,?,?,?,?,?)',(source,path,st.st_mtime_ns,st.st_size,s,sha));fid=cur.lastrowid
                    self.db.executemany('INSERT INTO entries VALUES(?,?,?,?,?,?)',((fid,*e) for e in parse_entries(path,s,source)))
                    seen.add(k);changed+=1
            for k,r in old.items():
                if k not in seen:self.db.execute('DELETE FROM files WHERE id=?',(r['id'],));changed+=1
        missing=[x for x in MANIFEST['blobs'] if ('api',x) not in seen]
        if missing:self.notes.append('Missing verified API dumps: '+', '.join(missing)+'; run --fetch-api once')
        return {'version':self.version,'target':VERSION,'changed_files':changed,'counts':dict(self.db.execute('SELECT source,count(*) FROM files GROUP BY source').fetchall()),'notes':self.notes[:15]+([f'{len(self.notes)-15} more coverage notes omitted'] if len(self.notes)>15 else []),'coverage':'lexical candidates; incomplete files and DLC/load-order semantics require manual verification'}
    def lookup(self,key,kind='',source='',limit=5):
        if not IDENT.fullmatch(key):raise ValueError('Use exact identifier, not arbitrary path or expression')
        sql='SELECT e.*,f.source,f.path,f.body FROM entries e JOIN files f ON f.id=e.file_id WHERE e.key=? COLLATE NOCASE';args=[key]
        if kind:sql+=' AND e.kind=?';args.append(kind)
        if source:sql+=' AND f.source=?';args.append(source)
        sql+=" ORDER BY CASE f.source WHEN 'tyrone' THEN 0 WHEN 'vanilla' THEN 1 ELSE 2 END,f.path,e.start LIMIT ?";args.append(limit+1)
        rows=self.db.execute(sql,args).fetchall();out=[]
        for r in rows[:limit]:out.append(self.entry(r))
        return {'results':out,'more':len(rows)>limit,'note':'Exact lexical matches, not effective load-order resolution. Missing result does not prove absence.'}
    def entry(self,r):
        s=r['body'].splitlines();return {'source':r['source'],'path':r['path'],'key':r['key'],'kind':r['kind'],'start':r['start'],'end':r['end'],'mode':r['mode'],'excerpt':clip('\n'.join(s[r['start']-1:r['end']])), 'evidence': {'api':'pinned '+VERSION+' game documentation; not runtime proof','vanilla':'installed '+str(self.version)+' static source','tyrone':'current mod source','docs':'approved or documented reference; inspect status and limitations'}[r['source']]}
    def references(self,key,source='tyrone',limit=10,offset=0):
        if not IDENT.fullmatch(key):raise ValueError('Use exact identifier')
        rx=re.compile(r'(?<![A-Za-z0-9_])'+re.escape(key)+r'(?![A-Za-z0-9_])',re.I);out=[];skipped=0
        for r in self.db.execute('SELECT source,path,body FROM files WHERE source=? AND instr(lower(body),lower(?))>0 ORDER BY path',(source,key)):
            for i,line in enumerate(r['body'].splitlines(),1):
                if rx.search(line):
                    if skipped<offset:skipped+=1;continue
                    out.append({'source':source,'path':r['path'],'line':i,'excerpt':clip(line.strip(),400)})
                    if len(out)>limit:return {'results':out[:limit],'next_offset':offset+limit,'note':'Lexical hits include comments, declarations and strings; dynamic references may be absent.'}
        return {'results':out,'next_offset':None,'note':'Lexical hits include comments, declarations and strings; dynamic references may be absent.'}
    def examples(self,query,category='',collection='all',limit=4):
        terms=re.findall(r'[\w-]+',query.lower())[:12];out=[]
        for r in self.db.execute("SELECT e.*,f.source,f.path,f.body FROM entries e JOIN files f ON f.id=e.file_id WHERE e.kind IN ('golden','pattern','rule') ORDER BY f.path,e.start"):
            if collection!='all' and r['kind']!=collection:continue
            text='\n'.join(r['body'].splitlines()[r['start']-1:r['end']]); data={}
            if r['kind'] in ('golden','pattern'):
                data=json.loads(text)
                if category and data.get('category')!=category:continue
            elif category:continue
            searchable=(r['key']+' '+str(data.get('title',''))+' '+str(data.get('category',''))+' '+text).lower()
            score=sum(1 for t in terms if t in searchable)+sum(3 for t in terms if t in (r['key']+' '+str(data.get('title',''))).lower())
            if terms and not score:continue
            row={'source':'docs','path':r['path'],'line':r['start'],'id':r['key'],'kind':r['kind'],'title':data.get('title',r['key']),'category':data.get('category'),'status':data.get('technical_status',data.get('status')),'rules':data.get('rules',[]),'excerpt':clip(str(data.get('golden',data.get('syntax',text))),1250),'checks':data.get('acceptance_checks',data.get('checks',[])),'limitations':clip(str(data.get('limitations',data.get('notes',''))),500)}
            out.append((score,row))
        out.sort(key=lambda t:(-t[0],t[1]['id']));return {'results':[r for _,r in out[:limit]],'more':len(out)>limit,'note':'Approved style is not proof of target-version syntax.'}
    def read(self,source,path,start=1,count=30):
        r=self.db.execute('SELECT body,sha FROM files WHERE source=? AND path=?',(source,path)).fetchone()
        if not r:raise ValueError('Path not present in allowed index')
        lines=r['body'].splitlines();end=min(len(lines),start+count-1)
        return {'source':source,'path':path,'start':start,'end':end,'total_lines':len(lines),'sha256':r['sha'],'excerpt':clip('\n'.join(f'{i}: {lines[i-1]}' for i in range(start,end+1)),6000)}
    def assets(self,query,limit=10):
        needle=query.lower().replace('\\','/');out=[]
        for r in self.db.execute("SELECT source,path FROM files WHERE sha='asset-path-only' AND instr(lower(path),?)>0 ORDER BY source DESC,path LIMIT ?",(needle,limit+1)):out.append(dict(r))
        return {'results':out[:limit],'more':len(out)>limit,'note':'Path existence only; not icon name mapping, engine visibility or licensing proof.'}
