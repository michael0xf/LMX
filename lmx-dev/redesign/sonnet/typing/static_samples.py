# RETIRED 15 Dec 2026: the references are maintained directly; expected texts come from a native run; do not regenerate.
# The cases below stay as the record of how the first references were written: the references of kernel-3 have been edited since the kernel-3
# migration and no longer equal what this script writes, so running it would put old expectations over the checked ones.
r"""The expected results of tests/static.lm2 (stage 3, phase P4e): the static integer of every node of the expressions of a method.

usage: python -I -B static_samples.py OUT_FILE

A case is the code of the method run of the group `probe` of typing_samples.py, bound by Binding, grouped by Expression and typed by Typing;
the expectation is that of typing_samples.py with the static integer of a node written after its TYPE, in the same brackets: `<int 6>` where the
node is the integer 6 of the TYPE int, `<int !>` where it is a constant expression whose evaluation is not defined (E18), `<int>` where it is not
static (a name, a call, a number that is no integer). Every expectation is derived from the rules of design/stage-3-translator/P4-EXPRESSIONS.md
section 8 by the model below, which knows nothing of the kernel: exact integers (Python's), the TYPEs int, uint, longlong, ulonglong and size_t
(no case depends on the width of long or on the sign of char), the usual arithmetic conversions of C99 6.3.1.8, a result that is no value of its
TYPE, a division or a remainder by zero, and a shift by a count below zero or not below the width of its promoted left side are not defined, an
operand that its operation would change by converting it is no static value, && || ?: read only the side they need. Never taken from a run.
OUT_FILE is tests/static-reference.txt: for each case a line `== name source-bytes expected-bytes`, then the source and the expectation.
"""
import sys
sys.exit("RETIRED 15 Dec 2026: the references are maintained directly; expected texts come from a native run; do not regenerate.")

import importlib.util
import pathlib
import sys

_here = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("typing_samples", _here / "typing_samples.py")
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)
source = base.source


class T:
    def __init__(self, name, bits, signed, rank):
        self.name, self.bits, self.signed, self.rank = name, bits, signed, rank

    def holds(self, value):
        if self.signed:
            return -(1 << (self.bits - 1)) <= value < (1 << (self.bits - 1))
        return 0 <= value < (1 << self.bits)


INT = T("int", 32, True, 1)
UINT = T("uint", 32, False, 1)
LONGLONG = T("longlong", 64, True, 3)
ULONGLONG = T("ulonglong", 64, False, 3)
SIZE = T("size_t", 64, False, 2)
CHAR = T("char", 8, True, 0)
UCHAR = T("uchar", 8, False, 0)
SHORT = T("short", 16, True, 0)
UNSIGNED_OF = {INT: UINT, LONGLONG: ULONGLONG}


def promote(t):
    return INT if t.bits < 32 else t


def usual(a, b):
    a, b = promote(a), promote(b)
    if a is b:
        return a
    if a.signed == b.signed:
        if a.bits != b.bits:
            return a if a.bits > b.bits else b
        return a if a.rank >= b.rank else b
    u, s = (a, b) if not a.signed else (b, a)
    if u.rank >= s.rank:
        return u
    if s.bits > u.bits:
        return s
    return UNSIGNED_OF[s]


NONE, KNOWN, UNDEFINED = "none", "known", "undefined"


class N:
    """a node: the TYPE it is of, its state and its value, and how the printer writes it"""

    def __init__(self, ty, state=NONE, value=0, tree="", lists=()):
        self.ty, self.state, self.value, self.tree, self.lists = ty, state, value, tree, list(lists)

    def mark(self):
        t = self.ty.name if self.ty is not None else "?"
        if self.state == KNOWN:
            return f"<{t} {self.value}>"
        if self.state == UNDEFINED:
            return f"<{t} !>"
        return f"<{t}>"


def finish(ty, state, value, tree, lists):
    node = N(ty, state, value, "", lists)
    node.tree = tree + node.mark()
    return node


def lit(text, ty, value):
    node = N(ty, KNOWN, value)
    node.tree = text + node.mark()
    return node


def word(text, ty):
    node = N(ty, NONE)
    node.tree = text + node.mark()
    return node


def fits_all(ty, *values):
    return all(ty.holds(v) for v in values)


def bits(ty, v):
    return v & ((1 << ty.bits) - 1)


