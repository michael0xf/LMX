#!/usr/bin/env python3
# dev/k3-work/mac-haiku/bigint-signs/gen_bigint_signs.py (mac-haiku, for mac-numbers, 24 December 2026): writes the eight tests of the signs of
# bigint beside itself, and ROWS.tsv. Every expected value is computed here, in Python: `/` and `%` truncate toward zero, as in C; `**` takes an
# int exponent. The written numbers are decimal, except one 0x numeral (bigint_unary_place) and one octal (bigint_int_beside). Each test is a module
# with return: int and run:, as lmx-dev/kernel-3/tests/decimal_from_int.lm2; each check returns its own number, 0 where all pass.
# NOT RUN: the tool with the signs of bigint is not built yet (mac-numbers says when). Only the dev service's syntax check is run on these files.
# Every expression has a bigint operand, so its TYPE is bigint: an expression of written ints is an int (mac-numbers, 24 December).
#   python3 -B dev/k3-work/mac-haiku/bigint-signs/gen_bigint_signs.py
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
IND = " " * 8  # the body of run:, as in decimal_from_int.lm2
NEG = {"<": ">=", "<=": ">", "=": "!=", ">": "<=", ">=": "<", "!=": "="}
REL = {
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    "=": lambda a, b: a == b,
    ">": lambda a, b: a > b,
    ">=": lambda a, b: a >= b,
    "!=": lambda a, b: a != b,
}


def cdiv(a, b):
    """C's integer division: the quotient truncates toward zero."""
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def cmod(a, b):
    """C's remainder: a - b * cdiv(a, b), so its sign is the dividend's."""
    return a - b * cdiv(a, b)


class Test:
    def __init__(self, name, module, purpose, groups=()):
        self.name = name
        self.module = module
        self.purpose = purpose
        self.groups = list(groups)  # group methods of the module, written before its return: and run:
        self.lines = []
        self.n = 0  # the number of the last check; each check returns its own number

    def raw(self, line):
        self.lines.append(f"{IND}{line}")

    def decl(self, var, expr):
        self.raw(f"{var} :bigint {expr}")

    def stmt(self, text):
        self.raw(text)

    def check(self, cond):
        """A check fails with its own number: the program returns the number of the first failed check."""
        self.n += 1
        self.raw(f"if: {cond}")
        self.raw(f"    return: {self.n}")

    def compare(self, lhs, op, rhs, truth):
        """The relation is expected to hold when truth is true, so the check fails where it does not hold; else where it holds."""
        self.check(f"{lhs} {NEG[op] if truth else op} {rhs}")

    def value(self, name, expr, expected):
        """The bigint place takes expr; the check compares it with expected, which Python computed."""
        self.decl(name, expr)
        self.decl("e" + name, str(expected))
        self.check(f"{name} != e{name}")

    def text(self):
        assert self.n < 256, self.name
        head = [
            f"# {self.name}.lm2 (mac-haiku, for mac-numbers, 24 December 2026): {self.purpose}.",
            "# Written by gen_bigint_signs.py, which computes every expected value in Python (`/` and `%` truncate toward zero, as C;",
            "# `**` takes an int exponent). Each check returns its own number; 0 where all pass. NOT RUN: the tool with the signs of bigint is not built yet.",
            "",
            f"{self.module}:",
        ] + self.groups + ["    return: int", "    run:"]
        return "\n".join(head + self.lines + [f"{IND}return: 0", ""])


