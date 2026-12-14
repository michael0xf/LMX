"""One analysis, one verdict: the operand of sizeof is admitted exactly as the same expression in CODE."""

from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from semantic import RECEIVING_DESTINATION
from syntax import BootstrapError

ABI = NumericABI.for_model("lp64")

TEMPLATE = """probe:
    Rec:
        int: x 0
    Quiet:
        step:
            return
    Pair:
        int: x 0
        int: y 0
        return: int
        run:
            return: x + y
    Count:
        int: k 0
        int: u
        return: int
        run:
            int: z 0
            z := k + 1
            return: z
    return: int
    run:
        int: n 0
        @int: p @n
        Rec: r
        [2]int: a
        {statement}
        return: 0
"""

ARITHMETIC = "pointer arithmetic requires an integer offset or a pointer difference"

HOLE_TEMPLATE = """probe:
    Hole:
        @: v 0
    Quiet:
        step:
            return
    return: int
    run:
        Hole: h
        {statement}
        return: 0
"""


def translated(statement, template=TEMPLATE):
    """The C of the probe, through the passes of the command line: the model, the flow check and the compiler."""
    program = analyze([("t.lm2", template.format(statement=statement))], abi=ABI, entry="probe\\run",
                      target_os="linux")
    entry = resolve(program.roots[0], "probe\\run", program)
    validate_entry(program, entry)
    return Backend(program, ABI).compile(entry, [])


def refusal(statement, template=TEMPLATE):
    try:
        translated(statement, template)
    except BootstrapError as error:
        return error.message
    return None


def body(statement):
    """The C of the probe's run body: the graph build, which keeps the written groups, is left out."""
    text = translated(statement)
    start = re.search(r" body_l_probe_run_\w*\(LmContext \*e\) \{", text).start()
    return text[start:text.index("\n}\n", start)]


