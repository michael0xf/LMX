"""compare_reports.py on two small synthetic reports: the differences, the totals, the wall time, exit status."""
from __future__ import annotations

import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import compare_reports as compare  # noqa: E402


def case(name, result, exit_code, translate, compile_s, execute_s, started, finished, **extra):
    record = {"case": name, "result": result,
              "translation": {"seconds": translate, "processPeakRssMb": 1140.5},
              "compilation": {"durationSeconds": compile_s, "exitCode": 0,
                              "memory": {"peakRssMb": 812.0, "raisedHighWaterMark": True}},
              "execution": {"durationSeconds": execute_s, "exitCode": exit_code},
              "startedUtc": started, "finishedUtc": finished,
              "artifacts": {"c": {"bytes": 7868053, "sha256": "x"}},
              "cComposition": {"bodyBytes": 1773826, "numericArrayBytes": 4476995, "restBytes": 1617232,
                               "totalBytes": 7868053}}
    record.update(extra)
    return record


BASE = {"result": "failed", "startedUtc": "2026-12-10T20:00:00+00:00", "finishedUtc": "2026-12-10T20:10:00+00:00",
        "cases": [
            case("A", "passed", 0, 10.0, 5.0, 3.0, "2026-12-10T20:00:00+00:00", "2026-12-10T20:01:00+00:00"),
            case("B", "failed", 1, 20.0, 6.0, 4.0, "2026-12-10T20:01:00+00:00", "2026-12-10T20:03:00+00:00"),
            case("C", "passed", 0, 7.0, 2.0, 1.0, "2026-12-10T20:03:00+00:00", "2026-12-10T20:04:00+00:00")]}

NEW = {"result": "failed", "startedUtc": "2026-12-10T21:00:00+00:00", "finishedUtc": "2026-12-10T21:06:00+00:00",
       "cases": [
           case("A", "passed", 0, 8.0, 5.0, 3.0, "2026-12-10T21:00:00+00:00", "2026-12-10T21:01:00+00:00"),
           case("B", "passed", 0, 9.0, 6.0, 4.0, "2026-12-10T21:01:00+00:00", "2026-12-10T21:02:00+00:00"),
           case("D", "passed", 0, 5.0, 2.0, 1.0, "2026-12-10T21:02:00+00:00", "2026-12-10T21:03:00+00:00")]}


