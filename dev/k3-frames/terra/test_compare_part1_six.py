import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from compare_part1_six import compare


HERE = Path(__file__).parent


class ComparePart1SixTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.baseline = json.loads((HERE / "d1-part1-baseline.json").read_text(encoding="utf-8"))
        self.head = "a" * 40
        state = lambda: {"head": {"exitCode": 0, "stdout": self.head},
                         "changes": {"exitCode": 0, "stdout": ""}}
        self.report = {"stale": False, "cancelled": False, "runId": "synthetic", "cases": [],
                       "gitBefore": state(), "gitAfter": state()}
        for name, expected in self.baseline["cases"].items():
            if name == "lower_run":
                text = "".join(f"=== run\n{item}\nexpected 0\nnot lowered\n" for item in expected["failures"])
            elif name == "lower":
                text = expected["failures"][0] + "\n"
            else:
                text = "".join(f"failed case:\n{item}\n" for item in expected["failures"])
            log = Path(self.tmp.name) / f"{name}.log"
            log.write_bytes(text.encode())
            self.report["cases"].append({"case": name, "stale": False,
                "compilation": {"execution": "completed", "exitCode": 0},
                "execution": {"execution": "completed", "exitCode": expected["exit"],
                              "log": str(log), "logSha256": hashlib.sha256(log.read_bytes()).hexdigest()}})

    def test_equal_baseline(self):
        self.assertTrue(compare(self.report, self.baseline, self.head)["same"])

    def test_added_and_disappeared_names_are_visible(self):
        self.baseline["cases"]["typing"]["failures"][0] = "different_baseline_name"
        result = compare(self.report, self.baseline, self.head)
        self.assertFalse(result["same"])
        self.assertEqual(result["cases"]["typing"]["added"], ["word_generic_infix"])
        self.assertEqual(result["cases"]["typing"]["disappeared"], ["different_baseline_name"])

    def test_stale_or_incomplete_report_is_rejected(self):
        self.report["stale"] = True
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)
        self.report["stale"] = False
        self.report["cases"].pop()
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)

    def test_changed_log_is_rejected(self):
        Path(self.report["cases"][0]["execution"]["log"]).write_text("changed")
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)

    def test_wrong_pin_and_tracked_changes_are_rejected(self):
        self.report["gitBefore"]["head"]["stdout"] = "b" * 40
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)
        self.report["gitBefore"]["head"]["stdout"] = self.head
        self.report["gitAfter"]["changes"]["stdout"] = "M\tkernel.lm2"
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)


if __name__ == "__main__":
    unittest.main()