def of_bits(ty, b):
    b &= (1 << ty.bits) - 1
    if ty.signed and b >> (ty.bits - 1):
        return b - (1 << ty.bits)
    return b


def sign_result(ty, value):
    return (KNOWN, value) if ty.holds(value) else (UNDEFINED, 0)


def op2(sign, left, right):
    lists = left.lists + right.lists
    tree = f"({sign} {left.tree} {right.tree})"
    if sign in ("&&", "||"):
        ty = INT
        if left.state == NONE:
            return finish(ty, NONE, 0, tree, lists)
        if left.state == UNDEFINED:
            return finish(ty, UNDEFINED, 0, tree, lists)
        if sign == "&&" and left.value == 0:
            return finish(ty, KNOWN, 0, tree, lists)
        if sign == "||" and left.value != 0:
            return finish(ty, KNOWN, 1, tree, lists)
        if right.state != KNOWN:
            return finish(ty, right.state, 0, tree, lists)
        return finish(ty, KNOWN, 1 if right.value != 0 else 0, tree, lists)
    if sign in ("<", "<=", ">", ">=", "=", "!="):
        ty = INT
    elif sign in ("<<", ">>"):
        ty = promote(left.ty)
    else:
        ty = usual(left.ty, right.ty)
    if left.state == NONE or right.state == NONE:
        return finish(ty, NONE, 0, tree, lists)
    if left.state == UNDEFINED or right.state == UNDEFINED:
        return finish(ty, UNDEFINED, 0, tree, lists)
    a, b = left.value, right.value
    if sign in ("<<", ">>"):
        if not ty.holds(a):
            return finish(ty, NONE, 0, tree, lists)
        if b < 0 or b >= ty.bits:
            return finish(ty, UNDEFINED, 0, tree, lists)
        value = a << b if sign == "<<" else a >> b
        state, value = sign_result(ty, value)
        return finish(ty, state, value, tree, lists)
    common = ty if sign not in ("<", "<=", ">", ">=", "=", "!=") else usual(left.ty, right.ty)
    if not fits_all(common, a, b):
        return finish(ty, NONE, 0, tree, lists)
    if sign in ("<", "<=", ">", ">=", "=", "!="):
        value = {"<": a < b, "<=": a <= b, ">": a > b, ">=": a >= b, "=": a == b, "!=": a != b}[sign]
        return finish(ty, KNOWN, int(value), tree, lists)
    if sign in ("/", "%") and b == 0:
        return finish(ty, UNDEFINED, 0, tree, lists)
    if sign in ("&", "|", "^"):
        x, y = bits(ty, a), bits(ty, b)
        r = {"&": x & y, "|": x | y, "^": x ^ y}[sign]
        return finish(ty, KNOWN, of_bits(ty, r), tree, lists)
    if sign == "+":
        value = a + b
    elif sign == "-":
        value = a - b
    elif sign == "*":
        value = a * b
    elif sign == "/":
        value = abs(a) // abs(b) * (1 if (a < 0) == (b < 0) else -1)
    else:
        value = abs(a) % abs(b) * (1 if a >= 0 else -1)
    state, value = sign_result(ty, value)
    return finish(ty, state, value, tree, lists)


def op1(sign, arg):
    ty = INT if sign == "!" else promote(arg.ty)
    tree = f"(pre {sign} {arg.tree})"
    if arg.state != KNOWN:
        return finish(ty, arg.state, 0, tree, arg.lists)
    a = arg.value
    if sign == "!":
        return finish(ty, KNOWN, int(a == 0), tree, arg.lists)
    if not ty.holds(a):
        return finish(ty, NONE, 0, tree, arg.lists)
    if sign == "+":
        value = a
    elif sign == "-":
        value = -a
    else:
        value = of_bits(ty, ~bits(ty, a))
    state, value = sign_result(ty, value)
    return finish(ty, state, value, tree, arg.lists)


def cond(c, first, second):
    tree = f"(? {c.tree} {first.tree} {second.tree})"
    lists = c.lists + first.lists + second.lists
    if first.ty is not None and second.ty is not None and first.ty is second.ty:
        ty = first.ty
    else:
        ty = usual(first.ty, second.ty)
    if c.state != KNOWN:
        return finish(ty, c.state, 0, tree, lists)
    taken = first if c.value != 0 else second
    if taken.state != KNOWN:
        return finish(ty, taken.state, 0, tree, lists)
    if not ty.holds(taken.value):
        return finish(ty, NONE, 0, tree, lists)
    return finish(ty, KNOWN, taken.value, tree, lists)


