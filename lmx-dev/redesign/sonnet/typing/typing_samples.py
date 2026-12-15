# RETIRED 15 Dec 2026: the references are maintained directly; expected texts come from a native run; do not regenerate.
# The cases below stay as the record of how the first references were written: the references of kernel-3 have been edited since the kernel-3
# migration and no longer equal what this script writes, so running it would put old expectations over the checked ones.
r"""The expected results of tests/typing.lm2 (stage 3, phase P4d): the TYPE of every node of the expressions of a method.

usage: python -I -B typing_samples.py OUT_FILE

A case is the code of the method run of a group `probe`, whose DATA holds the words the code may use (DATA) and which follows a Structure
Rec the TYPEs may name; the parser reads it, Binding binds the words, Expression groups the fields of every list read in the CODE of the
method and Typing gives each node its TYPE. The expectation is the one of expression_samples.py (a line `list` and its kind for each list,
then a line for each expression of it, an operation as (sign left right), (pre sign argument), (post sign argument) or (? c a b)), with
the TYPE of each node written after its text, between < and >: the TYPE as a head writes it (a @ for each pointer, [n] for each axis of an
Array, then the name of the system TYPE), the Structure of the program a value is, or points to, written with its @, TYPE and a space
first where the node is a TYPE written as an operand, ? where nothing is known of it. Every expectation is written by hand from the rules
of design/stage-3-translator/P4-EXPRESSIONS.md 7.1 (the usual arithmetic conversions of C99 6.3.1.8, on the widths of the targets llp64
and lp64: no case mixes types whose result the target tells apart), never taken from a run. OUT_FILE is tests/typing-reference.txt:
for each case a line `== name source-bytes expected-bytes`, then the source and the expectation.
"""
import sys
sys.exit("RETIRED 15 Dec 2026: the references are maintained directly; expected texts come from a native run; do not regenerate.")

import pathlib
import sys

# the Structure the TYPEs may name, and the fields of the DATA of the group probe; the method run is the one after them
REC = "Rec:\n    int: m 1\n    long: wide 2L\n"
DATA = """    int: a 1
    int: b 2
    uint: u 3U
    ulong: ul 5UL
    size_t: n 6U
    char: ch 'a'
    uchar: k 7
    ushort: h 8
    double: r 1.5
    float: g
    @int: p
    @@int: pp
    @char: str
    uint32_t: x32 5U
    @uint: pu
    [4]int: arr
    @Rec: q
    inner:
        int: m 1
    two:
        int: s
        int: t
        return: int
        go:
            return: 0
    pure:
        return: double
        h:
            return: 0
    util:
        int: s
        g:
            return: 0
    return: int
"""


# the number of the field of probe that is the method run, which follows the fields of its DATA, and probe follows the Structure Rec
RUN = sum(1 for line in DATA.split("\n") if line.startswith("    ") and not line.startswith("     "))


def refused_at(rule: str, *fields: int) -> str:
    return f"refused {rule} 1 {RUN} " + " ".join(str(f) for f in fields) + "\n"


def source(code: str) -> str:
    lines = "".join("        " + line + "\n" for line in code.split("\n"))
    return REC + "probe:\n" + DATA + "    run:\n" + lines


def case(code: str, expected: str):
    return (source(code), expected)


def one(code: str, typed: str):
    """a case of one expression in the code, written typed"""
    return case(code, "list code\n  " + typed + "\n")


CASES = {}

# a literal is of the TYPE its record has in the builder (Literal, P1): by its suffix and, without one, by what holds its value (int, then
# uint for hex and octal); a string is the Array []char of its characters, whose extent is not part of its TYPE. The printer writes the
# floating suffix in lower case and the U of an unsigned one, as toLmx does
LITERALS = {
    "lit_int": one("1", "1<int>"),
    "lit_uint": one("1U", "1U<uint>"),
    "lit_long": one("2L", "2L<long>"),
    "lit_ulong": one("3UL", "3UL<ulong>"),
    "lit_longlong": one("4LL", "4LL<longlong>"),
    "lit_ulonglong": one("5ULL", "5ULL<ulonglong>"),
    "lit_double": one("1.5", "1.5<double>"),
    "lit_float": one("1.5F", "1.5f<float>"),
    "lit_ldouble": one("1.5L", "1.5L<ldouble>"),
    "lit_char": one("'a'", "'a'<char>"),
    "lit_hex": one("0x10", "0x10<int>"),
    "lit_hex_unsigned": one("0x80000000", "0x80000000U<uint>"),
    "lit_octal": one("010", "010<int>"),
    "lit_string": one('"abc"', '"abc"<[]char>'),
}
CASES.update(LITERALS)

