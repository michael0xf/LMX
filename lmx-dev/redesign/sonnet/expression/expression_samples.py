# RETIRED 15 Dec 2026: the references are maintained directly; expected texts come from a native run; do not regenerate.
# The cases below stay as the record of how the first references were written: the references of kernel-3 have been edited since the kernel-3
# migration and no longer equal what this script writes, so running it would put old expectations over the checked ones.
r"""The expected results of tests/expression.lm2 (stage 3, phase P4): the fields of the lists of a method grouped into expressions.

usage: python -I -B expression_samples.py OUT_FILE

A case is the code of the method run of a group `probe`, whose DATA holds the words the code may use (TEMPLATE); the parser reads it,
Binding binds the words, and Expression groups the fields of every list that was read in the CODE of the method, the module of the
source being the only one. The expectation is, for each of those lists, in the order of the graph (a list comes before the lists in
its fields), a line `list` and its kind (`code`, `group`, `square`, `depth`, or `frame` and the head of the Frame), then a line for
each of its expressions, indented by two spaces: an operand is its text; an operation is (sign left right) where it takes two
arguments, (pre sign argument) where it is prefix and (post sign argument) where it is suffix; a free square after a value is
(index base); a depth modifier the operation takes ends it with ` depth`. A refusal is `refused RULE path`, the path the numbers of
the fields from the root of the source to the field it starts at. The expectations are written by hand from the rules of
design/stage-3-translator/P4-EXPRESSIONS.md and EXPRESSION_ALGORITHM, never taken from a run. OUT_FILE is
tests/expression-reference.txt: for each case a line `== name source-bytes expected-bytes`, then the source and the expectation.
"""
import sys
sys.exit("RETIRED 15 Dec 2026: the references are maintained directly; expected texts come from a native run; do not regenerate.")

import pathlib
import sys

# the fields of the DATA of the group probe; the method run is the one after them
DATA = """    int: a 1
    int: b 2
    int: c 3
    int: d 4
    int: e 5
    int: v 6
    int: w 7
    int: x 8
    int: y 9
    @int: p
    int: depth 0
    inner:
        int: m 1
        int: n 2
    f:
        int: s
        int: t
        return: int
    util:
        int: s
        g:
            return: 0
    pure:
        return: int
        h:
            return: 0
    two:
        int: s
        int: t
        return: int
        go:
            return: 0
    three:
        int: s
        int: t
        int: u
        return: int
        go:
            return: 0
    return: int
"""
# the number of the field of probe that is the method run: it follows the fields of its DATA, and the source has probe first
RUN = sum(1 for line in DATA.split("\n") if line.startswith("    ") and not line.startswith("     "))


def source(code: str) -> str:
    lines = "".join("        " + line + "\n" for line in code.split("\n"))
    return "probe:\n" + DATA + "    run:\n" + lines


def refused(rule: str, field: int) -> str:
    return f"refused {rule} 0 {RUN} {field}\n"


def refused_at(rule: str, *fields: int) -> str:
    return f"refused {rule} 0 {RUN} " + " ".join(str(f) for f in fields) + "\n"


def case(code: str, expected: str):
    return (source(code), expected)


# the words of the stream case of the author, a to h, each a value of its own
STREAM_DATA = "".join(f"    int: {name} {number}\n" for number, name in enumerate("abcefgh", 1)) + "    return: int\n"


def stream_case(code: str, expected: str):
    lines = "".join("        " + line + "\n" for line in code.split("\n"))
    return ("probe:\n" + STREAM_DATA + "    run:\n" + lines, expected)


