"""const: on declarations, inputs and results (semantics 10; the author's semantics 9.3).

const protects a binding: the common write check refuses a write to it, while the value behind a protected reference
stays writable ("For a pointer, const prevents pointer replacement; immutable protects its target").  A qualified TYPE
is a distinct requirement.  The three uses taken from the former parser (selfbuild/src/l2src/p0_parser.lm2) are
lm_p0_node_kind_class_name (a const result), lm_p0_node_structure (a const record input, a cast to a const TYPE and a
const result) and lm_p0_index_is_line_start (const text and index inputs).
"""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from compiler import CONST_FIELD_PATH, Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from semantic import CONST_WRITE
from syntax import BootstrapError

DATA_MODEL = "llp64" if sys.platform == "win32" else "lp64"

USES = r"""probe:
    Names:
        const: int: kind
        return: const: @char
        class_name:
            if: kind = 1
                return: "frame"
            if: kind = 2
                return: "atom"
            return: "unknown"
    Node:
        int: kind 0
        @int: payload 0
    Read:
        const: @Node: p0_node
        return: const: @int
        payload_of:
            if: p0_node = 0 || p0_node\kind != 1
                return: 0
            return: (cast: (const: @int) p0_node\payload)
    Text:
        const: @char: text
        const: size_t: index
        return: int
        starts_line:
            if: index = 0U
                return: 1
            return: text[index - 1U] = '\n' || text[index - 1U] = '\r'
    Spaces:
        const: @char: text
        const: size_t: count
        return: size_t
        skipped:
            # the former parser advances its text input; a const binding is not advanced, so a local is
            @char: at text
            size_t: left count
            while: left != 0U && \at = ' '
                at := at + 1
                left--
            return: count - left
    Echo:
        const: int: x
        return: int
        pass:
            return: Doubled\run(x)
    Doubled:
        const: int: x
        return: int
        run:
            return: x * 2
    return: int
    run:
        const: int: limit 10
        const(size_t: two 2U; size_t: three 3U)
        const: int: a 1; int: b 2
        const:
            @char: word "ab\ncd"
            @char: other
        if: limit != 10 || two + three != 5U || a + b != 3
            return: 1
        @char: name Names\class_name(2)
        if: name[0] != 'a'
            return: 2
        Node: leaf
        int: slot 7
        leaf\kind := 1
        leaf\payload := @slot
        const: @int: got Read\payload_of(@leaf)
        if: got = 0 || \got != 7
            return: 3
        if: Text\starts_line(word, three) != 1 || Text\starts_line(word, two) != 0
            return: 4
        if: Spaces\skipped("   x" 4U) != 3U || Echo\pass(21) != 42
            return: 5
        # the value behind a const binding stays writable
        \got := 8
        const: []int: cells [1 2 3]
        cells[1] := 5
        const: Node: kept
        kept\kind := 9
        if: slot != 8 || cells[1] != 5 || kept\kind != 9
            return: 6
        return: 0
"""

REFUSALS = r"""probe:
    Take:
        const: int: x 5
        return: int
        write:
            {inner}
            return: x
    Name:
        const: @char: text
        return: int
        skip:
            text := text + 1
            return: 0
    D:
        const: int: stored 4
    return: int
    run:
        const: int: limit 10
        const: []int: cells [1 2 3]
        int: free 0
        {statement}
        return: 0
"""

SIGNATURES = r"""probe:
    Doubled:
        const: int: x
        return: int
        run:
            return: x * 2
    Plain:
        int: x 0
        return: int
    Qualified:
        const: int: x
        return: int
    PlainSig :: Plain
    QualifiedSig :: Qualified
    return: int
    run:
        @{signature}: f @probe\Doubled\run
        return: f(21) - 42
"""


