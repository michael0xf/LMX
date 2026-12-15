"""Two TYPE group blocks at one level inside one method: the head of a CODE block with a system TYPE spelling is a TYPE,
not a member name to consume (01 section 4). The base refused the first such head with `multiple 'size_t' Structures
require an indexed selection`; the fixed completion pass reads the head as the TYPE.

Native checks cover translation, C compilation with -Werror and the run. Occurrence-numbered selection `size_t\\(2)name`
is not supported by this bootstrap (the path step is refused as `a path step needs a name`), so it has no test here.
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
ENTRY = "Probe\\run"
DATA_MODEL = "llp64" if sys.platform == "win32" else "lp64"

# Two size_t blocks in one method, read through the group path: the regression shape from the base trigger.
TWO_BLOCKS_CALLED = """include: "<stddef.h>"

Probe:
    return: int
    run:
        result :int Probe\\group_side\\check()
        return: result
    group_side:
        return: int
        check:
            size_t:
                root_id := 2U
                child_id := 3U
            size_t:
                first := 4U
                second := 5U
            if: root_id + child_id + first + second != 14U
                return: 1
            return: 0
"""

# The Clock shape of kernel-3 clock.lm2: a relative path `size_t\\half()` from a method of the same Structure into its
# `size_t:` method group. The path starts with a system TYPE spelling and is a path step, not a TYPE place.
CLOCK_SHAPE = """include: "<stddef.h>"

Probe:
    return: int
    run:
        return: Probe\\Clock\\check()
    Clock:
        return: int
        size_t:
            return: size_t
            now:
                return: 3U
            half:
                return: 5U
        check:
            if: size_t\\half() != 5U
                return: 1
            return: 0
"""

# A bare path to a field of a repeated block is refused: no occurrence was chosen.
BARE_REPEATED_PATH = TWO_BLOCKS_CALLED.replace(
    "            if: root_id + child_id + first + second != 14U\n                return: 1\n",
    "            if: size_t\\first != 0U\n                return: 1\n",
)


class TypeGroupBlockTests(unittest.TestCase):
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
        self.temporary = tempfile.TemporaryDirectory(dir=output, prefix="lmx-type-group-")
        self.addCleanup(self.temporary.cleanup)
        self.work = Path(self.temporary.name)

    def run_process(self, argv, *, timeout=60):
        return subprocess.run(
            [str(arg) for arg in argv], cwd=self.work, text=True,
            encoding="utf-8", errors="replace", capture_output=True, timeout=timeout, check=False,
        )

    def write_probe(self, source: str) -> Path:
        path = self.work / "probe.lm2"
        path.write_text(source, encoding="utf-8", newline="\n")
        return path

    def translate(self, probe: Path, output: Path):
        argv = [sys.executable, "-B", BOOTSTRAP, probe, "--entry", ENTRY, "--data-model", DATA_MODEL, "-o", output]
        return self.run_process(argv)

    def test_two_size_t_blocks_in_one_method_translate_compile_and_run(self):
        probe = self.write_probe(TWO_BLOCKS_CALLED)
        output = self.work / "program.c"
        translated = self.translate(probe, output)
        self.assertEqual(translated.returncode, 0, f"LMX to C translation failed\n{translated.stdout}\n{translated.stderr}")
        self.assertTrue(output.is_file(), "Successful translation did not publish C")
        executable = self.work / "program"
        compiled = self.run_process([
            self.gcc, "-std=c99", "-Wall", "-Wextra", "-Werror=implicit-function-declaration", output, "-o", executable,
        ])
        self.assertEqual(compiled.returncode, 0, f"C compilation failed\n{compiled.stdout}\n{compiled.stderr}")
        executed = self.run_process([executable])
        # 0: both blocks hold the written values (2+3+4+5 = 14); 1: a value differs.
        self.assertEqual(executed.returncode, 0, f"native run failed\n{executed.stdout}\n{executed.stderr}")

    def test_relative_path_into_a_same_structure_group_translates_compiles_and_runs(self):
        probe = self.write_probe(CLOCK_SHAPE)
        output = self.work / "clock.c"
        translated = self.translate(probe, output)
        self.assertEqual(translated.returncode, 0, f"LMX to C translation failed\n{translated.stdout}\n{translated.stderr}")
        executable = self.work / "clock"
        compiled = self.run_process([
            self.gcc, "-std=c99", "-Wall", "-Wextra", "-Werror=implicit-function-declaration", output, "-o", executable,
        ])
        self.assertEqual(compiled.returncode, 0, f"C compilation failed\n{compiled.stdout}\n{compiled.stderr}")
        executed = self.run_process([executable])
        self.assertEqual(executed.returncode, 0, f"native run failed\n{executed.stdout}\n{executed.stderr}")

    def test_bare_path_to_a_repeated_block_field_is_refused_and_publishes_nothing(self):
        probe = self.write_probe(BARE_REPEATED_PATH)
        output = self.work / "refused.c"
        translated = self.translate(probe, output)
        self.assertNotEqual(translated.returncode, 0, "a bare path to a repeated block field must be refused")
        self.assertIn("multiple 'size_t' Structures require an indexed selection", translated.stdout + translated.stderr)
        self.assertFalse(output.exists(), "a refused translation must not publish C")


if __name__ == "__main__":
    unittest.main()
