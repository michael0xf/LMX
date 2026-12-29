# apply.py KERNEL, over merge-carry: a merge touches of the tree above its sources what they use, and nothing where they use nothing («Копировщик merge должен трогать только используемую в указанной
# структуре часть дерева», the author, 29 December 2026; «весь используемый граф», «необходимые скопированные предки», LMX_semantics 14.3.3). A Structure whose code names nothing above it, asks for no parent
# and refers to no ancestor is copied without one: parent of the copy is 0 (fable_pc). Up to now each merge made a shell of every ancestor, a record for every cell of it (texts)
import sys,os
K=sys.argv[1]
def rd(f): return open(os.path.join(K,f),encoding='utf-8',newline='').read()
def wr(f,s): open(os.path.join(K,f),'w',encoding='utf-8',newline='').write(s)
def one(f,s,a,c,n=1):
    if s.count(a)!=n: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
    return s.replace(a,c)
f='graph_transfer.lm2'; s=rd(f)
# the ancestors are asked for when it is known whether anything uses them
early='''                if: made != 0 && rootless != 0
                    sys.changeParent(made, (cast: (@KernelLmx) 0))
                if: made != 0 && model\\parent != 0 && rootless = 0
                    above :@byte GraphTransfer\\context_value\\copy(context (cast: (@byte) model\\parent) 1)
                    if: above = 0
                        (fields\\error)@ := 1
                        made := 0
                    else:
                        sys.changeParent(made, (cast: (@KernelLmx) above))
'''
s=one(f,s,early,'''                if: made != 0
                    sys.changeParent(made, (cast: (@KernelLmx) 0))
''')
s=one(f,s,'''                at := 0U
                while: at < length(sources) && made != 0
                    if: GraphTransfer\\free_carry\\carried(context source_arena (cast: (@KernelLmx) list[at])) != 0
                        (fields\\error)@ := 1
                        made := 0
                    at := at + 1U
''','''                used :int 0
                at := 0U
                while: at < length(sources) && made != 0
                    if: GraphTransfer\\free_carry\\carried(context source_arena (cast: (@KernelLmx) list[at]) @used) != 0
                        (fields\\error)@ := 1
                        made := 0
                    at := at + 1U
                # an ancestor that a reference has brought into the copy is used too; and what a body bound at run time reads above it is not seen from here
                over :@KernelLmx model\\parent
                while: made != 0 && used = 0 && rootless = 0 && over != 0
                    if: GraphTransfer\\context_row\\exact(context (cast: (@byte) over)) != 0
                        used := 1
                    over := over\\parent
                bound_body :@ 0
                if: made != 0 && used = 0 && model_owner != 0 && (Tables\\arena_key_body\\read(model_owner model @bound_body) != 0 || bound_body != 0)
                    used := 1
                if: made != 0 && used != 0 && model\\parent != 0 && rootless = 0
                    above :@byte GraphTransfer\\context_value\\copy(context (cast: (@byte) model\\parent) 1)
                    if: above = 0
                        (fields\\error)@ := 1
                        made := 0
                    else:
                        sys.changeParent(made, (cast: (@KernelLmx) above))
''')
s=one(f,s,'''GraphTransfer\\free_carry\\carried(context (cast: (@KernelArena) (fields\\source)@) old) != 0''','''GraphTransfer\\free_carry\\carried(context (cast: (@KernelArena) (fields\\source)@) old (cast: (@int) 0)) != 0''')
i=s.index('        free_carry:\n'); j=s.index('        source_destination_graph_list:\n',i); p=s[i:j]
p=one(f,p,'''            graph :@KernelLmx
            return: int
''','''            graph :@KernelLmx
            # 1 is put there where the code of the graph uses something above it: a name, its parent, a path that begins above
            used :@int
            return: int
''')
p=one(f,p,'''                which :size_t 0U
''','''                if: failed = 0 && used != 0 && GraphTransfer\\arena_node_to_int_above\\asked(arena graph 0U) != 0
                    used@ := 1
                which :size_t 0U
''')
p=one(f,p,'''                                    taken := 1
''','''                                    taken := 1
                                    if: used != 0
                                        used@ := 1
''')
s=s[:i]+'''        arena_node_to_int_above:
            arena :@KernelArena
            node :@KernelLmx
            depth :size_t
            return: int
            # 1 where the code asks for a parent, `parent(x)`, or begins a path above the running method, `\\\\x`: neither is a name that free_scan finds
            asked:
                if: node = 0 || depth > 64U || Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                at :size_t 0U
                while: at < length(node)
                    child :@KernelLmx (cast: (@KernelLmx) cells[at])
                    if: child != 0 && Records\\value\\type_of((cast: (@byte) child)) = Types\\arena_to_ref_lmx\\structure(arena)
                        label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: label != 0 && Printer\\arena_name\\composite(arena label) = 0
                            if: Printer\\arena_name_word\\equals(arena label "parent") != 0 || (length(child) = 1U && Printer\\arena_name_word\\equals(arena label "\\\\\\\\") != 0)
                                return: 1
                        if: asked(arena child depth + 1U) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
'''.replace('\\\\\\\\','\\\\')+p+s[j:]
# an empty `independent` or `immutable` beside a Structure: the name is asked of an empty Structure alone, not of every neighbour
s=one(f,s,'''if: beside != 0 && beside != above
''','''if: beside != 0 && beside != above && Records\\value\\type_of((cast: (@byte) beside)) = Types\\arena_to_ref_lmx\\structure(arena) && length(beside) = 0U
''')
s=one(f,s,'''if: beside != 0 && beside != here
''','''if: beside != 0 && beside != here && Records\\value\\type_of((cast: (@byte) beside)) = Types\\arena_to_ref_lmx\\structure(arena) && length(beside) = 0U
''')
wr(f,s)
print('merge-used lies')