def group(text, inner):
    """a group that wraps one expression is that expression; its own list follows the list that holds it"""
    node = N(inner.ty, inner.state, inner.value)
    node.tree = f"({text})" + node.mark()
    node.lists = [inner.tree] + inner.lists
    return node


def code(node):
    out = "list code\n  " + node.tree + "\n"
    for text in node.lists:
        out += "list group\n  " + text + "\n"
    return out


CASES = {}


def expect(name, text, node):
    CASES[name] = (source(text), code(node))


def raw(name, text, expected):
    CASES[name] = (source(text), expected)


I = lambda v: lit(str(v), INT, v)
U = lambda v: lit(f"{v}U", UINT, v)
LL = lambda v: lit(f"{v}LL", LONGLONG, v)
ULL = lambda v: lit(f"{v}ULL", ULONGLONG, v)

# a number or a character written is the integer of its record, of the TYPE the builder gave it (the suffix, and for a number written in hex
# or octal that holds none in an int, the unsigned one); a floating number is no integer
expect("lit_int", "1", I(1))
expect("lit_uint", "1U", U(1))
expect("lit_longlong", "4LL", LL(4))
expect("lit_ulonglong", "5ULL", ULL(5))
expect("lit_hex", "0x10", lit("0x10", INT, 16))
expect("lit_octal", "010", lit("010", INT, 8))
expect("lit_hex_unsigned", "0x80000000", lit("0x80000000U", UINT, 2147483648))
expect("lit_char", "'a'", lit("'a'", CHAR, 97))
expect("lit_int_greatest", "2147483647", I(2147483647))
expect("lit_ulonglong_greatest", "18446744073709551615ULL", ULL(18446744073709551615))
raw("lit_double_is_none", "1.5", "list code\n  1.5<double>\n")
raw("lit_string_is_none", '"abc"', 'list code\n  "abc"<[]char>\n')

# an arithmetic operation is made in the TYPE of the usual arithmetic conversions, which holds its exact result or the operation is not defined
expect("add", "1 + 2", op2("+", I(1), I(2)))
expect("subtract_below_zero", "7 - 10", op2("-", I(7), I(10)))
expect("multiply", "6 * 7", op2("*", I(6), I(7)))
expect("divide_truncates", "7 / 2", op2("/", I(7), I(2)))
expect("divide_negative_toward_zero", "-7 / 2", op2("/", op1("-", I(7)), I(2)))
expect("remainder", "7 % 3", op2("%", I(7), I(3)))
expect("remainder_takes_the_dividend_sign", "-7 % 3", op2("%", op1("-", I(7)), I(3)))
expect("remainder_by_negative", "7 % -3", op2("%", I(7), op1("-", I(3))))
expect("divide_zero_by_number", "0 / 5", op2("/", I(0), I(5)))
expect("add_unsigned", "1 + 2U", op2("+", I(1), U(2)))
expect("add_wider", "1U + 2LL", op2("+", U(1), LL(2)))
expect("add_unsigned_wider", "1 + 2ULL", op2("+", I(1), ULL(2)))
expect("add_character_promoted", "'a' + 1", op2("+", lit("'a'", CHAR, 97), I(1)))
expect("precedence", "1 + 2 * 3", op2("+", I(1), op2("*", I(2), I(3))))
expect("left_to_right", "10 - 3 - 2", op2("-", op2("-", I(10), I(3)), I(2)))
expect("add_names_are_none", "a + 1", op2("+", word("a", INT), I(1)))
expect("add_none_wins_over_undefined", "a + 1 / 0", op2("+", word("a", INT), op2("/", I(1), I(0))))