# a word is of the TYPE it was declared with, with a pointer for each @ it starts with; a Structure is told by its name and the pointers
WORDS = {
    "word_int": one("a", "a<int>"),
    "word_uint": one("u", "u<uint>"),
    "word_ulong": one("ul", "ul<ulong>"),
    "word_size": one("n", "n<size_t>"),
    "word_char": one("ch", "ch<char>"),
    "word_uchar": one("k", "k<uchar>"),
    "word_ushort": one("h", "h<ushort>"),
    "word_double": one("r", "r<double>"),
    "word_float_without_value": one("g", "g<float>"),
    "word_pointer": one("p", "p<@int>"),
    "word_pointer_pointer": one("pp", "pp<@@int>"),
    "word_pointer_to_char": one("str", "str<@char>"),
    "word_array": one("arr", "arr<[4]int>"),
    "word_pointer_to_structure": one("q", "q<@Rec>"),
    "word_address": one("@a", "@a<@int>"),
    "word_address_of_pointer": one("@p", "@p<@@int>"),
}
CASES.update(WORDS)

# an operation of C takes the usual arithmetic conversions (6.3.1.8): floating before integer, the wider one, the unsigned one where both
# are as wide; what is narrower than an int is promoted to one first
ARITHMETIC = {
    "add_int": one("a + b", "(+ a<int> b<int>)<int>"),
    "add_unsigned": one("a + u", "(+ a<int> u<uint>)<uint>"),
    "add_double": one("a + r", "(+ a<int> r<double>)<double>"),
    "add_float": one("a + g", "(+ a<int> g<float>)<float>"),
    "add_floats_wider": one("g + r", "(+ g<float> r<double>)<double>"),
    "add_floats_same": one("g + g", "(+ g<float> g<float>)<float>"),
    "add_floating_literal": one("g + 1.5", "(+ g<float> 1.5<double>)<double>"),
    "add_chars_promoted": one("ch + ch", "(+ ch<char> ch<char>)<int>"),
    "add_narrow_unsigned_promoted": one("k + h", "(+ k<uchar> h<ushort>)<int>"),
    "add_wider_size": one("a + n", "(+ a<int> n<size_t>)<size_t>"),
    "add_unsigned_wider_size": one("u + n", "(+ u<uint> n<size_t>)<size_t>"),
    "add_signed_unsigned_long": one("a + ul", "(+ a<int> ul<ulong>)<ulong>"),
    "add_unsigned_unsigned_long": one("u + ul", "(+ u<uint> ul<ulong>)<ulong>"),
    "add_literals": one("1 + 2U", "(+ 1<int> 2U<uint>)<uint>"),
    "multiply_double": one("r * a", "(* r<double> a<int>)<double>"),
    "divide_unsigned": one("a / u", "(/ a<int> u<uint>)<uint>"),
    "remainder_int": one("a % b", "(% a<int> b<int>)<int>"),
    "priority_inner_type": one("a + b * u", "(+ a<int> (* b<int> u<uint>)<uint>)<uint>"),
    "bit_or": one("a | u", "(| a<int> u<uint>)<uint>"),
    "bit_and_promoted": one("k & h", "(& k<uchar> h<ushort>)<int>"),
    "bit_xor": one("a ^ b", "(^ a<int> b<int>)<int>"),
    "shift_is_its_left": one("a << u", "(<< a<int> u<uint>)<int>"),
    "shift_unsigned_left": one("u << a", "(<< u<uint> a<int>)<uint>"),
    "shift_narrow_left_promoted": one("k >> 1", "(>> k<uchar> 1<int>)<int>"),
    "minus_int": one("-a", "(pre - a<int>)<int>"),
    "minus_narrow_promoted": one("-k", "(pre - k<uchar>)<int>"),
    "minus_unsigned": one("-u", "(pre - u<uint>)<uint>"),
    "plus_double": one("+r", "(pre + r<double>)<double>"),
    "complement_narrow_promoted": one("~h", "(pre ~ h<ushort>)<int>"),
}
CASES.update(ARITHMETIC)

# a comparison and a logical operation are an int, whatever they take
LOGICAL = {
    "compare_less": one("a < b", "(< a<int> b<int>)<int>"),
    "compare_equal": one("a = b", "(= a<int> b<int>)<int>"),
    "compare_different": one("a != u", "(!= a<int> u<uint>)<int>"),
    "compare_double": one("r >= a", "(>= r<double> a<int>)<int>"),
    "compare_pointer": one("p = 0", "(= p<@int> 0<int>)<int>"),
    "logical_and": one("a && b", "(&& a<int> b<int>)<int>"),
    "logical_or_double": one("a || r", "(|| a<int> r<double>)<int>"),
    "logical_not": one("!r", "(pre ! r<double>)<int>"),
}
CASES.update(LOGICAL)

