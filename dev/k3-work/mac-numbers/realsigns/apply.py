#!/usr/bin/env python3
# The signs of B08 (:2464) that `decimal` and `real` lacked: `%`, `%=` of both, `**`, `**=` of `real` with a whole exponent. Over release 225.
#   python3 -B apply.py TREE   (number.lm2, lmx_real.c, walk.lm2, interpreter_numbers.lm2)
import pathlib, re, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"
N = tree / "lmx-dev/libraries/number/number.lm2"
C = tree / "third_party/lmx_c99_compact/vendor/libbf/lmx_real.c"


def edit(path, pairs):
    t = path.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (path.name, old[:90], t.count(old))
        t = t.replace(old, new)
    path.write_bytes(t.replace("\n", ends).encode("utf-8"))


# ---- the library: a remainder that truncates toward zero, as C's `%` and fmod (the sign is the dividend's)
def decimal_remainder(out, left, right):
    return '''        remainder:
            set :c.decContext sys.c\\zero(c.decContext)
            c.decContextDefault(@set c.DEC_INIT_DECQUAD)
'''  + out + '''            c.decQuadRemainder((cast: (@c.decQuad) %s) (cast: (@c.decQuad) %s) (cast: (@c.decQuad) %s) @set)
''' % (left[0], left[1], right)


t = N.read_bytes().decode("utf-8").replace("\r\n", "\n")
a = t.index("    left_right_to_decimal:\n")
b = t.index("    left_right_to_int:\n", a)
head = t[a:b]
assert head.count("            return: made\n") == 4
head += '''        remainder:
            set :c.decContext sys.c\\zero(c.decContext)
            c.decContextDefault(@set c.DEC_INIT_DECQUAD)
            made :decimal
            c.decQuadRemainder((cast: (@c.decQuad) @made) (cast: (@c.decQuad) @left) (cast: (@c.decQuad) @right) @set)
            return: made
'''
t = t[:a] + head + t[b:]
a = t.index("    place_right_to_decimal:\n")
b = t.index("    # `++` and `--` of a decimal place", a)
head = t[a:b]
assert head.count("            return: value@\n") == 4
head += '''        remainder:
            set :c.decContext sys.c\\zero(c.decContext)
            c.decContextDefault(@set c.DEC_INIT_DECQUAD)
            c.decQuadRemainder((cast: (@c.decQuad) value) (cast: (@c.decQuad) value) (cast: (@c.decQuad) @right) @set)
            return: value@
'''
t = t[:a] + head + t[b:]
# `real`
old = '''        divide:
            made :real
            c.lmx_real_apply(c.LMX_REAL_DIVIDE (cast: (@) @made) (cast: (@) @left) (cast: (@) @right))
            return: made
'''
assert t.count(old) == 1
t = t.replace(old, old + '''        remainder:
            made :real
            c.lmx_real_apply(c.LMX_REAL_REMAINDER (cast: (@) @made) (cast: (@) @left) (cast: (@) @right))
            return: made
''')
old = '''        divide:
            c.lmx_real_apply(c.LMX_REAL_DIVIDE (cast: (@) value) (cast: (@) value) (cast: (@) @right))
            return: value@
'''
assert t.count(old) == 1
t = t.replace(old, old + '''        remainder:
            c.lmx_real_apply(c.LMX_REAL_REMAINDER (cast: (@) value) (cast: (@) value) (cast: (@) @right))
            return: value@
''')
# `**` of a real with a whole exponent: the product of n factors, as for every TYPE with `*` and `/`
old = '''        uint:
            x :uint
            n :int
'''
assert t.count(old) == 1
t = t.replace(old, '''        real:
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
''' + old)
old = '''    decimal_into:
'''
assert t.count(old) == 1
t = t.replace(old, '''    real_into:
        at :@real
        n :int
        return: real
        run:
            at@ := number\\power\\case\\real\\by(at@ n)
            return: at@
''' + old)
N.write_bytes(t.encode("utf-8"))

