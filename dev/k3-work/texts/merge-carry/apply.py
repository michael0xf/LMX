# apply.py KERNEL: `merge` in one Thread takes with the copy what its code names above it, by the one map, as the making of a Thread does («Merge копирует весь используемый граф, включая необходимые ссылки
# и лексические цепочки до нулевого parent», LMX_semantics 14.3.3). It copied the ancestors as shells and left their cells empty: a method of the copy that names an outer Structure read an empty record and
# fell (139; the interpreter: «a path whose Structure is not found»). A Structure under `independent` has no name above it (9.3.3), and its chain is not climbed past that block (plan 66; texts)
import sys,os
K=sys.argv[1]
def rd(f): return open(os.path.join(K,f),encoding='utf-8',newline='').read()
def wr(f,s): open(os.path.join(K,f),'w',encoding='utf-8',newline='').write(s)
def one(f,s,a,c):
    if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
    return s.replace(a,c)
f='graph_transfer.lm2'; s=rd(f)
s=one(f,s,'''                    (held_fields\\keeps)@ := 1
''','''                    (held_fields\\keeps)@ := 1
                    (held_fields\\lexical)@ := 1
''')
s=one(f,s,'''                if: made != 0 && model_owner != 0
                    body :@ 0
''','''                # what the code of the sources names above them goes with the copy, by the same map: the sources are mapped to it, so a source named by its own code is the copy
                at := 0U
                while: at < length(sources) && made != 0
                    if: GraphTransfer\\free_carry\\carried(context source_arena (cast: (@KernelLmx) list[at])) != 0
                        (fields\\error)@ := 1
                        made := 0
                    at := at + 1U
                if: made != 0 && model_owner != 0
                    body :@ 0
''')
s=one(f,s,'''                    if: parent(old) != 0
                        parent :@byte context_value\\copy(session, (cast: (@byte) old\\parent), 1)
''','''                    # a merge does not climb past an `independent` block: no name above it is read below it (LMX_semantics 9.3.3)
                    cut :int 0
                    if: (fields\\keeps)@ != 0 && link != 0 && parent(old) != 0
                        wrapping :@KernelLmx Names\\arena_address\\lookup(source_arena (cast: (@) old))
                        cut := (cast: (int) (wrapping != 0 && Printer\\arena_name_word\\equals(source_arena wrapping "independent") != 0))
                    if: cut != 0
                        sys.changeParent(copied, (cast: (@KernelLmx) 0))
                    if: parent(old) != 0 && cut = 0
                        parent :@byte context_value\\copy(session, (cast: (@byte) old\\parent), 1)
''')
wr(f,s)
print('merge-carry lies')