CASES = {
    # the priorities of C: the product binds tighter than the sum, which binds tighter than the assignment
    "priority_mul_add": case("x := a + b * c", "list code\n  (:= x (+ a (* b c)))\n"),
    # operations of one priority bind to the left
    "left_add": case("a + b + c", "list code\n  (+ (+ a b) c)\n"),
    "left_sub": case("a - b - c", "list code\n  (- (- a b) c)\n"),
    "left_product": case("a * b / c % d", "list code\n  (% (/ (* a b) c) d)\n"),
    # the power binds to the right, tighter than the product, and tighter than a prefix minus (semantics 6.1.1)
    "power_right": case("a ** b ** c", "list code\n  (** a (** b c))\n"),
    "power_and_product": case("a * b ** c\na ** b * c", "list code\n  (* a (** b c))\n  (* (** a b) c)\n"),
    "prefix_power": case("- a ** b", "list code\n  (pre - (** a b))\n"),
    "group_power": case("(- a) ** b", "list code\n  (** (- a) b)\nlist group\n  (pre - a)\n"),
    # a sign whose left is another operation is the prefix of what follows, as many times as they stand
    "prefix_chain": case("- - a", "list code\n  (pre - (pre - a))\n"),
    "prefix_not_bitnot": case("! ~ a", "list code\n  (pre ! (pre ~ a))\n"),
    "prefix_increment": case("++ a", "list code\n  (pre ++ a)\n"),
    # a sign that declares the suffix and no bilateral template takes the operand before it, and the value after it begins an
    # expression
    "suffix_then_value": case("a ++ b", "list code\n  (post ++ a)\n  b\n"),
    "suffix_end": case("a --", "list code\n  (post -- a)\n"),
    # an assignment groups by priorities, as every operation does: its left side is the group before it
    "assign_priorities": case("1 + v := 2 + 3", "list code\n  (:= (+ 1 v) (+ 2 3))\n"),
    "assign_bracketed": case("1 + (v := 2) + 3", "list code\n  (+ (+ 1 (v := 2)) 3)\nlist group\n  (:= v 2)\n"),
    "assign_right": case("v := w := a", "list code\n  (:= v (:= w a))\n"),
    "assign_compound": case("v += a * b", "list code\n  (+= v (* a b))\n"),
    "logic": case("a = b && c != d || e", "list code\n  (|| (&& (= a b) (!= c d)) e)\n"),
    "bits": case("a << b | c & d ^ e", "list code\n  (| (<< a b) (^ (& c d) e))\n"),
    # a value after a value begins the next expression
    "adjacent": case("a b", "list code\n  a\n  b\n"),
    # the grouper splits a stream of atoms into expressions (the author, 10 December: «a b c + e f g h # тут "a b (c + e) f g h"»)
    "author_stream": stream_case("a b c + e f g h", "list code\n  a\n  b\n  (+ c e)\n  f\n  g\n  h\n"),
    "two_sums": case("1 + 2 3 + 4", "list code\n  (+ 1 2)\n  (+ 3 4)\n"),
    # plus and minus are binary between values, and prefix where the left is no value
    "minus_binary": case("a -b", "list code\n  (- a b)\n"),
    "minus_prefix_after_operation": case("a - -b", "list code\n  (- a (pre - b))\n"),
    "product_prefix": case("a * -b", "list code\n  (* a (pre - b))\n"),
    "not_after_value": case("a !b", "list code\n  a\n  (pre ! b)\n"),
    # the TYPE before a sign is no value, so that the sign is the prefix of what follows, and an expression of its own begins
    "type_then_prefix": case("(int) -x", "list code\n  (int)\n  (pre - x)\nlist group\n  int\n"),
    # a sign that has no template for the arguments it stands between is refused, E7
    "refuse_star_star": case("a * * b", refused("E7", 1)),
    "refuse_dangling": case("a +", refused("E7", 1)),
    "refuse_type_product": case("(int) * x", refused("E7", 1)),
    # an assignment takes no TYPE for its right argument: the template is none, which is E7, as for the product above, and no case of E15
    "refuse_assign_a_type": case("x := int", refused("E7", 1)),
    # the step of a path joins two values, and the dereference stands where no value is before it
    "path_step": case("inner\\m", "list code\n  (\\ inner m)\n"),
    "path_chain_sum": case("x := inner\\m + inner\\n", "list code\n  (:= x (+ (\\ inner m) (\\ inner n)))\n"),
    "path_deref": case("x := \\p", "list code\n  (:= x (pre \\ p))\n"),
    # a Frame's fields are the arguments of its call, grouped as the lists of their own
    "call_comma": case("f(a, -b)", "list code\n  f:\nlist frame f\n  a => a\n  (- b) => b value (pre - b)\nlist group\n  (pre - b)\n"),
    "call_one_sum": case("f(a -b)", "list code\n  f:\nlist frame f\n  (- a b) => a\n"),
    # a free square after a value indexes it
    "free_square": case("x := (a) [1]", "list code\n  (:= x (index (a)))\nlist group\n  a\nlist square\n  1\n"),
    # a depth modifier is the field of the operation after it
    "depth_sum": case("a .(d + 1)+ b", "list code\n  (+ a b depth)\nlist depth\n  (+ d 1)\n"),
    "refuse_depth_alone": case("a .(2)", refused("E9", 1)),
    "refuse_equal_equal": case("a == b", refused("E7", 1)),
    # the operand rule for the fields of cast, whose first argument is a TYPE (EXPRESSION_ALGORITHM section 1, the author, 9 Dec)
    "cast_prefix": case("cast: (int) -x", "list code\n  cast:\nlist frame cast\n  (int)\n  (pre - x)\nlist group\n  int\n"),
    "cast_minus": case("cast: int - 1", "list code\n  cast:\nlist frame cast\n  int\n  (pre - 1)\n"),
    "cast_deref": case("cast: (@int) \\p", "list code\n  cast:\nlist frame cast\n  (@int)\n  (pre \\ p)\nlist group\n  @int\n"),
    # a comma ends the expression above a line that begins with \\, which would join a step to it without one (binding refuses that
    # step through a scalar)
    "line_start_comma": case("x := a,\n\\p := b", "list code\n  (x := a)\n  (\\ p := b)\nlist group\n  (:= x a)\nlist group\n  (:= (pre \\ p) b)\n"),
    # a member that is called as a member of a path, and gives no value, leaves nothing before the next field, so that a \ is the
    # dereference of what follows it; one that gives a value leaves a value
    "member_call_no_value": case("util\\g(a)\n\\p := b", "list code\n  (\\ util g:)\n  (:= (pre \\ p) b)\nlist frame g\n  a => s\n"),
    "member_call_value": case("pure\\h() + 1", "list code\n  (+ (\\ pure h:) 1)\nlist frame h\n"),
    # comments and positions that are no field of an expression are skipped
    "comment_skipped": case("a +\n# between\nb", "list code\n  (+ a b)\n"),
    # an empty group is one operand
    "empty_group": case("x := ()", "list code\n  (:= x ())\nlist group\n"),
    # an actual that is named is the assignment it looks like
    "call_named": case("f(a := a + b)", "list code\n  f:\nlist frame f\n  (:= a (+ a b)) => a value (+ a b)\n"),
    "free_square_word": case("v := a [1]", "list code\n  (:= v (index a))\nlist square\n  1\n"),
}