class OneVerdict(unittest.TestCase):
    def test_a_sizeof_operand_is_refused_as_the_same_code_expression(self):
        for expression, message in (
                ("p + p", ARITHMETIC),
                ("p + 1.5", ARITHMETIC),
                ("p + r", ARITHMETIC),
                ("p + c.GetCurrentThreadId()", ARITHMETIC),
                ("++1", "increment requires a scalar or pointer place"),
                ("r ? 1 : 2", "bootstrap conditions require a scalar or pointer value"),
                ("!Quiet\\step()", "a procedure has no value"),
                ("-p", "numeric unary operator requires a scalar"),
                ("@1", "address requires an addressable place"),
                ("a[1.5]", "Array indices must be integers"),
                ("n = r", "structural comparisons are outside the bootstrap subset"),
                ("n && r", "bootstrap conditions require a scalar or pointer value"),
                ("1 := n", "assignment requires a writable place"),
                ("c.__atomic_load_n(p, p + p)", ARITHMETIC)):
            with self.subTest(expression):
                self.assertEqual(refusal(f"int: m ({expression})"), message)
                self.assertEqual(refusal(f"size_t: m sizeof({expression})"), message)

    def test_an_admitted_sizeof_operand_is_accepted(self):
        for expression in ("p - p", "p + n", "p && n", "n++", "n := 3", "\\p", "a[1]"):
            with self.subTest(expression):
                self.assertIsNone(refusal(f"size_t: m sizeof({expression})"))

    def test_every_spelling_of_an_operator_emits_one_c_operator(self):
        for written, same in (("sizeof: n", "sizeof(n)"), ("(sizeof)(n)", "sizeof(n)"),
                              ('sizeof(("abc"))', 'sizeof("abc")'), ("sys\\alignof: @", "sys\\alignof(@)"),
                              ("(sys\\alignof)(int)", "sys\\alignof(int)")):
            with self.subTest(written):
                self.assertEqual(body(f"size_t: m ({written})"), body(f"size_t: m ({same})"))

    def test_an_operator_takes_its_operands_by_the_common_matching(self):
        for statement, message in (("size_t: m sizeof(n, n)", "too many actual arguments"),
                                   ("size_t: m sizeof(n n)", "too many actual arguments"),
                                   ("size_t: m sizeof(int, n)", "too many actual arguments"),
                                   ("size_t: m sys\\alignof(int, int)", "too many actual arguments"),
                                   ("size_t: m sys\\offsetof(Rec n n)", "too many actual arguments"),
                                   ("size_t: m sys\\offsetof(type := Rec)", "unknown named argument 'type'"),
                                   ("size_t: m sizeof()", "sizeof takes one TYPE or expression"),
                                   ("size_t: m sys\\alignof()", "sys\\alignof takes one TYPE"),
                                   ("size_t: m sys\\alignof(n)", "sys\\alignof takes one TYPE")):
            with self.subTest(statement):
                self.assertEqual(refusal(statement), message)

    def test_an_actual_that_is_no_expression_is_refused_in_unreached_code(self):
        source = "probe:\n    Idle:\n        step:\n            int: m probe\\Idle([2][]@int)\n    run:\n        return\n"
        with self.assertRaises(BootstrapError) as raised:
            analyze([("t.lm2", source)], abi=ABI, entry="probe\\run", target_os="linux")
        self.assertEqual(raised.exception.message, "an index needs an expression")

    def test_the_c_names_alignof_and_offsetof_are_c_functions(self):
        self.assertEqual(refusal("size_t: m c.offsetof(Rec n)"),
                         "C function c.offsetof needs an explicit bootstrap ABI description")
        self.assertIsNotNone(refusal("size_t: m c.alignof(int)"))

    def test_a_type_size_with_an_undecided_value_is_refused_with_the_reason(self):
        self.assertEqual(refusal("[sizeof(ldouble)]char: b"),
                         "a TYPE size needs the size of long double, which the data model does not decide")
        self.assertEqual(refusal("[n]char: b"), "a TYPE size must be a static integer expression in the bootstrap set; "
                                                "a size that depends on a run-time value is outside it")
        ilp32 = NumericABI.for_model("ilp32")
        with self.assertRaises(BootstrapError) as raised:
            analyze([("t.lm2", TEMPLATE.format(statement="[sys\\alignof(double)]char: b"))], abi=ilp32,
                    entry="probe\\run", target_os="linux")
        self.assertEqual(raised.exception.message, "a TYPE size needs an alignment that the data model ilp32 does not decide")

    def test_a_later_actual_reads_a_place_before_the_call_binds_it(self):
        # kernel-implementation.en.md#retained-data-frame: every actual is evaluated before any place takes its value
        source = ("probe:\n    group:\n        int: x\n        int: y\n        return: int\n        f:\n"
                  "            return: y\n        run:\n            return: f(x := 1, y := x + 1)\n    ---\n"
                  "    run:\n        int: v probe\\group\\run()\n        return\n")
        program = analyze([("t.lm2", source)], abi=ABI, entry="probe\\run", target_os="linux")
        with self.assertRaises(BootstrapError) as raised:
            validate_entry(program, resolve(program.roots[0], "probe\\run", program))
        self.assertEqual(raised.exception.message, "read of uninitialized place 'x'")

    def test_a_destination_in_an_actual_is_a_place_of_the_receiving_call(self):
        for statement, name in (("c.puts(s := \"x\")", "s"), ("size_t: m length(n := 3)", "n"),
                                ("c.printf(\"%d\", sizeof(n := 3))", "n"),
                                ("int: m probe\\Pair\\run(sizeof(n := 3))", "n"),
                                ("int: m probe\\Pair\\run(1 + (n := 2))", "n")):
            with self.subTest(statement):
                self.assertEqual(refusal(statement), f"unknown named argument {name!r}")

    def test_a_destination_in_an_actual_must_be_a_receiving_place(self):
        # a caller-side write, a graph place included, is a statement of its own before the call
        self.assertEqual(refusal("int: m probe\\Pair\\run(1 + (probe\\Rec\\x := 2))"),
                         "unknown named argument 'probe'")
        self.assertEqual(refusal("n := probe\\Pair\\run(a[1] += 1)"), "unknown named argument 'a'")
        self.assertEqual(refusal("int: m probe\\Pair\\run(1 + (probe\\Count\\run()\\x := 1))"),
                         RECEIVING_DESTINATION)
        self.assertEqual(refusal("n := probe\\Count\\run(1 + (u += 1))"), "read of uninitialized place 'u'")

    def test_an_assignment_to_a_bare_name_is_named_supply(self):
        # a compound too: it supplies its value, so the counter rules and double supply apply to it
        self.assertIsNone(refusal("n := probe\\Pair\\run(x += 1, 5)"))
        self.assertEqual(refusal("n := probe\\Pair\\run(y += 1, 5)"),
                         "positional actual follows a named actual outside the current position")
        self.assertEqual(refusal("n := probe\\Pair\\run(x += 1, x := 2)"), "argument supplied twice")
        # += opens no short form, so a semicolon after it ends a segment of two fields
        self.assertEqual(refusal("n := probe\\Pair\\run(11, y += 2; 1)"),
                         "a multi-field semicolon actual segment is outside the bootstrap subset")

    def test_a_colon_receiver_inside_an_arm_needs_bounds(self):
        # TERNARY_AND_SLICES 2: a colon receiver in either arm is written in parentheses
        self.assertIsNone(refusal("n := n ? (probe\\Count\\run: 1) : 2"))
        for statement in ("n := n ? probe\\Count\\run: 1 : 2", "n ? 1 : 2: n", "n := n ? 1 : probe\\Count\\run: 2"):
            with self.subTest(statement):
                self.assertEqual(refusal(statement), "a colon receiver inside a conditional arm needs parentheses")

    def test_a_colon_belongs_to_the_head_just_before_it(self):
        # grammar 4.1, as the clean graph holds it: a + b: x is a + b(x)
        for colon, compact in (("n := n + probe\\Pair\\run: 1", "n := n + probe\\Pair\\run(1)"),
                               ("n + probe\\Pair\\run: 1", "n + probe\\Pair\\run(1)"),
                               ("n := probe\\Pair\\run: 1", "n := probe\\Pair\\run(1)")):
            with self.subTest(colon):
                self.assertEqual(body(colon), body(compact))

    def test_a_conditional_head_is_judged_as_any_compound_head(self):
        for statement, message in (
                ("(n ? 1 : 2): n", "a number cannot be a call head"),
                ("(n ? probe\\Count\\run : probe\\Pair\\run): 1",
                 "a call head choosing between methods by name is outside the bootstrap subset; choose between "
                 "typed references"),
                ("n(1)", "a number cannot be a call head")):
            with self.subTest(statement):
                self.assertEqual(refusal(statement), message)

    def test_assignment_actuals_accept_space_and_comma_boundaries(self):
        for call in ("probe\\Pair\\run(x := 1, 2)", "probe\\Pair\\run(1 + x := 2, 3)"):
            with self.subTest(call):
                self.assertIsNone(refusal(f"n := {call}"))
                self.assertEqual(body(f"n := {call}"), body(f"n := {call.replace(', ', ' ')}"))

    def test_a_call_inside_an_actual_keeps_its_own_places(self):
        # the receiving places belong to the call whose actual is written, not to the methods that actual runs
        for statement in ("int: m probe\\Pair\\run(probe\\Count\\run())",
                          "int: m probe\\Pair\\run(probe\\Count\\run(1 + (k := 2)), y := 3)",
                          "int: m probe\\Count\\run(1 + (u := 5))"):
            with self.subTest(statement):
                self.assertIsNone(refusal(statement))

    def test_a_call_inside_sizeof_is_admitted_as_in_code(self):
        for call, message in (("probe\\Pair\\run(1 2 3)", "too many actual arguments"),
                              ("probe\\Pair\\run(z := 1)", "unknown named argument 'z'"),
                              ("probe\\Pair\\run(p)", "cannot supply @int to int")):
            with self.subTest(call):
                self.assertEqual(refusal(f"int: m {call}"), message)
                self.assertEqual(refusal(f"size_t: m sizeof({call})"), message)

    def test_a_grouped_callee_is_the_same_direct_call(self):
        for grouped, written in (("n := (probe\\Pair\\run)(41)", "n := probe\\Pair\\run(41)"),
                                 ("n := (c.abs)(41)", "n := c.abs(41)")):
            with self.subTest(grouped):
                self.assertEqual(body(grouped), body(written))

    def test_a_compound_assignment_is_admitted_as_its_operation(self):
        self.assertEqual(refusal("p += p"), ARITHMETIC)
        self.assertEqual(refusal("p += 1.5"), ARITHMETIC)
        self.assertEqual(refusal("n += p"), "operator has unsupported operand requirements")
        self.assertEqual(refusal("r += 1"), "operator has unsupported operand requirements")
        self.assertIsNone(refusal("p += 1"))