# a pointer is moved by a number, two pointers are told apart by a ptrdiff_t; a dereference is what the pointer points to, an address
# a pointer to what it takes
POINTERS = {
    "pointer_plus": one("p + 1", "(+ p<@int> 1<int>)<@int>"),
    "pointer_plus_size": one("p + n", "(+ p<@int> n<size_t>)<@int>"),
    "number_plus_pointer": one("1 + p", "(+ 1<int> p<@int>)<@int>"),
    "pointer_minus": one("p - 1", "(- p<@int> 1<int>)<@int>"),
    "pointer_difference": one("p - p", "(- p<@int> p<@int>)<ptrdiff_t>"),
    "number_minus_pointer_is_none": one("a - p", "(- a<int> p<@int>)<?>"),
    "dereference": one("\\p", "(pre \\ p<@int>)<int>"),
    "dereference_twice_apart": one("\\pp", "(pre \\ pp<@@int>)<@int>"),
    "dereference_char": one("\\str", "(pre \\ str<@char>)<char>"),
    "dereference_of_a_number_is_none": one("\\a", "(pre \\ a<int>)<?>"),
}
CASES.update(POINTERS)

# a step of a path is of the TYPE of its last member, with the pointers its first word starts with taken of the whole path
PATHS = {
    "path_member": one("q\\m", "(\\ q<@Rec> m<int>)<int>"),
    "path_member_long": one("q\\wide", "(\\ q<@Rec> wide<long>)<long>"),
    "path_address": one("@q\\m", "(\\ @q<@@Rec> m<int>)<@int>"),
    "path_through_a_group": one("inner\\m", "(\\ inner<?> m<int>)<int>"),
}
CASES.update(PATHS)

# an index is the element of an Array of one axis or of what a pointer points to; the word glued to its square is typed by the word
INDEXES = {
    "index_pointer": case("p[1]", "list code\n  p[]<int>\nlist square\n  1<int>\n"),
    "index_array": case("arr[a]", "list code\n  arr[]<int>\nlist square\n  a<int>\n"),
    "index_pointer_pointer": case("pp[0]", "list code\n  pp[]<@int>\nlist square\n  0<int>\n"),
    "index_char": case("str[b]", "list code\n  str[]<char>\nlist square\n  b<int>\n"),
}
CASES.update(INDEXES)

# an assignment is of the TYPE of its left side, an increment of what it increments, a conditional of the TYPE of its arms
ASSIGNMENTS = {
    "assign_int": one("a := b", "(:= a<int> b<int>)<int>"),
    "assign_sum": one("a := b + u", "(:= a<int> (+ b<int> u<uint>)<uint>)<int>"),
    "assign_add_double": one("r += a", "(+= r<double> a<int>)<double>"),
    "assign_pointer": one("p := 0", "(:= p<@int> 0<int>)<@int>"),
    "increment_before": one("++ a", "(pre ++ a<int>)<int>"),
    "increment_after": one("a ++", "(post ++ a<int>)<int>"),
    "conditional_same": one("a ? b : 1", "(? a<int> b<int> 1<int>)<int>"),
    "conditional_converted": one("a ? b : r", "(? a<int> b<int> r<double>)<double>"),
    "conditional_pointers": one("a ? p : p", "(? a<int> p<@int> p<@int>)<@int>"),
    "conditional_pointer_or_number_is_none": one("a ? p : 0", "(? a<int> p<@int> 0<int>)<?>"),
}
CASES.update(ASSIGNMENTS)

