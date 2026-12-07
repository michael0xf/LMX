"""A member path through a pointer removes exactly one level; `@x` is a pointer to x in every pass.

Decisions of 7 December 2026 (design/plan-first-item/GENERAL-FORM-BOOTSTRAP.md#pass-disagreements): `p\\field` selects a
field of the record p points to, a deeper pointer needs an explicit prefix `\\` for each extra level (L2 section 18,
semantics 11.4 and 12.1.6).  The compiler, the flow analysis and DATA completion read one rule (model.member_owner,
model.c_member_base) through semantic.analyse.
"""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from completion import CompletionTyping
from flow import Context, FlowTyping, _Analysis
from model import Type, analyze, c_member_base, member_owner, resolve
from semantic import Result, analyse
from syntax import lex, parse_expression
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")


BOOTSTRAP = Path(__file__).resolve().parents[1] / "bootstrap.py"

SOURCE = """probe:
    box:
        int: x 1
    reach:
        @box: p
        return: int
        one:
            return: p\\x
    twice:
        @@box: pp
        return: int
        bad:
            return: pp\\x
        good:
            return: (\\pp)\\x
    runner:
        @box: single @box
        return: int
        run:
            return: twice\\{method}(@single)
"""

INT = Type("scalar", "int")


def program_and_record():
    program = analyze([("probe.lm2", SOURCE.format(method="good"))], abi=ABI, entry="probe\\runner\\run", target_os="linux")
    box = resolve(program.roots[0], "probe\\box", program)
    return program, box, Type("record", "box", box)


def path_of(text):
    return parse_expression(lex(text))


class OneLevelRule(unittest.TestCase):
    def test_member_owner_removes_at_most_one_pointer_level(self):
        program, box, record = program_and_record()
        self.assertIs(member_owner(record), box)
        self.assertIs(member_owner(Type("pointer", "", record)), box)
        self.assertIsNone(member_owner(Type("pointer", "", Type("pointer", "", record))))
        self.assertIsNone(member_owner(INT))
        self.assertIsNone(member_owner(None))

    def test_array_levels_are_not_pointer_levels(self):
        program, box, record = program_and_record()
        array = Type("array", "[]", record, (2,))
        self.assertIs(member_owner(array), box)
        self.assertIs(member_owner(Type("pointer", "", array)), box)
        self.assertIsNone(member_owner(Type("pointer", "", Type("array", "[]", Type("pointer", "", record), (2,)))))

    def test_c_member_base_removes_at_most_one_pointer_level(self):
        native = Type("c", "timespec")
        self.assertEqual(c_member_base(native), native)
        self.assertEqual(c_member_base(Type("pointer", "", native)), native)
        self.assertIsNone(c_member_base(Type("pointer", "", Type("pointer", "", native))))
        self.assertIsNone(c_member_base(INT))
        self.assertIsNone(c_member_base(None))


class EveryPassReadsTheRule(unittest.TestCase):
    def test_flow_types_one_level_and_leaves_two_unknown(self):
        program, box, record = program_and_record()
        analysis = _Analysis(program)
        method = resolve(program.roots[0], "probe\\runner\\run", program)
        environment = FlowTyping(analysis, Context(method))
        expression = path_of("p\\x")
        one = environment.path(expression, lambda: Result(Type("pointer", "", record)))
        two = environment.path(expression, lambda: Result(Type("pointer", "", Type("pointer", "", record))))
        self.assertEqual(one.type, INT)
        self.assertIsNone(two.type)

    def test_flow_places_a_c_member_through_one_pointer_only(self):
        program, box, record = program_and_record()
        analysis = _Analysis(program)
        method = resolve(program.roots[0], "probe\\runner\\run", program)
        environment = FlowTyping(analysis, Context(method))
        native = Type("c", "timespec")
        seconds = environment.path(path_of("t\\tv_sec"), lambda: Result(Type("pointer", "", native)))
        self.assertEqual(seconds.type, Type("c", "time_t"))
        deeper = environment.path(path_of("t\\tv_sec"), lambda: Result(Type("pointer", "", Type("pointer", "", native))))
        self.assertIsNone(deeper.type)

    def test_completion_types_one_level_and_leaves_two_unknown(self):
        program, box, record = program_and_record()
        method = resolve(program.roots[0], "probe\\runner\\run", program)
        environment = CompletionTyping(program, lambda owner, name: owner.fields.get(name), method)
        expression = path_of("p\\x")
        one = environment.path(expression, lambda: Result(Type("pointer", "", record)))
        two = environment.path(expression, lambda: Result(Type("pointer", "", Type("pointer", "", record))))
        self.assertEqual(one.type, INT)
        self.assertIsNone(two.type)


class AddressOf(unittest.TestCase):
    class Names:
        abi = ABI

        def __init__(self, types):
            self.types = types

        def name(self, expr):
            return Result(self.types.get(expr.value))

        def path(self, expr, base):
            return Result()

        def type_from(self, tokens):
            return None

        def call(self, expr):
            return Result()

        def admits(self, expected, result):
            return None

    def test_address_of_is_a_pointer_to_the_operand_in_the_shared_analysis(self):
        names = self.Names({"x": INT})
        self.assertEqual(analyse(names, path_of("@x")).type, Type("pointer", "", INT))
        self.assertEqual(analyse(names, path_of("@@x")).type, Type("pointer", "", Type("pointer", "", INT)))
        self.assertIsNone(analyse(names, path_of("@missing")).type)

    def test_completion_does_not_read_address_of_as_the_place_itself(self):
        program, box, record = program_and_record()
        method = resolve(program.roots[0], "probe\\runner\\run", program)
        environment = CompletionTyping(program, lambda owner, name: owner.fields.get(name), method)
        address = analyse(environment, path_of("@single")).type
        self.assertEqual((address.kind, address.target.kind), ("pointer", "pointer"))
        self.assertIs(member_owner(address.target), box)


class Translation(unittest.TestCase):
    def translate(self, method):
        root = Path(__file__).resolve().parents[3] / "build2/lmx_dev/bootstrap-tests"
        root.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root, prefix="lmx-levels-") as temporary:
            work = Path(temporary)
            (work / "probe.lm2").write_text(SOURCE.format(method=method), encoding="utf-8")
            argv = [sys.executable, "-B", str(BOOTSTRAP), str(work / "probe.lm2"), "--entry", "probe\\runner\\run",
                    "--data-model", "lp64", "--target-os", "linux", "-o", str(work / "out.c")]
            process = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
            return process, (work / "out.c").is_file()

    def test_an_explicit_prefix_reaches_a_record_through_two_pointers(self):
        process, written = self.translate("good")
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertTrue(written)

    def test_a_path_through_two_pointers_is_refused_with_the_rule(self):
        process, written = self.translate("bad")
        self.assertNotEqual(process.returncode, 0)
        self.assertIn("removes one pointer level", process.stderr)   # the flow analysis refuses first, with the same rule
        self.assertFalse(written)


if __name__ == "__main__":
    unittest.main()