# the words that name an operation take the template their DATA declares and the priority of their PRIORITY, which they declare (P4e2: the
# operation has an explicit ready constant PRIORITY; here that of the sum)
WORDS = {
    "word_bilateral": ("Wrap:\n    @int: left\n    int: depth\n    @int: right\n    const: int: PRIORITY sys\\priority(\"+\")\n    int: a 1\n    int: b 2\n    int: c 3\n"
                       "    plus:\n        return: 0\n    probe:\n        return: int\n        run:\n            a plus b * c\n            c * a plus b\n",
                       "list code\n  (plus a (* b c))\n  (plus (* c a) b)\n"),
    "word_prefix": ("Wrap:\n    int: depth\n    @int: right\n    const: int: PRIORITY sys\\priority(\"+\")\n    int: a 1\n    int: b 2\n"
                    "    neg:\n        return: 0\n    probe:\n        return: int\n        run:\n            neg a\n            a neg b\n",
                    "list code\n  (pre neg a)\n  a\n  (pre neg b)\n"),
    "word_suffix": ("Wrap:\n    @int: left\n    int: depth\n    const: int: PRIORITY sys\\priority(\"+\")\n    int: a 1\n    int: b 2\n"
                    "    inc:\n        return: 0\n    probe:\n        return: int\n        run:\n            a inc\n            a inc b\n",
                    "list code\n  (post inc a)\n  (post inc a)\n  b\n"),
}
CASES.update(WORDS)

# an operation may be written as a path (grammar 3.6): the word that ends the path names the Structure whose DATA has the template,
# and the words before it only qualify it, so that they are no operands of the expression
PATHS = {
    "path_operation_doc": ("Percent:\n    @int: left\n    int: depth\n    @int: right\n    const: int: PRIORITY sys\\priority(\"+\")\n"
                           "    return: int\n    addPercent:\n        return: \\left + \\left * \\right / 100\n"
                           "probe:\n    return: int\n    run:\n        return: 200 Percent\\addPercent 5 * 2\n",
                           "list code\n  return:\nlist frame return\n  (addPercent 200 (* 5 2))\n"),
    "path_operation_prefix": ("Prefixed:\n    int: depth\n    @int: right\n    const: int: PRIORITY sys\\priority(\"+\")\n    neg:\n        return: 0\n"
                              "probe:\n    int: x 1\n    return: int\n    run:\n        Prefixed\\neg x\n",
                              "list code\n  (pre neg x)\n"),
    "path_operation_suffix": ("Suffixed:\n    @int: left\n    int: depth\n    const: int: PRIORITY sys\\priority(\"+\")\n    inc:\n        return: 0\n"
                              "probe:\n    int: x 1\n    return: int\n    run:\n        x Suffixed\\inc\n",
                              "list code\n  (post inc x)\n"),
    "path_operation_deep": ("Outer:\n    Inner:\n        @int: left\n        int: depth\n        @int: right\n        const: int: PRIORITY sys\\priority(\"+\")\n        plus:\n            return: 0\n"
                            "probe:\n    int: x 1\n    return: int\n    run:\n        x Outer\\Inner\\plus 2 * 3\n",
                            "list code\n  (plus x (* 2 3))\n"),
}
CASES.update(PATHS)


def percent(priority, code):
    """the operation of the grammar's example (3.6) with the PRIORITY written as given, and a method that uses it"""
    return ("Percent:\n    @int: left\n    int: depth\n    @int: right\n    const: int: PRIORITY " + priority + "\n"
            "    return: int\n    addPercent:\n        return: \\left + \\left * \\right / 100\n"
            "probe:\n    int: x 1\n    return: int\n    run:\n        " + code + "\n")


