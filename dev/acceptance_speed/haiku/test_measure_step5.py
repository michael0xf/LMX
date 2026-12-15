"""The logic of measure_step5.py without a compiler: time parsing, the plan, the environment, the C check, verdicts."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import measure_step5 as study  # noqa: E402
import check_kernel_draft as checker  # noqa: E402

SAMPLE_TIME = """\tCommand being timed: "gcc x.c"
\tUser time (seconds): 19.50
\tSystem time (seconds): 0.75
\tElapsed (wall clock) time (h:mm:ss or m:ss): 0:20.31
\tMaximum resident set size (kbytes): 812344
\tExit status: 0
"""


class ParseTimeTests(unittest.TestCase):
    def test_the_fields_of_gnu_time(self):
        self.assertEqual(study.parse_time(SAMPLE_TIME), {
            "user_s": 19.5, "sys_s": 0.75, "max_rss_kb": 812344, "exit_code": 0, "signal": None,
            "wall_s": 20.31})

    def test_an_hour_long_elapsed_time(self):
        self.assertEqual(study.wall_seconds("1:02:03"), 3723.0)

    def test_a_missing_field_is_none(self):
        parsed = study.parse_time("")
        self.assertIsNone(parsed["max_rss_kb"])
        self.assertIsNone(parsed["exit_code"])

    def test_a_signal_is_reported(self):
        parsed = study.parse_time("\tCommand terminated by signal 6\n")
        self.assertEqual(parsed["signal"], 6)


class PlanTests(unittest.TestCase):
    def test_six_combinations_per_case_and_runs_only_for_the_two_cases(self):
        items = study.plan(list(study.CASES))
        compiles = [item for item in items if item[1] == "compile"]
        runs = [item for item in items if item[1] == "run"]
        self.assertEqual(len(compiles), 4 * 6)
        self.assertEqual({item[0] for item in runs}, {"binding_draft", "expression_draft"})
        self.assertEqual(len(runs), 2 * 6)
        self.assertEqual(len(set(items)), len(items))

    def test_the_combinations_are_the_six_of_the_study(self):
        combos = {(optimisation, sanitizers) for optimisation in study.OPTIMISATIONS for sanitizers in study.SANITIZERS}
        self.assertEqual(combos, {("-O0", "asan-ubsan"), ("-O0", "asan"), ("-O0", "none"),
                                  ("-O1", "asan-ubsan"), ("-O1", "asan"), ("-O1", "none")})


class EnvironmentTests(unittest.TestCase):
    def test_the_root_is_this_checkout_and_the_modules_are_the_checkers(self):
        env = study.run_env("binding_draft", {}, "none")
        self.assertEqual(env["LMX_KERNEL_TEST_ROOT"], str(checker.ROOT))
        self.assertEqual(env["LMX_KERNEL_TEST_MODULES"], checker.draft_modules())
        self.assertEqual(env["LMX_KERNEL_TEST_CASE"], "binding_draft")
        self.assertNotIn("ASAN_OPTIONS", env)

    def test_asan_ubsan_sets_both_sanitizer_options_as_the_checker_does(self):
        env = study.run_env("expression_draft", {}, "asan-ubsan")
        self.assertEqual(env["ASAN_OPTIONS"], "detect_leaks=0")
        self.assertEqual(env["UBSAN_OPTIONS"], "halt_on_error=1:print_stacktrace=1")

    def test_asan_only_sets_no_ubsan_option(self):
        env = study.run_env("expression_draft", {}, "asan")
        self.assertIn("ASAN_OPTIONS", env)
        self.assertNotIn("UBSAN_OPTIONS", env)

    def test_the_refused_allocation_case_allows_null(self):
        env = study.run_env("ownership", {}, "asan-ubsan")
        self.assertIn("allocator_may_return_null=1", env["ASAN_OPTIONS"])


class CompileArgvTests(unittest.TestCase):
    def test_optimisation_and_sanitizers_are_the_only_variables(self):
        argv = study.compile_argv("gcc", "-O1", "asan", Path("t.c"), Path("p"))
        self.assertIn("-O1", argv)
        self.assertNotIn("-O0", argv)
        self.assertIn("-fsanitize=address", argv)
        self.assertNotIn("-fsanitize=address,undefined", argv)
        self.assertNotIn("-fsanitize=address,undefined", study.compile_argv("gcc", "-O0", "none", Path("t.c"), Path("p")))


class VerifyCTests(unittest.TestCase):
    def test_the_verified_copy_is_accepted_and_a_changed_one_refused(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            (run / "base").mkdir()
            data = b"int main(void) { return 0; }\n"
            (run / "base" / "translated.c").write_bytes(data)
            good = {"artifacts": {"c": {"sha256": hashlib.sha256(data).hexdigest()}}}
            self.assertEqual(study.verify_c(run, "base", good), run / "base" / "translated.c")
            bad = {"artifacts": {"c": {"sha256": "0" * 64}}}
            with self.assertRaises(ValueError):
                study.verify_c(run, "base", bad)


class VerdictTests(unittest.TestCase):
    def test_compile_verdicts(self):
        self.assertEqual(study.verdict({"timed_out": False, "exit_code": 0, "signal": None}, "compile", 0), "ok")
        self.assertEqual(study.verdict({"timed_out": False, "exit_code": 1, "signal": None}, "compile", 0),
                         "compile-failed")
        self.assertEqual(study.verdict({"timed_out": True, "exit_code": None, "signal": None}, "compile", 0), "timeout")

    def test_run_verdicts_mark_wrong_exits(self):
        self.assertEqual(study.verdict({"timed_out": False, "exit_code": 0, "signal": None}, "run", 0), "ok")
        self.assertEqual(study.verdict({"timed_out": False, "exit_code": 7, "signal": None}, "run", 0), "wrong-exit")
        self.assertEqual(study.verdict({"timed_out": False, "exit_code": None, "signal": 6}, "run", 0), "wrong-exit")


class CsvShapeTests(unittest.TestCase):
    def test_every_field_is_a_csv_column(self):
        self.assertEqual(len(study.CSV_FIELDS), len(set(study.CSV_FIELDS)))
        self.assertIn("verdict", study.CSV_FIELDS)
        self.assertIn("max_rss_kb", study.CSV_FIELDS)
        json.dumps(study.CSV_FIELDS)


if __name__ == "__main__":
    unittest.main()
