#!/usr/bin/env python3
# Item 36, sys.translate: two forms of a store (census: double_control, point_numerals). A floating constant stored by `:=` into a float or a double is turned
# into it as C turns it: the walk writes such a constant with the suffix L, and declarations, returns and inputs did so already (long_numeral); the store did not.
# A compound sign with such a constant stays refused (C computes it in long double). And `:=` written as a value (`(b := .5) != .5`) is written, its operands at
# the depth of the expression. usage: python3 -I apply_numeral.py TREE (after apply_decimal.py)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


once('''            given :int SljitEmit\\expected\\written(s, n, right, (cast: (int) (target < 0)), @value_type, place_type)
            if: given != 0
                return: given
''', '''            given :int 0 - 1
            if: Printer\\arena_name_word\\equals(arena word ":=") != 0
                given := SljitEmit\\long_numeral\\emit(s right place_type c.SLJIT_R0)
            if: given = 0
                value_type := place_type
            else:
                given := SljitEmit\\expected\\written(s, n, right, (cast: (int) (target < 0)), @value_type, place_type)
            if: given != 0
                return: given
''')

# the store's own operands stand at the depth it is written at: 0 for a statement, as before
start = s.index("    update:\n        s :@@")
end = s.index("    signature:\n        n :@size_t", start)
body = s[start:end]
assert body.count("c.SLJIT_MEM1(c.SLJIT_SP), 0") >= 3 and body.count("(cast: (int) (target < 0))") == 1
body = body.replace("c.SLJIT_MEM1(c.SLJIT_SP), 0", "c.SLJIT_MEM1(c.SLJIT_SP), (cast: (long) depth) * 8")
body = body.replace("(cast: (int) (target < 0))", "depth + (cast: (int) (target < 0))")
s = s[:start] + body + s[end:]

# an assignment as a value
once('''            if: operands = 1U && Walk\\lmx_text_to_int\\among(name "++var --var var++ var--") != 0
                return: SljitEmit\\update\\written(s n name left 0 depth typed)
            code :int''', '''            if: operands = 1U && Walk\\lmx_text_to_int\\among(name "++var --var var++ var--") != 0
                return: SljitEmit\\update\\written(s n name left 0 depth typed)
            if: operands = 2U && Printer\\arena_name_word\\equals(arena name ":=") != 0 && depth < 30
                return: SljitEmit\\update\\written(s n name left right depth typed)
            code :int''')

p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied numeral")
