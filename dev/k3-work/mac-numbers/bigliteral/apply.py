#!/usr/bin/env python3
# A whole number past 2^64 - 1 written with no suffix is a `bigint` (LMX_semantics :666, :667), in a program that does not write the word. Over release 225 (or 226).
#   python3 -B apply.py TREE   (literal.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("literal.lm2", [(
    '''                    # no carrier holds the value exactly: nothing is rounded, the spelling stays a spelling
                    return: literal
''', '''                    # no carrier holds the value exactly: nothing is rounded, the spelling stays a spelling. A whole number past 2^64 - 1 is a `bigint` (LMX_semantics :666, :667): the word is met, as where it is written
                    if: row <= 3 && Names\\arena_bytes_count\\intern(arena "bigint" 6U) = 0
                        return: 0
                    return: literal
''', 1)])

# a sign with such a literal reads it from its spelling, as a written number beside a bigint is read
edit("walk.lm2", [(
    '''            # whether the cell holds a written whole number (decimal, 0x or octal, of any length, a minus before it or not): what a `bigint` place reads by its spelling
            bigint_literal:
''', '''            # whether the cell holds a whole number past 2^64 - 1 with no suffix: a `bigint` by itself, which C cannot hold
            huge_literal:
                arena :@KernelArena state\\arena
                cell :@@ slot
                cell := Walk\\state_grouped_to_ref_ref\\left(state cell)
                if: Printer\\arena_place\\field(arena cell) = Printer\\field\\frame
                    sign :@KernelLmx Names\\arena_slot\\lookup(arena cell)
                    under :@KernelLmx (cast: (@KernelLmx) cell@)
                    if: sign = 0 || length(under) != 1U || Printer\\arena_name_word\\equals(arena sign "-") = 0
                        return: 0
                    cell := (cast: (@@) under\\storage)
                digits :@KernelLmx Walk\\state_slot_to_ref_lmx\\written_digits(state cell)
                if: digits = 0
                    return: 0
                radix :uint 0U
                value :ulonglong 0
                ending :int 0
                return: (cast: (int) (Literal\\text_count_radix_value_suffix\\integer((cast: (@char) digits\\storage) length(digits) @radix @value @ending) = 2 && ending = 0))
            # whether the cell holds a written whole number (decimal, 0x or octal, of any length, a minus before it or not): what a `bigint` place reads by its spelling
            bigint_literal:
''', 1), (
    '''                if: left_side != 4 && right_side != 4
                    return: -1
                if: left_side = 4 && Walk\\state_slot_to_int\\bigint_literal(state operands + 1U) != 0
''', '''                if: left_side != 4 && right_side != 4
                    return: -1
                # a whole number past 2^64 - 1 is a bigint of its spelling (LMX_semantics :666): it is read from the text, as a written number beside a bigint is
                if: left_side = 4 && Walk\\state_slot_to_int\\huge_literal(state operands) != 0
                    left_side := 3
                if: right_side = 4 && Walk\\state_slot_to_int\\huge_literal(state operands + 1U) != 0
                    right_side := 3
                if: left_side = 4 && Walk\\state_slot_to_int\\bigint_literal(state operands + 1U) != 0
''', 1)])

# the program that asked for the refusal of a huge literal where `bigint` is written nowhere: the literal IS a bigint (:666), so what is refused now is the library that is not in the build
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
if table.exists():
    old = b"refused:11 a whole number past the widest machine TYPE has a TYPE only as a bigint, in a program that writes `bigint`: write it into a bigint place in BigNumeral\\run"
    new = b"refused:11 the library of this method is not among the components of the build (packages: number): number.bigint"
    data = table.read_bytes()
    assert data.count(old) == 1
    table.write_bytes(data.replace(old, new))
program = tree / "lmx-dev/kernel-3/programs/big_numeral_without_place.lm2"
if program.exists():
    data = program.read_bytes()
    words = b"# a whole number past 2^64 with no bigint anywhere: refused by its own words"
    assert data.count(words) == 1
    program.write_bytes(data.replace(words, b"# a whole number past 2^64 is a bigint (LMX_semantics :666): with no number package in the build it is refused for the library"))

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a whole number past 2^64 - 1 is a bigint")