edit(C, [('''enum { LMX_REAL_ADD, LMX_REAL_SUBTRACT, LMX_REAL_MULTIPLY, LMX_REAL_DIVIDE };
''', '''enum { LMX_REAL_ADD, LMX_REAL_SUBTRACT, LMX_REAL_MULTIPLY, LMX_REAL_DIVIDE, LMX_REAL_REMAINDER };
''', 1), ('''    else if (sign == LMX_REAL_MULTIPLY) status = bf_mul(&r, &a, &b, BF_PREC_INF, BF_RNDN);
''', '''    else if (sign == LMX_REAL_MULTIPLY) status = bf_mul(&r, &a, &b, BF_PREC_INF, BF_RNDN);
    /* the remainder with the quotient cut toward zero, as C's fmod: exact, then rounded once into the format like the others */
    else if (sign == LMX_REAL_REMAINDER) status = bf_rem(&r, &a, &b, BF_PREC_INF, BF_RNDN, BF_RNDZ);
''', 1)])

# ---- the translator
edit(K / "walk.lm2", [(
    '''                if: (signs_roots\\decimal_written != 0 || signs_roots\\real_written != 0) && Walk\\lmx_text_to_int\\among(name "+= -= *= /=") != 0
''', '''                if: (signs_roots\\decimal_written != 0 || signs_roots\\real_written != 0) && Walk\\lmx_text_to_int\\among(name "+= -= *= /= %=") != 0
''', 1), (
    '''                        if: Walk\\lmx_text_to_int\\among(name "/=") != 0
                            in_word := "divide"
''', '''                        if: Walk\\lmx_text_to_int\\among(name "/=") != 0
                            in_word := "divide"
                        if: Walk\\lmx_text_to_int\\among(name "%=") != 0
                            in_word := "remainder"
''', 1), (
    '''                if: (signs_roots\\decimal_written != 0 || signs_roots\\real_written != 0) && Walk\\lmx_text_to_int\\among(name "+ - * / = != < <= > >=") != 0
''', '''                if: (signs_roots\\decimal_written != 0 || signs_roots\\real_written != 0) && Walk\\lmx_text_to_int\\among(name "+ - * / % = != < <= > >=") != 0
''', 1), (
    '''                    if: Walk\\lmx_text_to_int\\among(name "/") != 0
                        word := "divide"
                    method :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state sign_library group word)
''', '''                    if: Walk\\lmx_text_to_int\\among(name "/") != 0
                        word := "divide"
                    if: Walk\\lmx_text_to_int\\among(name "%") != 0
                        word := "remainder"
                    method :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state sign_library group word)
''', 1), (
    '''                        if: Types\\arena_type_to_int\\bigint_cell(arena of_type) != 0
                            type_word := "bigint"
''', '''                        if: Types\\arena_type_to_int\\bigint_cell(arena of_type) != 0
                            type_word := "bigint"
                        if: Types\\arena_type_to_int\\real_cell(arena of_type) != 0
                            type_word := "real"
''', 1), (
    '''                        if: Memory\\left_right\\compare(type_word "decimal") = 0
                            into_group := "decimal_into"
''', '''                        if: Memory\\left_right\\compare(type_word "decimal") = 0
                            into_group := "decimal_into"
                        if: Memory\\left_right\\compare(type_word "real") = 0
                            into_group := "real_into"
''', 1)])
# the groups of number.power are listed one by one: the new one after the last entry, whatever its number
p = K / "walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
tail = "                return: 0\n        ---\n        # 1 where the module at the path word, or its group, is listed\n"
assert t.count(tail) == 1
head = t[:t.index(tail)]
numbers = [int(n) for n in re.findall(r"                if: at = (\d+)U\n                    return: ", head[head.rindex("        size_t_to_ref_char_group:"):])]
assert numbers == list(range(len(numbers))), numbers
t = t.replace(tail, '                if: at = %dU\n                    return: "number\\\\power\\\\real_into"\n' % len(numbers) + tail)
p.write_bytes(t.replace("\n", ends).encode("utf-8"))