# the priority of a word that names an operation is the PRIORITY in the DATA of what it names (EXPRESSION_ALGORITHM, grammar 3.6): a number,
# the priority of a sign that sys\priority gives, or an expression of those, all known before the program runs. The operation has an explicit
# ready constant PRIORITY (semantics 6.2) and no priority is made up (L2, the queries of priority): a word whose target has none, or none that is a
# static integer that an int holds (a negative one too: it binds looser than the assignment), is E19 at the word; one that is not defined (1 / 0) is E18 at the declaration; a string of
# sys\priority that names no sign is B10 at the string. The path of E19 is the last word of the path that names the operation
PRIORITIES = {
    "priority_of_a_sum": (percent('sys\\priority("+")', "200 Percent\\addPercent 5 * 2"), "list code\n  (addPercent 200 (* 5 2))\n"),
    "priority_literal_above_a_product": (percent("120", "200 Percent\\addPercent 5 * 2"), "list code\n  (* (addPercent 200 5) 2)\n"),
    "priority_literal_below_a_sum": (percent("50", "1 * 200 Percent\\addPercent 5 + 2"), "list code\n  (addPercent (* 1 200) (+ 5 2))\n"),
    "priority_of_a_product": (percent('sys\\priority("*")', "200 Percent\\addPercent 5 * 2"), "list code\n  (* (addPercent 200 5) 2)\n"),
    "priority_of_a_power": (percent('sys\\priority("**")', "2 * 200 Percent\\addPercent 5"), "list code\n  (* 2 (addPercent 200 5))\n"),
    "priority_of_a_sum_and_more": (percent('sys\\priority("+") + 20', "200 Percent\\addPercent 5 * 2"), "list code\n  (* (addPercent 200 5) 2)\n"),
    "priority_of_a_sum_less": (percent('sys\\priority("+") - 50', "1 * 200 Percent\\addPercent 5 + 2"), "list code\n  (addPercent (* 1 200) (+ 5 2))\n"),
    "priority_with_a_group": (percent("(100 + 20)", "200 Percent\\addPercent 5 * 2"), "list code\n  (* (addPercent 200 5) 2)\n"),
    "refuse_priority_of_a_name": (percent("x", "200 Percent\\addPercent 5 * 2"), "refused E19 1 2 3\n"),
    "refuse_priority_of_a_prefix_only_sign": (percent('sys\\priority("!")', "200 Percent\\addPercent 5 * 2"), "refused E19 1 2 3\n"),
    "refuse_priority_floating": (percent("1.5", "200 Percent\\addPercent 5 * 2"), "refused E19 1 2 3\n"),
    "priority_negative_binds_outside_assignment": (percent("-5", "x := 200 Percent\\addPercent 5"), "list code\n  (addPercent (:= x 200) 5)\n"),
    "priority_positive_below_assignment_is_the_same": (percent("5", "x := 200 Percent\\addPercent 5"), "list code\n  (addPercent (:= x 200) 5)\n"),
    "priority_above_assignment_binds_inside": (percent("11", "x := 200 Percent\\addPercent 5"), "list code\n  (:= x (addPercent 200 5))\n"),
    "priority_least_int_suffix": ("Suffixed:\n    @int: left\n    int: depth\n    const: int: PRIORITY -2147483648\n    inc:\n        return: 0\n"
                                   "probe:\n    int: x 1\n    return: int\n    run:\n        x := 3 Suffixed\\inc\n", "list code\n  (post inc (:= x 3))\n"),
    "refuse_priority_below_int": (percent("-3000000000", "200 Percent\\addPercent 5 * 2"), "refused E19 1 2 3\n"),
    "refuse_priority_beyond_int": (percent("3000000000", "200 Percent\\addPercent 5 * 2"), "refused E19 1 2 3\n"),
    "refuse_priority_of_an_unknown_name": (percent('sys\\priority("nosuch")', "200 Percent\\addPercent 5 * 2"), "refused B10 0 3 0 3 0\n"),
    "refuse_priority_name_in_code": ("probe:\n    int: x 1\n    return: int\n    run:\n        x := sys\\priority(\"nosuch\")\n", "refused B10 0 2 4 0\n"),
    "priority_not_defined_is_refused": (percent("1 / 0", "200 Percent\\addPercent 5 * 2"), "refused E18 0 3 0\n"),
    "refuse_no_priority": ("Percent:\n    @int: left\n    int: depth\n    @int: right\n    return: int\n"
                           "    addPercent:\n        return: 0\nprobe:\n    return: int\n    run:\n"
                           "        200 Percent\\addPercent 5 * 2\n", "refused E19 1 1 3\n"),
}
CASES.update(PRIORITIES)

