"""The form gate of stage 0 (design/stage-0/PLAN.md section 3): built from its L2 sources and run on its samples, on
src/, on the kernel draft and on its own sources.  Each expected line follows from the instruction (0.8) and the
sample that breaks it.  On Linux the gate is built with the address and undefined-behaviour sanitizers.
"""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
GATE = ROOT / "lmx-dev/gate"
KERNEL = ROOT / "lmx-dev/kernel-draft/kernel"
SOURCES = [GATE / "records.lm2", GATE / "lexer.lm2", GATE / "rules.lm2", GATE / "gate.lm2",
           KERNEL / "thread_tls.lm2", KERNEL / "counts.lm2", KERNEL / "memory.lm2", KERNEL / "platform.lm2"]
WINDOWS = sys.platform == "win32"
TARGET = ("llp64", "win") if WINDOWS else ("lp64", "linux")
SANITIZERS = [] if WINDOWS else ["-g", "-fsanitize=address,undefined", "-fno-sanitize-recover=undefined"]

DEFINITION = "0.8 row 1: a definition headed fn or sub"
THREE = "0.8 row 1: call with three arguments"
SUFFIXED = "0.8 row 2: a type constructor after its base"
SEPARATE = "0.8 row 2: a pointer with a type word before its value"
CAST = "0.8 row 2: a cast to a type written after its base"
PRIVATE = "0.8 row 3: the receiver private"
PREDEF = "0.8 row 4: a predef of a header"
GENERATED = "0.8 row 4: a .lm1, .c or .h file"
CARRIER = "0.8 row 5: a carrier of the ban list: "
FIXED = "0.8 row 6: a fixed extent without a # fixed: reason"
ROOT_ARENA = "gate row 7: a root-level declaration of KernelArena (a process-global arena)"

REFUSED = {
    "row1_definitions.lm2": [
        (3, DEFINITION), (5, DEFINITION), (8, CARRIER + "fncall"), (8, "0.8 row 1: the call word fncall"),
        (9, THREE), (10, THREE), (11, THREE), (15, "0.8 row 1: the path step data\\ and no declared data"),
        (16, THREE), (17, DEFINITION)],
    "row2_type_forms.lm2": [
        (4, SUFFIXED), (5, SUFFIXED), (6, SUFFIXED), (7, SEPARATE), (8, SEPARATE), (9, CAST), (10, CAST)],
    "row3_private.lm2": [(3, PRIVATE), (5, PRIVATE)],
    "row4_predef.lm2": [(2, PREDEF), (5, PREDEF)],
    "row5_carriers.lm2": [
        (4, CARRIER + "lmx_ids"), (5, CARRIER + "lmx_code_load"), (6, CARRIER + "LMX_WALK_OP_CALL"),
        (7, CARRIER + "reset_gen"), (8, CARRIER + "LmxOp")],
    "row6_extents.lm2": [(4, FIXED), (5, FIXED), (6, FIXED), (7, FIXED), (8, FIXED)],
    "row7_root_arena.lm2": [(6, ROOT_ARENA)],
    "row7_root_arena_forms.lm2": [(2, ROOT_ARENA), (3, ROOT_ARENA), (4, ROOT_ARENA)],
}


class FormGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        gcc = shutil.which("gcc")
        if not gcc:
            raise RuntimeError("gcc is unavailable; native verification was not run")
        output = ROOT / "build2/lmx_dev/bootstrap-tests"
        output.mkdir(parents=True, exist_ok=True)
        cls.temporary = tempfile.TemporaryDirectory(dir=output, prefix="lmx-gate-")
        cls.work = Path(cls.temporary.name)
        source = cls.work / "gate.c"
        translated = subprocess.run(
            [sys.executable, "-B", str(ROOT / "lmx-dev/bootstrap/bootstrap.py"), *map(str, SOURCES),
             "--entry", "Gate\\run\\main", "--data-model", TARGET[0], "--target-os", TARGET[1], "-o", str(source)],
            capture_output=True, text=True, timeout=600)
        if translated.returncode:
            raise RuntimeError("the gate does not translate:\n" + translated.stderr)
        cls.gate = cls.work / "gate"
        compiled = subprocess.run(
            [gcc, "-std=c99", "-Wall", "-Werror=implicit-function-declaration", *SANITIZERS, str(source), "-o",
             str(cls.gate), "-lm", "-lpthread"], capture_output=True, text=True, timeout=600)
        if compiled.returncode:
            raise RuntimeError("the gate does not compile:\n" + compiled.stderr)

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def run_gate(self, root, **variables):
        environment = {name: value for name, value in os.environ.items() if not name.startswith("LMX_GATE_")}
        if root is not None:
            environment["LMX_GATE_ROOT"] = str(root)
        environment.update(variables)
        process = subprocess.run([str(self.gate)], cwd=ROOT, env=environment, capture_output=True, text=True,
                                 encoding="utf-8", errors="replace", timeout=600)
        self.assertNotIn("Sanitizer", process.stderr, process.stderr)
        return process.returncode, process.stdout.splitlines()

    def test_every_refused_sample_is_named_line_by_line(self):
        root = "lmx-dev/gate/samples/refused"
        expected = [f"{root}/{name}:{line}: {row}" for name, findings in sorted(REFUSED.items())
                    for line, row in findings]
        self.assertEqual(self.run_gate(root), (1, expected))

    def test_legal_forms_near_the_rows_pass(self):
        self.assertEqual(self.run_gate("lmx-dev/gate/samples/accepted"), (0, []))

    def test_src_and_the_kernel_draft_pass(self):
        for root in ("src", "lmx-dev/kernel-draft"):
            with self.subTest(root=root):
                self.assertEqual(self.run_gate(root), (0, []))

    def test_the_gate_passes_its_own_sources(self):
        with tempfile.TemporaryDirectory(dir=self.work) as copy:
            for source in GATE.glob("*.lm2"):
                shutil.copy(source, copy)
            self.assertEqual(self.run_gate(copy), (0, []))

    def test_files_by_name_and_a_literal_left_open(self):
        with tempfile.TemporaryDirectory(dir=self.work) as root:
            deep = Path(root) / "deep"
            deep.mkdir()
            for path in (Path(root) / "c.lm1", deep / "a.c", deep / "b.h"):
                path.write_text("", encoding="utf-8")
            (Path(root) / "README.md").write_text("fn: lmx_ids\n", encoding="utf-8")
            (Path(root) / "open.lm2").write_text('Sample:\n    run:\n        @char: s "open\n', encoding="utf-8")
            expected = [f"{root}/c.lm1:1: {GENERATED}", f"{root}/deep/a.c:1: {GENERATED}",
                        f"{root}/deep/b.h:1: {GENERATED}",
                        f"{root}/open.lm2:3: 0.8: a literal or a block is left open"]
            self.assertEqual(self.run_gate(root), (1, expected))

    def test_a_check_that_cannot_be_made_is_not_a_pass(self):
        missing = self.work / "missing"
        self.assertEqual(self.run_gate(None)[0], 2)
        self.assertEqual(self.run_gate(missing)[0], 2)
        self.assertEqual(self.run_gate("src", LMX_GATE_BANNED=str(missing))[0], 2)


if __name__ == "__main__":
    unittest.main()
