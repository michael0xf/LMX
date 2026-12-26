# `independent` (mac, 26 December 2026; html LMX_semantics :1642, :1677-1679; fable_pc): the Structure a declaration under `independent:` builds is a root,
# its parent 0; the node `independent:` keeps its cell, so a path from outside goes as before. apply.py KERNELFOLDER (builder)
import sys
p = sys.argv[1] + '/builder.lm2'
s = open(p, encoding='utf-8', newline='').read()
def edit(old, new):
    global s
    assert s.count(old) == 1, (old[:90], s.count(old))
    s = s.replace(old, new)
edit('''                        if: old != 0 && ((cast: (@@) at\\storage) + declared_at)@ != before
                            settled_out@ := settled_out@ + 1U
                        declared_at := declared_at + 1U
''', '''                        if: old != 0 && ((cast: (@@) at\\storage) + declared_at)@ != before
                            settled_out@ := settled_out@ + 1U
                        declared_at := declared_at + 1U
                    if: failed = 0
                        Builder\\arena_structure\\cut(arena at)
''')
edit('''        arena_root_bytes_count_refusal:''', '''        # the declarations of a node `independent:` are roots: their outer lexical link is cut; a modifier's line among them is no declaration
        arena_structure_to_int_cut:
            arena :@KernelArena
            node :@KernelLmx
            return: int
            cut:
                word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) node))
                if: word = 0 || length(word) != 11U || Memory\\left_right_count\\compare(word\\storage "independent" 11U) != 0
                    return: 0
                at :size_t 0U
                while: at < length(node)
                    slot :@@ (cast: (@@) node\\storage) + at
                    at := at + 1U
                    if: slot@ = 0 || Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\structure(arena)
                        continue
                    child :@KernelLmx (cast: (@KernelLmx) slot@)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: child\\parent = node && (label = 0 || Modifiers\\arena_name_to_int\\modifier(arena label) = 0)
                        child\\parent := 0
                return: 0
        ---
        arena_root_bytes_count_refusal:''')
s = s.replace('Builder\\arena_structure\\cut(arena at)', 'Builder\\arena_structure_to_int_cut\\cut(arena at)')
open(p, 'w', encoding='utf-8', newline='').write(s)