# a question mark and its colon make a conditional that binds to the right above the assignments; the colon closes the nearest
# question mark that still waits for it in the list, and the first arm is a whole expression
CONDITIONALS = {
    "cond_basic": case("x := a ? b : c", "list code\n  (:= x (? a b c))\n"),
    "cond_else_chain": case("a ? b : c ? d : e", "list code\n  (? a b (? c d e))\n"),
    "cond_then_nested": case("a ? b ? c : d : e", "list code\n  (? a (? b c d) e)\n"),
    "cond_priorities": case("a + b ? c * d : e - f", "list code\n  (? (+ a b) (* c d) (- e f))\n"),
    "cond_assign_first_arm": case("a ? v := b : w := c", "list code\n  (:= (? a (:= v b) w) c)\n"),
    "cond_two_expressions": case("a ? b : c\nd ? e : f", "list code\n  (? a b c)\n  (? d e f)\n"),
    "cond_group": case("(a ? b : c) + d", "list code\n  (+ (a ? b : c) d)\nlist group\n  (? a b c)\n"),
    # the refusals of the records 270 to 272, and the colon with no question mark
    "refuse_cond_missing_colon": case("return: a ? b", "refused E1 0 %d 0 1\n" % RUN),
    "refuse_cond_missing_condition": case("return: ? b : c", "refused E2 0 %d 0 0\n" % RUN),
    "refuse_cond_missing_first": case("return: a ? : b", "refused E3 0 %d 0 1\n" % RUN),
    "refuse_cond_missing_else": case("return: a ? b :", "refused E4 0 %d 0 1\n" % RUN),
    "refuse_colon_alone": case("x := a : b", "refused E5 0 %d 3\n" % RUN),
}
CASES.update(CONDITIONALS)

# the squares of a composite head are lists of their own, `head`, in the order they are written and before the body of the Frame: each holds the
# extent of one axis, none (it stays unwritten) or one expression (E17), the words of which are bound back and up from the Frame (P3e; the
# book, 12.1.2: written extents are full VALUE expressions)
HEADS = {
    "head_extent_expression": case("[a + 1]int: z", "list code\n  [a + 1]int:\nlist head\n  (+ a 1)\nlist frame [a + 1]int\n  z\n"),
    "head_extents_in_order": case("[a][b * 2]int: z", "list code\n  [a][b * 2]int:\nlist head\n  a\nlist head\n  (* b 2)\nlist frame [a][b * 2]int\n  z\n"),
    # [] with no expression is a word of the TYPE (an Array of an extent obtained later), no square of a head
    "head_extent_none": case("[]int: z", "list code\n  []int: z\n"),
    # an empty square glued to a pointer is a square of the head, with no expression, when the declaration has an initializer and is a Frame
    # (the draft writes []@lmx: primary [...]): the extent is left unwritten, and an index with none, a[], is E17 only because an index
    # needs an expression
    "head_extent_unwritten": case("[]@int: z p", "list code\n  []@int:\nlist head\nlist frame []@int\n  z\n  p\n"),
    "head_extent_unwritten_then_written": case("[][a]@int: z p", "list code\n  [][a]@int:\nlist head\nlist head\n  a\nlist frame [][a]@int\n  z\n  p\n"),
    "head_extent_group": case("[(a + 1) * 2]int: z", "list code\n  [(a + 1) * 2]int:\nlist head\n  (* (a + 1) 2)\nlist group\n  (+ a 1)\nlist frame [(a + 1) * 2]int\n  z\n"),
    "head_extent_call": case("[f(a b)]int: z", "list code\n  [f(a b)]int:\nlist head\n  f:\nlist frame f\n  a => a\n  b => b\nlist frame [f(a b)]int\n  z\n"),
    "refuse_head_two_expressions": case("[a b]int: z", refused_at("E17", 0)),
    "refuse_head_unknown_word": case("[nothere + 1]int: z", refused_at("B1", 0)),
    # the square of a head is read as any square is (the author: one parse of the brackets, with no context, and the check against the context
    # after it): a colon is a separator, the parts of a slice are parts, `?` and its colon are a conditional; the place then asks for one value,
    # so a slice is E21 and not E5 of another parse, and what the parse itself refuses stays what it is (E6 for a fourth part, E17 for two
    # expressions in a part)
    "head_extent_conditional": case("[a ? b : c]int: z", "list code\n  [a ? b : c]int:\nlist head\n  (? a b c)\nlist frame [a ? b : c]int\n  z\n"),
    "refuse_head_colon": case("[a : b]int: z", refused_at("E21", 0)),
    "refuse_head_slice_stop_left_out": case("[a :]int: z", refused_at("E21", 0)),
    "refuse_head_slice_start_left_out": case("[: a]int: z", refused_at("E21", 0)),
    "refuse_head_slice_bare": case("[:]int: z", refused_at("E21", 0)),
    "refuse_head_slice_three_parts": case("[a : b : c]int: z", refused_at("E21", 0)),
    "refuse_head_slice_four_parts": case("[a : b : c : d]int: z", refused_at("E6", 0)),
    "refuse_head_part_two_expressions": case("[a b : c]int: z", refused_at("E17", 0)),
    "refuse_head_slice_frame_start": case("[a: b]int: z", refused_at("E21", 0)),
}
CASES.update(HEADS)

