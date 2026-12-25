#!/usr/bin/env python3
# nine/block-auto-type (examples, 25 December 2026; over 214). `T :lmx` and `T: a b c`: a block headed by the group's automatic TYPE declares inputs, as
# `a :T` does one (LMX_semantics :461, the book's program e070; «a method has an input `T :lmx` … another input uses `T` as its type»). T is the TYPE of the first
# argument of the block, and the marker T holds it for `return: T`. Usage: apply.py KERNELFOLDER
import pathlib, sys

where = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
text = open(where, newline="").read()
old = """                    if: body != 0
                        of_block :@KernelLmx Interpreter\\state_block_to_ref_lmx\\kind(state cells + at)
                        names_of :@@ (cast: (@@) body\\storage)
                        in_it :size_t 0U
                        while: in_it < length(body)
"""
new = """                    of_auto :int 0
                    if: body = 0 && what != Builder\\cells\\declaration && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena cells + at)) != 0
                        body := (cast: (@KernelLmx) (cells + at)@)
                        of_auto := 1
                    if: body != 0
                        of_block :@KernelLmx 0
                        if: of_auto = 0
                            of_block := Interpreter\\state_block_to_ref_lmx\\kind(state cells + at)
                        names_of :@@ (cast: (@@) body\\storage)
                        in_it :size_t 0U
                        # the automatic TYPE is what the first argument of the block brings; a number as written has the TYPE of its digits
                        if: of_auto != 0
                            if: taken@ >= count || (present != 0 && present[taken@] = 0)
                                return: Interpreter\\state_rule_to_int\\refuse(state "an automatic TYPE that no argument of its block brings is not interpreted yet")
                            brought :@StaticValue state\\values + from + taken@
                            of_block := brought\\type
                            if: of_block = 0
                                if: brought\\floating != 0
                                    return: Interpreter\\state_rule_to_int\\refuse(state "a written number with a fraction is decimal, which the interpreter does not hold yet")
                                of_block := Static\\arena_negative_magnitude_to_ref_lmx\\holding(arena brought\\negative brought\\magnitude)
                            marker_word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                            of_type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                            marked :@byte Records\\arena_description_source\\write(arena of_type (cast: (@) @of_block))
                            of_group :@@ (cast: (@@) state\\frame\\group\\storage)
                            each :size_t 0U
                            while: each < length(state\\frame\\group)
                                if: Names\\arena_slot\\lookup(arena of_group + each) = marker_word && marked != 0
                                    kept :int Interpreter\\state_slot_name_record_to_int\\declare(state of_group + each marker_word marked)
                                    if: kept != Interpreter\\flows\\next
                                        return: kept
                                    ---
                                each := each + 1U
                        while: in_it < length(body)
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)
# the two counters of the inputs ask the same of a block headed by the automatic TYPE
for who in ("body :@KernelLmx Interpreter\\state_block_to_ref_lmx\\body(state places + over)\n",):
    lines = text.split("\n")
    out, met = [], 0
    for line in lines:
        out.append(line)
        if line.strip() == who.strip():
            pad = line[: len(line) - len(line.lstrip())]
            out.append(pad + "if: body = 0 && Printer\\arena_place\\field(arena places + over) = Printer\\field\\frame && Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena places + over)) != 0")
            out.append(pad + "    body := (cast: (@KernelLmx) (places + over)@)")
            met += 1
    assert met == 2, met
    text = "\n".join(out)
# and the input is a TYPE where such a block is headed by it: `T :lmx` with `T: a b c` alone
line = "                used :int Interpreter\\state_group_label_marker_to_int\\named_in_a_block(state group label)\n"
assert text.count(line) == 1, text.count(line)
text = text.replace(line, line + """                headed_at :size_t 0U
                while: headed_at < length(group)
                    if: Printer\\arena_place\\field(arena cells + headed_at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + headed_at) = label
                        used := 1
                    headed_at := headed_at + 1U
""")
# `return: T` of an automatic TYPE: the word is not spelled here, the marker tells it after the inputs are filled (result_came)
old = """                        if: length(answers) = 1U
                            state\\frame\\type := Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) answers\\storage))
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, """                        if: length(answers) = 1U && Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena (cast: (@@) answers\\storage))) = 0
                            state\\frame\\type := Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) answers\\storage))
""")
open(where, "w", newline="").write(text)
