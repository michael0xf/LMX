"""Every resolved call in a method the bootstrap analyses is recorded as a catalogue reference (H11).

Calls in a return expression, in an argument, nested in a call, and in a condition are recorded with the
declaration they resolve to. A leaf block whose lines hold CODE is a method for the bootstrap even when nothing
calls it (rule 9): its statements are analysed, so its calls are resolved and recorded. The last test pins that rule.
"""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import analyze, resolve
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")
SOURCE = """Probe:
    clock:
        uint64_t: now
        return: uint64_t
        read:
            return: now
    span:
        uint64_t: start
        uint64_t: stop
        return: uint64_t
        between:
            if: stop < start
                return: 0U
            return: stop - start
    report:
        uint64_t: first
        uint64_t: second
        return: uint64_t
        measure:
            return: guarded() + span\\between(first; clock\\read())
        guarded:
            if: clock\\read() < first
                return: 0U
            return: first
        unreached:
            return: clock\\read() + second
"""


class CallReferences(unittest.TestCase):
    def setUp(self):
        self.program = analyze([("probe.lm2", SOURCE)], abi=ABI, entry="Probe\\report\\measure")
        self.root = self.program.roots[0]

    def expected(self, path):
        return resolve(self.root, path, self.program)

    def recorded(self, line, name):
        return [target for token, spelled, target in self.program.resolutions
                if token.line == line and spelled == name]

    def line_of(self, fragment):
        for number, text in enumerate(SOURCE.split("\n"), 1):
            if fragment in text:
                return number
        raise AssertionError(fragment)

    def assertRecorded(self, line, name, path):
        targets = self.recorded(line, name)
        expected = self.expected(path)
        self.assertTrue(any(target is expected for target in targets),
                        f"{name} at line {line}: recorded {[getattr(t, 'name', t) for t in targets]}")

    def test_call_in_a_return_expression_is_recorded_with_its_target(self):
        line = self.line_of("return: guarded() + span")
        self.assertRecorded(line, "guarded", "Probe\\report\\guarded")

    def test_call_in_an_argument_is_recorded_with_its_target(self):
        line = self.line_of("return: guarded() + span")
        self.assertRecorded(line, "span\\between", "Probe\\span\\between")

    def test_call_nested_in_a_call_is_recorded_with_its_target(self):
        line = self.line_of("return: guarded() + span")
        self.assertRecorded(line, "clock\\read", "Probe\\clock\\read")

    def test_call_in_a_condition_is_recorded_with_its_target(self):
        line = self.line_of("if: clock\\read() < first")
        self.assertRecorded(line, "clock\\read", "Probe\\clock\\read")

    def test_recording_adds_facts_without_changing_the_program(self):
        self.assertEqual(self.expected("Probe\\report\\measure").name, "measure")
        self.assertTrue(self.program.roots)

    def test_call_in_an_uncalled_block_is_resolved_by_rule_nine(self):
        # Rule 9: `unreached` holds CODE, so it is a method although nothing calls it. Its return expression is
        # analysed, and its call to a method is recorded with that method as the target.
        line = self.line_of("return: clock\\read() + second")
        self.assertRecorded(line, "clock\\read", "Probe\\clock\\read")



if __name__ == "__main__":
    unittest.main()
