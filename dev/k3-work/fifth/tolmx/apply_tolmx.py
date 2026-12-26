# apply_tolmx.py KERNEL_FOLDER: `sys.toLmx(@S)` gives a text, an Array of char, as a string in quotes does (fifth, 26 December; the method's group
# in sys.lm2 is shared with fromLmx and says `@KernelLmx`, so `text :[]char sys.toLmx(@S)` had no route). By anchors over 80b4601155 (222).
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = """                    out\\sort := Operations\\sorts\\value
                    out\\type := state\\pathtype
                    state\\rule := "the TYPE of a call is the result description of the group of its method (semantics, a callable: its actual parent supplies any result description)"
"""
new = """                    out\\sort := Operations\\sorts\\value
                    out\\type := state\\pathtype
                    # `sys.toLmx(@S)`: the text of S, an Array of char (LMX_semantics, Writing the current graph)
                    if: label != 0 && Walk\\lmx_text_to_int\\among(label "sys.toLmx") != 0
                        out\\type := Types\\arena_to_ref_lmx\\characters(arena)
                    # `sys.fromLmx(text)`: an ordinary LMX value, of no Model that a name tells: a place of any requirement takes it, as it takes `@`
                    if: label != 0 && Walk\\lmx_text_to_int\\among(label "sys.fromLmx") != 0
                        out\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    state\\rule := "the TYPE of a call is the result description of the group of its method (semantics, a callable: its actual parent supplies any result description)"
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)

# the words stay those of 222 (the question of names at run time is open with the author): the same refusal, now asked for `length` too
FIELD = 'return: Walk\\state_form_to_int\\note(state "a field read through a bare pointer, whose Structure is not named at the place, is not written yet" 0)'
SYS = 'return: Walk\\state_form_to_int\\note(state "the sys operations are not written in this slice" 0)'
def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)
# the one question about the head of a path, asked by the typing of a path and by the writer of `length`
once("""                    head_kind :int 0
                    head_met :c.NameHit sys.c\\zero(c.NameHit)
                    head_met\\level := 2
                    kept_head_wanted :@KernelLmx state\\wanted
                    kept_head_found :@KernelLmx state\\found
                    state\\wanted := Names\\arena_slot\\lookup(arena operands)
                    state\\found := 0
                    if: Walk\\state_into_to_int\\find(state @head_met) = 1 && head_met\\cell != 0
                        head_kind := Walk\\state_bare_step_to_int\\kind(state head_met\\cell)
                    state\\wanted := kept_head_wanted
                    state\\found := kept_head_found
                    if: head_kind = 1
                        return: Walk\\state_form_to_int\\note(state "a field read through a bare pointer, whose Structure is not named at the place, is not written yet" 0)
                    if: head_kind = 2
                        return: Walk\\state_form_to_int\\note(state "the sys operations are not written in this slice" 0)
""", """                    head_kind :int Walk\\state_bare_step_to_int\\of_step(state operands)
                    if: head_kind = 1
                        """ + FIELD + """
                    if: head_kind = 2
                        """ + SYS + """
""")
once("""                if: field = Printer\\field\\declaration
                    held :@KernelLmx (cast: (@KernelLmx) cell@)
                    kids :@@ (cast: (@@) held\\storage)
                    at :size_t 0U
                    while: at < length(held)
                        if: Walk\\state_slot_to_int\\sys_inside(state kids + at) != 0
                            return: 2
                        at := at + 1U
                    if: length(held) < 2U
                        return: 1
                return: 0
""", """                if: field = Printer\\field\\declaration
                    held :@KernelLmx (cast: (@KernelLmx) cell@)
                    kids :@@ (cast: (@@) held\\storage)
                    at :size_t 0U
                    while: at < length(held)
                        if: Walk\\state_slot_to_int\\sys_inside(state kids + at) != 0
                            return: 2
                        at := at + 1U
                    if: length(held) < 2U
                        return: 1
                return: 0
            # the same question of the first step of a path, `cell`: what the name there is declared as
            of_step:
                arena :@KernelArena state\\arena
                answer :int 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\level := 2
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := Names\\arena_slot\\lookup(arena cell)
                state\\found := 0
                if: Walk\\state_into_to_int\\find(state @met) = 1 && met\\cell != 0
                    answer := Walk\\state_bare_step_to_int\\kind(state met\\cell)
                state\\wanted := kept_wanted
                state\\found := kept_found
                return: answer
""")
once("""                    if: wrap != 0 && LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    # a path that names a Structure is its record in the graph, as `@` of it is written; the word of its last step names no C
""", """                    if: wrap != 0 && LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    if: frame_operand != 0 && Walk\\arena_slot_to_int\\path(arena operands) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena operands) "\\\\") != 0
                        under_head :int Walk\\state_bare_step_to_int\\of_step(state (cast: (@@) ((cast: (@KernelLmx) operands@))\\storage))
                        if: under_head = 1
                            """ + FIELD + """
                        if: under_head = 2
                            """ + SYS + """
                    # a path that names a Structure is its record in the graph, as `@` of it is written; the word of its last step names no C
""")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: toLmx gives a text")
