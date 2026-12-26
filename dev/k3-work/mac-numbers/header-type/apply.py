#!/usr/bin/env python3
# the group header writer asks the TYPE word of an input from the group's place: python3 -B apply.py KERNEL
import pathlib, sys
p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = p.read_bytes().decode("utf-8")
old = '        input_head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena state\\want_cell @input_name)\n                        if: Walk\\state_type_word_to_int\\names_nothing(state input_head) != 0\n                            return: Walk\\state_rule_to_int\\refuse(state "the TYPE of the place names nothing")\n'
new = '        input_head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena state\\want_cell @input_name)\n                        # the word is asked from where the input is written: the group\'s own place (a TYPE that an import of a level above it brings is found there)\n                        kept_origin :@KernelLmx state\\origin\n                        state\\origin := holder\n                        nothing :int Walk\\state_type_word_to_int\\names_nothing(state input_head)\n                        state\\origin := kept_origin\n                        if: nothing != 0\n                            return: Walk\\state_rule_to_int\\refuse(state "the TYPE of the place names nothing")\n'
assert t.count(old) == 1, t.count(old)
p.write_bytes(t.replace(old, new).encode("utf-8"))

# a local whose TYPE is a path to a Model, `p :@A\B`, is held as any pointer to a Model (`@KernelLmx`): main writes it through the branch of path TYPEs as `B *`, which no C has
t = p.read_bytes().decode("utf-8")
old = """                if: Records\\value\\type_of((cast: (@byte) word)) != Types\\arena_to_ref_lmx\\characters(arena) && Records\\value\\type_of((cast: (@byte) word)) != Types\\arena_to_ref_lmx\\name(arena)
                    # a declaration with no value"""
assert t.count(old) == 1, (old, t.count(old))
new = old.replace("                if: Records\\value\\type_of((cast: (@byte) word))", "                if: local_model = 0 && Records\\value\\type_of((cast: (@byte) word))", 1)
p.write_bytes(t.replace(old, new).encode("utf-8"))

# the Model of a TYPE head written as a path: the Frame `\` of its steps is read as the one word the lookup of paths takes
t = p.read_bytes().decode("utf-8")
for old, new in (
    ("""            pointed:
                if: head = 0 || length(head) = 0U || Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 0
                if: Builder\\word\\ats(head) = 0U
                    return: 0
                return: Walk\\state_head_to_ref_lmx\\structure(state head)
""", """            path_word:
                # the one word `A\\B` of a head that is the Frame `\\` over names (the first may carry its @); 0 for any other head
                arena :@KernelArena state\\arena
                if: length(head) != 1U
                    return: 0
                top :@@ (cast: (@@) head\\storage)
                if: Printer\\arena_place\\field(arena top) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena top) "\\\\") = 0
                    return: 0
                body :@KernelLmx (cast: (@KernelLmx) top@)
                steps :@@ (cast: (@@) body\\storage)
                made :@LowerText LowerOut\\to_ref_text\\new()
                if: made = 0
                    return: 0
                at :size_t 0U
                bad :int 0
                while: bad = 0 && at < length(body)
                    step :@KernelLmx Names\\arena_slot\\lookup(arena steps + at)
                    if: at != 0U && LowerOut\\text_char_to_int\\put(made '\\\\') != 0
                        bad := 1
                    if: step != 0 && at = 0U && Printer\\arena_place\\field(arena steps) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena step "@") != 0
                        under :@KernelLmx (cast: (@KernelLmx) steps@)
                        if: LowerOut\\text_char_to_int\\put(made '@') != 0 || length(under) != 1U
                            bad := 1
                        else:
                            step := Names\\arena_slot\\lookup(arena (cast: (@@) under\\storage))
                    else:
                        if: Printer\\arena_place\\field(arena steps + at) != Printer\\field\\atom
                            bad := 1
                    if: step = 0
                        bad := 1
                    if: bad = 0 && LowerOut\\text_lmx_to_int\\add(made step) != 0
                        bad := 1
                    at := at + 1U
                word :@KernelLmx 0
                if: bad = 0
                    word := Names\\arena_bytes_count\\intern(arena made\\bytes made\\used)
                LowerOut\\text_to_int\\release(made)
                return: word
            pointed:
                if: head = 0 || length(head) = 0U
                    return: 0
                word :@KernelLmx head
                if: Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\structure(state\\arena)
                    word := Walk\\state_head_to_ref_lmx\\path_word(state head)
                if: word = 0 || Builder\\word\\ats(word) = 0U
                    return: 0
                return: Walk\\state_head_to_ref_lmx\\structure(state word)
"""),
):
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)
p.write_bytes(t.encode("utf-8"))
