"""Exercise acceptance scheduling with mocked translation, compilation and execution."""

from pathlib import Path
import sys
import tempfile
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))
import check_kernel_draft as checker


COMPILER = checker.Compiler("/tools/zig", "zig", ("/tools/zig", "cc"))


class AcceptancePoolsTest(unittest.TestCase):
    def test_compile_preserves_a_multi_argument_compiler_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "translated.c"
            work = {"case": "base", "directory": tmp}
            ctx = {"artifacts": {"c": {"path": str(source)}}}

            def compile_program(argv, directory, *args, **kwargs):
                Path(argv[-1]).write_bytes(b"executable")
                log = directory / "compile.log"
                log.write_text("", encoding="utf-8")
                return {"execution": "completed", "exitCode": 0, "log": str(log)}

            flags = checker.native_flags(COMPILER, "checked")
            with patch.object(checker, "process", side_effect=compile_program) as process:
                checker.compile_case(work, ctx, threading.Event(), SimpleNamespace(timeout=30),
                                     COMPILER, flags, {}, shared=False)
            argv = process.call_args.args[0]
            self.assertEqual(argv, [*COMPILER.prefix, *flags, str(source), "-o", work["executable"]["path"]])
            self.assertIn("-fsanitize=address,undefined", argv)

    def test_per_case_memory_marks_possible_concurrent_native_work(self):
        runner = Mock()
        runner.run.return_value = {"result": "passed"}
        request = {"manifest": "bootstrap-check.json", "sources": []}
        sampler = Mock()
        sampler.stop.return_value = {"peakRssMb": 100}
        with tempfile.TemporaryDirectory() as tmp:
            work = {"case": "first", "entry": "First", "directory": tmp}
            artifacts = {"c": {"path": str(Path(tmp) / "unused.c")}}
            with patch.object(checker, "source_inventory", return_value=(request, {})), \
                    patch.object(checker, "MemorySampler", return_value=sampler), \
                    patch.object(checker, "verified_artifacts", return_value=artifacts), \
                    patch.object(checker, "c_composition", return_value={}), \
                    patch.object(checker, "write_json"):
                checker.translate_case(work, runner, None, threading.Event(), 1, concurrent_stages=True)
            self.assertTrue(work["translation"]["memoryIncludesConcurrentStages"])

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
                checker.run_cases(ledger, None, None, args, {}, COMPILER, [], threading.Event(), root, cases)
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
                    patch.object(checker, "translate_case", return_value={}) as translate, \
                    patch.object(checker, "finish_case", finish):
                checker.run_cases(ledger, None, None, args, {}, COMPILER, [], threading.Event(), root, cases)
            self.assertEqual([call.kwargs["concurrent_stages"] for call in translate.call_args_list], [False, True])
            self.assertEqual(order, ["first", "second"])
            self.assertEqual([case["result"] for case in cases], ["passed", "passed"])

    def test_shared_and_lowered_path_still_compiles_then_executes(self):
        phases = []
        work = {"case": "first", "result": "notRun"}
        with patch.object(checker, "compile_case", side_effect=lambda *a, **k: phases.append("compile")), \
                patch.object(checker, "execute_case", side_effect=lambda *a, **k: phases.append("execute")):
            checker.finish_case(work, {}, None, None, threading.Event(), None, COMPILER, [], {}, shared=False)
        self.assertEqual(phases, ["compile", "execute"])


if __name__ == "__main__":
    unittest.main()
