#!/usr/bin/env python3
# Two red rows of the table of 224 (opus):
# 1. A default value is no part of a signature (book_s2575_01b :2584): the header line of an input is `name :TYPE value`, and both comparisons of signatures took the value for a
#    part of the TYPE (`x :int 5` against `n :int 9`), the store into `p :@ @m` too. The line is cut after the TYPE.
# 2. `@Data`, where Data only declares and has a result line, is the Structure's address, not a method's (satisfies_static_s1081_02a/b): a method is what has code.
#   python3 -B apply_defaults.py TREE   (over the join of 224 at 34ffc4039: kernel/walk.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
assert "a default value after the TYPE" not in t, "applied already"
CUT = '''                        # a default value after the TYPE is no part of a signature (LMX_semantics :2584)
                        if: from < stop
                            cut := from + 1U
                            while: cut < stop && made\\bytes[cut] != ' '
                                cut := cut + 1U
'''


def once(old, new):
    global t
    assert t.count(old) == 1, (old[:100], t.count(old))
    t = t.replace(old, new)


once('''                    from :size_t at
                    if: stop - at < 7U || Memory\\left_right_count\\compare(made\\bytes + at "return:" 7U) != 0
                        while: from < stop && made\\bytes[from] != ':'
                            from := from + 1U
                    if: LowerOut\\text_bytes_count_to_int\\add(text made\\bytes + from stop - from) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
''', '''                    from :size_t at
                    cut :size_t stop
                    if: stop - at < 7U || Memory\\left_right_count\\compare(made\\bytes + at "return:" 7U) != 0
                        while: from < stop && made\\bytes[from] != ':'
                            from := from + 1U
''' + CUT + '''                    if: LowerOut\\text_bytes_count_to_int\\add(text made\\bytes + from cut - from) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
''')
once('''                    from :size_t at
                    hidden :int 0
''', '''                    from :size_t at
                    cut :size_t stop
                    hidden :int 0
''')
once('''                        inputs := inputs + 1U
                        while: from < stop && made\\bytes[from] != ':'
                            from := from + 1U
                    if: hidden = 0 && (LowerOut\\text_bytes_count_to_int\\add(text made\\bytes + from stop - from) != 0''', '''                        inputs := inputs + 1U
                        while: from < stop && made\\bytes[from] != ':'
                            from := from + 1U
''' + CUT + '''                    if: hidden = 0 && (LowerOut\\text_bytes_count_to_int\\add(text made\\bytes + from cut - from) != 0''')
# a method is what has code: a Structure of declarations and `return: TYPE` alone is a header, its address is the Structure's
once('''                            if: (cast: (@KernelLmx) above[at]) = found && UnitDeclarations\\arena_slot_to_int\\is_method(arena above + at) != 0
                                method_of := 1
''', '''                            if: (cast: (@KernelLmx) above[at]) = found && UnitDeclarations\\arena_slot_to_int\\is_method(arena above + at) != 0
                                method_of := (cast: (int) (Walk\\state_holder_to_int_header\\only(state found) = 0))
''')
once('''                if: found != 0
                    if: Walk\\state_slot_to_int\\callable(state (cast: (@@) @found)) = 0
                        return: 0
''', '''                if: found != 0
                    if: Walk\\state_slot_to_int\\callable(state (cast: (@@) @found)) = 0 || Walk\\state_holder_to_int_header\\only(state found) != 0
                        return: 0
''')
# `return: @counter` is code (the address of a place), `return: @int` and `return: @Holder` name a TYPE
once('''                            if: kind = Printer\\field\\atom && child_word != 0 && Types\\arena_spelling\\system(arena child_word) != 0
                                typed := 1
                            if: kind = Printer\\field\\frame && child_word != 0 && Printer\\arena_name_word\\equals(arena child_word "@") != 0
                                typed := 1
''', '''                            if: kind = Printer\\field\\atom && child_word != 0 && Types\\arena_spelling\\system(arena child_word) != 0
                                typed := 1
                            pointed :@KernelLmx (cast: (@KernelLmx) child@)
                            if: kind = Printer\\field\\frame && child_word != 0 && Printer\\arena_name_word\\equals(arena child_word "@") != 0
                                while: length(pointed) = 1U && Printer\\arena_place\\field(arena (cast: (@@) pointed\\storage)) = Printer\\field\\frame
                                    pointed := (cast: (@KernelLmx) ((cast: (@@) pointed\\storage))[0])
                                if: length(pointed) = 1U
                                    of :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) pointed\\storage))
                                    if: of != 0 && (Printer\\arena_name\\composite(arena of) != 0 || Types\\arena_spelling\\system(arena of) != 0 || Walk\\state_name_to_ref_lmx\\structure(state of) != 0)
                                        typed := 1
''')
p.write_bytes(t.replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS-two.tsv").exists():
    shutil.copytree(here / "tests-two", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    rows = table.read_bytes()
    for row in (here / "ACCEPTANCE-ROWS-two.tsv").read_bytes().splitlines(keepends=True):
        if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
            rows += row
    table.write_bytes(rows)
print("applied: defaults are no part of a signature, a header is no method")
