"""Test the proc sampler with a synthetic process tree; no compiler is run."""

import tempfile
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sample_memory as sampler


class SamplerTest(unittest.TestCase):
    def make_process(self, proc, pid, parent, args, *, pss=9, start=123, state="S"):
        path = proc / str(pid)
        path.mkdir()
        fields = [state, str(parent), *["0"] * 17, str(start)]
        (path / "stat").write_text(f"{pid} (name with spaces) {' '.join(fields)}")
        if args is not None:
            (path / "cmdline").write_bytes(b"\0".join(a.encode() for a in args) + b"\0")
        (path / "status").write_text("VmHWM: 20 kB\nVmRSS: 10 kB\nThreads: 1\n")
        if pss is not None:
            (path / "smaps_rollup").write_text(f"Rss: 10 kB\nPss: {pss} kB\nAnonymous: 8 kB\n")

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
            self.make_process(proc, 10, 1, ["/bin/python", "check_kernel_draft.py"])
            self.make_process(proc, 11, 10, ["/usr/bin/tcc", str(case / "translated.c")])
            self.make_process(proc, 12, 11, ["/usr/bin/ld", str(case / "program")])
            self.make_process(proc, 13, 1, ["/usr/bin/tcc", str(case / "translated.c")], pss=90)
            self.make_process(proc, 14, 10, ["/opt/adapter/loader-check"])
            self.make_process(proc, 15, 10, None, pss=90, state="Z")
            row = sampler.sample(proc, 10, root, log)
            self.assertTrue(row["checkerAlive"])
            self.assertEqual(row["checkerStartTicks"], 123)
            self.assertEqual([p["pid"] for p in row["processes"]], [10, 11, 12, 14])
            self.assertEqual(row["processes"][1]["role"], "tcc")
            self.assertEqual(row["processes"][2]["case"], "lower_draft")
            self.assertEqual(row["processes"][2]["cBytes"], 3)
            self.assertTrue(row["processes"][2]["compilerTree"])
            self.assertEqual(row["processes"][3]["role"], "other")
            self.assertEqual(row["treePssBytes"], 36 * 1024)
            self.assertEqual(row["compilerTreePssBytes"], 18 * 1024)
            self.assertEqual(row["missingPssPids"], [])
            self.assertFalse(sampler.sample(proc, 10, root, log, checker_start=124)["checkerAlive"])

    def test_captures_tree_before_report_is_announced_and_exposes_missing_pss(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proc = root / "proc"
            proc.mkdir()
            (proc / "meminfo").write_text("")
            self.make_process(proc, 10, 1, ["/bin/python", "check_kernel_draft.py"])
            compiler = Path("/opt/compiler/custom-name")
            self.make_process(proc, 11, 10, [str(compiler)], pss=None)
            self.make_process(proc, 12, 10, None, pss=5)
            log = root / "not-written-yet"
            row = sampler.sample(proc, 10, root, log, compiler)
            self.assertIsNone(row["runDirectory"])
            self.assertEqual(row["treePssBytes"], 14 * 1024)
            self.assertEqual(row["processes"][1]["role"], "compiler")
            self.assertEqual(row["missingPssPids"], [11])
            self.assertEqual(row["processes"][2]["Pss"], 5)

            summary = sampler.new_summary(0.5, root / "samples.jsonl", 10, compiler)
            sampler.record_sample(summary, row)
            sampler.record_sample(summary, {**row, "treePssBytes": 11 * 1024, "missingPssPids": [],
                                            "compilerTreePssBytes": 3 * 1024})
            sampler.record_sample(summary, {"checkerAlive": False})
            self.assertEqual(summary["treePeakPss"]["bytes"], 14 * 1024)
            self.assertEqual(summary["treePeakPss"]["missingPssPids"], [11])
            self.assertEqual(summary["compilerTreePeakPss"]["bytes"], 3 * 1024)
            self.assertEqual(summary["processPeakRssBytes"]["compiler"], 20 * 1024)
            self.assertEqual((summary["samples"], summary["incompleteSamples"]), (2, 1))
            self.assertTrue(summary["checkerExitObserved"])

    def test_distinguishes_p5_from_normal_execution(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proc = root / "proc"
            proc.mkdir()
            (proc / "meminfo").write_text("")
            run = root / "build/kernel-draft/verification-p5"
            log = root / "check.log"
            log.write_text(f"Report: {run / 'report.json'}\n")
            self.make_process(proc, 10, 1, ["/bin/python", "check_kernel_draft.py"])
            self.make_process(proc, 11, 10, [str(run / "lower_case/program")])
            self.make_process(proc, 12, 10, [str(run / "lower_case/program")])
            (proc / "12/environ").write_bytes(b"LMX_LOWER_OUT=program.c\0")
            row = sampler.sample(proc, 10, root, log)
            self.assertEqual([p["role"] for p in row["processes"]], ["checker", "test", "p5"])
            summary = sampler.new_summary(1, root / "samples.jsonl", 10, None)
            sampler.record_sample(summary, row)
            self.assertEqual(summary["processPeakRssBytes"]["p5"], 20 * 1024)
            self.assertEqual(summary["processPeakRssBytes"]["test"], 20 * 1024)

    def test_rejects_report_outside_checkout_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            log = root / "check.log"
            log.write_text("Report: /tmp/other/report.json\n")
            with self.assertRaises(ValueError):
                sampler.report_run(log, root)

    def test_report_follows_selected_tree_and_rejects_other_or_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            log = root / "check.log"
            draft = root / "build/kernel-draft/verification-old/report.json"
            new = root / "build/kernel-2/verification-new/report.json"
            for path in (draft, new):
                path.parent.mkdir(parents=True)
                path.write_text("{}")
            log.write_text(f"Report: {new}\n")
            self.assertEqual(sampler.report_run(log, root, "lmx-dev/kernel-2"), new.parent)
            with self.assertRaises(ValueError):
                sampler.report_run(log, root)
            log.write_text(f"Report: {draft}\n")
            with self.assertRaises(ValueError):
                sampler.report_run(log, root, "lmx-dev/kernel-2")
            self.assertEqual(sampler.report_run(log, root), draft.parent)
            summary = sampler.new_summary(0.5, root / "samples.jsonl", 10, None, "lmx-dev/kernel-2")
            self.assertEqual(summary["treeRoot"], "lmx-dev/kernel-2")
            alias = root / "build/kernel-2/alias"
            try:
                alias.symlink_to(draft.parent, target_is_directory=True)
            except OSError as error:
                self.skipTest(f"symlinks unavailable: {error}")
            log.write_text(f"Report: {alias / 'report.json'}\n")
            with self.assertRaises(ValueError):
                sampler.report_run(log, root, "lmx-dev/kernel-2")


if __name__ == "__main__":
    unittest.main()
