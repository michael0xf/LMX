#!/usr/bin/env python3
# A TYPE written as a path is a path (opus, 28 December; LMX_semantics about :1646): a step takes a field that stands directly in the Structure reached, so
# `p :@D\Inner` through `const:` is refused by the step's words on both roads, and `@D\const\Inner` names it. Base: 96304a03b (229). Usage: apply.py KERNELFOLDER
import pathlib, sys


def lay_in(name, pairs):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    if crlf:
        t = t.replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    if crlf:
        t = t.replace("\n", "\r\n")
    open(p, "w", newline="").write(t)


WORDS = '"a step of a path takes a physical field: the field stands under a modifier, which the path has to name"'

# the walk's resolver of a name that is a path
lay_in("walk.lm2", [
("""                        else:
                            current := Walk\\state_holder_name_to_ref_lmx\\level(state current part)
                            if: state\\named != 1
                                return: 0
                        if: current = 0
                            return: 0
                        start := at + 1U
""", """                        else:
                            probe_named :@byte Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\name(arena))
                            if: probe_named != 0 && Names\\arena_address_record\\bind(arena probe_named part) = 0
                                probe_cell :@ (cast: (@) probe_named)
                                if: Walk\\state_step_modified_to_int\\passed_over(state current @probe_cell) != 0
                                    state\\stepped_over := 1
                                    Walk\\state_rule_to_int\\refuse(state """ + WORDS + """)
                                    return: 0
                            current := Walk\\state_holder_name_to_ref_lmx\\level(state current part)
                            if: state\\named != 1
                                return: 0
                        if: current = 0
                            return: 0
                        start := at + 1U
"""),
])

# the statement that declares a local must fail with the words where its TYPE stepped over a modifier: the classification alone only finds no TYPE
lay_in("walk.lm2", [
("""                local_model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_cell(state 0 slot)
""", """                state\\stepped_over := 0
                local_model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_cell(state 0 slot)
                if: state\\stepped_over != 0
                    state\\stepped_over := 0
                    state\\wanted := declared_name
                    return: Walk\\state_rule_to_int\\refuse(state """ + WORDS + """)
"""),
])

# on the interpreter's road the TYPE is classified by the walk's resolver too: the refusal that follows says the step's words
lay_in("interpreter.lm2", [
("""                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: word = 0 || walking = 0
                    return: 0
""", """                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: word = 0 || walking = 0
                    return: 0
                walking\\stepped_over := 0
"""),
("""                if: state\\cycled != 0
                    state\\rule := "the declared value of a place needs that place before it has a value"
                return: Interpreter\\flows\\refused
""", """                if: state\\cycled != 0
                    state\\rule := "the declared value of a place needs that place before it has a value"
                if: state\\names != 0 && state\\names\\stepped_over != 0
                    state\\rule := """ + WORDS + """
                return: Interpreter\\flows\\refused
"""),
])

lay_in("layout.lm2", [
("""            held_count :size_t, held_room :size_t, held_serial :size_t
""", """            held_count :size_t, held_room :size_t, held_serial :size_t
            stepped_over :int
"""),
])

# the interpreter's own resolver of the bytes of a path
lay_in("interpreter.lm2", [
("""                    else:
                        found := Walk\\state_holder_name_to_ref_lmx\\level(walking holder step)
                    if: found = 0
                        if: holder != 0
                            walking\\method := holder
""", """                    else:
                        probe_named :@byte Records\\arena_description\\fresh(state\\arena Types\\arena_to_ref_lmx\\name(state\\arena))
                        if: probe_named != 0 && Names\\arena_address_record\\bind(state\\arena probe_named step) = 0
                            probe_cell :@ (cast: (@) probe_named)
                            if: Walk\\state_step_modified_to_int\\passed_over(walking holder @probe_cell) != 0
                                Interpreter\\state_rule_to_int\\refuse(state """ + WORDS + """)
                                return: 0
                        found := Walk\\state_holder_name_to_ref_lmx\\level(walking holder step)
                    if: found = 0
                        if: holder != 0
                            walking\\method := holder
"""),
])