def add_sub():
    t = Test("bigint_add_sub", "BigintAddSub",
             "the signs of bigint under + and -, the op= forms += and -=, carries across the 32-bit limbs")
    pairs = [
        (5, 3), (-3, 5), (3, -5), (-3, -5),
        (4294967295, 1),                  # the first 32-bit limb is full; the sum carries into the second
        (-18446744073709551616, 1),       # -(2 ** 64) plus 1 stays negative
        (10**30 + 7, -(10**30 + 7)),      # the two cancel to 0
        (123456789012345678901234567890, -987654321098765432109876543210),
    ]
    for k, (a, b) in enumerate(pairs):
        t.decl(f"x{k}", str(a))
        t.decl(f"y{k}", str(b))
        t.decl(f"ex{k}", str(a))
        t.value(f"s{k}", f"x{k} + y{k}", a + b)
        t.value(f"d{k}", f"x{k} - y{k}", a - b)
        t.stmt(f"x{k} += y{k}")
        t.check(f"x{k} != es{k}")
        t.stmt(f"x{k} -= y{k}")
        t.check(f"x{k} != ex{k}")
    return t


def mul():
    t = Test("bigint_mul", "BigintMul",
             "the signs of bigint under *, the product of zero is 0 and not -0, and the op= form *=")
    pairs = [
        (3, 4), (-3, 4), (3, -4), (-3, -4),
        (0, -99),
        (2**64, 2**64),
        (-(10**20), 10**20),
        (-(2**70), -(2**70 + 1)),
    ]
    for k, (a, b) in enumerate(pairs):
        t.decl(f"x{k}", str(a))
        t.decl(f"y{k}", str(b))
        t.value(f"p{k}", f"x{k} * y{k}", a * b)
        t.stmt(f"x{k} *= y{k}")
        t.check(f"x{k} != ep{k}")
    return t


def divide():
    t = Test("bigint_divide", "BigintDivide",
             "the quotient and the remainder of bigint, / and % truncating toward zero as in C, the identity of division, and /=")
    pairs = [
        (7, 2), (-7, 2), (7, -2), (-7, -2),
        (3, 5), (-3, 5),
        (10**30 + 1, -(10**15)),
        (-(2**100) - 12345, 2**50),
    ]
    for k, (a, b) in enumerate(pairs):
        q, r = cdiv(a, b), cmod(a, b)
        assert q * b + r == a and abs(r) < abs(b)
        t.decl(f"x{k}", str(a))
        t.decl(f"y{k}", str(b))
        t.value(f"q{k}", f"x{k} / y{k}", q)
        t.value(f"r{k}", f"x{k} % y{k}", r)
        t.check(f"q{k} * y{k} + r{k} != x{k}")
        t.stmt(f"x{k} /= y{k}")
        t.check(f"x{k} != eq{k}")
    return t


def compare():
    t = Test("bigint_compare", "BigintCompare",
             "the six comparisons of bigint over signs, lengths and equal values")
    pairs = [(3, 5), (5, 3), (3, 3), (-3, 5), (-5, -3), (0, 0), (-(10**30), 10**29), (10**30, -(10**30))]
    for k, (a, b) in enumerate(pairs):
        t.decl(f"x{k}", str(a))
        t.decl(f"y{k}", str(b))
        for op in ("<", "<=", "=", ">", ">=", "!="):
            t.compare(f"x{k}", op, f"y{k}", REL[op](a, b))
    return t


