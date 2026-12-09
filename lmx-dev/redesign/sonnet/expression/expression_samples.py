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
    return: int
"""
# the number of the field of probe that is the method run: it follows the fields of its DATA, and the source has probe first
RUN = sum(1 for line in DATA.split("\n") if line.startswith("    ") and not line.startswith("     "))


def source(code: str) -> str:
    lines = "".join("        " + line + "\n" for line in code.split("\n"))
    return "probe:\n" + DATA + "    run:\n" + lines


def refused(rule: str, field: int) -> str:
    return f"refused {rule} 0 {RUN} {field}\n"


def case(code: str, expected: str):
    return (source(code), expected)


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
    # the step of a path joins two values, and the dereference stands where no value is before it
    "path_step": case("inner\\m", "list code\n  (\\ inner m)\n"),
    "path_chain_sum": case("x := inner\\m + inner\\n", "list code\n  (:= x (+ (\\ inner m) (\\ inner n)))\n"),
    "path_deref": case("x := \\p", "list code\n  (:= x (pre \\ p))\n"),
    # a Frame's fields are the arguments of its call, grouped as the lists of their own
    "call_comma": case("f(a, -b)", "list code\n  f:\nlist frame f\n  a\n  (- b)\nlist group\n  (pre - b)\n"),
    "call_one_sum": case("f(a -b)", "list code\n  f:\nlist frame f\n  (- a b)\n"),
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
    "member_call_no_value": case("util\\g(a)\n\\p := b", "list code\n  (\\ util g:)\n  (:= (pre \\ p) b)\nlist frame g\n  a\n"),
    "member_call_value": case("pure\\h(a) + 1", "list code\n  (+ (\\ pure h:) 1)\nlist frame h\n  a\n"),
    # comments and positions that are no field of an expression are skipped
    "comment_skipped": case("a +\n# between\nb", "list code\n  (+ a b)\n"),
    # an empty group is one operand
    "empty_group": case("x := ()", "list code\n  (:= x ())\nlist group\n"),
    # an actual that is named is the assignment it looks like
    "call_named": case("f(s := a + b)", "list code\n  f:\nlist frame f\n  (:= s (+ a b))\n"),
    "free_square_word": case("v := a [1]", "list code\n  (:= v (index a))\nlist square\n  1\n"),
}

# the words that name an operation take the template their DATA declares, and the priority of a word is provisional until it is read
# from its PRIORITY (P4e): that of the sum
WORDS = {
    "word_bilateral": ("Wrap:\n    @int: left\n    int: depth\n    @int: right\n    int: a 1\n    int: b 2\n    int: c 3\n"
                       "    plus:\n        return: 0\n    probe:\n        return: int\n        run:\n            a plus b * c\n            c * a plus b\n",
                       "list code\n  (plus a (* b c))\n  (plus (* c a) b)\n"),
    "word_prefix": ("Wrap:\n    int: depth\n    @int: right\n    int: a 1\n    int: b 2\n"
                    "    neg:\n        return: 0\n    probe:\n        return: int\n        run:\n            neg a\n            a neg b\n",
                    "list code\n  (pre neg a)\n  a\n  (pre neg b)\n"),
    "word_suffix": ("Wrap:\n    @int: left\n    int: depth\n    int: a 1\n    int: b 2\n"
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
    "path_operation_prefix": ("Prefixed:\n    int: depth\n    @int: right\n    neg:\n        return: 0\n"
                              "probe:\n    int: x 1\n    return: int\n    run:\n        Prefixed\\neg x\n",
                              "list code\n  (pre neg x)\n"),
    "path_operation_suffix": ("Suffixed:\n    @int: left\n    int: depth\n    inc:\n        return: 0\n"
                              "probe:\n    int: x 1\n    return: int\n    run:\n        x Suffixed\\inc\n",
                              "list code\n  (post inc x)\n"),
    "path_operation_deep": ("Outer:\n    Inner:\n        @int: left\n        int: depth\n        @int: right\n        plus:\n            return: 0\n"
                            "probe:\n    int: x 1\n    return: int\n    run:\n        x Outer\\Inner\\plus 2 * 3\n",
                            "list code\n  (plus x (* 2 3))\n"),
}
CASES.update(PATHS)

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

# in a square a colon that closes no question mark separates the parts of a slice, which are the expressions of the list of the square
# with the colons between them; a third separator is refused (E6), and a question mark that no colon of its own square closes is E1.
# A colon glued to a name or to a group makes a Frame (grammar 5.5.1), so that the colons after names and groups are written apart
SLICES = {
    "slice_start_stop": case("x := p[a : b]", "list code\n  (:= x p[])\nlist square\n  a\n  :\n  b\n"),
    "slice_open_ends": case("x := p[::2]", "list code\n  (:= x p[])\nlist square\n  :\n  :\n  2\n"),
    "slice_open_stop": case("x := p[1:]", "list code\n  (:= x p[])\nlist square\n  1\n  :\n"),
    "slice_three_parts": case("x := p[1:2:3]", "list code\n  (:= x p[])\nlist square\n  1\n  :\n  2\n  :\n  3\n"),
    "slice_expressions": case("x := p[a + 1:b * 2]", "list code\n  (:= x p[])\nlist square\n  (+ a 1)\n  :\n  (* b 2)\n"),
    "slice_conditional": case("x := p[a ? 1 : 2:6]", "list code\n  (:= x p[])\nlist square\n  (? a 1 2)\n  :\n  6\n"),
    "slice_conditional_group": case("x := p[(a ? 1 : 2) : 6]", "list code\n  (:= x p[])\nlist square\n  (a ? 1 : 2)\n  :\n  6\nlist group\n  (? a 1 2)\n"),
    "index_one": case("x := p[a]", "list code\n  (:= x p[])\nlist square\n  a\n"),
    "array_literal": case("x := [1 2 3]", "list code\n  (:= x [])\nlist square\n  1\n  2\n  3\n"),
    "refuse_slice_third_separator": case("x := p[1:2:3:4]", "refused E6 0 %d 2 5\n" % RUN),
    "refuse_slice_outer_conditional": case("x := a ? p[2:6]", "refused E1 0 %d 3\n" % RUN),
    "refuse_slice_inner_conditional": case("x := a ? p[b ? 1] : p[2]", "refused E1 0 %d 4 1\n" % RUN),
    "refuse_slice_else_empty": case("x := p[a ? 1 : : 6]", "refused E4 0 %d 2 1\n" % RUN),
    "refuse_slice_double_colon": case("x := p[a ? 1 :: 2]", "refused E4 0 %d 2 1\n" % RUN),
}
CASES.update(SLICES)

def main(argv: list[str]) -> None:
    parts = []
    for name, (text, expected) in CASES.items():
        data = text.encode("utf-8")
        tree = expected.encode("utf-8")
        parts.append(f"== {name} {len(data)} {len(tree)}\n".encode("ascii") + data + tree)
    pathlib.Path(argv[0]).write_bytes(b"".join(parts))


if __name__ == "__main__":
    main(sys.argv[1:])
