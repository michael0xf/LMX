"""Exercise acceptance scheduling with mocked translation, compilation and execution."""

from pathlib import Path
import sys
import tempfile
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))
import check_kernel_draft as checker


class AcceptancePoolsTest(unittest.TestCase):
    def test_separate_pools_overlap_and_record_failures_in_case_order(self):
        execution_started = threading.Event()
        overlapping_compile = threading.Event()
        executed = []

        def translate(work, *args, **kwargs):
            return {"case": work["case"]}

        def compile_case(work, *args, **kwargs):
            if work["case"] == "second":
                if not execution_started.wait(3):
                    raise AssertionError("first execution did not start")
                overlapping_compile.set()
            if work["case"] == "third":
                raise ValueError("compile refused")

        def execute_case(work, *args, **kwargs):
            executed.append(work["case"])
            if work["case"] == "first":
                execution_started.set()
                if not overlapping_compile.wait(3):
                    raise AssertionError("compilation did not overlap execution")
            work["result"] = "passed"

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cases = [{"case": name, "result": "notRun"} for name in ("first", "second", "third")]
            report = {"cases": cases}
            ledger = checker.Ledger(report, root / "report.json")
            args = SimpleNamespace(jobs=1, run_jobs=1, translation="per-case")
            entries = {"first": "First", "second": "Second", "third": "Third"}
            with patch.dict(checker.CASES, entries), patch.object(checker, "translate_case", translate), \
                    patch.object(checker, "compile_case", compile_case), \
                    patch.object(checker, "execute_case", execute_case):
                checker.run_cases(ledger, None, None, args, {}, "cc", [], threading.Event(), root, cases)
            self.assertEqual([case["case"] for case in cases], ["first", "second", "third"])
            self.assertEqual([case["result"] for case in cases], ["passed", "passed", "failed"])
            self.assertEqual(cases[2]["message"], "compile refused")
            self.assertEqual(executed, ["first", "second"])
            self.assertTrue(all(case.get("finishedUtc") for case in cases))

    def test_execution_failure_is_recorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            case = {"case": "first", "result": "notRun"}
            ledger = checker.Ledger({"cases": [case]}, root / "report.json")
            work = dict(case)
            with patch.object(checker, "execute_case", side_effect=ValueError("execution refused")):
                checker.execute_and_record(ledger, case, work, {}, None, None, threading.Event(), None, {})
            self.assertEqual(case["result"], "failed")
            self.assertEqual(case["message"], "execution refused")
            self.assertTrue(case.get("finishedUtc"))

    def test_default_mode_uses_the_original_shared_worker(self):
        order = []

        def finish(work, *args, **kwargs):
            order.append(work["case"])
            work["result"] = "passed"

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cases = [{"case": name, "result": "notRun"} for name in ("first", "second")]
            ledger = checker.Ledger({"cases": cases}, root / "report.json")
            args = SimpleNamespace(jobs=1, run_jobs=None, translation="per-case")
            with patch.dict(checker.CASES, {"first": "First", "second": "Second"}), \
                    patch.object(checker, "translate_case", return_value={}), \
                    patch.object(checker, "finish_case", finish):
                checker.run_cases(ledger, None, None, args, {}, "cc", [], threading.Event(), root, cases)
            self.assertEqual(order, ["first", "second"])
            self.assertEqual([case["result"] for case in cases], ["passed", "passed"])

    def test_shared_and_lowered_path_still_compiles_then_executes(self):
        phases = []
        work = {"case": "first", "result": "notRun"}
        with patch.object(checker, "compile_case", side_effect=lambda *a, **k: phases.append("compile")), \
                patch.object(checker, "execute_case", side_effect=lambda *a, **k: phases.append("execute")):
            checker.finish_case(work, {}, None, None, threading.Event(), None, "cc", [], {}, shared=False)
        self.assertEqual(phases, ["compile", "execute"])


if __name__ == "__main__":
    unittest.main()
