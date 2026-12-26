# `name :@ @X`: the bare `@` writes no TYPE of its own, so the record takes the TYPE of what it names (the author's four conditions, 25 December; one rule with `:@T @X`, opus)
#   python3 -I apply221.py KERNEL      edits KERNEL/{builder,walk}.lm2 in place (walk: the one with `copy`/`merge`, fifth's compose)
import sys, pathlib
KERNEL=pathlib.Path(sys.argv[1])
p=KERNEL/'builder.lm2'
b=open(p,'rb').read(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
def one(old,new):
    global s
    assert s.count(old)==1,(old[:90],s.count(old)); s=s.replace(old,new)
a=s.index('            aimed:\n'); z=s.index('        ---\n',a); g=s[a:z]
def two(old,new):
    global g
    assert g.count(old)==1,(old[:90],g.count(old)); g=g.replace(old,new)
two('''                if: word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0
                    return: 0
''','''                # the bare `@` writes no TYPE of its own: the record takes the TYPE of what it names (LMX_blog/2026-12-25-builder-computes-static-addresses.md)
                bare :int 0
                if: word = 0 && Printer\\arena_place\\field(arena cells + 1U) != Printer\\field\\frame
                    written :@KernelLmx Names\\arena_slot\\lookup(arena cells + 1U)
                    if: written != 0 && Printer\\arena_name_word\\equals(arena written "@") != 0
                        bare := 1
                        marks := 1U
                if: bare = 0 && (word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0)
                    return: 0
''')
two('''                told_type :int 0
                named_type :@KernelLmx Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena structure at 0 1 word @told_type)
''','''                told_type :int 0
                named_type :@KernelLmx 0
                if: bare != 0
                    named_type := reached
                    told_type := 1
                else:
                    named_type := Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena structure at 0 1 word @told_type)
''')
# the declaration's own TYPE stays the bare pointer (fable_pc, 25 December, LMX_semantics :1919, :2981): another address, of another TYPE, may be stored into it later with no
# match asked; only the step through it goes by the model of the value WRITTEN in the declaration. The record knows X only for its address
two('''                row :@KernelLmx Types\\arena_family_bytes_alignment_target_shape_requirements_template_rank\\intern(arena Types\\arena_to_ref_lmx\\structure(arena) sizeof(KernelLmx) sys.alignof(KernelLmx) reached 0 0 0 0)
                if: row = 0
                    return: 1
                type :@KernelLmx Builder\\arena_type_count\\pointers(arena row marks 0)
                if: type = 0
                    return: 1
''','''                type :@KernelLmx 0
                if: bare != 0
                    # a bare `@` written with a path stays a void pointer: the record takes its address, not its TYPE
                    type := Types\\arena_to_ref_lmx\\pointer(arena)
                else:
                    row :@KernelLmx Types\\arena_family_bytes_alignment_target_shape_requirements_template_rank\\intern(arena Types\\arena_to_ref_lmx\\structure(arena) sizeof(KernelLmx) sys.alignof(KernelLmx) reached 0 0 0 0)
                    if: row = 0
                        return: 1
                    type := Builder\\arena_type_count\\pointers(arena row marks 0)
                if: type = 0
                    return: 1
''')
s=s[:a]+g+s[z:]
open(p,'wb').write(s.replace('\n',nl).encode('utf-8')); print('ok')

# the walk reads the model of a written value from the declaration; where the builder has made the record of `@X`, the record holds the address of X, and the model is X's
p=KERNEL/'walk.lm2'
b=open(p,'rb').read(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
helper="""        # the model of a record of a bare `@` that holds the address of a Structure: the graph builder makes one of a written `@X` (LMX_blog/2026-12-25-builder-computes-static-addresses.md), and
        # the model of the written value is that of the Structure at the address
        state_recorded_to_ref_lmx:
            state :@WalkState
            cell :@@
            return: @KernelLmx
            model:
                arena :@KernelArena state\\arena
                if: cell = 0 || Printer\\arena_place\\field(arena cell) != Printer\\field\\record
                    return: 0
                if: Records\\value\\type_of((cast: (@byte) cell@)) != Types\\arena_to_ref_lmx\\pointer(arena)
                    return: 0
                data :@@ (cast: (@@) cell@)
                target :@KernelLmx (cast: (@KernelLmx) data@)
                if: target = 0 || Arena\\arena_address\\held_value(arena, (cast: (@byte) target)) = 0 || Records\\value\\type_of((cast: (@byte) target)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                described :@KernelLmx Walk\\state_owner_to_ref_lmx\\described(state target)
                if: described = 0
                    return: 0
                return: Builder\\arena_type_count\\pointers(arena described 1U 0)
        ---
"""
mark='        state_written_to_ref_lmx:\n'
one(mark,helper+mark)
one("""                if: cell = 0 || Printer\\arena_place\\field(arena cell) != Printer\\field\\declaration
                    return: 0
                declaration :@KernelLmx (cast: (@KernelLmx) cell@)
""","""                if: cell != 0 && Printer\\arena_place\\field(arena cell) = Printer\\field\\record
                    return: Walk\\state_recorded_to_ref_lmx\\model(state cell)
                if: cell = 0 || Printer\\arena_place\\field(arena cell) != Printer\\field\\declaration
                    return: 0
                declaration :@KernelLmx (cast: (@KernelLmx) cell@)
""")
one("""                if: cell = 0 || Printer\\arena_place\\field(arena cell) != Printer\\field\\declaration
                    return: 0
                typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
""","""                if: cell != 0 && Printer\\arena_place\\field(arena cell) = Printer\\field\\record
                    return: Walk\\state_recorded_to_ref_lmx\\model(state cell)
                if: cell = 0 || Printer\\arena_place\\field(arena cell) != Printer\\field\\declaration
                    return: 0
                typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
""")
one("""                if: outcome = 0 && graph_steps != 0 && graph_held = 0 && Walk\\state_read_to_int\\apart(state holder) != 0
                    return: 2
""","""                if: outcome = 0 && graph_steps != 0 && graph_held = 0 && Walk\\state_read_to_int\\apart(state holder) != 0
                    return: 2
                # a path that ENDS at a bare `@` names a void pointer: only a step THROUGH it goes by the model of the written value (LMX_semantics :1919, :2981)
                if: outcome = 0 && out\\path_cell != 0 && Walk\\state_bare_to_ref_lmx\\model(state out\\path_cell) != 0
                    state\\pathtype := Types\\arena_to_ref_lmx\\pointer(state\\arena)
                    state\\steptype := state\\pathtype
""")
open(p,'wb').write(s.replace('\n',nl).encode('utf-8')); print('walk ok')
