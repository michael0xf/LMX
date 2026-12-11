"""The receipts of a batch translation: one per case, with the case's own verdict, in the form the checker verifies."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from tools.lmx_dev.new_sources import NAME, PHASES, case_receipt, read_events

SUMMARY_KEYS = ("operation", "mode", "jobs", "runId", "runDirectory", "log", "dataModel", "targetOs", "sourceFiles",
                "sourceManifest", "bootstrapProducerSha256", "closure", "argv", "cwd", "inputSnapshot", "inputCoverage")


def summary(directory: Path) -> dict:
    values = {key: f"{key}-value" for key in SUMMARY_KEYS}
    values.update(operation="check:translate", mode="batch", jobs=1, dataModel="llp64", targetOs="win",
                  sourceFiles=["a.lm2"], sourceManifest=None, closure={"name": NAME, "role": "bootstrap"},
                  argv=["python"], cwd=str(directory))
    return values


class CaseReceiptTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.case = Path(self.directory.name) / "base"
        self.case.mkdir()
        (self.case / "output.c").write_bytes(b"int x;\n")
        (self.case / "closure.json").write_bytes(b"{}\n")
        self.analysis = {"event": "analysis", "seconds": {"read": 0.1}, "peakRssBytes": 1}

    def tearDown(self):
        self.directory.cleanup()

    def test_a_written_case_is_passed_with_its_two_files_hashed(self):
        event = {"event": "case", "case": "base", "entry": "DraftChecks\\run", "ok": True, "outputBytes": 7,
                 "seconds": {"compile": 1.0, "write": 0.1}, "peakRssBytes": 42}
        receipt = case_receipt(summary(self.case), "base", "DraftChecks\\run", self.case, event, False, self.analysis)
        self.assertEqual(receipt["result"], "passed")
        self.assertEqual(receipt["exitCode"], 0)
        self.assertEqual(receipt["execution"], "completed")
        self.assertFalse(receipt["stale"])
        self.assertEqual(receipt["achievedPhase"], PHASES["translate"])
        self.assertEqual(receipt["artifacts"], {
            str(self.case / "output.c"): hashlib.sha256(b"int x;\n").hexdigest(),
            str(self.case / "closure.json"): hashlib.sha256(b"{}\n").hexdigest()})
        self.assertEqual(receipt["timings"]["peakRssBytes"], 42)
        self.assertEqual(receipt["receipt"], str(self.case / "service-receipt.json"))

    def test_a_refused_case_is_rejected_with_its_message(self):
        event = {"event": "case", "case": "base", "ok": False, "message": "bootstrap: x.lm2:1:1: refused"}
        receipt = case_receipt(summary(self.case), "base", "DraftChecks\\run", self.case, event, False, self.analysis)
        self.assertEqual(receipt["result"], "rejected")
        self.assertEqual(receipt["exitCode"], 1)
        self.assertIn("refused", receipt["message"])
        self.assertNotIn("artifacts", receipt)

    def test_a_case_without_an_event_is_indeterminate(self):
        receipt = case_receipt(summary(self.case), "base", "DraftChecks\\run", self.case, None, False, self.analysis)
        self.assertEqual(receipt["result"], "indeterminate")

    def test_a_stale_run_gives_no_verdict_for_any_case(self):
        event = {"event": "case", "case": "base", "ok": True}
        receipt = case_receipt(summary(self.case), "base", "DraftChecks\\run", self.case, event, True, self.analysis)
        self.assertEqual(receipt["result"], "indeterminate")
        self.assertTrue(receipt["stale"])

    def test_a_written_case_whose_files_are_gone_is_indeterminate(self):
        event = {"event": "case", "case": "base", "ok": True}
        (self.case / "output.c").unlink()
        receipt = case_receipt(summary(self.case), "base", "DraftChecks\\run", self.case, event, False, self.analysis)
        self.assertEqual(receipt["result"], "indeterminate")


class ReadEventsTests(unittest.TestCase):
    def test_each_json_line_is_an_event_and_blank_lines_are_skipped(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "events.jsonl"
            path.write_text(json.dumps({"event": "analysis"}) + "\n\n" + json.dumps({"event": "done", "cases": 1}) + "\n",
                            encoding="utf-8")
            self.assertEqual(read_events(path), [{"event": "analysis"}, {"event": "done", "cases": 1}])

    def test_a_line_that_is_not_json_is_an_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "events.jsonl"
            path.write_text("bootstrap: broken\n", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                read_events(path)


if __name__ == "__main__":
    unittest.main()