# a result that is no value of its TYPE is not defined, an unsigned one too (the exact result must fit)
expect("overflow_int", "2147483647 + 1", op2("+", I(2147483647), I(1)))
expect("greatest_int_minus_one_more", "-2147483647 - 1", op2("-", op1("-", I(2147483647)), I(1)))
expect("overflow_below_int", "-2147483647 - 2", op2("-", op1("-", I(2147483647)), I(2)))
expect("overflow_multiply", "100000 * 100000", op2("*", I(100000), I(100000)))
expect("multiply_wider", "100000LL * 100000LL", op2("*", LL(100000), LL(100000)))
expect("unsigned_below_zero", "0U - 1", op2("-", U(0), I(1)))
expect("unsigned_overflow", "4294967295U + 1U", op2("+", U(4294967295), U(1)))
expect("unsigned_longlong_overflow", "18446744073709551615ULL + 1", op2("+", ULL(18446744073709551615), I(1)))
expect("divide_by_zero", "1 / 0", op2("/", I(1), I(0)))
expect("remainder_by_zero", "1 % 0", op2("%", I(1), I(0)))
expect("least_int_by_minus_one", "(-2147483647 - 1) / -1",
       op2("/", group("- 2147483647 - 1", op2("-", op1("-", I(2147483647)), I(1))), op1("-", I(1))))

# a bitwise operation is made on the bits of the TYPE of the usual arithmetic conversions; an operand that conversion would change is no value
expect("bit_and", "12 & 10", op2("&", I(12), I(10)))
expect("bit_or", "12 | 3", op2("|", I(12), I(3)))
expect("bit_xor", "12 ^ 10", op2("^", I(12), I(10)))
expect("complement", "~0", op1("~", I(0)))
expect("complement_five", "~5", op1("~", I(5)))
expect("complement_unsigned", "~0U", op1("~", U(0)))
expect("bit_and_negative", "-1 & 255", op2("&", op1("-", I(1)), I(255)))
expect("bit_and_unsigned_wide", "0xFFFFFFFF & 1", op2("&", lit("0xffffffffU", UINT, 4294967295), I(1)))
expect("bit_or_unsigned", "1 | 2U", op2("|", I(1), U(2)))
expect("bit_or_changed_operand_is_none", "-1 | 0U", op2("|", op1("-", I(1)), U(0)))

# a shift is made in the promoted TYPE of its left side by a count that is not below zero and below its width
expect("shift_left", "1 << 4", op2("<<", I(1), I(4)))
expect("shift_left_into_the_sign", "1 << 31", op2("<<", I(1), I(31)))
expect("shift_left_by_the_width", "1 << 32", op2("<<", I(1), I(32)))
expect("shift_left_unsigned", "1U << 31", op2("<<", U(1), I(31)))
expect("shift_left_unsigned_by_the_width", "1U << 32", op2("<<", U(1), I(32)))
expect("shift_left_longlong", "1LL << 40", op2("<<", LL(1), I(40)))
expect("shift_negative_left", "-1 << 1", op2("<<", op1("-", I(1)), I(1)))
expect("shift_right", "7 >> 1", op2(">>", I(7), I(1)))
expect("shift_right_negative_rounds_down", "-8 >> 1", op2(">>", op1("-", I(8)), I(1)))
expect("shift_right_minus_one", "-1 >> 1", op2(">>", op1("-", I(1)), I(1)))
expect("shift_by_negative", "1 << -1", op2("<<", I(1), op1("-", I(1))))
expect("shift_right_by_the_width", "1 >> 32", op2(">>", I(1), I(32)))
expect("shift_promotes_the_left", "'a' << 1", op2("<<", lit("'a'", CHAR, 97), I(1)))

# a comparison is an int, made in the TYPE of the usual arithmetic conversions of its sides, which must hold both
expect("less", "1 < 2", op2("<", I(1), I(2)))
expect("less_equal", "2 <= 1", op2("<=", I(2), I(1)))
expect("greater", "3 > 2", op2(">", I(3), I(2)))
expect("greater_equal", "3 >= 4", op2(">=", I(3), I(4)))
expect("equal", "1 = 1", op2("=", I(1), I(1)))
expect("different", "1 != 1", op2("!=", I(1), I(1)))
expect("compare_unsigned", "1 < 2U", op2("<", I(1), U(2)))
expect("compare_negative_with_unsigned_is_none", "-1 < 0U", op2("<", op1("-", I(1)), U(0)))
expect("compare_wider", "1LL = 1", op2("=", LL(1), I(1)))