class RecordOrTree(unittest.TestCase):
    """The compiler and the flow check read one rule, syntax.literal_value: a literal value is a {type value} record,
    any other value keeps its tree (the author, 29 November)."""

    SOURCE = ("probe:\n    Keep:\n        int: minus -1\n        int: grouped (7)\n        int: sum 4 * 8\n"
              "        int: plus +1\n        @char: text \"abc\"\n    Box:\n        @char: s \"xy\"\n"
              "    return: int\n    run:\n        {statement}\n")

    def translated(self, statement):
        program = analyze([("t.lm2", self.SOURCE.format(statement=statement))], abi=ABI, entry="probe\\run",
                          target_os="linux")
        entry = resolve(program.roots[0], "probe\\run", program)
        validate_entry(program, entry)
        backend = Backend(program, ABI)
        backend.compile(entry, [])
        return backend, resolve(program.roots[0], "probe\\Keep", program)

    def test_literal_values_are_records_and_expressions_are_trees_for_both_passes(self):
        backend, keep = self.translated("return: 0")
        self.assertEqual({name: backend.terminal(field) for name, field in keep.fields.items()},
                         {"minus": True, "grouped": True, "sum": False, "plus": False, "text": True})
        for name in ("minus", "grouped"):
            with self.subTest(name):
                self.translated(f"return: probe\\Keep\\{name}")
        # the string given to the pointer `text` is a record to a [3]char array in the arena (PORT.md, the record rule of
        # 8 December; LMX_blog/2026-12-08-record-when-it-compiles.md): it is ready, and its element is read through the
        # record. The string of the Box instance is a record too, and its address is the one it was built with.
        self.translated("return: probe\\Keep\\text[1]")
        self.translated("Box: b\n        return: b\\s[0]")
        for name in ("sum", "plus"):
            with self.subTest(name), self.assertRaises(BootstrapError) as raised:
                self.translated(f"return: probe\\Keep\\{name}")
            self.assertEqual(raised.exception.message, f"read of uninitialized place {name!r}")



class VoidWords(unittest.TestCase):
    def test_a_void_place_and_a_procedure_have_their_own_words(self):
        for expression, message in (
                ("(cast: (int) \\h\\v)", "a void place has no value"),
                ("(cast: (int) Quiet\\step())", "a procedure has no value"),
                ("!Quiet\\step()", "a procedure has no value")):
            with self.subTest(expression):
                self.assertEqual(refusal(f"int: m ({expression})", HOLE_TEMPLATE), message)

if __name__ == "__main__":
    unittest.main()
