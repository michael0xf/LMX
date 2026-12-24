# compare.py LMX.ROWS ROWS-OF-THE-PRODUCER CALLS-OF-THE-PRODUCER: the database that catalogue.py's own parse and parse_walk fill, from the tool's file and from the two producers, table by table and row by row; run from the root of the repository by .venv/lmx-dev
import sys,sqlite3
sys.path.insert(0,'.')
from tools.lmx_dev import catalogue as c
new=open(sys.argv[1],encoding='utf-8',errors='surrogateescape').read(); rows=open(sys.argv[2],encoding='utf-8',errors='surrogateescape').read(); calls=open(sys.argv[3],encoding='utf-8',errors='surrogateescape').read()
n=sum(1 for l in new.split('\n') if l.startswith('S\t'))
def fill(rowtext,calltext):
    db=sqlite3.connect(':memory:'); db.executescript(c.SCHEMA)
    for i,f in enumerate(c.parse(rowtext,n)):
        k=db.execute("INSERT INTO file(path,sha256,producer,code,nodes,indexedAt) VALUES(?,?,?,?,?,?)",(str(i),'','',f['code'],len(f['nodes']),'')).lastrowid
        db.executemany("INSERT INTO node VALUES(?,?,?,?,?,?,?,?,?,?)",[(k,*r) for r in f['nodes']]); db.executemany("INSERT INTO diag VALUES(?,?,?,?)",[(k,*r) for r in f['diag']])
    w=c.parse_walk(calltext); db.execute("INSERT INTO walk VALUES(1,'','','','',?,?,?,?,'')",(*w['end'][:3],' '.join(w['unknown'])))
    db.executemany("INSERT INTO method VALUES(?,?)",w['methods']); db.executemany("INSERT INTO call VALUES(?,?)",w['calls']); db.executemany("INSERT INTO binding VALUES(?,?,?,?,?,?)",sorted(w['names'])); return db
a=fill(rows,calls); b=fill(new,new); bad=0
for t in ('file','node','diag','walk','method','call','binding'):
    x=a.execute(f'SELECT * FROM {t} ORDER BY rowid').fetchall(); y=b.execute(f'SELECT * FROM {t} ORDER BY rowid').fetchall()
    d=[(p,q) for p,q in zip(x,y) if p!=q]; bad+=(x!=y); print(t,len(x),len(y),'THE SAME' if x==y else 'DIFFERENT',d[:2])
sys.exit(bad)