# && and || read the right side only where the left one does not decide; a negation is an int
expect("and_false", "1 && 0", op2("&&", I(1), I(0)))
expect("and_true", "2 && 3", op2("&&", I(2), I(3)))
expect("or_false", "0 || 0", op2("||", I(0), I(0)))
expect("or_true", "0 || 5", op2("||", I(0), I(5)))
expect("not_zero", "!0", op1("!", I(0)))
expect("not_seven", "!7", op1("!", I(7)))
expect("and_stops_at_a_false_left", "0 && (1 / 0)", op2("&&", I(0), group("1 / 0", op2("/", I(1), I(0)))))
expect("or_stops_at_a_true_left", "1 || (1 / 0)", op2("||", I(1), group("1 / 0", op2("/", I(1), I(0)))))
expect("and_reads_the_right_after_a_true_left", "1 && (1 / 0)", op2("&&", I(1), group("1 / 0", op2("/", I(1), I(0)))))
expect("and_with_a_name_is_none", "a && 0", op2("&&", word("a", INT), I(0)))
expect("and_false_left_over_a_name", "0 && a", op2("&&", I(0), word("a", INT)))

# a sign before a number: + - ~ in the promoted TYPE, an exact result that the TYPE holds
expect("minus", "-5", op1("-", I(5)))
expect("minus_zero", "-0", op1("-", I(0)))
expect("plus", "+5", op1("+", I(5)))
expect("minus_unsigned_is_not_defined", "-1U", op1("-", U(1)))
expect("minus_unsigned_zero", "-0U", op1("-", U(0)))
expect("minus_character_promoted", "- 'a'", op1("-", lit("'a'", CHAR, 97)))
expect("minus_of_a_name_is_none", "-a", op1("-", word("a", INT)))

# a conditional is the arm its condition chooses, which the TYPE of both arms must hold; the other arm is not read
expect("conditional_first", "1 ? 2 : 3", cond(I(1), I(2), I(3)))
expect("conditional_second", "0 ? 2 : 3", cond(I(0), I(2), I(3)))
expect("conditional_unsigned_arm", "1 ? 2 : 3U", cond(I(1), I(2), U(3)))
expect("conditional_changed_arm_is_none", "1 ? -1 : 1U", cond(I(1), op1("-", I(1)), U(1)))
expect("conditional_unread_arm", "1 ? 2 : (1 / 0)", cond(I(1), I(2), group("1 / 0", op2("/", I(1), I(0)))))
expect("conditional_unread_first_arm", "0 ? (1 / 0) : 3", cond(I(0), group("1 / 0", op2("/", I(1), I(0))), I(3)))
expect("conditional_read_arm", "1 ? (1 / 0) : 3", cond(I(1), group("1 / 0", op2("/", I(1), I(0))), I(3)))
expect("conditional_name_condition_is_none", "a ? 1 : 2", cond(word("a", INT), I(1), I(2)))
expect("conditional_undefined_condition", "(1 / 0) ? 1 : 2", cond(group("1 / 0", op2("/", I(1), I(0))), I(1), I(2)))

# a group that wraps one expression is that expression
expect("group_changes_the_grouping", "(1 + 2) * 3", op2("*", group("1 + 2", op2("+", I(1), I(2))), I(3)))
expect("group_of_a_literal", "(5)", group("5", I(5)))

# sizeof and alignof of a TYPE or of a value are size_t: of a scalar they are known, of an Array or a Structure not
raw("sizeof_char", "sizeof: char", "list code\n  sizeof:<size_t 1>\nlist frame sizeof\n  char<TYPE char>\n")
raw("sizeof_short", "sizeof: short", "list code\n  sizeof:<size_t 2>\nlist frame sizeof\n  short<TYPE short>\n")
raw("sizeof_int", "sizeof: int", "list code\n  sizeof:<size_t 4>\nlist frame sizeof\n  int<TYPE int>\n")
raw("sizeof_longlong", "sizeof: longlong", "list code\n  sizeof:<size_t 8>\nlist frame sizeof\n  longlong<TYPE longlong>\n")
raw("sizeof_double", "sizeof: double", "list code\n  sizeof:<size_t 8>\nlist frame sizeof\n  double<TYPE double>\n")
raw("sizeof_pointer", "sizeof: @int", "list code\n  sizeof:<size_t 8>\nlist frame sizeof\n  @int<TYPE @int>\n")
raw("sizeof_value", "sizeof: a", "list code\n  sizeof:<size_t 4>\nlist frame sizeof\n  a<int>\n")
raw("sizeof_array_is_none", "sizeof: arr", "list code\n  sizeof:<size_t>\nlist frame sizeof\n  arr<[4]int>\n")
raw("sizeof_structure_is_none", "sizeof: Rec", "list code\n  sizeof:<size_t>\nlist frame sizeof\n  Rec<TYPE Rec>\n")
raw("alignof_int", "sys\\alignof(int)", "list code\n  (\\ sys<?> alignof:<size_t 4>)<size_t 4>\nlist frame alignof\n  int<TYPE int>\n")
raw("alignof_char", "sys\\alignof(char)", "list code\n  (\\ sys<?> alignof:<size_t 1>)<size_t 1>\nlist frame alignof\n  char<TYPE char>\n")
raw("alignof_structure_is_none", "sys\\alignof(Rec)", "list code\n  (\\ sys<?> alignof:<size_t>)<size_t>\nlist frame alignof\n  Rec<TYPE Rec>\n")

