# apply.py KERNELFOLDER: an arena in which the interpreter stands is not collected till the run is over: the places of its activations hang on no root. layout.lm2, interpreter.lm2, collection.lm2; over ../worded
import sys,os
def ed(n,prs):
    p=os.path.join(sys.argv[1],n); t=open(p,encoding='utf-8').read()
    for o,w in prs:
        assert t.count(o)==1,(n,t.count(o),o[:110]); t=t.replace(o,w)
    open(p,'w',encoding='utf-8').write(t)
ed('layout.lm2',[('''            main_due :int
            turn_ended :int
''','''            main_due :int
            turn_ended :int
            # how many runs of the interpreter stand in this arena: their places are records of it that no root holds
            interpreted :int
''')])
ed('interpreter.lm2',[('''                state\\arena := arena
                began :@KernelLmx Thread\\ref_lmx\\current()
''','''                state\\arena := arena
                arena\\interpreted := arena\\interpreted + 1
                began :@KernelLmx Thread\\ref_lmx\\current()
'''),('''                Memory\\address\\free(state\\payload)
                Memory\\address\\free(state)
                return: flow
        ---
        # THE CHECKS OF A BUILD''','''                Memory\\address\\free(state\\payload)
                Memory\\address\\free(state)
                arena\\interpreted := arena\\interpreted - 1
                return: flow
        ---
        # THE CHECKS OF A BUILD''')])
ed('collection.lm2',[('''                if: canonical = arena
                    return: 0
                if: thread != 0 && (Message''','''                if: canonical = arena
                    return: 0
                # the interpreter stands in it: what its activations hold is reached from no root, and would be swept under them. The next turn that ends when the run is over collects
                if: arena\\interpreted != 0
                    return: 0
                if: thread != 0 && (Message''')])
print('layout.lm2 1, interpreter.lm2 2, collection.lm2 1')
