# records.py TESTSFOLDER: the records that pinned a refusal become the readings (parser-set-reference.txt 352 and 768) and one line of lexer-reference.txt, whose hash lexer_record.py derives from the rules; laid by words over whatever version stands there
import re,sys,os
p=os.path.join(sys.argv[1],'parser-set-reference.txt'); s=open(p,encoding='utf-8').read()
for n,path,graph in((352,'tests/parser/current/depth_joined_operator_refused.lmx','structure fields=1\n  frame head="x" body=structure fields=1\n    atom "a.`op`"\n'),
                    (768,'tests/parser/current/spacing5_at_7.lmx','structure fields=1\n  frame head="\\" body=structure fields=2\n    atom "a"\n    frame head="@" body=structure fields=1\n      atom "b"\n')):
    m=re.search(r'(?m)^== %d %d (\d+)( [^\n]*\n)%s(REFUSED [^\n]*\n)'%(n,len(path),re.escape(path)),s); assert m,n
    s=s[:m.start()]+'== %d %d %d%s%s%s'%(n,len(path),len(graph),m.group(2),path,graph)+s[m.end():]
open(p,'w',encoding='utf-8').write(s); print('parser-set-reference.txt 2')
p=os.path.join(sys.argv[1],'lexer-reference.txt'); s=open(p,encoding='utf-8').read(); o='5ab24aff 4714e5d4 tests/parser/current/depth_joined_operator_refused.lmx\n'
assert s.count(o)==1; open(p,'w',encoding='utf-8').write(s.replace(o,o.replace('4714e5d4','660fad90'))); print('lexer-reference.txt 1')