# a cast of a static integer to an integer TYPE holds the value where the TYPE holds it; none where it does not, a floating TYPE, a pointer
raw("cast_in_range", "cast: (uchar) 200",
    "list code\n  cast:<uchar 200>\nlist frame cast\n  (uchar)<TYPE uchar>\n  200<int 200>\nlist group\n  uchar<TYPE uchar>\n")
raw("cast_out_of_range_is_none", "cast: (uchar) 300",
    "list code\n  cast:<uchar>\nlist frame cast\n  (uchar)<TYPE uchar>\n  300<int 300>\nlist group\n  uchar<TYPE uchar>\n")
raw("cast_negative_into_unsigned_is_none", "cast: (uint) -1",
    "list code\n  cast:<uint>\nlist frame cast\n  (uint)<TYPE uint>\n  (pre - 1<int 1>)<int -1>\nlist group\n  uint<TYPE uint>\n")
raw("cast_negative_into_signed", "cast: (short) -1",
    "list code\n  cast:<short -1>\nlist frame cast\n  (short)<TYPE short>\n  (pre - 1<int 1>)<int -1>\nlist group\n  short<TYPE short>\n")
raw("cast_to_floating_is_none", "cast: (double) 1",
    "list code\n  cast:<double>\nlist frame cast\n  (double)<TYPE double>\n  1<int 1>\nlist group\n  double<TYPE double>\n")
raw("cast_of_a_name_is_none", "cast: (uchar) a",
    "list code\n  cast:<uchar>\nlist frame cast\n  (uchar)<TYPE uchar>\n  a<int>\nlist group\n  uchar<TYPE uchar>\n")
raw("cast_of_an_undefined_is_undefined", "cast: (int) (1 / 0)",
    "list code\n  cast:<int !>\nlist frame cast\n  (int)<TYPE int>\n  (1 / 0)<int !>\nlist group\n  int<TYPE int>\nlist group\n  (/ 1<int 1> 0<int 0>)<int !>\n")


def source_with(extra, code):
    """a case whose group probe declares more words, which the builder makes records of where it can: [2 * 3]int: sq"""
    marker = "    return: int\n"
    assert base.DATA.endswith(marker)
    data = base.DATA[: -len(marker)] + "".join("    " + line + "\n" for line in extra) + marker
    lines = "".join("        " + line + "\n" for line in code.split("\n"))
    return base.REC + "probe:\n" + data + "    run:\n" + lines


def declared(name, extra, word, shown):
    """the builder reads the head of a declaration of the DATA: the word is of the TYPE it makes (shown), or of none where it keeps the tree"""
    CASES[name] = (source_with([extra], word), f"list code\n  {word}<{shown}>\n")


