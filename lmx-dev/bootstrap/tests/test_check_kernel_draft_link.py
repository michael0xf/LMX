"""Pure checks of the per-case link table of the kernel draft driver: the compiler command of a linked case and of an
ordinary case, and the SHA-256 of each linked source in the inventory. No compiler is run."""

import hashlib
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_kernel_draft as checker

PROBE = "lmx-dev/kernel-3/tests/watchdog_join.c"
WRAPS = ("-pthread", "-Wl,--wrap=pthread_create,--wrap=pthread_join,--wrap=free")


class LinkedCaseTest(unittest.TestCase):
    def test_the_case_is_registered_with_its_entry(self):
        self.assertEqual(checker.CASES["executor_watchdog"], "ExecutorCheck\\watchdog\\run")

    def test_an_ordinary_case_keeps_the_command_it_had(self):
        argv = checker.compile_argv(("cc",), ("-std=c99",), "w/program.c", "w/program", ("-lm",), "executor")
        self.assertEqual(argv, ["cc", "-std=c99", "w/program.c", "-o", "w/program", "-lm"])
        self.assertFalse(any("wrap" in part for part in argv))

    def test_the_linked_case_gets_its_source_before_the_output_and_its_flags_after_the_link_flags(self):
        argv = checker.compile_argv(("cc",), ("-std=c99",), "w/program.c", "w/program", ("-lm",), "executor_watchdog")
        probe = str(checker.ROOT / PROBE)
        self.assertEqual(argv, ["cc", "-std=c99", "w/program.c", probe, "-o", "w/program", "-lm", *WRAPS])

    def test_the_wrappers_stay_with_their_own_case(self):
        for name in checker.CASES:
            if name == "executor_watchdog":
                continue
            argv = checker.compile_argv(("cc",), (), "w/p.c", "w/p", (), name)
            self.assertFalse(any(part.startswith("-Wl,--wrap") for part in argv), name)

    def test_the_linked_source_sha_is_recorded_for_the_case(self):
        expected = hashlib.sha256((checker.ROOT / PROBE).read_bytes()).hexdigest()
        self.assertEqual(checker.linked_inventory("executor_watchdog"), {PROBE: expected})
        self.assertEqual(checker.linked_inventory("executor"), {})

    def test_changing_the_linked_source_changes_the_inventory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "lmx-dev/kernel-3/tests").mkdir(parents=True)
            source = root / PROBE
            shutil.copyfile(checker.ROOT / PROBE, source)
            with mock.patch.object(checker, "ROOT", root):
                before = checker.linked_inventory("executor_watchdog")
                source.write_bytes(source.read_bytes() + b"\n/* changed */\n")
                after = checker.linked_inventory("executor_watchdog")
            self.assertNotEqual(before, after)
            self.assertEqual(after[PROBE], hashlib.sha256(source.read_bytes()).hexdigest())


if __name__ == "__main__":
    unittest.main()