# ---- the table of signs by TYPE: `decimal` takes `%` as it takes `/`; `%` of a `real` is the library's, not C's integer remainder
edit(K / "operations.lm2", [(
    '''                    if: kind = Operations\\kinds\\assignment && Walk\\lmx_text_to_int\\among(name "+= -= *= /=") != 0
''', '''                    if: kind = Operations\\kinds\\assignment && Walk\\lmx_text_to_int\\among(name "+= -= *= /= %=") != 0
''', 1), (
    '''                    if: Walk\\lmx_text_to_int\\among(name "+ - * /") != 0 && answer\\common != 0
                        answer\\rule := "a sign of two decimals is computed by a method of the library"
''', '''                    if: Walk\\lmx_text_to_int\\among(name "+ - * / %") != 0 && answer\\common != 0
                        answer\\rule := "a sign of two decimals is computed by a method of the library"
''', 1), (
    '''                if: kind = Operations\\kinds\\bitwise || Walk\\lmx_text_to_int\\among(name "%") != 0
''', '''                if: kind = Operations\\kinds\\bitwise || (Walk\\lmx_text_to_int\\among(name "%") != 0 && Types\\arena_type_to_int\\real_cell(arena left) = 0 && Types\\arena_type_to_int\\real_cell(arena right) = 0)
''', 1)])

# ---- the interpreter: the same methods
edit(K / "interpreter_numbers.lm2", [(
    '''                    if: big != 0 && Printer\\arena_name_word\\equals(arena word "%") != 0
                        method := "remainder"
''', '''                    if: Printer\\arena_name_word\\equals(arena word "%") != 0
                        method := "remainder"
''', 1), (
    '''                    if: big = 0 && binary = 0 && Printer\\arena_name_word\\equals(arena word "**") != 0
                        module := "number\\\\power"
                        group := "case_decimal"
                        method := "by"
''', '''                    if: big = 0 && Printer\\arena_name_word\\equals(arena word "**") != 0
                        module := "number\\\\power"
                        group := "case_decimal"
                        if: binary != 0
                            group := "case_real"
                        method := "by"
''', 1), (
    '''"left_right_to_decimal" "divide" "left_right_to_int" "less"''', '''"left_right_to_decimal" "divide" "left_right_to_decimal" "remainder" "left_right_to_int" "less"''', 1), (
    '''kept(state root "number\\\\decimal" (cast: (@@) @pairs[0]) 26U)''', '''kept(state root "number\\\\decimal" (cast: (@@) @pairs[0]) 28U)''', 1), (
    '''"left_right_to_real" "divide" "left_right_to_int" "less"''', '''"left_right_to_real" "divide" "left_right_to_real" "remainder" "left_right_to_int" "less"''', 1), (
    '''kept(state root "number\\\\real" (cast: (@@) @reals[0]) 24U)''', '''kept(state root "number\\\\real" (cast: (@@) @reals[0]) 26U)''', 1), (
    '''                    raised :[]@char ["decimal" "by"]
                    if: InterpreterNumbers\\state_root_module_pairs_count_to_int\\kept(state root "number\\\\power\\\\case" (cast: (@@) @raised[0]) 2U) != 0
                        return: 1
''', '''                    raised :[]@char ["decimal" "by"]
                    if: InterpreterNumbers\\state_root_module_pairs_count_to_int\\kept(state root "number\\\\power\\\\case" (cast: (@@) @raised[0]) 2U) != 0
                        return: 1
''', 1)])
edit(K / "interpreter_numbers.lm2", [(
    '''                if: (written & 4) != 0
                    reals :[]@char''', '''                if: (written & 4) != 0
                    raised_real :[]@char ["real" "by"]
                    if: InterpreterNumbers\\state_root_module_pairs_count_to_int\\kept(state root "number\\\\power\\\\case" (cast: (@@) @raised_real[0]) 2U) != 0
                        return: 1
                    reals :[]@char''', 1)])

# the program that asked for a refusal of `%` on a decimal asks it of `&`, which a decimal never takes
edit(tree / "lmx-dev/kernel-3/programs/interpreter_decimal_refused.lm2", [(
    '''            d := d % 2
''', '''            d := d & 1
''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: the remainder of decimal and real, the whole powers of real")