# in a square a colon that closes no question mark separates the parts of a slice, which are the expressions of the list of the square
# with the colons between them; a third separator is refused (E6), and a question mark that no colon of its own square closes is E1.
# A colon glued to a name or to a group makes a Frame (grammar 5.5.1), so that the colons after names and groups are written apart
SLICES = {
    "slice_start_stop": case("x := p[a : b]", "list code\n  (:= x p[])\nlist square\n  a\n  :\n  b\n  parts a | b\n"),
    "slice_open_ends": case("x := p[::2]", "list code\n  (:= x p[])\nlist square\n  :\n  :\n  2\n  parts - | - | 2\n"),
    "slice_open_stop": case("x := p[1:]", "list code\n  (:= x p[])\nlist square\n  1\n  :\n  parts 1 | -\n"),
    "slice_three_parts": case("x := p[1:2:3]", "list code\n  (:= x p[])\nlist square\n  1\n  :\n  2\n  :\n  3\n  parts 1 | 2 | 3\n"),
    "slice_expressions": case("x := p[a + 1:b * 2]", "list code\n  (:= x p[])\nlist square\n  (+ a 1)\n  :\n  (* b 2)\n  parts (+ a 1) | (* b 2)\n"),
    "slice_conditional": case("x := p[a ? 1 : 2:6]", "list code\n  (:= x p[])\nlist square\n  (? a 1 2)\n  :\n  6\n  parts (? a 1 2) | 6\n"),
    "slice_conditional_group": case("x := p[(a ? 1 : 2) : 6]", "list code\n  (:= x p[])\nlist square\n  (a ? 1 : 2)\n  :\n  6\n  parts (a ? 1 : 2) | 6\nlist group\n  (? a 1 2)\n"),
    "index_one": case("x := p[a]", "list code\n  (:= x p[])\nlist square\n  a\n"),
    "array_literal": case("x := [1 2 3]", "list code\n  (:= x [])\nlist square\n  1\n  2\n  3\n"),
    "refuse_slice_third_separator": case("x := p[1:2:3:4]", "refused E6 0 %d 2 5\n" % RUN),
    "refuse_slice_outer_conditional": case("x := a ? p[2:6]", "refused E1 0 %d 3\n" % RUN),
    "refuse_slice_inner_conditional": case("x := a ? p[b ? 1] : p[2]", "refused E1 0 %d 4 1\n" % RUN),
    "refuse_slice_else_empty": case("x := p[a ? 1 : : 6]", "refused E4 0 %d 2 1\n" % RUN),
    "refuse_slice_double_colon": case("x := p[a ? 1 :: 2]", "refused E4 0 %d 2 1\n" % RUN),
}
CASES.update(SLICES)

# the actuals of a call are matched with the inputs of what it calls, the variables of the DATA that holds the Structure it names, in the order
# they are declared (semantics 7.6): an actual written a := value fills the input a, any other the next position while no other position
# was named; the comma makes a group of an expression of several fields, which the actual is once the group is taken off it
ACTUALS = {
    "actuals_positional": case("two\\go(a b)", "list code\n  (\\ two go:)\nlist frame go\n  a => s\n  b => t\n"),
    "actuals_fewer": case("two\\go(a)", "list code\n  (\\ two go:)\nlist frame go\n  a => s\n"),
    "actuals_none": case("two\\go()", "list code\n  (\\ two go:)\nlist frame go\n"),
    # with commas each expression of several fields is a group, the last one too; without them the fields stand as they are (grammar 2.3)
    "actuals_named_out_of_order": case("two\\go(t := a, s := b)",
        "list code\n  (\\ two go:)\nlist frame go\n  (t := a) => t value a\n  (s := b) => s value b\nlist group\n  (:= t a)\nlist group\n  (:= s b)\n"),
    "actuals_named_without_commas": case("two\\go(t := a s := b)",
        "list code\n  (\\ two go:)\nlist frame go\n  (:= t a) => t value a\n  (:= s b) => s value b\n"),
    "actuals_named_current_position": case("three\\go(s := a, b, c)",
        "list code\n  (\\ three go:)\nlist frame go\n  (s := a) => s value a\n  b => t\n  c => u\nlist group\n  (:= s a)\n"),
    # an assignment that is not the whole actual is an expression of the call, which the next position takes
    "actuals_assignment_inside": case("two\\go(a + (s := b))",
        "list code\n  (\\ two go:)\nlist frame go\n  (+ a (s := b)) => s\nlist group\n  (:= s b)\n"),
    "actuals_assignment_to_path": case("two\\go(\\p := a)", "list code\n  (\\ two go:)\nlist frame go\n  (:= (pre \\ p) a) => s\n"),
    "actuals_call_in_call": case("two\\go(util\\g(a) b)",
        "list code\n  (\\ two go:)\nlist frame go\n  (\\ util g:) => s\n  b => t\nlist frame g\n  a => s\n"),
    "actuals_head_is_no_label": case("two\\go(f(a))", "list code\n  (\\ two go:)\nlist frame go\n  f: => s\nlist frame f\n  a => a\n"),
    # a depth modifier of a call is the actual depth := value after those written, so that what is called must have the input depth
    "actuals_depth": case(".(2) f(a)", "list code\n  f: depth\nlist depth\n  2\nlist frame f\n  a => a\n"),
    "refuse_unnamed_after_named": case("two\\go(t := a, b)", refused_at("E13", 2, 1)),
    "refuse_unknown_input": case("two\\go(c := a)", refused_at("E10", 2, 0)),
    "refuse_input_twice_named": case("two\\go(s := a, s := b)", refused_at("E11", 2, 1, 0)),
    "refuse_input_named_after_position": case("two\\go(a, s := b)", refused_at("E11", 2, 1, 0)),
    "refuse_more_actuals_than_inputs": case("two\\go(a b c)", refused_at("E12", 2, 2)),
    "refuse_actual_of_no_input": case("pure\\h(a)", refused_at("E12", 2, 0)),
    "refuse_depth_of_no_input": ("Plain:\n    return: int\nprobe:\n    int: a 1\n    return: int\n    run:\n        .(2) Plain()\n", "refused E10 1 2 0\n"),
}
CASES.update(ACTUALS)

