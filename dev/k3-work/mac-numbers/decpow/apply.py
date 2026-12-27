#!/usr/bin/env python3
# `decimal ** fraction` (opus, plan item 12): a decimal raised to a decimal that is no whole number literal, by decNumberPower in decimal128. Over `realsigns` (release 225).
#   python3 -B apply.py TREE   (lmx_decquad.c, number.lm2, walk.lm2, operations.lm2, interpreter_numbers.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"
N = tree / "lmx-dev/libraries/number/number.lm2"
C = tree / "third_party/lmx_c99_compact/vendor/decnumber/lmx_decquad.c"


def edit(path, pairs):
    t = path.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (path.name, old[:90], t.count(old))
        t = t.replace(old, new)
    path.write_bytes(t.replace("\n", ends).encode("utf-8"))


# ---- the glue: the power of the library's own decNumber, on the two decimal128 numbers as they stand. decNumber.c, decimal64.c and decimal128.c
# are made to live in one unit with decQuad.c: the names that both hold are given others, and the two tables the decimal formats want under their own names are made again
t = C.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n").rstrip("\n") + '''
/* `**` with an exponent that is no whole literal (LMX_semantics :2466): decNumberPower in the context of decimal128; a negative number to a fraction is NaN, as C's pow */
#undef DECNUMBERLOC
#undef DECDPD2BIN
#undef DECBIN2DPD
#undef dpd2char
#undef DECNUMDIGITS
#define bcdnum lmx_d64_bcdnum
#include "decimal64.c"
#undef bcdnum
#undef DPD2BIN
#undef BIN2DPD
#undef DECNUMBERLOC
#undef dpd2char
#undef targhi
#undef sourhi
#undef DECNUMDIGITS
#define bcdnum lmx_d128_bcdnum
#include "decimal128.c"
#undef bcdnum
#undef DPD2BIN
#undef BIN2DPD
#undef DECNUMBERLOC
#undef DIVIDE
#undef DIVIDEINT
#undef REMAINDER
#undef REMNEAR
#undef DECNUMDIGITS
#define bcdnum lmx_dn_bcdnum
#define decFinalize lmx_dn_decFinalize
#define decNaNs lmx_dn_decNaNs
#define decBiStr lmx_dn_decBiStr
#define multies lmx_dn_multies
#include "decNumber.c"
#undef decFinalize
#undef decNaNs
#undef decBiStr
#undef multies
#undef bcdnum
static void lmx_decquad_power(void *result, const void *left, const void *right)
{
    decContext set;
    decNumber a, b, r;
    decimal128 x, y, z;
    memcpy(&x, left, sizeof x);
    memcpy(&y, right, sizeof y);
    decContextDefault(&set, DEC_INIT_DECIMAL128);
    decimal128ToNumber(&x, &a);
    decimal128ToNumber(&y, &b);
    decNumberPower(&r, &a, &b, &set);
    decimal128FromNumber(&z, &r, &set);
    memcpy(result, &z, sizeof z);
}
'''
C.write_bytes(t.replace("\n", ends).encode("utf-8"))

# ---- the library
t = N.read_bytes().decode("utf-8").replace("\r\n", "\n")
a = t.index("    left_right_to_decimal:\n")
b = t.index("    left_right_to_int:\n", a)
head = t[a:b] + '''        power:
            made :decimal
            c.lmx_decquad_power((cast: (@) @made) (cast: (@) @left) (cast: (@) @right))
            return: made
'''
t = t[:a] + head + t[b:]
a = t.index("    place_right_to_decimal:\n")
b = t.index("    # `++` and `--` of a decimal place", a)
head = t[a:b] + '''        power:
            c.lmx_decquad_power((cast: (@) value) (cast: (@) value) (cast: (@) @right))
            return: value@
'''
t = t[:a] + head + t[b:]
N.write_bytes(t.encode("utf-8"))

# ---- the table of signs: a decimal to a decimal is a decimal
edit(K / "operations.lm2", [(
    '''                    # a floating exponent: C's pow in the floating TYPE of the two
''', '''                    # a decimal to a decimal (a fraction written beside a decimal is one) is a decimal: the library's power
                    if: Types\\arena_type_to_int\\decimal_cell(arena left) != 0 && Types\\arena_type_to_int\\decimal_cell(arena right) != 0
                        answer\\rule := "a decimal raised to a decimal is a decimal, by the library's power"
                        answer\\result := left
                        return: 0
                    # a floating exponent: C's pow in the floating TYPE of the two
