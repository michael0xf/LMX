"""Test the proc sampler with a synthetic process tree; no compiler is run."""

import tempfile
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sample_memory as sampler


class SamplerTest(unittest.TestCase):
    def test_numeric_fields_do_not_treat_non_numeric_values_as_memory(self):
        value = sampler.numeric_fields(
            "Rss: 1024 kB\nPss: 512 kB\nName: sample\nSwap: unknown\n",
            {"Rss", "Pss", "Swap"},
        )
        self.assertEqual(value, {"Rss": 1024, "Pss": 512})

    def test_descendants_do_not_include_unrelated_processes(self):
        self.assertEqual(sampler.descendants(10, {10: 1, 11: 10, 12: 11, 13: 2}), {10, 11, 12})

    def test_checker_and_compiler_belong_to_run_but_unrelated_process_does_not(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proc = root / "proc"
            proc.mkdir()
            (proc / "meminfo").write_text("MemAvailable: 4096 kB\nSwapFree: 100 kB\n")
            run = root / "build/kernel-draft/verification-test"
            case = run / "lower_draft"
            case.mkdir(parents=True)
            (case / "translated.c").write_bytes(b"abc")
            log = root / "check.log"
            log.write_text(f"Report: {run / 'report.json'}\n")
            processes = [
                (10, 1, ["/bin/python", "check_kernel_draft.py"]),
                (11, 10, ["/usr/bin/gcc", str(case / "translated.c")]),
                (12, 11, ["/usr/lib/gcc/cc1", str(case / "translated.c")]),
                (13, 1, ["/usr/lib/gcc/cc1", str(case / "translated.c")]),
            ]
            for pid, parent, args in processes:
                path = proc / str(pid)
                path.mkdir()
                (path / "stat").write_text(f"{pid} (name with spaces) S {parent} 0 0")
                (path / "cmdline").write_bytes(b"\0".join(a.encode() for a in args) + b"\0")
                (path / "status").write_text("VmHWM: 20 kB\nVmRSS: 10 kB\nThreads: 1\n")
                (path / "smaps_rollup").write_text("Rss: 10 kB\nPss: 9 kB\nAnonymous: 8 kB\n")
            row = sampler.sample(proc, 10, root, log)
            self.assertTrue(row["checkerAlive"])
            self.assertEqual([p["pid"] for p in row["processes"]], [10, 11, 12])
            self.assertEqual(row["processes"][2]["case"], "lower_draft")
            self.assertEqual(row["processes"][2]["cBytes"], 3)
            self.assertEqual(row["processes"][2]["Pss"], 9)
            (proc / "10/stat").write_text("10 (checker) Z 1 0 0")
            self.assertFalse(sampler.sample(proc, 10, root, log)["checkerAlive"])

    def test_rejects_report_outside_checkout_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            log = root / "check.log"
            log.write_text("Report: /tmp/other/report.json\n")
            with self.assertRaises(ValueError):
                sampler.report_run(log, root)


if __name__ == "__main__":
    unittest.main()
