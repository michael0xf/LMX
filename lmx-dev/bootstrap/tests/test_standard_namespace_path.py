"""The standard namespace `sys.` and `math.` in a written path (K3-GATE-P-DISCOVER, stop 3 of ParserServiceCheck\\run).

01-LMX-rules section 12 writes the standard namespace with a dot: `sys.fromLmx(x)`. A head `sys.name` (likewise `math.name`) denotes
the member `name` of that namespace and the rest of the path is an ordinary path (`sys.c\\callback`). When the closure defines the
package `sys` (kernel/sys.lm2 declares fromLmx and toLmx under it), that package is the namespace, so `sys.a\\b` resolves, is marked
as reached and gets its frame exactly like `sys\\a\\b`. The foreign doors `c.` and `py.` are not namespaces, and `G.x` for any other
package G stays refused. One helper, syntax.standard_path, gives every pass the parts of such a path.
The programs are checked natively: translated, compiled with gcc and run; the values come from the written programs.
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
sys.path.insert(0, str(BOOTSTRAP.parent))
ENTRY = "probe\\run"
DATA_MODEL = "llp64" if sys.platform == "win32" else "lp64"

# the package of the kernel's own build, as kernel/sys.lm2 has it: DATA (operand, return) of the group and one method per operator
SYS_PACKAGE = """sys:
    operand :int
    return: int
    fromLmx:
        if: operand = 0
            return: 0
        return: operand + 1
    toLmx:
        return: operand * 2
"""

# a member group of the package: `a` holds the DATA and the method `b`
SYS_NESTED = """sys:
    a:
        operand :int
        return: int
        b:
            return: operand + 1
"""

OTHER_PACKAGE = SYS_PACKAGE.replace("sys:", "G:", 1)


def caller(call: str, include: str = "") -> str:
    return f"""{include}probe:
    Seen:
        got :int 0
    run:
        Seen\\got := {call}
"""


class StandardNamespacePathTests(unittest.TestCase):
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
        self.temporary = tempfile.TemporaryDirectory(dir=output, prefix="lmx-standard-namespace-")
        self.addCleanup(self.temporary.cleanup)
        self.work = Path(self.temporary.name)

    def run_process(self, argv):
        return subprocess.run([str(arg) for arg in argv], cwd=self.work, text=True, encoding="utf-8", errors="replace",
                              capture_output=True, timeout=60, check=False)

    def translate(self, *texts):
        inputs = []
        for number, text in enumerate(texts):
            path = self.work / f"part{number}.lm2"
            path.write_text(text, encoding="utf-8")
            inputs.append(path)
        argv = [sys.executable, "-B", BOOTSTRAP, *inputs, "--entry", ENTRY, "--data-model", DATA_MODEL,
                "--observe", "probe\\Seen\\got", "-o", self.work / "program.c"]
        return self.run_process(argv)

    def native(self, *texts, expected):
        translated = self.translate(*texts)
        self.assertEqual(translated.returncode, 0, f"translation failed\nstderr:\n{translated.stderr}")
        executable = self.work / ("program.exe" if sys.platform == "win32" else "program")
        compiled = self.run_process([self.gcc, "-std=c99", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
                                     self.work / "program.c", "-o", executable])
        self.assertEqual(compiled.returncode, 0, f"C compilation failed\nstderr:\n{compiled.stderr}")
        executed = self.run_process([executable])
        self.assertEqual(executed.returncode, 0, f"native execution failed\nstdout:\n{executed.stdout}\nstderr:\n{executed.stderr}")
        self.assertEqual(executed.stderr, "")
        self.assertEqual(executed.stdout.splitlines(), [f"probe\\Seen\\got={expected}"])

    def refused(self, *texts):
        translated = self.translate(*texts)
        self.assertNotEqual(translated.returncode, 0, "the program was translated")
        self.assertFalse((self.work / "program.c").exists(), "a refused translation published C")
        return translated.stderr

    # the package of the closure is the namespace: the dot and the backslash name the same method

    def test_a_dotted_call_of_the_package_sys_runs_the_method_like_the_backslash_call(self):
        self.native(SYS_PACKAGE, caller("sys.fromLmx(4)"), expected=5)
        self.native(SYS_PACKAGE, caller("sys\\fromLmx(4)"), expected=5)

    def test_the_second_operator_of_the_package_takes_the_same_route(self):
        self.native(SYS_PACKAGE, caller("sys.toLmx(4)"), expected=8)
        self.native(SYS_PACKAGE, caller("sys\\toLmx(4)"), expected=8)

    def test_a_dotted_head_is_followed_by_an_ordinary_path(self):
        # `sys.a\\b`: the member a of the namespace, then the member b of a by the backslash
        self.native(SYS_NESTED, caller("sys.a\\b(4)"), expected=5)
        self.native(SYS_NESTED, caller("sys\\a\\b(4)"), expected=5)

    # what the helper does not change

    def test_a_dot_after_another_package_is_still_refused(self):
        self.assertIn("unexpected dot before a designator", self.refused(OTHER_PACKAGE, caller("G.fromLmx(4)")))

    def test_a_c_door_is_not_a_namespace(self):
        self.native(caller("c.abs(-7)", 'include: "<stdlib.h>"\n'), expected=7)

    def test_without_the_package_the_dotted_operator_is_outside_the_subset(self):
        self.assertIn("outside the bootstrap subset", self.refused(caller("sys.fromLmx(4)")))

    # the one helper

    def test_standard_path_reads_only_the_dot_after_a_standard_namespace_head(self):
        from syntax import standard_path
        for written, parts in {
            "sys.fromLmx": "sys\\fromLmx",
            "sys.a\\b": "sys\\a\\b",
            "sys.c\\callback": "sys\\c\\callback",
            "math.cos": "math\\cos",
            "sys\\fromLmx": "sys\\fromLmx",        # the backslash form is already the path
            "sys": "sys",
            "G.fromLmx": "G.fromLmx",              # another head: unchanged, the lexer refuses it before this
            "c.puts": "c.puts",                    # a foreign door
            "`sys.x`": "`sys.x`",                  # an exact identifier keeps its spelling
            "system.x": "system.x",
        }.items():
            with self.subTest(written):
                self.assertEqual(standard_path(written), parts)


if __name__ == "__main__":
    unittest.main()