# a declaration is its NAME and an initializer, which begins an expression of its own: what stands after the NAME is no operand of it
DECLARATIONS = {
    "declaration_prefix_initializer": case("int: z -a", "list code\n  int:\nlist frame int\n  z\n  (pre - a)\n"),
    "declaration_deref_initializer": case("int: z \\p", "list code\n  int:\nlist frame int\n  z\n  (pre \\ p)\n"),
    "declaration_sum_initializer": case("int: z a + b", "list code\n  int:\nlist frame int\n  z\n  (+ a b)\n"),
    "refuse_declaration_two_initializers": case("int: z 1 2", refused_at("E17", 0)),
}
CASES.update(DECLARATIONS)

# the forms with a contract take the number of expressions it says (E17), and the body of a square is an index, a slice or an Array literal
CONTRACTS = {
    # a Structure in the place of a TYPE is the TYPE (the first argument of cast is read as one), so that what follows it is an expression
    # of its own, and a word spelled as a system TYPE is that TYPE even where a Structure of the program has its name
    "cast_structure_type": case("cast: (@inner) \\p", "list code\n  cast:\nlist frame cast\n  (@inner)\n  (pre \\ p)\nlist group\n  @inner\n"),
    "cast_system_type_not_hidden": ("ulong:\n    return: int\n    now:\n        return: 0\nprobe:\n    return: int\n    run:\n        cast: (ulong) -1\n",
        "list code\n  cast:\nlist frame cast\n  (ulong)\n  (pre - 1)\nlist group\n  ulong\n"),
    # a TYPE written as a path to the alias of one (Calls\\Body) is one expression of three fields, and a TYPE as a whole
    "cast_type_alias_path": ("Calls:\n    Body :: @Calls\\body_data\n    body_data:\n        @int: result\n        return: int\nprobe:\n    @int: p\n    return: int\n    run:\n        cast: (@Calls\\Body) \\p\n",
        "list code\n  cast:\nlist frame cast\n  (@Calls \\ Body)\n  (pre \\ p)\nlist group\n  (\\ @Calls Body)\n"),
    "cast_two": case("cast: (int) a", "list code\n  cast:\nlist frame cast\n  (int)\n  a\nlist group\n  int\n"),
    "sizeof_one": case("sizeof: int", "list code\n  sizeof:\nlist frame sizeof\n  int\n"),
    "length_one": case("length(a)", "list code\n  length:\nlist frame length\n  a\n"),
    "refuse_cast_three": case("cast: (int) a b", refused_at("E17", 0)),
    "refuse_cast_one": case("cast: a", refused_at("E17", 0)),
    "refuse_sizeof_two": case("sizeof: a b", refused_at("E17", 0)),
    "refuse_sizeof_none": case("sizeof()", refused_at("E17", 0)),
    "refuse_length_two": case("length(a b)", refused_at("E17", 0)),
    "refuse_return_two": case("return: a b", refused_at("E17", 0)),
    "refuse_index_empty": case("x := p[]", refused_at("E17", 2)),
    "refuse_index_two": case("x := p[a b]", refused_at("E17", 2)),
    "refuse_free_index_two": case("x := a [b c]", refused_at("E17", 3)),
    "refuse_slice_part_two": case("x := p[a b : c]", refused_at("E17", 2)),
    "slice_all_omitted": case("x := p[:]", "list code\n  (:= x p[])\nlist square\n  :\n  parts - | -\n"),
    "refuse_literal_colon": case("x := [1 : 2]", refused_at("E5", 2, 1)),
}
CASES.update(CONTRACTS)

