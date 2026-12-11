"""The atomic provider is selected independently for each TinyCC C unit."""

from pathlib import Path
from types import SimpleNamespace
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))
import check_kernel_draft as checker


class AtomicDriverPolicyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.directory = Path(self.tmp.name)
        self.source = self.directory / "input.c"
        self.compiler = checker.Compiler("/tools/tcc", "tcc", ("/tools/tcc", "-B/private"))
        self.provider = {"path": "/pinned/libatomic.so.1.2.0", "soname": "libatomic.so.1"}

    def compile(self, marked, provider):
        marker = "/* LMX atomic operations used by this translation unit. */\n" if marked else ""
        self.source.write_text(marker + "int main(void) { return 0; }\n", encoding="utf-8")
        work = {"case": "base", "directory": str(self.directory)}
        ctx = {"artifacts": {"c": {"path": str(self.source), "sha256": checker.sha(self.source)}}}

        def fake_compile(argv, directory, *args, **kwargs):
            Path(argv[argv.index("-o") + 1]).write_bytes(b"program")
            log = directory / "compile.log"
            log.write_text("", encoding="utf-8")
            return {"execution": "completed", "exitCode": 0, "log": str(log)}

        args = SimpleNamespace(timeout=30, ldflag=["-pthread"], atomic_provider=provider)
        with patch.object(checker, "process", side_effect=fake_compile) as process, \
                patch.object(checker.atomic_provider, "check_provider"), \
                patch.object(checker.atomic_provider, "inspect_elf", return_value={"needed": []}) as inspect:
            checker.compile_case(work, ctx, threading.Event(), args, self.compiler, ["-std=c99"], {}, False)
        return work, process.call_args.args[0], inspect

    def test_isolated_python_cli_can_import_the_provider_module(self):
        script = ROOT / "lmx-dev/bootstrap/check_kernel_draft.py"
        result = subprocess.run([sys.executable, "-I", "-B", str(script), "--help"],
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--atomic-library", result.stdout)

    def test_marked_unit_adds_provider_and_unmarked_unit_does_not(self):
        marked, argv, inspect = self.compile(True, self.provider)
        self.assertTrue(marked["compilation"]["atomicMarker"])
        self.assertIn("-DLMX_USE_LIBATOMIC=1", marked["compilation"]["compileFlags"])
        self.assertEqual(marked["compilation"]["linkFlags"], ["-pthread", self.provider["path"]])
        self.assertEqual(argv[-1], self.provider["path"])
        self.assertTrue(inspect.call_args.args[-1])
        plain, argv, inspect = self.compile(False, self.provider)
        self.assertFalse(plain["compilation"]["atomicMarker"])
        self.assertNotIn("-DLMX_USE_LIBATOMIC=1", argv)
        self.assertNotIn(self.provider["path"], argv)
        self.assertFalse(inspect.call_args.args[-1])

    def test_marked_tinycc_without_provider_fails_before_compilation(self):
        self.source.write_text("/* LMX atomic operations used by this translation unit. */\n", encoding="utf-8")
        work = {"case": "base", "directory": str(self.directory)}
        ctx = {"artifacts": {"c": {"path": str(self.source), "sha256": checker.sha(self.source)}}}
        with patch.object(checker, "process") as process, \
                self.assertRaisesRegex(ValueError, "no pinned --atomic-library"):
            checker.compile_case(work, ctx, threading.Event(), SimpleNamespace(timeout=30, ldflag=[]),
                                 self.compiler, ["-std=c99"], {}, False)
        process.assert_not_called()

    def test_unmarked_ilp32_does_not_use_the_elf64_provider_inspector(self):
        self.source.write_text("int main(void) { return 0; }\n", encoding="utf-8")
        work = {"case": "base", "directory": str(self.directory)}
        ctx = {"request": {"target_os": "linux", "data_model": "ilp32"},
               "artifacts": {"c": {"path": str(self.source), "sha256": checker.sha(self.source)}}}

        def fake_compile(argv, directory, *args, **kwargs):
            Path(argv[argv.index("-o") + 1]).write_bytes(b"32-bit program")
            log = directory / "compile.log"
            log.write_text("", encoding="utf-8")
            return {"execution": "completed", "exitCode": 0, "log": str(log)}

        with patch.object(checker, "process", side_effect=fake_compile), \
                patch.object(checker.atomic_provider, "inspect_elf") as inspect:
            checker.compile_case(work, ctx, threading.Event(), SimpleNamespace(timeout=30, ldflag=[]),
                                 self.compiler, ["-std=c99"], {}, False)
        inspect.assert_not_called()

    def test_user_cannot_force_the_reserved_macro(self):
        for args in (["-DLMX_USE_LIBATOMIC=1"], ["-D", "LMX_USE_LIBATOMIC"], ["-DLMX_USE_LIBATOMIC"]):
            self.assertTrue(checker.reserved_atomic_define(args))
        self.assertFalse(checker.reserved_atomic_define(["-DLMX_USE_LIBATOMIC_OTHER=1"]))

    def test_user_cannot_bypass_provider_with_ambiguous_link_flags(self):
        for args in (["-latomic"], ["-l", "atomic"], ["-l:libatomic.so.1"],
                     ["-Wl,-latomic"], ["-Wl,-l,atomic"], ["/other/libatomic.so.1"]):
            self.assertTrue(checker.reserved_atomic_link(args))
        self.assertFalse(checker.reserved_atomic_link(["-pthread", "-lm"]))

    def test_incomplete_or_unpinned_provider_is_refused_before_work(self):
        cases = (["--atomic-library", "/tmp/libatomic.so.1"],
                 ["--atomic-library-sha256", "0" * 64],
                 ["--cc", "tcc", "--require-compiler-family", "tcc", "--profile", "fast",
                  "--cflag=-DLMX_USE_LIBATOMIC=1"],
                 ["--cc", "tcc", "--require-compiler-family", "tcc", "--profile", "fast",
                  "--ldflag=-latomic"])
        for argv in cases:
            with self.subTest(argv=argv), self.assertRaises(SystemExit) as error:
                checker.main(argv)
            self.assertEqual(error.exception.code, 2)

    def test_atomic_execution_uses_controlled_environment_and_rechecks_loader(self):
        executable = self.directory / "program"
        executable.write_bytes(b"program")
        work = {"case": "base", "entry": "DraftChecks\\run", "directory": str(self.directory),
                "executable": {"path": str(executable), "sha256": checker.sha(executable)},
                "atomic": {"marker": True, "provider": self.provider}}
        ctx = {"before": {}, "request": {"target_os": "linux"}}
        args = SimpleNamespace(timeout=30, no_sanitizers=True, atomic_provider=self.provider)
        receipt = {"resolvedPath": self.provider["path"], "resolvedSha256": "a" * 64}

        def fake_process(*args, **kwargs):
            self.assertEqual(kwargs["env"], {"CONTROLLED": "yes"})
            return {"execution": "completed", "exitCode": 0}

        with patch.object(checker, "source_inventory", return_value=({}, {})), \
                patch.object(checker, "process", side_effect=fake_process), \
                patch.object(checker.atomic_provider, "check_provider"), \
                patch.object(checker.atomic_provider, "loader_preflight",
                             return_value=({"CONTROLLED": "yes"}, receipt)) as loader:
            checker.execute_case(work, ctx, None, None, threading.Event(), args, {}, False)
        self.assertEqual(work["result"], "passed")
        self.assertEqual(loader.call_count, 2)
        self.assertEqual(work["atomic"]["loaderBefore"], work["atomic"]["loaderAfter"])

    def test_changed_loader_resolution_fails_and_marks_stale(self):
        executable = self.directory / "program"
        executable.write_bytes(b"program")
        work = {"case": "base", "entry": "DraftChecks\\run", "directory": str(self.directory),
                "executable": {"path": str(executable), "sha256": checker.sha(executable)},
                "atomic": {"marker": True, "provider": self.provider}}
        ctx = {"before": {}, "request": {"target_os": "linux"}}
        args = SimpleNamespace(timeout=30, no_sanitizers=True, atomic_provider=self.provider)
        with patch.object(checker, "source_inventory", return_value=({}, {})), \
                patch.object(checker, "process", return_value={"execution": "completed", "exitCode": 0}), \
                patch.object(checker.atomic_provider, "check_provider"), \
                patch.object(checker.atomic_provider, "loader_preflight",
                             side_effect=[({"SAFE": "1"}, {"path": "first"}),
                                          ({"SAFE": "1"}, {"path": "different"})]):
            checker.execute_case(work, ctx, None, None, threading.Event(), args, {}, False)
        self.assertEqual(work["result"], "failed")
        self.assertTrue(work["stale"])
        self.assertIn("loader resolution changed", work["atomicProviderError"])

    def test_generated_c_changed_during_failed_execution_is_stale(self):
        self.source.write_text("int main(void) { return 0; }\n", encoding="utf-8")
        executable = self.directory / "program"
        executable.write_bytes(b"program")
        work = {"case": "base", "entry": "DraftChecks\\run", "directory": str(self.directory),
                "executable": {"path": str(executable), "sha256": checker.sha(executable)},
                "atomic": {"marker": False, "sourceSha256": checker.sha(self.source)}}
        ctx = {"before": {}, "request": {"target_os": "linux"},
               "artifacts": {"c": {"path": str(self.source)}}}
        args = SimpleNamespace(timeout=30, no_sanitizers=True, atomic_provider=None)

        def failed_process(*args, **kwargs):
            self.source.write_text("changed\n", encoding="utf-8")
            return {"execution": "completed", "exitCode": 1}

        with patch.object(checker, "source_inventory", return_value=({}, {})), \
                patch.object(checker, "process", side_effect=failed_process):
            checker.execute_case(work, ctx, None, None, threading.Event(), args, {}, False)
        self.assertEqual(work["result"], "failed")
        self.assertTrue(work["stale"])
        self.assertIn("expected exit 0", work["message"])
        self.assertIn("differs from its recorded SHA-256", work["atomicInputError"])

    def test_execution_exception_still_snapshots_inputs_and_executable(self):
        executable = self.directory / "program"
        executable.write_bytes(b"program")
        work = {"case": "base", "entry": "DraftChecks\\run", "directory": str(self.directory),
                "executable": {"path": str(executable), "sha256": checker.sha(executable)}}
        ctx = {"before": {}, "request": {"target_os": "linux"}}
        args = SimpleNamespace(timeout=30, no_sanitizers=True, atomic_provider=None)

        def failed_process(*args, **kwargs):
            executable.write_bytes(b"changed")
            raise OSError("native process could not start")

        with patch.object(checker, "source_inventory", side_effect=[({}, {}), ({}, {"changed": "yes"})]), \
                patch.object(checker, "process", side_effect=failed_process):
            checker.execute_case(work, ctx, None, None, threading.Event(), args, {}, False)
        self.assertEqual(work["result"], "failed")
        self.assertTrue(work["stale"])
        self.assertIn("native process could not start", work["message"])

    def test_missing_executable_before_execution_marks_stale(self):
        executable = self.directory / "program"
        executable.write_bytes(b"program")
        work = {"case": "base", "entry": "DraftChecks\\run", "directory": str(self.directory),
                "executable": {"path": str(executable), "sha256": checker.sha(executable)}}
        executable.unlink()
        ctx = {"before": {}, "request": {"target_os": "linux"}}
        args = SimpleNamespace(timeout=30, no_sanitizers=True, atomic_provider=None)
        with patch.object(checker, "source_inventory", return_value=({}, {})), \
                patch.object(checker, "process") as process:
            checker.execute_case(work, ctx, None, None, threading.Event(), args, {}, False)
        process.assert_not_called()
        self.assertEqual(work["result"], "failed")
        self.assertTrue(work["stale"])
        self.assertIn("Executable unavailable before execution", work["message"])

    def test_lowered_translator_reuses_its_own_provider_environment(self):
        translator_dir = self.directory / "lower_case"
        translator_dir.mkdir()
        executable = translator_dir / "program"
        executable.write_bytes(b"translator")
        translator = {"result": "passed", "entry": "LowerCaseCheck\\run", "directory": str(translator_dir),
                      "executable": {"path": str(executable), "sha256": checker.sha(executable)},
                      "inputsBeforeSha256": checker.inventory_hash({}), "atomic": {"marker": True}}
        case = {"case": "base", "entry": "DraftChecks\\run", "result": "notRun"}
        ledger = checker.Ledger({"lowered": [case], "sanitizers": {"options": []}}, self.directory / "report.json")
        request = {"target_os": "linux", "data_model": "lp64", "manifest": "test", "sources": []}
        args = SimpleNamespace(timeout=30, no_sanitizers=True, atomic_provider=self.provider)
        receipt = {"resolvedPath": self.provider["path"], "resolvedSha256": "a" * 64}

        def fake_lower(argv, directory, *args, **kwargs):
            self.assertEqual(kwargs["env"], {"CONTROLLED": "yes"})
            (directory / "program.c").write_text("int main(void) { return 0; }\n", encoding="utf-8")
            return {"execution": "completed", "exitCode": 0}

        def fake_finish(work, *args, **kwargs):
            work["result"] = "passed"

        with patch.object(checker, "source_inventory", return_value=(request, {})), \
                patch.object(checker, "run_inventory", return_value={}), \
                patch.object(checker, "c_composition", return_value={}), \
                patch.object(checker, "process", side_effect=fake_lower), \
                patch.object(checker, "finish_case", side_effect=fake_finish), \
                patch.object(checker.atomic_provider, "check_provider"), \
                patch.object(checker.atomic_provider, "loader_preflight",
                             return_value=({"CONTROLLED": "yes"}, receipt)) as loader:
            checker.run_lowered(ledger, None, None, args, {}, self.compiler, [],
                                threading.Event(), self.directory, translator, [case])
        self.assertEqual(case["result"], "passed")
        self.assertEqual(loader.call_count, 2)
        self.assertEqual(case["translatorAtomic"]["loaderBefore"], case["translatorAtomic"]["loaderAfter"])

    def test_failed_lowering_still_rechecks_translator_binary(self):
        translator_dir = self.directory / "lower_case"
        translator_dir.mkdir()
        executable = translator_dir / "program"
        executable.write_bytes(b"translator")
        translator = {"result": "passed", "entry": "LowerCaseCheck\\run", "directory": str(translator_dir),
                      "executable": {"path": str(executable), "sha256": checker.sha(executable)},
                      "inputsBeforeSha256": checker.inventory_hash({})}
        case = {"case": "base", "entry": "DraftChecks\\run", "result": "notRun"}
        ledger = checker.Ledger({"lowered": [case], "sanitizers": {"options": []}}, self.directory / "report.json")
        request = {"target_os": "linux", "data_model": "lp64", "manifest": "test", "sources": []}
        args = SimpleNamespace(timeout=30, no_sanitizers=True, atomic_provider=None)

        def failed_lower(*args, **kwargs):
            executable.write_bytes(b"changed")
            raise OSError("translator could not start")

        with patch.object(checker, "source_inventory", return_value=(request, {})), \
                patch.object(checker, "run_inventory", return_value={}), \
                patch.object(checker, "process", side_effect=failed_lower):
            checker.run_lowered(ledger, None, None, args, {}, self.compiler, [],
                                threading.Event(), self.directory, translator, [case])
        self.assertEqual(case["result"], "failed")
        self.assertTrue(case["stale"])
        self.assertIn("translator could not start", case["message"])
        self.assertIn("Translator executable changed", case["translatorCheckError"])

    def test_missing_lowered_c_after_execution_marks_stale(self):
        translator_dir = self.directory / "lower_case"
        translator_dir.mkdir()
        executable = translator_dir / "program"
        executable.write_bytes(b"translator")
        translator = {"result": "passed", "entry": "LowerCaseCheck\\run", "directory": str(translator_dir),
                      "executable": {"path": str(executable), "sha256": checker.sha(executable)},
                      "inputsBeforeSha256": checker.inventory_hash({})}
        case = {"case": "base", "entry": "DraftChecks\\run", "result": "notRun"}
        ledger = checker.Ledger({"lowered": [case], "sanitizers": {"options": []}}, self.directory / "report.json")
        request = {"target_os": "linux", "data_model": "lp64", "manifest": "test", "sources": []}
        args = SimpleNamespace(timeout=30, no_sanitizers=True, atomic_provider=None)

        def fake_lower(argv, directory, *args, **kwargs):
            (directory / "program.c").write_text("int main(void) { return 0; }\n", encoding="utf-8")
            return {"execution": "completed", "exitCode": 0}

        def remove_source(work, *args, **kwargs):
            Path(work["artifacts"]["c"]["path"]).unlink()
            work["result"] = "passed"

        with patch.object(checker, "source_inventory", return_value=(request, {})), \
                patch.object(checker, "run_inventory", return_value={}), \
                patch.object(checker, "c_composition", return_value={}), \
                patch.object(checker, "process", side_effect=fake_lower), \
                patch.object(checker, "finish_case", side_effect=remove_source):
            checker.run_lowered(ledger, None, None, args, {}, self.compiler, [],
                                threading.Event(), self.directory, translator, [case])
        self.assertEqual(case["result"], "failed")
        self.assertTrue(case["stale"])
        self.assertIn("Lowered artifact unavailable", case["inputCheckError"])


if __name__ == "__main__":
    unittest.main()