# S8: an Array TYPE whose extent is an expression of records alone is the TYPE of the integer it holds, as one whose extent is a literal is;
# the builder asks the one grouper and Static, which refuse nothing, so that an expression that is no static integer of a size_t (a name, a
# negative number, a division by zero, an overflow, a floating number) leaves the declaration as it was, a tree, and it is none (?)
declared("s8_literal_as_before", "[3]int: s3", "s3", "[3]int")
# declared("s8_product", "[2 * 3]int: sq", "sq", "[6]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# the kernel does not compute `sizeof(int)`: the width of a TYPE is known to the C compiler of the target (work_plan, the old road), so the extent stays the tree as written and is obtained when the
# declaration runs (html LMX_semantics 179 and 12.1.2, «Written extents are full VALUE expressions inside a TYPE requirement»)
declared("s8_sizeof", "[sizeof(int)]char: sc", "sc", "[sizeof(int)]char")
# declared("s8_priority_and_group", "[(1 + 2) * 3]int: sg", "sg", "[9]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_priority_without_group", "[1 + 2 * 3]int: sp", "sp", "[7]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_two_axes", "[2 * 2][3]int: sm", "sm", "[4][3]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_second_axis", "[2][1 + 2]int: sv", "sv", "[2][3]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_shift_and_or", "[1 << 3 | 1]char: sb", "sb", "[9]char")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_unsigned", "[2U * 3U]int: su", "su", "[6]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_longlong", "[2LL * 3LL]int: sl", "sl", "[6]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_comparison", "[2 < 3]int: sr", "sr", "[1]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_negation", "[!0]int: sn1", "sn1", "[1]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_nested_groups", "[((1 + 1)) * 2]int: sw", "sw", "[4]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_pointer_array", "[2 * 2]@int: sa2", "sa2", "[4]@int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# declared("s8_zero_extent", "[2 - 2]int: s0", "s0", "[0]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
declared("s8_name_keeps_the_tree", "[a + 1]int: sk1", "sk1", "[n0]int")
CASES["s8_floating_keeps_the_tree"] = (source_with(["[1.5 * 2]int: sk5"], "sk5"), f"refused E20 1 {base.RUN - 1}\n")
CASES["s8_two_expressions_in_an_axis_are_refused"] = (source_with(["[2 3]int: sk6"], "sk6"), f"refused E17 1 {base.RUN - 1}\n")
CASES["s8_a_slice_in_an_axis_is_refused"] = (source_with(["[2 : 3]int: sk6"], "sk6"), f"refused E21 1 {base.RUN - 1}\n")
declared("s8_call_keeps_the_tree", "[two\\go(1 2)]int: sk7", "sk7", "[n0]int")


# a constant that holds a number is the static integer of its record, in an expression too; one that holds an expression, a floating number or
# is no constant is not static. sys\priority("sign") is the priority of that sign in the table of signs
declared_all = lambda name, extra, code, expected: CASES.__setitem__(name, (source_with(extra, code), expected))
declared_all("const_word", ["const: int: K 6"], "K", "list code\n  K<int 6>\n")
declared_all("const_word_in_an_expression", ["const: int: K 6"], "K * 2", "list code\n  (* K<int 6> 2<int 2>)<int 12>\n")
declared_all("const_word_unsigned", ["const: uint: KU 7U"], "KU - 8", "list code\n  (- KU<uint 7> 8<int 8>)<uint !>\n")
declared_all("const_word_with_an_expression_is_none", ["const: int: K 6", "const: int: L K + 1"], "L", "list code\n  L<int>\n")
declared_all("const_word_floating_is_none", ["const: double: D 1.5"], "D", "list code\n  D<double>\n")
declared_all("word_that_is_no_constant_is_none", ["int: V 6"], "V", "list code\n  V<int>\n")
raw("priority_of_a_sum", 'sys\\priority("+")', 'list code\n  (\\ sys<?> priority:<int 100>)<int 100>\nlist frame priority\n  "+"<[]char>\n')
raw("priority_of_a_power", 'sys\\priority("**")', 'list code\n  (\\ sys<?> priority:<int 131>)<int 131>\nlist frame priority\n  "**"<[]char>\n')
raw("priority_of_a_product", 'sys\\priority("*")', 'list code\n  (\\ sys<?> priority:<int 110>)<int 110>\nlist frame priority\n  "*"<[]char>\n')
raw("priority_of_minus_is_the_subtraction", 'sys\\priority("-")', 'list code\n  (\\ sys<?> priority:<int 100>)<int 100>\nlist frame priority\n  "-"<[]char>\n')
raw("priority_of_a_shift", 'sys\\priority("<<")', 'list code\n  (\\ sys<?> priority:<int 90>)<int 90>\nlist frame priority\n  "<<"<[]char>\n')
raw("priority_of_the_assignment", 'sys\\priority(":=")', 'list code\n  (\\ sys<?> priority:<int 10>)<int 10>\nlist frame priority\n  ":="<[]char>\n')
raw("priority_of_a_suffix", 'sys\\priority("++")', 'list code\n  (\\ sys<?> priority:<int 150>)<int 150>\nlist frame priority\n  "++"<[]char>\n')
raw("priority_of_a_prefix_only_sign_is_none", 'sys\\priority("!")', 'list code\n  (\\ sys<?> priority:<int>)<int>\nlist frame priority\n  "!"<[]char>\n')
CASES["refuse_priority_of_no_sign"] = (source('sys\\priority("nosuch")'), base.refused_at("B10", 2, 0))