def unary_place():
    t = Test("bigint_unary_place", "BigintUnaryPlace",
             "unary - and + of bigint places, -0 is 0, ++ and -- of places (a copy keeps its value when the original moves), one 0x numeral")
    t.decl("x", "5")
    t.decl("ex", "-5")
    t.decl("nx", "-x")
    t.check("nx != ex")
    t.decl("px", "+x")
    t.check("px != x")
    t.decl("nn", "-(-x)")
    t.check("nn != x")
    t.decl("zz", "0")
    t.decl("zp", "-zz")
    t.check("zp != zz")
    t.decl("nz", "-zz")
    t.check("nz != zz")
    t.decl("big", str(-(2**70)))
    t.decl("ebig", str(2**70))
    t.decl("pbig", "-big")
    t.check("pbig != ebig")
    # a copy shares the value; ++ gives the copy a new value and the original is not changed
    t.decl("cp", "big")
    t.stmt("cp++")
    t.decl("ecp", str(-(2**70) + 1))
    t.check("cp != ecp")
    t.decl("ebig2", str(-(2**70)))
    t.check("big != ebig2")
    # the post- and pre- forms, as expressions and as statements
    t.decl("cnt", "10")
    t.decl("before", "cnt++")
    t.decl("e10", "10")
    t.check("before != e10")
    t.decl("e11", "11")
    t.check("cnt != e11")
    t.decl("after", "--cnt")
    t.check("after != e10")
    t.check("cnt != e10")
    t.stmt("++cnt")
    t.check("cnt != e11")
    t.stmt("--cnt")
    t.check("cnt != e10")
    # one hexadecimal numeral of 80 bits, and its negative
    hexlit = "0xFFFFFFFFFFFFFFFFFFFF"
    t.decl("hx", hexlit)
    t.decl("ehx", str(int(hexlit, 16)))
    t.check("hx != ehx")
    t.decl("nhx", "-hx")
    t.decl("enhx", str(-int(hexlit, 16)))
    t.check("nhx != enhx")
    return t


def int_beside():
    t = Test("bigint_int_beside", "BigintIntBeside",
             "a bigint beside an int (the int goes to bigint): + - * / % and the comparisons, op= with an int, one octal numeral")
    b = 10**21
    t.decl("b", str(b))
    t.value("r1", "b + 5", b + 5)
    t.value("r2", "5 - b", 5 - b)
    t.value("r3", "b - 2147483647", b - 2147483647)
    t.value("r4", "b * (-3)", -3 * b)
    t.value("r5", "(-3) * b", -3 * b)
    t.value("r6", "b / 2147483647", cdiv(b, 2147483647))
    t.value("r7", "b % 7", cmod(b, 7))
    t.value("r8", "(-b) % 7", cmod(-b, 7))
    t.compare("b", ">", "2147483647", True)
    t.compare("(-2147483647)", "<", "b", True)
    t.compare("b", "=", "1000000000000000000000", True)
    t.compare("b", "!=", "5", True)
    t.stmt("b += 1")
    t.decl("eb1", str(b + 1))
    t.check("b != eb1")
    # one octal numeral: the leading 0 makes it octal, 2 ** 63 - 1
    octlit = "0777777777777777777777"
    o = int(octlit, 8)
    t.value("o1", octlit, o)
    t.value("o2", "o1 - 1", o - 1)
    t.value("o3", "o1 / 3", cdiv(o, 3))
    t.value("o4", "o1 % 3", cmod(o, 3))
    t.value("o5", "(-7) * o1", -7 * o)
    return t


GROUPS = [
    "    fact:",
    "        n :int",
    "        return: bigint",
    "        run:",
    "            one :bigint 1",
    "            if: n <= 1",
    "                return: one",
    "            return: n * BigintMethods\\fact\\run(n - 1)",
    "    sum:",
    "        a :bigint",
    "        b :bigint",
    "        return: bigint",
    "        run:",
    "            return: a + b",
    "    quotient:",
    "        a :bigint",
    "        b :bigint",
    "        return: bigint",
    "        run:",
    "            return: a / b",
    "    remainder:",
    "        a :bigint",
    "        b :bigint",
    "        return: bigint",
    "        run:",
    "            return: a % b",
    "    neg:",
    "        a :bigint",
    "        return: bigint",
    "        run:",
    "            return: -a",
    "    scale:",
    "        a :bigint",
    "        k :int",
    "        return: bigint",
    "        run:",
    "            return: a * k",
]


