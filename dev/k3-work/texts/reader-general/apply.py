# apply.py KERNELFOLDER: a sign behind a sign that awaits its operand is a prefix, whatever the two are. reader.lm2; over 72a6c2f31 (reader.lm2 is the same in the files of 203). FIRST STEP of README.md, not for a kernel yet: the records that pin the refusals are not changed
import sys,os
p=os.path.join(sys.argv[1],'reader.lm2'); t=open(p,encoding='utf-8').read()
# the two branches that named a pair of signs, `\\\\` and `\\@`
i=t.index("                        # a backslash directly after a backslash is an empty step"); j=t.index("                        use := 0\n                        if: behind != 0 && ahead != 0\n",i)
t=t[:i]+t[j:]
o='''                    # infix needs a left operand (grammar 3.2): after an opening bracket'''
assert t.count(o)==1
t=t.replace(o,'''                    # behind a sign that awaits its operand the operand begins: a sign that adjoins what follows it is a prefix there
                    if: ops\\waiting != 0 && ahead != 0
                        use := 1
'''+o)
open(p,'w',encoding='utf-8').write(t); print('reader.lm2 2')