def undefined(name, extra, word):
    """an extent that is static and not defined is refused (E18) at the declaration, which is the field of the DATA that the word takes"""
    CASES[name] = (source_with([extra], word), f"refused E18 1 {base.RUN - 1}\n")


undefined("s8_division_by_zero_is_refused", "[1 / 0]int: sk3", "sk3")
# undefined("s8_shift_by_the_width_is_refused", "[1 << 40]int: sk4", "sk4")   (moved to tests/extents-reference.txt, as s8_shift_by_the_width_of_an_int_is_an_extent / s8_overflow_is_an_extent / the same name: read by the Reader and the Builder, tests/extents.lm2)
# undefined("s8_overflow_is_refused", "[2147483647 + 1]int: sk8", "sk8")   (moved to tests/extents-reference.txt, as s8_shift_by_the_width_of_an_int_is_an_extent / s8_overflow_is_an_extent / the same name: read by the Reader and the Builder, tests/extents.lm2)
undefined("s8_second_axis_is_refused", "[2][5 % 0]int: sk9", "sk9")
undefined("s8_group_of_an_undefined_is_refused", "[(1 / 0) + 1]int: sk10", "sk10")
# the book (12.1.2): "a noninteger or negative extent ... is invalid"; an extent that is static and below zero, or a floating number written alone, is E20 at
# the declaration, as E18's slot is; zero is an extent; a square that holds a word is an extent obtained when the declaration runs (no TYPE to the translator yet)
CASES["s8_negative_extent_is_refused"] = (source_with(["[1 - 2]int: sk13"], "sk13"), f"refused E20 1 {base.RUN - 1}\n")
CASES["s8_negative_literal_extent_is_refused"] = (source_with(["[-1]int: sk14"], "sk14"), f"refused E20 1 {base.RUN - 1}\n")
CASES["s8_negative_second_axis_is_refused"] = (source_with(["[2][0 - 3]int: sk15"], "sk15"), f"refused E20 1 {base.RUN - 1}\n")
CASES["s8_floating_extent_is_refused"] = (source_with(["[1.5]int: sk16"], "sk16"), f"refused E20 1 {base.RUN - 1}\n")
declared("s8_zero_extent_is_a_type", "[0]int: sk17", "sk17", "[0]int")
# declared("s8_zero_by_difference_is_a_type", "[3 - 3]int: sk18", "sk18", "[0]int")   (moved to tests/extents-reference.txt: read by the Reader and the Builder, tests/extents.lm2)
# a string that sys\\priority is asked for and that names no sign is a resolution error (B10), also in an extent: the slot is the declaration's, as E18's
CASES["s8_priority_of_no_sign_is_refused"] = (source_with(['[sys\\priority("nosuch")]int: sk11'], "sk11"), f"refused B10 1 {base.RUN - 1}\n")
# CASES["s8_priority_of_a_sign_is_an_extent"] = (source_with(['[sys\\priority("*") / 10]int: sk12'], "sk12"), "list code\n  sk12<[11]int>\n")   (moved to tests/extents-reference.txt, as s8_shift_by_the_width_of_an_int_is_an_extent / s8_overflow_is_an_extent / the same name: read by the Reader and the Builder, tests/extents.lm2)


def main(argv):
    parts = []
    for name, (text, expected) in CASES.items():
        data = text.encode("utf-8")
        tree = expected.encode("utf-8")
        parts.append(f"== {name} {len(data)} {len(tree)}\n".encode("ascii") + data + tree)
    pathlib.Path(argv[0]).write_bytes(b"".join(parts))
    print(len(CASES), "cases")


if __name__ == "__main__":
    main(sys.argv[1:])