# a group that wraps one expression is that expression; a cast is the TYPE it takes, sizeof and length a size_t, a TYPE is told as written
FORMS = {
    "group_wrapped": case("(a + u)", "list code\n  (a + u)<uint>\nlist group\n  (+ a<int> u<uint>)<uint>\n"),
    "group_as_argument": case("(a + b) * u", "list code\n  (* (a + b)<int> u<uint>)<uint>\nlist group\n  (+ a<int> b<int>)<int>\n"),
    "cast_system": case("cast: (uchar) a", "list code\n  cast:<uchar>\nlist frame cast\n  (uchar)<TYPE uchar>\n  a<int>\nlist group\n  uchar<TYPE uchar>\n"),
    "cast_pointer": case("cast: (@char) p", "list code\n  cast:<@char>\nlist frame cast\n  (@char)<TYPE @char>\n  p<@int>\nlist group\n  @char<TYPE @char>\n"),
    "cast_structure": case("cast: (@Rec) str", "list code\n  cast:<@Rec>\nlist frame cast\n  (@Rec)<TYPE @Rec>\n  str<@char>\nlist group\n  @Rec<TYPE @Rec>\n"),
    "cast_of_a_sign": case("cast: (uint) -a", "list code\n  cast:<uint>\nlist frame cast\n  (uint)<TYPE uint>\n  (pre - a<int>)<int>\nlist group\n  uint<TYPE uint>\n"),
    "cast_literal": case("cast: (double) 1", "list code\n  cast:<double>\nlist frame cast\n  (double)<TYPE double>\n  1<int>\nlist group\n  double<TYPE double>\n"),
    "sizeof_type": case("sizeof: int", "list code\n  sizeof:<size_t>\nlist frame sizeof\n  int<TYPE int>\n"),
    "sizeof_value": case("sizeof: a", "list code\n  sizeof:<size_t>\nlist frame sizeof\n  a<int>\n"),
    "length_array": case("length(arr)", "list code\n  length:<size_t>\nlist frame length\n  arr<[4]int>\n"),
}
CASES.update(FORMS)

# a call is of what its method describes after return, none where it describes none; a declaration is of the TYPE it declares
CALLS = {
    "call_returns_int": case("two\\go(a b)", "list code\n  (\\ two<?> go:<int>)<int>\nlist frame go\n  a<int> => s\n  b<int> => t\n"),
    "call_returns_double": case("pure\\h()", "list code\n  (\\ pure<?> h:<double>)<double>\nlist frame h\n"),
    "call_returns_nothing_told": case("util\\g(a)", "list code\n  (\\ util<?> g:<?>)<?>\nlist frame g\n  a<int> => s\n"),
    "declaration_with_expression": case("int: z a + b", "list code\n  int:<int>\nlist frame int\n  z<?>\n  (+ a<int> b<int>)<int>\n"),
}
CASES.update(CALLS)

# a TYPE where a value is required is refused (E15): the actuals of a method, the initializer of a declaration, what a cast takes after its
# TYPE, a length, a return of the CODE, an index; where none is required it is the TYPE it is (sizeof, the first of a cast). The path is
# that of the field of the TYPE. `x := int` is no case of it: an assignment takes no TYPE for an argument, which is E7
TYPES = {
    "refuse_type_as_actual": case("two\\go(int b)", refused_at("E15", 2, 0)),
    "refuse_type_as_second_actual": case("two\\go(a int)", refused_at("E15", 2, 1)),
    "refuse_type_as_initializer": case("int: z int", refused_at("E15", 0, 1)),
    "refuse_type_as_cast_value": case("cast: (int) int", refused_at("E15", 0, 1)),
    "refuse_type_as_length": case("length(int)", refused_at("E15", 0, 0)),
    "refuse_type_as_return": case("return: int", refused_at("E15", 0, 0)),
    "refuse_type_as_index": case("p[int]", refused_at("E15", 0, 0)),
    "refuse_pointer_type_as_actual": case("two\\go(@char b)", refused_at("E15", 2, 0)),
}
CASES.update(TYPES)

# a Structure of the program is a TYPE only where a TYPE is read (the head of a declaration, the first of a cast, the one of a sizeof); where
# a value is, its name, and the @ before it, are a value of a TYPE not known, which no place refuses
STRUCTURES = {
    "structure_address_is_a_value_as_actual": case("two\\go(@Rec b)",
        "list code\n  (\\ two<?> go:<int>)<int>\nlist frame go\n  @Rec<?> => s\n  b<int> => t\n"),
}
CASES.update(STRUCTURES)

# the first argument of sys\alignof and of sys\c\zero is a TYPE, a Structure of the program too, as that of cast and sizeof is; the first is a
# size_t, the second a value of the TYPE it takes
SYSTEM = {
    "alignof_system_type": case("sys\\alignof(int)", "list code\n  (\\ sys<?> alignof:<size_t>)<size_t>\nlist frame alignof\n  int<TYPE int>\n"),
    "alignof_structure": case("sys\\alignof(Rec)", "list code\n  (\\ sys<?> alignof:<size_t>)<size_t>\nlist frame alignof\n  Rec<TYPE Rec>\n"),
    "zero_structure": case("sys\\c\\zero(Rec)", "list code\n  (\\ (\\ sys<?> c<?>)<?> zero:<Rec>)<Rec>\nlist frame zero\n  Rec<TYPE Rec>\n"),
}
CASES.update(SYSTEM)