''', 1), (
    '''                        if: Types\\arena_type_to_int\\decimal_cell(arena left) != 0 && right != 0 && Walk\\arena_type_to_int\\number(arena right) != 0 && Walk\\arena_type_to_ref_lmx\\promoted(arena right) =''',
    '''                        if: Types\\arena_type_to_int\\decimal_cell(arena left) != 0 && Types\\arena_type_to_int\\decimal_cell(arena right) != 0
                            answer\\rule := "an assignment is what its left side is"
                            answer\\result := left
                            return: 0
                        if: Types\\arena_type_to_int\\decimal_cell(arena left) != 0 && right != 0 && Walk\\arena_type_to_int\\number(arena right) != 0 && Walk\\arena_type_to_ref_lmx\\promoted(arena right) =''', 1)])

# ---- the translator: a fraction written as the exponent of a decimal is a decimal of its spelling; the call of the library's power
edit(K / "walk.lm2", [(
    '''                    if: left\\type != 0 && right\\type != 0 && Walk\\lmx_text_to_int\\among(name "** **= :=") = 0
''', '''                    fraction_exponent :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "** **=") != 0 && Walk\\state_slot_to_int\\decimal_literal(state operands + 1U) = 1 && Walk\\state_slot_to_int\\bigint_literal(state operands + 1U) = 0))
                    if: left\\type != 0 && right\\type != 0 && (Walk\\lmx_text_to_int\\among(name "** **= :=") = 0 || (fraction_exponent != 0 && Types\\arena_type_to_int\\decimal_cell(arena left\\type) != 0))
''', 1), (
    '''                    int: floating_power := (cast: (int) (''', '''                    # a decimal to a decimal, a fraction written there included: the library's power over the two
                    fraction_written :int (cast: (int) (Walk\\state_slot_to_int\\decimal_literal(state operands + 1U) = 1 && Walk\\state_slot_to_int\\bigint_literal(state operands + 1U) = 0))
                    if: Memory\\left_right\\compare(type_word "decimal") = 0 && (fraction_written != 0 || (exponent_told = 0 && exponent_cell\\type != 0 && Types\\arena_type_to_int\\decimal_cell(arena exponent_cell\\type) != 0))
                        @char: powered := "left_right_to_decimal"
                        if: compound != 0
                            powered := "place_right_to_decimal"
                        power_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "number\\\\decimal" powered "power")
                        power_reader :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "number\\\\decimal" "text_to_decimal" "from")
                        if: power_call = 0 || (fraction_written != 0 && power_reader = 0)
                            state\\wanted := name
                            return: Walk\\state_rule_to_int\\refuse(state "the library of this method is not among the components of the build (packages: number): number.decimal")
                        if: compound != 0 && state\\flat != 0 && Walk\\state_slot_text_to_int\\empty_target(state operands text) != 0
                            return: 1
                        state\\callee := power_call
                        if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                            return: 2
                        state\\callee := 0
                        if: compound != 0 && LowerOut\\text_word_to_int\\add(text "@(") != 0
                            return: 2
                        powered_base :int Walk\\state_slot_text_to_int\\node(state operands text)
                        if: powered_base != 0
                            return: powered_base
                        if: compound != 0 && LowerOut\\text_char_to_int\\put(text ')') != 0
                            return: 2
                        if: LowerOut\\text_word_to_int\\add(text ", ") != 0
                            return: 2
                        if: fraction_written != 0
                            state\\callee := power_reader
                            if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                                return: 2
                            state\\callee := 0
                            state\\quoted := operands + 1U
                        powered_exponent :int Walk\\state_slot_text_to_int\\node(state operands + 1U text)
                        if: powered_exponent != 0
                            return: powered_exponent
                        if: fraction_written != 0 && LowerOut\\text_char_to_int\\put(text ')') != 0
                            return: 2
                        if: LowerOut\\text_char_to_int\\put(text ')') != 0
                            return: 2
                        return: 0
                    int: floating_power := (cast: (int) (''', 1)])

# ---- the interpreter: the same method
edit(K / "interpreter_numbers.lm2", [(
    '''                powering :int (cast: (int) (Printer\\arena_name_word\\equals(arena word "**") != 0))
''', '''                powering :int (cast: (int) (Printer\\arena_name_word\\equals(arena word "**") != 0))
                # a decimal raised to a decimal or to a fraction written there: the library's power, the right side taken to decimal as of any sign
                if: powering != 0 && big = 0 && binary = 0 && right != 0 && (right\\floating != 0 || (right\\type != 0 && Types\\arena_type_to_int\\decimal_cell(arena right\\type) != 0))
                    module := "number\\\\decimal"
                    group := "left_right_to_decimal"
                    method := "power"
                    powering := 0
''', 1), (
    '''"left_right_to_decimal" "remainder" "left_right_to_int" "less"''', '''"left_right_to_decimal" "remainder" "left_right_to_decimal" "power" "left_right_to_int" "less"''', 1), (
    '''kept(state root "number\\\\decimal" (cast: (@@) @pairs[0]) 28U)''', '''kept(state root "number\\\\decimal" (cast: (@@) @pairs[0]) 30U)''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a decimal raised to a decimal")
