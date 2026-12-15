"""The operand of the prefix @ and the TYPE forms around it (K3-GATE-P-DISCOVER, stop 2 of ParserServiceCheck\\run).

01-LMX-rules section 7: the address of the result of a whole path is written `@(p\\field)`; the parentheses only delimit the
operand of the prefix @. In a VALUE place `go :@Sig @(worker\\run)` is therefore the reference to the method and
`p :@int @(S\\x)` is the address of the field. In a TYPE place `@(N)` is a pointer-depth count (TYPE_DECLARATION_FORMS
section 6), so `cast: (@A\\B) x` is the pointer to A\\B and `cast: (@(A\\B)) x` is a size that is not a static integer.
The sources below are checked natively: translated, compiled with gcc and run; the values come from the written programs.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
BOOTSTRAP = ROOT / "lmx-dev/bootstrap/bootstrap.py"
ENTRY = "probe\\run"
DATA_MODEL = "llp64" if sys.platform == "win32" else "lp64"

METHOD_ADDRESS = """probe:
    worker:
        a :int
        return: int
        run:
            return: a
    Sig :: @(worker)
    API:
        go :@Sig @(worker\\run)
    Seen:
        via_method :int 0
    run:
        methods :@API @API
        Seen\\via_method := methods\\go(5)
"""

FIELD_ADDRESS = """probe:
    S:
        x :int 7
    Seen:
        via_field :int 0
        written :int 0
    run:
        p :@int @(S\\x)
        Seen\\via_field := p@
        p@ := 9
        Seen\\written := S\\x
"""

COMPUTED_OPERAND = FIELD_ADDRESS.replace("@(S\\x)", "@(S\\x + 1)")

CAST_TYPE = """probe:
    Calls:
        Body:
            n :int 3
    Seen:
        read :int 0
    run:
        raw :@byte (cast: (@byte) @(Calls\\Body))
        back :@Calls\\Body (cast: (@Calls\\Body) raw)
        Seen\\read := back\\n
"""

CAST_SIZE = CAST_TYPE.replace("(cast: (@Calls\\Body) raw)", "(cast: (@(Calls\\Body)) raw)")

DEPTH_COUNT = """probe:
    Seen:
        deep :int 0
    run:
        v :int 4
        p :@int @v
        q :@(2)int @p
        Seen\\deep := q@@
"""


class AddressGroupOperandTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not BOOTSTRAP.is_file():
            raise RuntimeError(f"Bootstrap translator is unavailable: {BOOTSTRAP}")
        cls.gcc = shutil.which("gcc")
        if not cls.gcc:
            raise RuntimeError("gcc is unavailable; native verification was not run")

    def setUp(self):
        output = ROOT / "build/lmx_dev/bootstrap-tests"
        output.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=output, prefix="lmx-address-group-")
        self.addCleanup(self.temporary.cleanup)
        self.work = Path(self.temporary.name)

    def run_process(self, argv):
        return subprocess.run([str(arg) for arg in argv], cwd=self.work, text=True, encoding="utf-8", errors="replace",
                              capture_output=True, timeout=60, check=False)

    def translate(self, text, observed):
        source = self.work / "probe.lm2"
        source.write_text(text, encoding="utf-8")
        argv = [sys.executable, "-B", BOOTSTRAP, source, "--entry", ENTRY, "--data-model", DATA_MODEL, "-o", self.work / "program.c"]
        for name in observed:
            argv.extend(["--observe", f"probe\\Seen\\{name}"])
        return self.run_process(argv)

    def native(self, text, expected):
        translated = self.translate(text, expected)
        self.assertEqual(translated.returncode, 0, f"translation failed\nstderr:\n{translated.stderr}")
        executable = self.work / ("program.exe" if sys.platform == "win32" else "program")
        compiled = self.run_process([self.gcc, "-std=c99", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
                                     self.work / "program.c", "-o", executable])
        self.assertEqual(compiled.returncode, 0, f"C compilation failed\nstderr:\n{compiled.stderr}")
        executed = self.run_process([executable])
        self.assertEqual(executed.returncode, 0, f"native execution failed\nstdout:\n{executed.stdout}\nstderr:\n{executed.stderr}")
        self.assertEqual(executed.stderr, "")
        self.assertEqual(executed.stdout.splitlines(), [f"probe\\Seen\\{name}={value}" for name, value in expected.items()])

    def refused(self, text, observed):
        translated = self.translate(text, observed)
        self.assertNotEqual(translated.returncode, 0, "the program was translated")
        self.assertFalse((self.work / "program.c").exists(), "a refused translation published C")
        return translated.stderr

    # the VALUE place: the parentheses delimit the operand of the prefix @

    def test_the_address_of_a_method_in_parentheses_is_the_reference_to_that_method(self):
        self.native(METHOD_ADDRESS, {"via_method": 5})

    def test_the_address_of_a_data_field_in_parentheses_is_the_address_of_that_field(self):
        self.native(FIELD_ADDRESS, {"via_field": 7, "written": 9})

    def test_the_operand_in_parentheses_must_still_be_a_path(self):
        # `@(S\x + 1)` is the address of a computed value: no place, so it is still refused
        self.assertIn("address requires an addressable place", self.refused(COMPUTED_OPERAND, ["via_field", "written"]))

    # the TYPE place: `@A\B` is a pointer to A\B and `@(N)` counts pointer levels

    def test_a_cast_to_a_qualified_pointer_type_is_written_without_parentheses(self):
        self.native(CAST_TYPE, {"read": 3})

    def test_a_parenthesized_qualified_name_in_a_cast_type_is_a_size_and_is_refused(self):
        self.assertIn("a TYPE size must be a static integer expression", self.refused(CAST_SIZE, ["read"]))

    def test_a_number_in_parentheses_after_the_at_is_a_pointer_depth(self):
        self.native(DEPTH_COUNT, {"deep": 4})


if __name__ == "__main__":
    unittest.main()