class CompareReportsTests(unittest.TestCase):
    def run_compare(self, base, new, *options):
        with tempfile.TemporaryDirectory() as directory:
            base_path, new_path = Path(directory) / "base.json", Path(directory) / "new.json"
            base_path.write_text(json.dumps(base), encoding="utf-8")
            new_path.write_text(json.dumps(new), encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                status = compare.main([str(base_path), str(new_path), *options])
            return out.getvalue(), status

    def test_every_difference_is_marked_and_the_exit_status_is_one(self):
        text, status = self.run_compare(BASE, NEW)
        self.assertEqual(status, 1)
        self.assertIn("B", text)
        self.assertIn("result: failed -> passed", text)
        self.assertIn("exit code: 1 -> 0", text)
        self.assertIn("missing: in the base run only", text)
        self.assertIn("missing: in the new run only", text)
        self.assertIn("4 difference(s)", text)

    def test_identical_reports_have_no_difference_and_exit_zero(self):
        text, status = self.run_compare(BASE, copy.deepcopy(BASE))
        self.assertEqual(status, 0)
        self.assertIn("0 difference(s)", text)
        self.assertNotIn("->", text.split("STAGE SECONDS")[0])

    def test_totals_and_wall_time(self):
        text, _ = self.run_compare(BASE, NEW)
        self.assertIn("TOTAL", text)
        # base translate: 10 + 20 + 7 = 37.00; new: 8 + 9 + 5 = 22.00
        self.assertIn("37.00 / 22.00", text)
        # base compile 13.00, new compile 13.00; execute base 8.00, new 8.00
        self.assertIn("13.00 / 13.00", text)
        # base: 20:00 to 20:04 = 240 s; new: 21:00 to 21:03 = 180 s
        self.assertIn("wall time, whole report: base 600.00 s, new 360.00 s", text)

    def test_c_bytes_composition_and_peaks_are_printed(self):
        text, _ = self.run_compare(BASE, NEW)
        self.assertIn("C BYTES AND COMPOSITION", text)
        self.assertIn("7868053 / 7868053", text)
        self.assertIn("PEAK MEMORY", text)
        self.assertIn("1140.50 / 1140.50", text)

    def test_a_report_without_composition_or_memory_says_so(self):
        bare = {"result": "passed", "cases": [{"case": "A", "result": "passed", "execution": {"exitCode": 0}}]}
        text, status = self.run_compare(bare, copy.deepcopy(bare))
        self.assertEqual(status, 0)
        self.assertIn("no C bytes or composition", text)
        self.assertIn("no peak memory", text)

    def test_wall_time_is_known_before_cases_have_individual_clocks(self):
        bare = {"startedUtc": "2026-12-10T20:00:00+00:00", "finishedUtc": "2026-12-10T20:00:30+00:00", "cases": []}
        self.assertEqual(compare.wall_seconds(bare), 30.0)

    def test_case_times_cannot_replace_a_missing_batch_start(self):
        partial = copy.deepcopy(BASE)
        del partial["startedUtc"]
        self.assertIsNone(compare.wall_seconds(partial))

    def test_same_outputs_checks_both_hashes_for_every_case(self):
        old = copy.deepcopy(BASE)
        for row in old["cases"]:
            row["artifacts"] = {"c": {"sha256": "a" * 64}, "manifest": {"sha256": "b" * 64}}
        new = copy.deepcopy(old)
        self.assertEqual(self.run_compare(old, new, "--same-outputs")[1], 0)
        new["cases"][0]["artifacts"]["manifest"]["sha256"] = "c" * 64
        del new["cases"][1]["artifacts"]["c"]
        text, status = self.run_compare(old, new, "--same-outputs")
        self.assertEqual(status, 1)
        self.assertIn("manifest: " + "b" * 64, text)
        self.assertIn("c: missing or invalid SHA-256", text)
        self.assertEqual(self.run_compare(old, new)[1], 0)

    def test_incomparable_coverage_and_stale_report_cannot_match(self):
        old = copy.deepcopy(BASE)
        old.update(target={"targetOs": "linux", "dataModel": "lp64"},
                   sanitizers={"enabled": True, "options": ["address", "undefined"]})
        new = copy.deepcopy(old)
        new["target"]["dataModel"] = "llp64"
        new["sanitizers"]["options"].pop()
        new["cases"].reverse()
        new.update(cancelled=True, stale=True)
        text, status = self.run_compare(old, new)
        self.assertEqual(status, 1)
        for reason in ("report target", "sanitizer coverage", "case order", "cancelled", "stale"):
            self.assertIn(reason, text)

    def test_duplicate_and_empty_case_lists_do_not_establish_a_match(self):
        for cases in ([], [BASE["cases"][0], BASE["cases"][0]]):
            with self.subTest(count=len(cases)), self.assertRaises(ValueError):
                compare.compare({"cases": cases}, BASE)

    def test_compiler_and_program_exits_are_distinct(self):
        new = copy.deepcopy(BASE)
        failed = new["cases"][1]
        failed.pop("execution")
        failed["compilation"]["exitCode"] = 1
        text, status = self.run_compare(BASE, new)
        self.assertEqual(status, 1)
        self.assertIn("only one run reached the program", text)

    def test_lowered_cases_have_separate_artifacts_and_stages(self):
        old = {"result": "passed", "cases": [{
            "case": "base", "result": "passed", "artifacts": {
                "c": {"sha256": "a" * 64}, "manifest": {"sha256": "b" * 64},
            },
        }], "lowered": [{
            "case": "base", "result": "passed", "artifacts": {"c": {"sha256": "c" * 64}},
            "lowering": {"exitCode": 0, "durationSeconds": 37.0},
        }]}
        self.assertEqual(self.run_compare(old, copy.deepcopy(old), "--same-outputs")[1], 0)
        changed = copy.deepcopy(old)
        changed["lowered"][0]["lowering"]["exitCode"] = 2
        text, status = self.run_compare(old, changed)
        self.assertEqual(status, 1)
        self.assertIn("lowered base", text)
        self.assertIn("lowering: stage state or exit code differs", text)
        self.assertIn("37.00 / 37.00", text)
        changed["lowered"].clear()
        self.assertIn("missing: in the base run only", self.run_compare(old, changed)[0])

    def test_toolchain_control_requires_completed_stages_and_matching_inputs(self):
        base = {
            "target": {"targetOs": "linux", "dataModel": "lp64"},
            "result": "passed", "stale": False, "inputsBeforeSha256": "c" * 64,
            "finishedUtc": "2026-12-11T13:00:00+00:00",
            "compiler": {"family": "gcc", "profile": "checked", "underlying": {"sha256": "a" * 64}},
            "sanitizers": {"enabled": True, "options": ["address", "undefined"]},
            "cases": [{
                "case": "base", "result": "passed", "stale": False, "expectedExitCode": 0,
                "service": {"execution": "completed", "exitCode": 0},
                "compilation": {"execution": "completed", "exitCode": 0},
                "execution": {"execution": "completed", "exitCode": 0},
            }],
            "lowered": [{
                "case": "c_call_one_actual", "result": "passed", "stale": False, "expectedExitCode": 7,
                "lowering": {"execution": "completed", "exitCode": 0},
                "compilation": {"execution": "completed", "exitCode": 0},
                "execution": {"execution": "completed", "exitCode": 7},
            }],
        }
        new = copy.deepcopy(base)
        new["compiler"] = {"family": "tcc", "profile": "fast", "underlying": {"sha256": "b" * 64}}
        new["sanitizers"] = {"enabled": False, "options": []}
        self.assertEqual(self.run_compare(base, new, "--toolchain-control")[1], 0)
        self.assertNotEqual(self.run_compare(base, new)[1], 0)
        new["inputsBeforeSha256"] = "d" * 64
        new["lowered"][0]["compilation"]["execution"] = "timeout"
        text, status = self.run_compare(base, new, "--toolchain-control")
        self.assertEqual(status, 1)
        self.assertIn("input snapshot SHA-256", text)
        self.assertIn("new lowered c_call_one_actual: compilation did not complete", text)


if __name__ == "__main__":
    unittest.main()
