"""Source-to-C check for the demand of a DATA default.

No compiler or native program is run here.  The fixture's four return-code
checks need a separate coordinated native execution to establish their result.
"""

from pathlib import Path
import re
import sys
import unittest

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))

from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI


FIXTURE = TESTS / "fixtures" / "m1_data_default_demand.lm2"
ENTRY = "Probe\\Verify\\run"
ABI = NumericABI.for_model("lp64")


def function_body(c_text, name):
    header = re.search(r"\b" + re.escape(name) + r"\([^;{}]*\)\s*\{", c_text)
    if header is None:
        raise AssertionError(f"generated definition missing: {name}")
    start = header.end()
    depth = 1
    for offset in range(start, len(c_text)):
        if c_text[offset] == "{":
            depth += 1
        elif c_text[offset] == "}":
            depth -= 1
            if depth == 0:
                return c_text[start:offset]
    raise AssertionError(f"unclosed generated definition: {name}")


class M1DataDefaultDemand(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = FIXTURE.read_text(encoding="utf-8")
        cls.program = analyze([(str(FIXTURE), source)], abi=ABI,
                              target_os="linux", entry=ENTRY)
        root = cls.program.roots[0]
        cls.entry = resolve(root, ENTRY, cls.program)
        validate_entry(cls.program, cls.entry)
        cls.backend = Backend(cls.program, ABI)
        cls.c_text = cls.backend.compile(cls.entry, [])
        cls.worker = resolve(root, "Probe\\Worker\\run", cls.program)
        cls.mark = resolve(root, "Probe\\Actions\\mark", cls.program)
        cls.default = resolve(root, "Probe\\Actions\\f", cls.program)

    def test_both_effect_methods_are_in_the_generated_program(self):
        for method in (self.worker, self.mark, self.default):
            with self.subTest(method=method.path):
                self.assertIn(method, self.program.methods)
                function_body(self.c_text, "body_" + self.backend.name(method))
                function_body(self.c_text, "call_" + self.backend.name(method))

    def test_default_call_is_inside_read_branch_after_mark(self):
        b = self.backend
        worker = self.worker.parent
        field = worker.fields["a"]
        fill = "fill_" + b.name(worker) + "_" + b.field_name(field)
        body = function_body(self.c_text, "body_" + b.name(self.worker))
        fill_body = function_body(self.c_text, fill)
        mark = "invoke_complete_" + b.name(self.mark) + "("
        default = "invoke_complete_" + b.name(self.default) + "("
        self.assertEqual(body.count(mark), 1)
        self.assertNotIn(default, body)
        self.assertEqual(fill_body.count(default), 1)
        self.assertEqual(body.count(fill + "("), 1)
        self.assertRegex(body, r"(?s)" + re.escape(mark) + r".*?if\s*\([^\n]*\)\s*\{"
                         + r"[^{}]*" + re.escape(fill) + r"\(")
        self.assertIn("ready_" + b.field_name(field), body)

    def test_four_calls_distinguish_omitted_and_supplied_zero(self):
        body = function_body(self.c_text, "body_" + self.backend.name(self.entry))
        worker_call = re.escape("invoke_" + self.backend.name(self.worker))
        calls = re.findall(worker_call + r"\(e,\s*([01]),\s*([^,]+),\s*([01]),", body)
        self.assertEqual([(a, b) for a, _, b in calls], [("0", "1"), ("0", "1")])
        complete = re.escape("invoke_complete_" + self.backend.name(self.worker))
        supplied = re.findall(complete + r"\(e,\s*(v_\d+),\s*(v_\d+),", body)
        self.assertEqual(len(supplied), 2)
        # Both supplied calls pass a real zero value with the presence bit set.
        zeros = set(re.findall(r"int\s+(v_\d+)\s*=\s*0;", body))
        self.assertTrue(all(value in zeros for value, _ in supplied))


if __name__ == "__main__":
    unittest.main()
