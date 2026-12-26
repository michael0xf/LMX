#!/usr/bin/env python3
# `**` and `**=` of a `real` with an int exponent, by the design's one body for every TYPE with `*` and `/` (NUMBERS-LIBRARY-20261223, section 4):
#   python3 -B apply.py TREE     (a checkout; stops at the first block that is not there). A fractional exponent stays refused, as for decimal.
import pathlib, shutil, sys

tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(path, pairs):
    t = path.read_bytes().decode("utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, (path.name, old, t.count(old))
        t = t.replace(old, new)
    path.write_bytes(t.encode("utf-8"))


edit(K / "walk.lm2", [(
    '''                        if: Types\\arena_type_to_int\\bigint_cell(arena of_type) != 0
                            type_word := "bigint"
''', '''                        if: Types\\arena_type_to_int\\bigint_cell(arena of_type) != 0
                            type_word := "bigint"
                        if: Types\\arena_type_to_int\\real_cell(arena of_type) != 0
                            type_word := "real"
'''), (
    '''                        if: Memory\\left_right\\compare(type_word "decimal") = 0
                            into_group := "decimal_into"
''', '''                        if: Memory\\left_right\\compare(type_word "decimal") = 0
                            into_group := "decimal_into"
                        if: Memory\\left_right\\compare(type_word "real") = 0
                            into_group := "real_into"
''')])

edit(K / "interpreter_numbers.lm2", [(
    '''                        group := "case_decimal"
                        method := "by"
''', '''                        group := "case_decimal"
                        method := "by"
                    if: binary != 0 && Printer\\arena_name_word\\equals(arena word "**") != 0
                        module := "number\\\\power"
                        group := "case_real"
                        method := "by"
'''), (
    '''                if: (written & 4) != 0
                    reals :[]@char [''', '''                if: (written & 4) != 0
                    real_raised :[]@char ["real" "by"]
                    if: InterpreterNumbers\\state_root_module_pairs_count_to_int\\kept(state root "number\\\\power\\\\case" (cast: (@@) @real_raised[0]) 2U) != 0
                        return: 1
                    reals :[]@char [''')])

edit(tree / "lmx-dev/libraries/number/number.lm2", [(
    '''                if: n < 0
                    one :decimal 1
                    return: one / product
                return: product
        ---
''', '''                if: n < 0
                    one :decimal 1
                    return: one / product
                return: product
        ---
        real:
            x :real
            n :int
            return: real
            by:
                left :uint (cast: (uint) n)
                if: n < 0
                    left := 0U - left
                factor :real x
                product :real 1
                while: left != 0U
                    if: left % 2U = 1U
                        product := product * factor
                    factor := factor * factor
                    left := left / 2U
                if: n < 0
                    one :real 1
                    return: one / product
                return: product
        ---
'''), (
    '''    decimal_into:
        at :@decimal
        n :int
        return: decimal
        run:
            at@ := number\\power\\case\\decimal\\by(at@ n)
            return: at@
''', '''    decimal_into:
        at :@decimal
        n :int
        return: decimal
        run:
            at@ := number\\power\\case\\decimal\\by(at@ n)
            return: at@
    real_into:
        at :@real
        n :int
        return: real
        run:
            at@ := number\\power\\case\\real\\by(at@ n)
            return: at@
''')])
here = pathlib.Path(__file__).resolve().parent
shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
rows = table.read_bytes()
for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
    if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
        rows += row
table.write_bytes(rows)
print("applied: ** of a real, 6 tests and rows")
