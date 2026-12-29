# apply.py KERNEL: a Structure that an `import:` line gave is asked for a second bearer of its name at the level of the line, not at its own: what the imported module imports itself is no
# declaration of its root (LMX_semantics 5.4.1; opus, 28 December 2026, the LMX Commander; texts)
import sys,os
K=sys.argv[1]
def ed(f,prs):
    p=os.path.join(K,f); s=open(p,encoding='utf-8',newline='').read()
    for a,c in prs:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,c)
    open(p,'w',encoding='utf-8',newline='').write(s)
ed('walk.lm2',[('''                    level := level\\parent
                if: Walk\\state_holder_name_own_to_int\\doubled(state level name own) != 0
                    return: 1
''','''                    level := level\\parent
                # a Structure that an `import:` line gave stands in a module that the look did not pass: the lines of that module are its own (LMX_semantics 5.4.1)
                passed :@KernelLmx holder
                while: passed != 0 && passed != level
                    passed := passed\\parent
                if: passed = 0
                    return: 0
                if: Walk\\state_holder_name_own_to_int\\doubled(state level name own) != 0
                    return: 1
''')])
print('import-inside lies')