# a Frame in a square whose head is a value is the head, the colon and the body it holds, again for the Frame that body ends with, so that
# the parts of a slice are the same however its colons are written (grammar 5.7, BRACKET_SUBPARSER 5); a Frame whose head is a method is a call
FRAMES = {
    "slice_frame_head": case("x := p[a:b]", "list code\n  (:= x p[])\nlist square\n  a\n  parts a | b\nlist frame a\n  b\n"),
    "slice_frame_chain": case("x := p[a:b:c]", "list code\n  (:= x p[])\nlist square\n  a\n  parts a | b | c\nlist frame a\n  b\nlist frame b\n  c\n"),
    "slice_frame_omitted_stop": case("x := p[a:]", "list code\n  (:= x p[])\nlist square\n  a\n  parts a | -\nlist frame a\n"),
    "slice_atoms_then_frame": case("x := p[1:b:2]", "list code\n  (:= x p[])\nlist square\n  1\n  :\n  b\n  parts 1 | b | 2\nlist frame b\n  2\n"),
    "slice_frame_ends_expression": case("x := p[a + b:c]", "list code\n  (:= x p[])\nlist square\n  (+ a b)\n  parts (+ a b) | c\nlist frame b\n  c\n"),
    "slice_method_is_a_call": case("x := p[f(a)]", "list code\n  (:= x p[])\nlist square\n  f:\nlist frame f\n  a => a\n"),
    "slice_minus_is_a_sign_of_a_part": case("x := a [-1:1:0]",
        "list code\n  (:= x (index a))\nlist square\n  (pre - 1)\n  :\n  1\n  :\n  0\n  parts (pre - 1) | 1 | 0\n"),
    "refuse_slice_frames_four": case("x := p[a:b:c:d]", refused_at("E6", 2, 0, 0, 0)),
    "refuse_literal_frame": case("x := [a:b]", refused_at("E5", 2, 0)),
    "refuse_slice_frame_part_two": case("x := p[a b:c]", refused_at("E17", 2)),
}
CASES.update(FRAMES)

# a free square names an operation by a sign alone, by a Frame headed by a sign or a matrix operator, by a sign and the group that ends it:
# the operation takes the priority and the templates of its sign, between two values or before one, and what the square holds is read by the
# template of the operator, so that its fields are no expressions; a sign that is followed by anything else is the sign of a part of an index
MATRICES = {
    "matrix_infix": case("x := a [*] b", "list code\n  (:= x ([*] a b))\nlist operation\n"),
    "matrix_priority": case("x := a [*] b + c", "list code\n  (:= x (+ ([*] a b) c))\nlist operation\n"),
    "matrix_with_arguments": case("x := a [*: 1:0] b", "list code\n  (:= x ([*:] a b))\nlist operation\nlist args\n"),
    "matrix_with_settings": case("x := a [+: 1:0; reduce := c] b", "list code\n  (:= x ([+:] a b))\nlist operation\nlist args\n"),
    "matrix_group_arguments": case("x := a [*(1:0)] b", "list code\n  (:= x ([*()] a b))\nlist operation\nlist args\n"),
    "matrix_prefix": case("x := [+: 1:] b", "list code\n  (:= x (pre [+:] b))\nlist operation\nlist args\n"),
    "matrix_sign_then_part_is_an_index": case("x := a [-b]", "list code\n  (:= x (index a))\nlist square\n  (pre - b)\n"),
    "matrix_word": ("Wrap:\n    @int: left\n    int: depth\n    @int: right\n    @int: args\n    const: int: PRIORITY sys\\priority(\"+\")\n    int: a 1\n    int: b 2\n"
                    "    max:\n        return: 0\n    probe:\n        return: int\n        run:\n            a [max] b\n            a [max: 1:0] b\n",
                    "list code\n  ([max] a b)\n  ([max:] a b)\nlist operation\nlist operation\nlist args\n"),
    "refuse_matrix_without_right": case("x := a [*]", refused_at("E7", 3)),
    "refuse_matrix_as_extent": case("[*: 1:0]int: z a", refused_at("E14", 0)),
}
CASES.update(MATRICES)

def main(argv: list[str]) -> None:
    parts = []
    for name, (text, expected) in CASES.items():
        data = text.encode("utf-8")
        tree = expected.encode("utf-8")
        parts.append(f"== {name} {len(data)} {len(tree)}\n".encode("ascii") + data + tree)
    pathlib.Path(argv[0]).write_bytes(b"".join(parts))


if __name__ == "__main__":
    main(sys.argv[1:])
