#!/usr/bin/env python3
# For 230 (opus, 28 December; g1138): LMX_grammar 6.2, `case: int: fields` is a branch Structure named int, never a type group; `int: a := 1, b := 2` elsewhere
# stays the dense group. One method answers it for a graph, Builder\arena_cell_to_int\branch, asked by the Builder's test of a declaring block and by its twins
# of the walk and of the unit; the interpreter asks the same of a path as written (`case\int\v`). usage: python3 -I apply_case_branch.py TREE (over 229)
import sys, pathlib

root = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel"


def patch(name, old, new):
    p = root / name
    b = p.read_bytes()
    nl = "\r\n" if b"\r\n" in b else "\n"
    s = b.decode("utf-8").replace("\r\n", "\n")
    assert s.count(old) == 1, (name, s.count(old), old)
    p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))


patch("builder.lm2", '''            declaring:
                if: cell = 0 || name = 0 || length(name) = 0U
                    return: 0
''', '''            declaring:
                if: cell = 0 || name = 0 || length(name) = 0U
                    return: 0
                if: Builder\\arena_cell_to_int\\branch(arena cell) != 0
                    return: 0
''')
patch("builder.lm2", '''        arena_include_to_int:
''', '''        arena_cell_to_int:
            arena :@KernelArena
            cell :@KernelLmx
            return: int
            # 1 where cell is the block of a Frame that stands directly under `case`: a branch Structure, whatever word names it, never a type group (LMX_grammar 6.2)
            branch:
                if: cell = 0 || cell\\parent = 0
                    return: 0
                over :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) cell\\parent))
                return: (cast: (int) (over != 0 && length(over) = 4U && Printer\\arena_name_word\\equals(arena over "case") != 0))
        ---
        arena_include_to_int:
''')
patch("walk.lm2", '''                label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) frame))
                if: label = 0
                    return: 0
                status :int 0
                if: Walk\\state_view_to_ref_lmx\\classify(state label @status 0 0 Walk\\state_head_to_ref_lmx\\base(state label)) = 0 || status != 0
''', '''                label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) frame))
                if: label = 0 || Builder\\arena_cell_to_int\\branch(arena frame) != 0
                    return: 0
                status :int 0
                if: Walk\\state_view_to_ref_lmx\\classify(state label @status 0 0 Walk\\state_head_to_ref_lmx\\base(state label)) = 0 || status != 0
''')
patch("unit.lm2", '''                head :@KernelLmx Names\\arena_slot\\lookup(arena above)
                if: head = 0 || Operations\\list_name_to_ref_sign\\row(state\\ops head) != 0
                    return: 0
                if: levels != 0U
                    return: 1
''', '''                head :@KernelLmx Names\\arena_slot\\lookup(arena above)
                if: head = 0 || Operations\\list_name_to_ref_sign\\row(state\\ops head) != 0 || Builder\\arena_cell_to_int\\branch(arena block) != 0
                    return: 0
                if: levels != 0U
                    return: 1
''')
patch("interpreter.lm2", '''                if: word = 0 || Printer\\arena_name\\composite(arena word) != 0 || Types\\arena_bytes_description\\get(arena (cast: (@char) word\\storage) length(word)) = 0
                    return: 0
                return: word
''', '''                if: word = 0 || Printer\\arena_name\\composite(arena word) != 0 || Types\\arena_bytes_description\\get(arena (cast: (@char) word\\storage) length(word)) = 0
                    return: 0
                # a TYPE word written directly under `case` names a branch Structure (LMX_grammar 6.2): an ordinary step, no head of a group
                if: length(holder) >= 4U
                    before :@@ (cast: (@@) holder\\storage) + length(holder) - 3U
                    over :@KernelLmx Names\\arena_slot\\lookup(arena before)
                    if: Printer\\arena_place\\field(arena before) = Printer\\field\\atom && over != 0 && length(over) = 4U && Printer\\arena_name_word\\equals(arena over "case") != 0
                        return: 0
                return: word
''')
print("applied case branch")
