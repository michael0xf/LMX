"""K3-BOOT-DATA-TYPE-GROUP: a variable group in DATA (a system TYPE head whose children are simple declarations) is a group of
the owner's frame variables. Its names are reached by plain name and by path (S\\size_t\\first), take named actuals of the
owner's methods in written order, and are read and written as places of the owner's frame. A group that holds methods
(`size_t:` with `half:`) stays a method group and is still called as M\\size_t\\half().

The pure checks need no compiler; the native check translates, compiles with gcc and runs the program.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import analyze
from numeric import NumericABI

ROOT = Path(__file__).resolve().parents[3]
BOOTSTRAP = ROOT / "lmx-dev/bootstrap/bootstrap.py"
ABI = NumericABI.for_model("lp64")
DATA_MODEL = "llp64" if sys.platform == "win32" else "lp64"
ENTRY = "Probe\\run"

MODULE = (
    "Mod:\n"
    "    return: int\n"
    "    int:\n"
    "        first := 0U\n"
    "        last := 0U\n"
    "    size_t: pair := 1U, extra := 2U\n"
    "    step:\n"
    "        first := first + 1U\n"
    "        return: (cast: (int) first)\n"
    "    size_t:\n"
    "        return: size_t\n"
    "        half:\n"
    "            zero :size_t 0U\n"
    "            return: (zero - 1U) / 2U + 1U\n"
    "        ---\n"
)

PROBE = (
    "Probe:\n"
    "    return: int\n"
    "    run:\n"
    "        if: Mod\\step(first := 3U) != 4\n"
    "            return: 1\n"
    "        if: Mod\\step(first := 10U) != 11\n"
    "            return: 2\n"
    "        if: Mod\\size_t\\half() = 0U\n"
    "            return: 3\n"
    "        if: Mod\\int\\last != 0U\n"
    "            return: 4\n"
    "        if: Mod\\pair != 1U\n"
    "            return: 5\n"
    "        return: 0\n"
)


class VariableGroupPureTests(unittest.TestCase):
    """The shape of the analysed scopes, without a compiler."""

    def scopes(self):
        program = analyze([("mod.lm2", MODULE), ("probe.lm2", PROBE)], abi=ABI, target_os="linux", entry="Probe\\run")
        return {scope.path: scope for scope in program.scopes}

    def test_block_group_of_declarations_is_a_variable_group(self):
        scopes = self.scopes()
        group = scopes[("Mod", "int")]
        self.assertTrue(group.variable)
        self.assertFalse(group.is_method)

    def test_block_group_names_are_fields_of_the_owner_in_written_order(self):
        owner = self.scopes()[("Mod",)]
        self.assertEqual(list(owner.fields)[:2], ["first", "last"])
        self.assertIs(owner.fields["first"].scope, owner)

    def test_group_keeps_the_same_fields_for_paths(self):
        scopes = self.scopes()
        group = scopes[("Mod", "int")]
        self.assertEqual(list(group.fields), ["first", "last"])
        self.assertIs(group.fields["first"], scopes[("Mod",)].fields["first"])

    def test_method_group_is_not_a_variable_group(self):
        scopes = self.scopes()
        group = scopes[("Mod", "size_t")]
        self.assertFalse(group.variable)
        self.assertIn("half", group.children)


class VariableGroupNativeTests(unittest.TestCase):
    """Translate, compile with gcc and run the program; the exit code names the first failed check."""

    @classmethod
    def setUpClass(cls):
        cls.gcc = shutil.which("gcc")
        if not cls.gcc:
            raise unittest.SkipTest("gcc is unavailable; native verification was not run")

    def setUp(self):
        output = ROOT / "build/lmx_dev/bootstrap-tests"
        output.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=output, prefix="lmx-variable-group-")
        self.addCleanup(self.temporary.cleanup)
        self.work = Path(self.temporary.name)
        (self.work / "mod.lm2").write_text(MODULE, encoding="utf-8", newline="\n")
        (self.work / "probe.lm2").write_text(PROBE, encoding="utf-8", newline="\n")

    def run_process(self, argv, *, env=None):
        return subprocess.run([str(arg) for arg in argv], cwd=self.work, text=True, encoding="utf-8",
                              errors="replace", capture_output=True, timeout=60, check=False, env=env)

    def test_block_and_inline_variable_groups_run_natively(self):
        output = self.work / "program.c"
        translated = self.run_process([sys.executable, "-B", BOOTSTRAP, "mod.lm2", "probe.lm2", "--entry", ENTRY,
                                       "--data-model", DATA_MODEL, "-o", output])
        self.assertEqual(translated.returncode, 0, f"translation failed\n{translated.stdout}\n{translated.stderr}")
        executable = self.work / "program"
        compiled = self.run_process([self.gcc, "-std=c99", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
                                     output, "-o", executable])
        self.assertEqual(compiled.returncode, 0, f"C compilation failed\n{compiled.stderr}")
        executed = self.run_process([executable], env=os.environ.copy())
        self.assertEqual(executed.returncode, 0,
                         f"a check failed (exit names it: 1 step, 2 second actual, 3 method group, 4 path, 5 inline group)\n"
                         f"stdout:\n{executed.stdout}\nstderr:\n{executed.stderr}")


if __name__ == "__main__":
    unittest.main()
