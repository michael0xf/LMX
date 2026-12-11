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
    def run_compare(self, base, new):
        with tempfile.TemporaryDirectory() as directory:
            base_path, new_path = Path(directory) / "base.json", Path(directory) / "new.json"
            base_path.write_text(json.dumps(base), encoding="utf-8")
            new_path.write_text(json.dumps(new), encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                status = compare.main([str(base_path), str(new_path)])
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
        self.assertIn("wall time, first start to last finish: base 240.00 s, new 180.00 s", text)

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

    def test_the_wall_time_falls_back_to_the_report_times(self):
        bare = {"startedUtc": "2026-12-10T20:00:00+00:00", "finishedUtc": "2026-12-10T20:00:30+00:00", "cases": []}
        self.assertEqual(compare.wall_seconds(bare), 30.0)


if __name__ == "__main__":
    unittest.main()