def methods():
    t = Test("bigint_methods", "BigintMethods",
             "methods over bigint: parameters and a return of bigint, and recursion 30 deep (30!)", groups=GROUPS)
    f30, f25 = math.factorial(30), math.factorial(25)
    t.value("f0", "BigintMethods\\fact\\run(0)", 1)
    t.value("f1", "BigintMethods\\fact\\run(1)", 1)
    t.value("f20", "BigintMethods\\fact\\run(20)", math.factorial(20))
    t.value("f30", "BigintMethods\\fact\\run(30)", f30)
    t.value("f25", "BigintMethods\\fact\\run(25)", f25)
    t.value("s_sum", "BigintMethods\\sum\\run(f30 f25)", f30 + f25)
    t.value("s_quo", "BigintMethods\\quotient\\run(f30 f25)", cdiv(f30, f25))
    t.value("neg30", "BigintMethods\\neg\\run(f30)", -f30)
    t.value("s_rem", "BigintMethods\\remainder\\run(neg30 f25)", cmod(-f30, f25))
    t.raw("k :int -3")
    t.value("s_sc", "BigintMethods\\scale\\run(neg30 k)", (-f30) * (-3))
    return t


def power():
    t = Test("bigint_power", "BigintPower",
             "** of bigint with an int exponent: n = 0 is 1 for every base, the book's grouping, large results")
    big = 123456789012345678901234567890
    t.decl("zero", "0")
    t.value("p0", "zero ** 0", 1)
    t.decl("neg5", "-5")
    t.value("p1", "neg5 ** 0", 1)
    t.decl("big", str(big))
    t.value("p2", "big ** 0", 1)
    t.value("p3", "big ** 1", big)
    t.value("p4", "big ** 2", big * big)
    t.decl("m2", "-2")
    t.value("p5", "m2 ** 3", -8)
    # every expression below has a bigint operand: an expression of written ints is an int, and an int overflows
    t.decl("mtwo", "-2")
    t.value("p6", "mtwo ** 4", 16)
    t.decl("two", "2")
    t.decl("three", "3")
    # the book's grouping: -two ** 2 is -(two ** 2), and ** groups to the right: two ** 3 ** 2 is two ** 9
    t.value("p7", "-two ** 2", -4)
    t.value("p8", "two ** 3 ** 2", 512)
    t.value("p9", "two * three ** 2", 18)
    t.value("p10", "two ** 200", 2**200)
    t.decl("seven", "7")
    t.value("p11", "seven ** 50", 7**50)
    t.decl("m7", "-7")
    t.value("p12", "m7 ** 51", (-7)**51)
    t.decl("ten", "10")
    t.value("p13", "ten ** 40", 10**40)
    t.decl("mten", "-10")
    t.value("p14", "mten ** 41", (-10)**41)
    return t


TESTS = [add_sub, mul, divide, compare, unary_place, int_beside, methods, power]
NOTES = {
    "bigint_add_sub": "the signs of bigint under + - and += -=, carries across the 32-bit limbs",
    "bigint_mul": "the signs of bigint under *, zero is 0 and not -0, *=",
    "bigint_divide": "bigint / and % truncate toward zero as in C, the identity of division, /=",
    "bigint_compare": "the six comparisons of bigint over signs, lengths and equal values",
    "bigint_unary_place": "unary - and +, -0 is 0, ++ and -- of places, a copy is not changed, one 0x numeral",
    "bigint_int_beside": "a bigint beside an int (the int goes to bigint), op= with an int, one octal numeral",
    "bigint_methods": "bigint parameters and a bigint return, recursion 30 deep (30!)",
    "bigint_power": "** with an int exponent, n = 0 gives 1, the grouping of the book",
}


def main():
    rows = ["# name\tfile\tentry\texpected\tnote"]
    for build in TESTS:
        t = build()
        (HERE / f"{t.name}.lm2").write_text(t.text(), encoding="utf-8")
        rows.append(f"{t.name}\t{t.name}.lm2\t{t.module}\\run\t0\tpackages: numbers; {NOTES[t.name]}")
        print(f"{t.name}.lm2: {t.n} checks")
    (HERE / "ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"ROWS.tsv: {len(rows) - 1} rows")


if __name__ == "__main__":
    main()
