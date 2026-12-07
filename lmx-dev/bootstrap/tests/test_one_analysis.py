"""One analysis, one verdict: the operand of sizeof is admitted exactly as the same expression in CODE."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from compiler import Backend
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError

ABI = NumericABI.for_model("lp64")

TEMPLATE = """probe:
    Rec:
        int: x 0
    Quiet:
        step:
            return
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


def refusal(statement):
    program = analyze([("t.lm2", TEMPLATE.format(statement=statement))], abi=ABI, entry="probe\\run",
                      target_os="linux")
    entry = resolve(program.roots[0], "probe\\run", program)
    try:
        Backend(program, ABI).compile(entry, [])
    except BootstrapError as error:
        return error.message
    return None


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
                ("1 := n", "assignment requires a writable place")):
            with self.subTest(expression):
                self.assertEqual(refusal(f"int: m ({expression})"), message)
                self.assertEqual(refusal(f"size_t: m sizeof({expression})"), message)

    def test_an_admitted_sizeof_operand_is_accepted(self):
        for expression in ("p - p", "p + n", "p && n", "n := 5", "\\p", "a[1]"):
            with self.subTest(expression):
                self.assertIsNone(refusal(f"size_t: m sizeof({expression})"))

    def test_a_compound_assignment_is_admitted_as_its_operation(self):
        self.assertEqual(refusal("p += p"), ARITHMETIC)
        self.assertEqual(refusal("p += 1.5"), ARITHMETIC)
        self.assertEqual(refusal("n += p"), "operator has unsupported operand requirements")
        self.assertEqual(refusal("r += 1"), "operator has unsupported operand requirements")
        self.assertIsNone(refusal("p += 1"))


if __name__ == "__main__":
    unittest.main()
