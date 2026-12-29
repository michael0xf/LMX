# quotes.py FOLDER OUT: every quotation of the journal (a run of lines `> …`, or «…» of 25 signs and more in a line that names the author), with what stands before it (mac-opus, plan 69).
# A second source, for what he said in the chats of fable_pc and opus since 24 December: DECISIONS and the pages of dev/k3-actors/fable, the quotations «…» of a paragraph that names him
# as the speaker («Слова автора», «Автор, 29 декабря», «The author's words»); of these the date is the one named before the quotation.
# Columns: date, file, line, who (author: the words before it name him; agent: they name an agent; ?: neither), what stands before, the quotation whole
import sys,os,re
F,O=sys.argv[1:3]
A=re.compile(r'автор|author|владел|owner|reply|реплик|уточнени|clarif|дословно|verbatim|выдержк',re.I)
G=re.compile(r'(opus|fable|astra|codex|sonnet|haiku|агент|agent)[^.:]{0,60}(спрос|ответ|предлож|напис|asked|answer|propos|wrote|представ)[^:]*:?\s*$',re.I)
rows=[]
for n in sorted(os.listdir(F)):
    L=open(os.path.join(F,n),encoding='utf-8',errors='replace').read().split('\n'); d=(re.search(r'20\d\d-?\d\d-?\d\d',n) or [''])[0]
    i=0; before=''; head=L[0][:160] if L else ''
    while i<len(L):
        if L[i].lstrip().startswith('>'):
            j=i; q=[]
            while j<len(L) and L[j].lstrip().startswith('>'): q.append(L[j].lstrip()[1:].strip()); j+=1
            who='agent' if G.search(before) and not re.search(r'автор[^а-я]*(выдержк|:|дословно|ответ)',before,re.I) else 'author' if A.search(before) else '?'
            rows.append((d,n,i+1,who,before[-300:],' '.join(x for x in q if x))); i=j; continue
        if L[i].strip(): before=(before+' '+L[i].strip())[-600:] if L[i-1].strip() and i else L[i].strip()
        for m in re.finditer(r'«([^»]{25,})»',L[i]):
            if re.search(r'автор|author',L[i][:m.start()],re.I): rows.append((d,n,i+1,'author',L[i][max(0,m.start()-200):m.start()].strip(),m.group(1)))
        i+=1
MON={'января':1,'февраля':2,'марта':3,'апреля':4,'мая':5,'июня':6,'июля':7,'августа':8,'сентября':9,'октября':10,'ноября':11,'декабря':12,'September':9,'October':10,'November':11,'December':12}
D=re.compile(r'(\d{1,2})\s+('+'|'.join(MON)+')')
S=re.compile(r"[Сс]лова автора|Автор,|[Аа]втор[^а-я]{0,3}\d|автор (сказал|ответил|пишет)|The author('s)?( words)?|HIS WORDS|His words|[Ее]го слов",re.I)
def when(s):
    m=D.findall(s); return '2026-%02d-%02d'%(MON[m[-1][1]],int(m[-1][0])) if m else ''
for n in sys.argv[3:]:
    T=open(n,encoding='utf-8',errors='replace').read(); at=1; sec=''
    for P in re.split(r'(\n\s*\n)',T):
        head=re.match(r'#+ (.*)',P.strip())
        if head: sec=head.group(1)
        ctx=(sec+' '+P) if re.search(r"author's words|слова автора|his words",sec,re.I) else P
        if S.search(ctx):
            for m in re.finditer(r'«([^»]{12,})»',P):
                b=P[:m.start()]
                rows.append((when(b) or when(sec) or when(T[:600]),'/'.join(n.split('/')[-2:]),at+b.count('\n'),'author' if S.search(b[-400:]) else 'near',(sec+' | '+b[-240:]).replace('\n',' '),m.group(1).replace('\n',' ')))
        at+=P.count('\n')
with open(O,'w',encoding='utf-8') as f:
    f.write('date\tfile\tline\twho\tbefore\tquotation\n')
    for r in rows: f.write('\t'.join(str(x).replace('\t',' ').replace('\n',' ') for x in r)+'\n')
import collections
print(len(rows),collections.Counter(r[3] for r in rows),'files',len({r[1] for r in rows}))
