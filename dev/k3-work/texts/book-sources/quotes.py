# quotes.py FOLDER OUT: every quotation of the journal (a run of lines `> …`, or «…» of 25 signs and more in a line that names the author), with what stands before it (mac-opus, plan 69).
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
with open(O,'w',encoding='utf-8') as f:
    f.write('date\tfile\tline\twho\tbefore\tquotation\n')
    for r in rows: f.write('\t'.join(str(x).replace('\t',' ').replace('\n',' ') for x in r)+'\n')
import collections
print(len(rows),collections.Counter(r[3] for r in rows),'files',len({r[1] for r in rows}))
