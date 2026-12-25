# compare.py TESTSFOLDER: the files each case of the table takes by the rule before (a nested Structure of the case is not looked at) and by the new one, and by the rule before with the
# folder read in twenty other orders
import sys,random,collections; sys.path.insert(0,sys.path[0]); import case_closure as c
T=sys.argv[1]; names,defines,own,inner=c.tables(T); none={k:set() for k in inner}
cases=sorted({r.split('\t')[1] for r in open('tools/lmx_dev/acceptance_cases.tsv',encoding='utf-8') if r.strip() and r[0]!='#'}&set(names))
other=[]
for s in range(20):
    k=sorted(own); random.Random(s).shuffle(k); d={}
    for f in k:
        for w in own[f]: d.setdefault(w,f)
    other.append((names,d,own,none))
fewer=0; more=0; wander=collections.Counter()
for x in cases:
    a=set(c.closure(T,x,read=(names,defines,own,none))); b=set(c.closure(T,x,read=(names,defines,own,inner)))
    if len({tuple(c.closure(T,x,read=o)) for o in other})>1: wander[x]+=1
    if a!=b: fewer+=1; print('%-34s no longer takes: %-60s %s'%(x,' '.join(sorted(a-b)),('NOW TAKES: '+' '.join(sorted(b-a))) if b-a else ''))
d2=[]
for n,d,o,_ in other: d2.append((n,d,o,inner))
still=[x for x in cases if len({tuple(c.closure(T,x,read=o)) for o in d2})>1]
print(len(cases),'cases;',fewer,'take fewer files; by the rule before',len(wander),'depended on the order of the folder, by the new one',len(still),still[:8])