# a place takes a value of the TYPE it has, or one the table of conversions names for it (7.2): the declaration of a variable, an assignment,
# an actual, a return. A number goes into a number where the table has the pair and does not forbid it (uint into int, double into int, int
# into size_t, and not int into uchar, for which it has none), a pointer into a pointer that points to the same TYPE or to nothing, a number
# into a pointer as an address, and a pointer into no number. A literal is judged by what the TYPE of the place admits of its value, as the
# builder judges a declaration (S4: no negative address; S5: no inexact value into an integer, nothing past the range); a declaration the
# builder made a record is not read again. The path is that of the start of the value
ADMISSION = {
    "take_declared_unsigned_into_int": case("int: z u", "list code\n  int:<int>\nlist frame int\n  z<?>\n  u<uint>\n"),
    "take_declared_double_into_int": case("int: z r", "list code\n  int:<int>\nlist frame int\n  z<?>\n  r<double>\n"),
    "take_declared_pointer_into_bare": case("@: z p", "list code\n  @:<@>\nlist frame @\n  z<?>\n  p<@int>\n"),
    "take_declared_number_into_pointer": case("@int: z a", "list code\n  @int:<@int>\nlist frame @int\n  z<?>\n  a<int>\n"),
    "refuse_declared_int_into_uchar": case("uchar: z a", refused_at("E16", 0, 1)),
    "refuse_declared_pointer_into_int": case("int: z p", refused_at("E16", 0, 1)),
    "refuse_declared_other_pointer": case("@char: z p", refused_at("E16", 0, 1)),
    "refuse_declared_range": case("uint8_t: z 300", refused_at("E16", 0, 1)),
    "refuse_declared_inexact": case("int: z 5.5", refused_at("E16", 0, 1)),
    "refuse_declared_negative_address": case("@int: z -1", refused_at("E16", 0, 1)),
    "take_assigned_unsigned": case("a := u", "list code\n  (:= a<int> u<uint>)<int>\n"),
    "take_assigned_double": case("a := r", "list code\n  (:= a<int> r<double>)<int>\n"),
    "take_assigned_address": case("p := a", "list code\n  (:= p<@int> a<int>)<@int>\n"),
    "take_assigned_zero_address": case("p := 0", "list code\n  (:= p<@int> 0<int>)<@int>\n"),
    "take_assigned_in_range": case("h := 70", "list code\n  (:= h<ushort> 70<int>)<ushort>\n"),
    "take_assigned_string": case('str := "abc"', 'list code\n  (:= str<@char> "abc"<[]char>)<@char>\n'),
    "refuse_assigned_int_into_uchar": case("k := a", refused_at("E16", 2)),
    "refuse_assigned_pointer_into_int": case("a := p", refused_at("E16", 2)),
    "refuse_assigned_other_pointer": case("p := str", refused_at("E16", 2)),
    "refuse_assigned_negative_address": case("p := -1", refused_at("E16", 2)),
    "refuse_assigned_inexact": case("a := 5.5", refused_at("E16", 2)),
    "refuse_assigned_range": case("h := 70000", refused_at("E16", 2)),
    "refuse_assigned_string_into_int": case('a := "abc"', refused_at("E16", 2)),
    "take_actual_double": case("two\\go(r b)", "list code\n  (\\ two<?> go:<int>)<int>\nlist frame go\n  r<double> => s\n  b<int> => t\n"),
    "refuse_actual_pointer": case("two\\go(p b)", refused_at("E16", 2, 0)),
    "refuse_actual_inexact": case("two\\go(a 5.5)", refused_at("E16", 2, 1)),
    "refuse_returned_pointer": case("return: p", refused_at("E16", 0, 0)),
    # a string is the pointer to its first character: a place that points to nothing takes it, one that points to char does, one that points to
    # any other TYPE does not, and no number does
    "take_declared_string_into_bare_pointer": case('@: z "abc"', 'list code\n  @:<@>\nlist frame @\n  z<?>\n  "abc"<[]char>\n'),
    "refuse_declared_string_into_other_pointer": case('@byte: z "abc"', refused_at("E16", 0, 1)),
    "refuse_actual_string_into_int": case('two\\go("abc" b)', refused_at("E16", 2, 0)),
}
CASES.update(ADMISSION)

