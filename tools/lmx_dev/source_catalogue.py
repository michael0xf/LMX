"""Persistent source inventory, with live views excluding stale inputs."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import time
from datetime import datetime, timezone
from .tree_selection import DEFAULT_TREE, DRAFT_TREE, select_tree

SCHEMA = '''
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS file(id INTEGER PRIMARY KEY,path TEXT NOT NULL UNIQUE,sha256 TEXT NOT NULL,producer TEXT NOT NULL,indexedAt TEXT NOT NULL,phase TEXT NOT NULL,closure TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS node(id INTEGER PRIMARY KEY,file INTEGER REFERENCES file(id) ON DELETE CASCADE,parent INTEGER REFERENCES node(id) ON DELETE CASCADE,idx INTEGER NOT NULL,kind TEXT NOT NULL CHECK(kind IN ('structure','leaf')),head TEXT,type TEXT,value TEXT,line INTEGER,col INTEGER,endLine INTEGER,endCol INTEGER,context TEXT);
CREATE TABLE IF NOT EXISTS decl(id INTEGER PRIMARY KEY,node INTEGER REFERENCES node(id) ON DELETE CASCADE,name TEXT,type TEXT,scope INTEGER REFERENCES node(id) ON DELETE CASCADE,role TEXT);
CREATE TABLE IF NOT EXISTS ref(id INTEGER PRIMARY KEY,node INTEGER REFERENCES node(id) ON DELETE CASCADE,name TEXT,decl INTEGER REFERENCES decl(id) ON DELETE SET NULL,via TEXT);
CREATE TABLE IF NOT EXISTS diag(id INTEGER PRIMARY KEY,file INTEGER REFERENCES file(id) ON DELETE CASCADE,phase TEXT,code TEXT,message TEXT,line INTEGER,col INTEGER);
CREATE TABLE IF NOT EXISTS csym(decl INTEGER REFERENCES decl(id) ON DELETE CASCADE,cName TEXT,kind TEXT);
CREATE TABLE IF NOT EXISTS ledger(module TEXT,newModule TEXT,state TEXT,details TEXT);
CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY,value TEXT);
CREATE INDEX IF NOT EXISTS node_file ON node(file);
CREATE INDEX IF NOT EXISTS node_parent ON node(parent,idx);
CREATE INDEX IF NOT EXISTS node_head ON node(head);
CREATE INDEX IF NOT EXISTS decl_name ON decl(name);
CREATE INDEX IF NOT EXISTS ref_name ON ref(name);
CREATE INDEX IF NOT EXISTS csym_name ON csym(cName);
-- Every column that references another table is indexed: ON DELETE CASCADE/SET NULL looks the referring rows up
-- by it, and without the index deleting one file's nodes scans decl and ref once per node (130 s for 13.6k nodes).
CREATE INDEX IF NOT EXISTS decl_node ON decl(node);
CREATE INDEX IF NOT EXISTS decl_scope ON decl(scope);
CREATE INDEX IF NOT EXISTS ref_node ON ref(node);
CREATE INDEX IF NOT EXISTS ref_decl ON ref(decl);
CREATE INDEX IF NOT EXISTS csym_decl ON csym(decl);
CREATE INDEX IF NOT EXISTS diag_file ON diag(file);
'''
PHASES = {'syntax': 0, 'static': 1, 'translate': 2}
_NO_LEDGER_HASH = object()


def digest(path: Path) -> str | None:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def producer_hash(root: Path) -> str:
    parts = {p.relative_to(root).as_posix(): digest(p) for p in sorted((root/'lmx-dev/bootstrap').glob('*.py'))}
    return hashlib.sha256(json.dumps(parts,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def page(items, offset=0, limit=100):
    if not isinstance(offset,int) or offset < 0 or not isinstance(limit,int) or not 1 <= limit <= 1000:
        raise ValueError('offset must be nonnegative and limit must be 1..1000')
    selected=items[offset:offset+limit]
    return {'items':selected,'total':len(items),'truncated':offset+limit<len(items),
            'nextOffset':offset+limit if offset+limit<len(items) else None}


def public_tables_only(sql):
    # SQLite reports database=None for the COUNT(*) fast path. Public temporary
    # tables shadow every source table; reject an explicit main qualification
    # as well, including quoted names and comments between its tokens.
    token = re.compile(r'''--[^\n]*|/\*[\s\S]*?\*/|"(?:[^"]|"")*"|'(?:[^']|'')*'|`(?:[^`]|``)*`|\[[^\]]*\]|[A-Za-z_][A-Za-z_0-9]*|\S''')
    tokens=[]
    for match in token.finditer(sql):
        value=match.group()
        if value.startswith(('--','/*')):continue
        if value[0] in ('"',"'",'`','['):value=value[1:-1]
        tokens.append(value.lower())
    return not any(a=='main' and b=='.' for a,b in zip(tokens,tokens[1:]))


class SourceCatalogue:
    def __init__(self, root: Path, tree_root: str = DEFAULT_TREE):
        self.root=root.resolve()
        self.tree=select_tree(self.root, tree_root, require_exists=False)
        self.path=self.tree.catalogue
        if self.tree.name == DRAFT_TREE and self.path.resolve() != self.path:
            raise ValueError('Selected catalogue path must not resolve through a link')

    def _source_path(self, name):
        lexical=Path(os.path.abspath(self.root/name))
        actual=lexical.resolve()
        if not lexical.is_relative_to(self.root) or not actual.is_relative_to(self.root):
            raise ValueError('Export path must name a file inside the project')
        kernel2=self.root/DRAFT_TREE
        if self.tree.name == DRAFT_TREE:
            if not lexical.is_relative_to(self.tree.path) or not actual.is_relative_to(self.tree.path):
                raise ValueError('Export path must stay inside the selected kernel tree')
        elif lexical.is_relative_to(kernel2) or actual.is_relative_to(kernel2):
            raise ValueError('Another kernel tree requires its own catalogue')
        return actual

    def _check_tree(self):
        current=select_tree(self.root, self.tree.name, require_exists=False)
        if current.path != self.tree.path:
            raise ValueError('Selected tree identity changed')
        if current.name == DRAFT_TREE and self.path.resolve() != self.path:
            raise ValueError('Selected catalogue path must not resolve through a link')

    def ingest(self, export: dict, mapping: dict, hashes: dict, producer: str, phase: str, context=None):
        self._check_tree()
        if export.get('format')!='lmx-source-graph-1' or phase not in PHASES:
            raise ValueError('Unsupported source graph export')
        for name in hashes:
            self._source_path(name)
        expected_ledger=(context or {}).get('ledgerHash',_NO_LEDGER_HASH)
        if expected_ledger is not _NO_LEDGER_HASH and digest(self.tree.member(self.tree.ledger)) != expected_ledger:
            raise ValueError('Selected module ledger changed before catalogue publication')
        # A stronger result is kept only for a request that was accepted (the verdict of its own report, given by the caller; an export
        # that comes without one is judged by the diagnostics of each file) and completed in the phase it asked for. A refusal exports
        # the syntax facts of a semantic request, and a rejected syntax run is no clean inventory: each replaces what it contradicts and
        # leaves its diagnostics.
        accepted=(context or {}).get('catalogueResult','passed')=='passed' and (context or {}).get('phase',phase)==phase
        self.path.parent.mkdir(parents=True,exist_ok=True)
        db=sqlite3.connect(self.path,timeout=30)
        try:
            db.execute('PRAGMA journal_mode=WAL')
            db.executescript(SCHEMA)
            files=[]
            old_nodes={}; old_decls={}
            with db:
                for item in export['files']:
                    name=mapping.get(item['path'],item['path'])
                    path=self._source_path(name)
                    if not path.is_file():
                        raise ValueError('Export path must name a file inside the project')
                    name=path.relative_to(self.root).as_posix()
                    expected=hashes.get(name)
                    if expected is None or digest(path)!=expected:
                        raise ValueError('Source changed before catalogue publication: '+name)
                    previous=db.execute('SELECT id,sha256,producer,phase,closure FROM file WHERE path=?',(name,)).fetchone()
                    closure=json.dumps({'sources':hashes,'entry':(context or {}).get('entry',''),
                                        'data_model':(context or {}).get('data_model'),'target_os':(context or {}).get('target_os')},sort_keys=True,separators=(',',':'))
                    if accepted and not item['diagnostics'] and previous and previous[1]==expected and previous[2]==producer and previous[4]==closure and PHASES[previous[3]]>PHASES[phase]:
                        # A later syntax check must not erase completed lowering.
                        continue
                    if previous:
                        db.execute('DELETE FROM file WHERE id=?',(previous[0],))
                    file_id=db.execute('INSERT INTO file(path,sha256,producer,indexedAt,phase,closure) VALUES(?,?,?,?,?,?)',
                        (name,expected,producer,datetime.now(timezone.utc).isoformat(),phase,closure)).lastrowid
                    files.append(({key: item[key] for key in ('decls', 'refs', 'csym', 'diagnostics')}, file_id))
                    for node in item['nodes']:
                        values=[file_id,old_nodes.get(node['parent']),node['idx'],node['kind'],node.get('head'),node.get('type'),node.get('value'),node['line'],node['col'],node['endLine'],node['endCol'],node.get('context')]
                        nid=db.execute('INSERT INTO node(file,parent,idx,kind,head,type,value,line,col,endLine,endCol,context) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',values).lastrowid
                        old_nodes[node['id']]=nid
                for item,fid in files:
                    for decl in item['decls']:
                        did=db.execute('INSERT INTO decl(node,name,type,scope,role) VALUES(?,?,?,?,?)',
                            (old_nodes[decl['node']],decl['name'],decl['type'],old_nodes.get(decl['scope']),decl['role'])).lastrowid
                        old_decls[decl['id']]=did
                for item,fid in files:
                    for ref in item['refs']:
                        db.execute('INSERT INTO ref(node,name,decl,via) VALUES(?,?,?,?)',
                            (old_nodes[ref['node']],ref['name'],old_decls.get(ref['decl']),ref['via']))
                    for symbol in item['csym']:
                        if symbol['decl'] in old_decls:
                            db.execute('INSERT INTO csym(decl,cName,kind) VALUES(?,?,?)',
                                (old_decls[symbol['decl']],symbol['cName'],symbol['kind']))
                    for diag in item['diagnostics']:
                        db.execute('INSERT INTO diag(file,phase,code,message,line,col) VALUES(?,?,?,?,?,?)',
                            (fid,diag.get('phase',phase),diag.get('code'),diag['message'],diag.get('line',1),diag.get('column',diag.get('col',1))))
                self._ledger(db,expected_ledger)
                if expected_ledger is not _NO_LEDGER_HASH and digest(self.tree.member(self.tree.ledger)) != expected_ledger:
                    raise ValueError('Selected module ledger changed during catalogue publication')
        finally:
            db.close()
        return {'path':self.path.relative_to(self.root).as_posix(),'filesUpdated':len(files),'producer':producer}

    def _ledger(self, db, expected=_NO_LEDGER_HASH):
        path=self.tree.member(self.tree.ledger)
        try:
            data=path.read_bytes()
        except FileNotFoundError:
            data=None
        h=hashlib.sha256(data).hexdigest() if data is not None else None
        if expected is not _NO_LEDGER_HASH and h != expected:
            raise ValueError('Selected module ledger changed before catalogue ingestion')
        previous=db.execute("SELECT value FROM metadata WHERE key='ledgerHash'").fetchone()
        if previous and previous[0]==h:
            return
        db.execute('DELETE FROM ledger')
        if h:
            data=json.loads(data.decode('utf-8-sig'))
            rows=data if isinstance(data,list) else data.get('modules',data.get('entries',[]))
            for row in rows:
                if not isinstance(row,dict): continue
                old=row.get('source',row.get('oldModule',row.get('old_module',row.get('module',row.get('old','')))))
                new=row.get('draft_apis',row.get('newModule',row.get('new_module',row.get('proposed_components',row.get('new','')))))
                if isinstance(old,dict): old=old.get('path',json.dumps(old,sort_keys=True))
                if isinstance(new,(dict,list)): new=json.dumps(new,ensure_ascii=False,sort_keys=True)
                db.execute('INSERT INTO ledger VALUES(?,?,?,?)',(str(old),str(new),str(row.get('transfer_state',row.get('status',row.get('state','')))),json.dumps(row,ensure_ascii=False,sort_keys=True)))
        db.execute("INSERT OR REPLACE INTO metadata VALUES('ledgerHash',?)",(h or '',))

    def query(self, sql: str, parameters=None, offset=0, limit=100, timeout_ms=1000):
        self._check_tree()
        page([],offset,limit)
        if not isinstance(timeout_ms,int) or not 1<=timeout_ms<=5000:
            raise ValueError('timeout_ms must be 1..5000')
        if not re.match(r'^\s*SELECT\b',sql,re.I):
            raise ValueError('Only a SELECT query is accepted')
        if not public_tables_only(sql):
            return {'result':'rejected','message':'Only the current public catalogue tables may be queried.',
                    'items':[],'truncated':False,'nextOffset':None}
        if not self.path.is_file():
            return {'result':'notRun','message':'Build the source catalogue first.','items':[], 'truncated':False,'nextOffset':None,'staleFiles':0}
        db=sqlite3.connect(self.path.as_uri()+'?mode=ro',uri=True,timeout=5)
        try:
            db.row_factory=sqlite3.Row
            db.execute('PRAGMA temp_store=MEMORY')
            current=[]; stale=[]; stale_count=0
            producer=producer_hash(self.root)
            files=list(db.execute('SELECT * FROM file ORDER BY path'))
            hashes={}
            def live_hash(name):
                if name not in hashes:
                    try:
                        path=self._source_path(name)
                    except (ValueError,OSError):
                        hashes[name]=None
                    else:
                        hashes[name]=digest(path)
                return hashes[name]
            for row in files:
                closure=json.loads(row['closure'])
                source_hashes=closure.get('sources',closure)
                good=row['producer']==producer and row['sha256']==live_hash(row['path']) and all(live_hash(name)==sha for name,sha in source_hashes.items())
                if good:
                    current.append(row['id'])
                else:
                    # The shared default catalogue can contain other source trees.
                    # Only the requested tree belongs in its stale diagnostics;
                    # this does not change which current rows the SQL can query.
                    lexical=Path(os.path.abspath(self.root/row['path']))
                    if lexical.is_relative_to(self.tree.path):
                        stale_count+=1
                        if len(stale)<min(limit,20):
                            stale.append(lexical.relative_to(self.root).as_posix())
            ids=','.join(str(i) for i in current) or '-1'
            db.execute(f'CREATE TEMP TABLE file AS SELECT * FROM main.file WHERE id IN ({ids})')
            db.execute('CREATE TEMP TABLE node AS SELECT * FROM main.node WHERE file IN (SELECT id FROM temp.file)')
            db.execute('CREATE TEMP TABLE decl AS SELECT * FROM main.decl WHERE node IN (SELECT id FROM temp.node)')
            db.execute('CREATE TEMP TABLE ref AS SELECT r.id,r.node,r.name,CASE WHEN r.decl IN (SELECT id FROM temp.decl) THEN r.decl ELSE NULL END AS decl,r.via FROM main.ref r WHERE node IN (SELECT id FROM temp.node)')
            db.execute('CREATE TEMP TABLE diag AS SELECT * FROM main.diag WHERE file IN (SELECT id FROM temp.file)')
            db.execute('CREATE TEMP TABLE csym AS SELECT * FROM main.csym WHERE decl IN (SELECT id FROM temp.decl)')
            ledger_hash=db.execute("SELECT value FROM metadata WHERE key='ledgerHash'").fetchone()
            ledger_live=bool(ledger_hash and ledger_hash[0]==digest(self.tree.member(self.tree.ledger)))
            db.execute('CREATE TEMP TABLE ledger AS SELECT * FROM main.ledger'+('' if ledger_live else ' WHERE 0'))
            views={'file','node','decl','ref','diag','csym','ledger'}
            functions={'count','min','max','avg','sum','total','length','lower','upper','substr','substring','instr','coalesce','ifnull','nullif','abs','round','like','glob','replace','trim','ltrim','rtrim','printf','format','json_extract','json_type','json_array_length','hex','unicode','char','typeof'}
            def authorize(action,arg1,arg2,database,source):
                if action==sqlite3.SQLITE_SELECT: return sqlite3.SQLITE_OK
                if action==sqlite3.SQLITE_READ:
                    return sqlite3.SQLITE_OK if arg1 in views and (database=='temp' or (database is None and arg2=='')) else sqlite3.SQLITE_DENY
                if action==sqlite3.SQLITE_FUNCTION:
                    return sqlite3.SQLITE_OK if str(arg2).lower() in functions else sqlite3.SQLITE_DENY
                return sqlite3.SQLITE_DENY
            deadline=time.monotonic()+timeout_ms/1000
            db.set_authorizer(authorize)
            db.set_progress_handler(lambda: int(time.monotonic()>deadline),1000)
            try:
                statement=sql.strip().rstrip(';')
                # The connection also rejects multiple statements. Row limits are
                # outside the supplied SELECT, so a large LIMIT cannot bypass them.
                cursor=db.execute('SELECT * FROM ('+statement+') LIMIT :_lmx_limit OFFSET :_lmx_offset',
                    dict(parameters or {},_lmx_limit=limit+1,_lmx_offset=offset))
                rows=[{k:(v.hex() if isinstance(v,bytes) else v) for k,v in dict(row).items()} for row in cursor]
                more=len(rows)>limit
                return {'result':'passed','items':rows[:limit],'truncated':more,'nextOffset':offset+limit if more else None,
                        'staleFiles':stale_count,'stalePaths':stale,'stalePathsTruncated':stale_count>len(stale),
                        'producer':producer,'ledgerStale':not ledger_live}
            except sqlite3.Error as error:
                return {'result':'rejected','message':str(error),'items':[],'truncated':False,'nextOffset':None,
                        'staleFiles':stale_count,'producer':producer}
        finally:
            db.close()

    def named(self, query, parameters=None, **paging):
        p=parameters or {}
        projection='n.*, f.path AS filePath'
        join=' FROM node n JOIN file f ON f.id=n.file '
        if query=='definition':
            sql='SELECT d.*,f.path AS filePath,n.line,n.col FROM decl d JOIN node n ON n.id=d.node JOIN file f ON f.id=n.file WHERE (d.name=:name OR substr(d.name,-length(:suffix))=:suffix)'
            args={'name':p.get('name',''),'suffix':'\\'+p.get('name','')}
            if p.get('file'): sql+=' AND f.path=:file';args['file']=p['file']
        elif query=='references':
            sql='SELECT r.*,f.path AS filePath,n.line,n.col FROM ref r JOIN node n ON n.id=r.node JOIN file f ON f.id=n.file LEFT JOIN decl d ON d.id=r.decl WHERE r.name=:name OR d.name=:name OR substr(d.name,-length(:suffix))=:suffix'
            args={'name':p.get('name',''),'suffix':'\\'+p.get('name','')}
        elif query=='forms':
            sql='SELECT '+projection+',p.head AS parentHead,s.head AS prevSiblingHead'+join+' LEFT JOIN node p ON p.id=n.parent LEFT JOIN node s ON s.parent=n.parent AND s.idx=n.idx-1 WHERE n.head=:head'
            args={'head':p.get('head','')}
            if p.get('parentHead') is not None:
                # Frame -> Body -> written occurrence: its containing Frame is
                # the named source parent; the Body is an ordinary graph node.
                sql+=' AND COALESCE(NULLIF(p.head,\'\'),(SELECT head FROM node WHERE id=p.parent))=:parentHead';args['parentHead']=p['parentHead']
            if p.get('prevSiblingHead') is not None:
                values=p['prevSiblingHead'] if isinstance(p['prevSiblingHead'],list) else [p['prevSiblingHead']]
                sql+=' AND s.head IN ('+','.join(':previous'+str(i) for i in range(len(values)))+')'
                args.update({'previous'+str(i):value for i,value in enumerate(values)})
            if p.get('context'):sql+=' AND n.context=:context';args['context']=p['context']
            if p.get('file'):sql+=' AND f.path=:file';args['file']=p['file']
        elif query=='diagnostics':
            sql='SELECT d.*,f.path AS filePath FROM diag d JOIN file f ON f.id=d.file WHERE f.path=:file';args={'file':p.get('file','')}
        elif query=='symbol':
            sql='SELECT c.*,d.name,f.path AS filePath,n.line,n.col FROM csym c JOIN decl d ON d.id=c.decl JOIN node n ON n.id=d.node JOIN file f ON f.id=n.file WHERE c.cName=:cName';args={'cName':p.get('cName','')}
        elif query=='ledger':
            sql='SELECT * FROM ledger WHERE module=:module OR substr(module,-length(:suffix))=:suffix';args={'module':p.get('module',''),'suffix':'/'+p.get('module','')}
        else: raise ValueError('Unknown named query: '+query)
        return self.query(sql+' ORDER BY 1',args,**paging)
