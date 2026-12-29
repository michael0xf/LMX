# apply.py KERNEL, over instance-own and the copier of Astra (merge-copier, with or without fast/instances.patch): the interpreter makes the instances of an Array in the arena of the graph it reads, all in one
# call, as compiled code does. instance-own made them one by one in the arena of the Thread: where the two are not one (a program read into an arena of its own, as interpreter_check reads them) the Model is
# no value of the Thread's arena, and merge stopped the program: «lmx: merge: the copy could not be made» (found by mac, 29 December 2026; texts)
import sys,os
K=sys.argv[1]
g=open(os.path.join(K,'graph_transfer.lm2'),encoding='utf-8').read()
i=g.index('        instances:\n'); last=' 0' if 'retire :@KernelLmx' in g[i:i+400] else ''
p=os.path.join(K,'interpreter.lm2'); s=open(p,encoding='utf-8',newline='').read()
def one(a,c):
    global s
    if s.count(a)!=1: sys.exit('interpreter.lm2: %d places of %r'%(s.count(a),a[:90]))
    s=s.replace(a,c)
one('''                at :size_t 0U
                while: at < count
                    instance :@KernelLmx Arrays\\merged_source_to_ref_lmx\\made(model)
                    if: instance = 0
                        return: 0
                    elements[at] := instance
                    at := at + 1U
                return: made
''','''                if: count != 0U && GraphTransfer\\instances\\make(arena model elements count%s) != 0
                    return: 0
                return: made
'''%last)
one('''                        elements[at] := Arrays\\merged_source_to_ref_lmx\\made(item)
                        if: elements[at] = 0
''','''                        if: GraphTransfer\\instances\\make(arena item elements + at 1U%s) != 0
'''%last)
one('''                            receiving[each] := Arrays\\merged_source_to_ref_lmx\\made(given_one)
                            if: receiving[each] = 0
''','''                            if: GraphTransfer\\instances\\make(arena given_one receiving + each 1U%s) != 0
'''%last)
one('''                elements :@@ (cast: (@@) made\\storage)
                fields :@@ (cast: (@@) model\\storage)
''','''                elements :@@ (cast: (@@) made\\storage)
''')
open(p,'w',encoding='utf-8',newline='').write(s); print('instance-arena lies')