# one TYPE is another over the fields of their descriptions, not the spelling that names them (the book, admission): uint and uint32_t are
# one, of one kind and one width, and no row is asked for; uint and size_t are two, of two widths, and the table has no row for the pair; a
# character is no integer of its width, and char and uchar are two
SAME = {
    "take_same_fields_assigned": case("x32 := u", "list code\n  (:= x32<uint32_t> u<uint>)<uint32_t>\n"),
    "take_same_fields_declared": case("uint32_t: z u", "list code\n  uint32_t:<uint32_t>\nlist frame uint32_t\n  z<?>\n  u<uint>\n"),
    "take_same_fields_pointer": case("@uint32_t: z pu", "list code\n  @uint32_t:<@uint32_t>\nlist frame @uint32_t\n  z<?>\n  pu<@uint>\n"),
    "take_table_pair_of_another_width": case("n := x32", "list code\n  (:= n<size_t> x32<uint32_t>)<size_t>\n"),
    "refuse_other_width_assigned": case("n := u", refused_at("E16", 2)),
    "refuse_other_width_declared": case("size_t: z u", refused_at("E16", 0, 1)),
    "refuse_other_width_pointer": case("@size_t: z pu", refused_at("E16", 0, 1)),
    "refuse_character_is_no_integer": case("ch := k", refused_at("E16", 2)),
}
CASES.update(SAME)

# int and long hold on each host whatever its data model: where long is as wide as int (llp64) they are one TYPE by their fields, and where it
# is wider (lp64) the table has the rows that admit them both ways (the widening and the narrowing the run checks); a uint is no long on either
INTLONG = {
    "take_int_into_long_declared": case("long: z a", "list code\n  long:<long>\nlist frame long\n  z<?>\n  a<int>\n"),
    "take_long_into_int_declared": case("int: z q\\wide", "list code\n  int:<int>\nlist frame int\n  z<?>\n  (\\ q<@Rec> wide<long>)<long>\n"),
    "take_long_into_int_assigned": case("a := q\\wide", "list code\n  (:= a<int> (\\ q<@Rec> wide<long>)<long>)<int>\n"),
    "take_int_into_long_assigned": case("q\\wide := a", "list code\n  (:= (\\ q<@Rec> wide<long>)<long> a<int>)<long>\n"),
    "refuse_uint_into_long": case("long: z u", refused_at("E16", 0, 1)),
}
CASES.update(INTLONG)

# the head of a declaration that writes an extent that is static and not defined is refused (E18), at the Frame: a division by zero, a shift
# by the width or more, a result that no int holds. The builder keeps such a declaration as a tree, so that it is the typing that refuses it
EXTENTS = {
    "refuse_extent_division_by_zero": case("[1 / 0]int: z", refused_at("E18", 0)),
    "refuse_extent_shift_by_the_width": case("[1 << 99]int: z", refused_at("E18", 0)),
    "refuse_extent_overflow": case("[2147483647 + 1]int: z", refused_at("E18", 0)),
    "refuse_extent_second_axis": case("[2][1 % 0]int: z", refused_at("E18", 0)),
}
CASES.update(EXTENTS)

# the contract of an assignment := (E8; the book, 14.2): the left side is a place, or a group of places that a group of as many values
# answers by position; the path is that of the start of the left side that is no place, or of the sign where the groups do not match. A group
# value into one place is no E8: it is an lmx, and the TYPE of the place judges it
ASSIGNMENT = {
    "refuse_assign_to_an_operation": case("1 + 2 := 3", refused_at("E8", 0)),
    "refuse_assign_to_a_literal": case("1 := a", refused_at("E8", 0)),
    "refuse_assign_to_a_call": case("two\\go(a b) := 1", refused_at("E8", 0)),
    "refuse_assign_to_an_address": case("@a := p", refused_at("E8", 0)),
    "refuse_assign_to_a_group_of_a_sum": case("(a + b) := 1", refused_at("E8", 0)),
    "refuse_group_of_two_answered_by_three": case("(a b) := (1 2 3)", refused_at("E8", 1)),
    "refuse_group_answered_by_a_number": case("(a b) := 1", refused_at("E8", 1)),
    "refuse_group_member_that_is_no_place": case("(a 1) := (b a)", refused_at("E8", 0, 1)),
    "take_group_of_places": case("(a b) := (b a)",
        "list code\n  (:= (a b)<?> (b a)<?>)<?>\nlist group\n  a<int>\n  b<int>\nlist group\n  b<int>\n  a<int>\n"),
    "take_group_of_places_by_pairs": case("(a r) := (r a)",
        "list code\n  (:= (a r)<?> (r a)<?>)<?>\nlist group\n  a<int>\n  r<double>\nlist group\n  r<double>\n  a<int>\n"),
    "refuse_group_pair_admission": case("(a k) := (r p)", refused_at("E16", 2, 1)),
    "take_group_value_into_one_place": case("a := (1 2)",
        "list code\n  (:= a<int> (1 2)<?>)<int>\nlist group\n  1<int>\n  2<int>\n"),
    "take_door_word_as_a_place": case("c.errno := 0", "list code\n  (:= c.errno<?> 0<int>)<?>\n"),
    "take_dereference_as_a_place": case("\\p := 3", "list code\n  (:= (pre \\ p<@int>)<int> 3<int>)<int>\n"),
    "take_member_as_a_place": case("q\\m := 3", "list code\n  (:= (\\ q<@Rec> m<int>)<int> 3<int>)<int>\n"),
    "take_element_as_a_place": case("arr[1] := 3", "list code\n  (:= arr[]<int> 3<int>)<int>\nlist square\n  1<int>\n"),
}
CASES.update(ASSIGNMENT)


