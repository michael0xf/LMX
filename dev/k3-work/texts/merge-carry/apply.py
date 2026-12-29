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
''','''                    # a merge does not climb into an `independent` block: the root of a value made under it has no parent (LMX_semantics 9.3.3)
                    cut :int (cast: (int) ((fields\\keeps)@ != 0 && link != 0 && GraphTransfer\\arena_node_to_int_retained\\rootless(source_arena old) != 0))
                    if: cut != 0
                        sys.changeParent(copied, (cast: (@KernelLmx) 0))
                    if: parent(old) != 0 && cut = 0
                        parent :@byte context_value\\copy(session, (cast: (@byte) old\\parent), 1)
''')
s=one(f,s,'''                if: made != 0 && model\\parent != 0
                    above :@byte''','''                rootless :int GraphTransfer\\arena_node_to_int_retained\\rootless(source_arena model)
                if: made != 0 && rootless != 0
                    sys.changeParent(made, (cast: (@KernelLmx) 0))
                if: made != 0 && model\\parent != 0 && rootless = 0
                    above :@byte''')
s=one(f,s,'''            # 1 where the Structure stands under both `independent` and `immutable`: each is a Structure above it, or an empty one beside it or beside a Structure above it
''','''            # 1 where the Structure is written in an `independent` block, blocks of other qualifiers between them or not, or beside an empty `independent`: a value made of it has no parent
            rootless:
                here :@KernelLmx node
                while: here != 0 && here\\parent != 0
                    cells :@@ (cast: (@@) here\\parent\\storage)
                    at :size_t 0U
                    while: at < length(here\\parent)
                        beside :@KernelLmx (cast: (@KernelLmx) cells[at])
                        if: beside != 0 && beside != here
                            word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) beside))
                            if: word != 0 && Printer\\arena_name_word\\equals(arena word "independent") != 0 && length(beside) = 0U
                                return: 1
                        at := at + 1U
                    wrapping :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) here\\parent))
                    if: wrapping = 0 || Modifiers\\arena_name_to_int\\modifier(arena wrapping) = 0
                        return: 0
                    if: Printer\\arena_name_word\\equals(arena wrapping "independent") != 0
                        return: 1
                    here := here\\parent
                return: 0
            # 1 where the Structure stands under both `independent` and `immutable`: each is a Structure above it, or an empty one beside it or beside a Structure above it
''')
wr(f,s)
print('merge-carry lies')