def translated(source: str) -> str:
    """The C of a probe through the passes of the command line: the model, the flow check and the compiler."""
    abi = NumericABI.for_model(DATA_MODEL)
    program = analyze([("t.lm2", source)], abi=abi, entry="probe\\run", target_os="linux")
    entry = resolve(program.roots[0], "probe\\run", program)
    validate_entry(program, entry)
    return Backend(program, abi).compile(entry, [])


class ConstTests(unittest.TestCase):
    def refused(self, message: str, statement: str, inner: str = "int: unused 0"):
        with self.assertRaisesRegex(BootstrapError, re.escape(message)):
            translated(REFUSALS.format(statement=statement, inner=inner))

    def native(self, c_code: str):
        gcc = shutil.which("gcc")
        if not gcc:
            self.fail("gcc is unavailable; native verification was not run")
        output = ROOT / "build2/lmx_dev/bootstrap-tests"
        output.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=output, prefix="lmx-const-") as work:
            source, binary = Path(work) / "program.c", Path(work) / "program"
            source.write_text(c_code, encoding="utf-8")
            built = subprocess.run([gcc, "-std=c99", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
                                    str(source), "-o", str(binary)], capture_output=True, text=True, check=False)
            self.assertEqual(built.returncode, 0, built.stderr)
            self.assertNotIn("qualifier", built.stderr)
            run = subprocess.run([str(binary)], capture_output=True, text=True, timeout=30, check=False)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_const_places_are_read_passed_on_and_written_behind(self):
        self.native(translated(USES))

    def test_a_write_to_a_const_binding_is_refused_by_the_common_check(self):
        for statement in ("limit := 2", "limit += 2", "limit++", "--limit", "\\(@limit) := 2", "cells := cells"):
            with self.subTest(statement=statement):
                self.refused(CONST_WRITE, statement)

    def test_an_input_is_not_written_by_its_method_or_by_an_actual(self):
        self.refused(CONST_WRITE, "Take\\write(1)", inner="x := 2")
        # a compound actual supplies the formal by reading and writing it (semantics 6.1.3)
        self.refused(CONST_WRITE, "free := Take\\write(x += 1)")
        # a plain named actual only supplies it
        translated(REFUSALS.format(statement="free := Take\\write(x := 3)", inner="int: unused 0"))
        self.refused(CONST_WRITE, "Name\\skip(\"ab\")")

    def test_the_address_of_a_const_cell_is_not_supplied_to_a_writable_pointer(self):
        self.refused("cannot supply @const int to @int", "@int: p @limit")

    def test_a_const_declaration_is_not_reached_past_its_written_record(self):
        self.refused(CONST_FIELD_PATH, "free := probe\\D\\stored")

    def test_each_argument_of_const_is_a_const_local(self):
        # semantics 9.3.4; grammar 24: `;` terminates the current short form, so const: goes on with int: n 2
        for declarations in ("const(int: m 1; int: n 2)", "const: int: m 1; int: n 2"):
            for write in ("m := 3", "n := 3"):
                with self.subTest(declarations=declarations, write=write):
                    self.refused(CONST_WRITE, declarations + "\n        " + write)
            translated(REFUSALS.format(statement=declarations + "\n        free := m + n", inner="int: unused 0"))

    def test_a_qualified_type_is_a_distinct_requirement(self):
        qualified = translated(SIGNATURES.format(signature="QualifiedSig"))
        self.assertIn("lm_type_target(e, \"const\"", qualified)
        self.native(qualified)
        with self.assertRaisesRegex(BootstrapError, "cannot supply"):
            translated(SIGNATURES.format(signature="PlainSig"))

    def test_the_line_and_call_forms_give_one_graph_that_keeps_const(self):
        data = "probe:\n    D:\n{form}    return: int\n    run:\n        return: 0\n"
        forms = ("        const: int: a 1; int: b 2\n", "        const(int: a 1; int: b 2)\n")
        outputs = [translated(data.format(form=form)) for form in forms]
        self.assertEqual(outputs[0], outputs[1])
        self.assertIn("lm_intern(e, \"const\")", outputs[0])


if __name__ == "__main__":
    unittest.main()