# a call through a variable that points to a named signature takes the inputs from the signature, as the call of a method does, and is of the TYPE
# the signature describes after return; the call must satisfy the signature, and an actual that the input does not take is B7 (the table of
# refusals gives the call through a signature that rule), not E16. A TYPE for a value is E15 here as anywhere, and the matching of the actuals with
# the inputs (E10 to E13) is that of every call. The words are the Structure Adder, whose fields are the inputs a and b, the signatures Add (the
# address of Adder) and Ptr (a group), and the Structure API that holds a pointer to each; the fields before the method run are those of the
# Structure and a signature, 11 more than in the other cases (Add :: @probe\Adder is five fields: Add, ::, @probe, \, Adder; Ptr :: (...) is three)
SIGNATURE_DATA = """    Adder:
        int: a
        int: b
        return: int
    Add :: @probe\\Adder
    Ptr :: (@int: target; int: amount; return: int)
    API:
        @Add: add
        @Ptr: ptr
    @API: api
"""
SIGNATURE_FIELDS = 1 + 5 + 3 + 1 + 1


def signature_case(code: str, expected: str):
    data = source("x")
    marker = "    return: int\n    run:\n"
    assert data.count(marker) == 1
    text = data.replace(marker, SIGNATURE_DATA + marker)
    first = text.index("    run:\n") + len("    run:\n")
    lines = "".join("        " + line + "\n" for line in code.split("\n"))
    return (text[:first] + lines, expected)


def signature_refused_at(rule: str, *fields: int) -> str:
    return f"refused {rule} 1 {RUN + SIGNATURE_FIELDS} " + " ".join(str(f) for f in fields) + "\n"


SIGNATURES = {
    "signature_call_returns_int": signature_case("api\\add(a b)",
        "list code\n  (\\ api<@API> add:<int>)<int>\nlist frame add\n  a<int> => a\n  b<int> => b\n"),
    "signature_call_of_a_group": signature_case("api\\ptr(p b)",
        "list code\n  (\\ api<@API> ptr:<int>)<int>\nlist frame ptr\n  p<@int> => target\n  b<int> => amount\n"),
    "signature_call_in_an_expression": signature_case("a := api\\add(a b) + 1",
        "list code\n  (:= a<int> (+ (\\ api<@API> add:<int>)<int> 1<int>)<int>)<int>\nlist frame add\n  a<int> => a\n  b<int> => b\n"),
    "signature_call_takes_a_number_by_the_table": signature_case("api\\add(r b)",
        "list code\n  (\\ api<@API> add:<int>)<int>\nlist frame add\n  r<double> => a\n  b<int> => b\n"),
    "refuse_signature_actual_pointer": signature_case("api\\add(p b)", signature_refused_at("B7", 2, 0)),
    "refuse_signature_second_actual_inexact": signature_case("api\\add(a 5.5)", signature_refused_at("B7", 2, 1)),
    "refuse_signature_actual_other_pointer": signature_case("api\\ptr(str b)", signature_refused_at("B7", 2, 0)),
    "refuse_signature_string_into_number": signature_case('api\\add("abc" b)', signature_refused_at("B7", 2, 0)),
    "refuse_signature_type_as_actual": signature_case("api\\add(int b)", signature_refused_at("E15", 2, 0)),
    "refuse_signature_beyond_the_inputs": signature_case("api\\add(a b a)", signature_refused_at("E12", 2, 2)),
    "refuse_method_actual_stays_e16": signature_case("two\\go(p b)", signature_refused_at("E16", 2, 0)),
}
CASES.update(SIGNATURES)

# the expression of the square of a head is the extent of an axis (P3e): a value of a number TYPE, or of any TYPE where it is not known, since
# a floating number may hold an integer and only the run knows; a TYPE for a value is E15, a value that is no number (a pointer, a string, a
# Structure of the program) is E21. The refusal is told at the Frame of the head
EXTENTS = {
    "extent_of_an_int": case("[a + 1]int: z", "list code\n  [a + 1]int:<[n0]int>\nlist head\n  (+ a<int> 1<int>)<int>\nlist frame [a + 1]int\n  z<?>\n"),
    "extent_of_a_mixed_word": case("[a * 1.5]int: z", "list code\n  [a * 1.5]int:<[n0]int>\nlist head\n  (* a<int> 1.5<double>)<double>\nlist frame [a * 1.5]int\n  z<?>\n"),
    "extent_of_a_double_is_the_run's": case("[r]int: z", "list code\n  [r]int:<[n0]int>\nlist head\n  r<double>\nlist frame [r]int\n  z<?>\n"),
    "extent_of_a_size": case("[n]int: z", "list code\n  [n]int:<[n0]int>\nlist head\n  n<size_t>\nlist frame [n]int\n  z<?>\n"),
    "refuse_extent_a_pointer": case("[p]int: z", refused_at("E21", 0)),
    "refuse_extent_a_string": case('["abc"]int: z', refused_at("E21", 0)),
    "refuse_extent_a_structure": case("[q]int: z", refused_at("E21", 0)),
    "refuse_extent_a_type": case("[int]int: z", refused_at("E15", 0)),
}
CASES.update(EXTENTS)

# the counted groups of F1: a literal counted form and its repeated form are ONE TYPE (the norm,
# "[](3)int equals [][][]int"); a declaration whose TYPE the builder knows is placed - the record
# keeps the TYPE and the declared name, not the written head, so both lines of a pair print the
# TYPE's spelling and nothing else
COUNTED = {
    "counted_rank_equals_repeated": case("[](2)int: a\n[][]int: a2", "list code\n  [][]int: a<[][]int>\n  [][]int: a2<[][]int>\n"),
    "counted_depth_equals_repeated": case("@(2)int: b\n@@int: b2", "list code\n  @@int: b<@@int>\n  @@int: b2<@@int>\n"),
    "counted_rank_depth_baseless_equals_repeated": case("[](2)@(3): c\n[][]@@@: c2", "list code\n  [][]@@@: c<[][]@@@>\n  [][]@@@: c2<[][]@@@>\n"),
    "counted_square_depth_equals_repeated": case("[2]@(3)int: d\n[2]@@@int: d2", "list code\n  [2]@@@int: d<[2]@@@int>\n  [2]@@@int: d2<[2]@@@int>\n"),
}
CASES.update(COUNTED)

# the marker cases of F2: a counted form with a word stays a Frame declaration (S3a builds no
# Structure yet): the declaration line prints the head as written and the template name, the
# place stays ?; a square prints its list section (the expression list where it has one), a
# group prints nothing, and a head with no square has no list section at all
MARKERS = {
    "counted_rank_marker": case("[](n)int: v", "list code\n  [](n)int:<[](n0)int>\nlist head\nlist frame [](n)int\n  v<?>\n"),
    "counted_depth_marker": case("@(n)int: v", "list code\n  @(n)int:<@(n0)int>\nlist frame @(n)int\n  v<?>\n"),
    "counted_rank_depth_marker": case("[](n)@(m)int: v", "list code\n  [](n)@(m)int:<[](n0)@(n1)int>\nlist head\nlist frame [](n)@(m)int\n  v<?>\n"),
    "counted_square_depth_marker": case("[n]@(a)int: v", "list code\n  [n]@(a)int:<[n0]@(n1)int>\nlist head\n  n<size_t>\nlist frame [n]@(a)int\n  v<?>\n"),
    "counted_depth_rank_marker": case("@(a)[](b)int: v", "list code\n  @(a)[](b)int:<@(n0)[](n1)int>\nlist head\nlist frame @(a)[](b)int\n  v<?>\n"),
    "counted_sizes_marker": case("[](arr)int: v", "list code\n  [](arr)int:<[](n0)int>\nlist head\nlist frame [](arr)int\n  v<?>\n"),
    "counted_mixed_rank_depth_marker": case("[](2)@(n)int: v", "list code\n  [](2)@(n)int:<[](2)@(n0)int>\nlist head\nlist frame [](2)@(n)int\n  v<?>\n"),
}
CASES.update(MARKERS)


def main(argv: list[str]) -> None:
    parts = []
    for name, (text, expected) in CASES.items():
        data = text.encode("utf-8")
        tree = expected.encode("utf-8")
        parts.append(f"== {name} {len(data)} {len(tree)}\n".encode("ascii") + data + tree)
    pathlib.Path(argv[0]).write_bytes(b"".join(parts))


if __name__ == "__main__":
    main(sys.argv[1:])
