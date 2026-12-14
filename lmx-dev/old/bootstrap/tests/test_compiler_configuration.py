"""The acceptance driver pins one compiler and keeps compile and link arguments separate."""

from pathlib import Path
from types import SimpleNamespace
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))
import check_kernel_draft as checker


class CompilerConfigurationTest(unittest.TestCase):
    def test_pinned_compiler_preserves_wrapper_prefix_and_private_library(self):
        with tempfile.TemporaryDirectory() as tmp:
            driver = Path(tmp) / "wrapper"
            driver.write_bytes(b"wrapper")
            selected = checker.Compiler(str(driver), "tcc", (str(driver), "compiler-subcommand"))
            identity = checker.sha(driver)
            with patch.object(checker, "native_compiler", return_value=selected) as resolver:
                compiler, actual = checker.select_compiler("fast", str(driver), ["-B/private"], "tcc", identity)
            resolver.assert_called_once_with("fast", str(driver))
            self.assertEqual(compiler.prefix, (str(driver), "compiler-subcommand", "-B/private"))
            self.assertEqual(checker.compiler_version_prefix(compiler, ["-B/private"]),
                             (str(driver), "compiler-subcommand"))
            self.assertEqual(checker.compiler_version_prefix(compiler, []), compiler.prefix)
            self.assertEqual(actual, identity)
            checker.verify_compiler_banner("tcc", "tcc version 0.9.27 (x86_64 Linux)")

    def test_refuses_wrong_family_hash_or_tcc_banner(self):
        with tempfile.TemporaryDirectory() as tmp:
            driver = Path(tmp) / "compiler"
            driver.write_bytes(b"compiler")
            selected = checker.Compiler(str(driver), "gcc", (str(driver),))
            with patch.object(checker, "native_compiler", return_value=selected):
                with self.assertRaisesRegex(ValueError, "Expected compiler family tcc"):
                    checker.select_compiler("fast", str(driver), [], "tcc", None)
                with self.assertRaisesRegex(ValueError, "SHA-256 differs"):
                    checker.select_compiler("fast", str(driver), [], "gcc", "0" * 64)
            with self.assertRaisesRegex(ValueError, "did not identify itself as TinyCC"):
                checker.verify_compiler_banner("tcc", "gcc version 11")
            with self.assertRaisesRegex(ValueError, "did not identify itself as GCC"):
                checker.verify_compiler_banner("gcc", "clang version 18")
            with self.assertRaisesRegex(ValueError, "did not identify itself as Clang"):
                checker.verify_compiler_banner("clang", "gcc version 11")
            checker.verify_compiler_banner("gcc", "gcc version 11")
            checker.verify_compiler_banner("clang", "clang version 18")

    def test_explicit_wrapper_keeps_the_underlying_compiler_and_version_prefix(self):
        compiler = checker.Compiler("/tools/tcc", "tcc", ("/tools/tcc", "-B/private"))
        with patch.object(checker.shutil, "which", return_value="/tools/wrapper"):
            wrapped = checker.wrap_compiler(compiler, "/tools/wrapper", ["--mode=cache"])
        self.assertEqual(wrapped.family, "tcc")
        self.assertEqual(wrapped.prefix, (checker.os.path.abspath("/tools/wrapper"), "--mode=cache",
                                          "/tools/tcc", "-B/private"))
        self.assertEqual(checker.compiler_version_prefix(wrapped, ["-B/private"]), wrapped.prefix[:-1])
        with patch.object(checker.shutil, "which", return_value=None), \
                self.assertRaisesRegex(ValueError, "wrapper not found"):
            checker.wrap_compiler(compiler, "missing-wrapper", [])
        with self.assertRaisesRegex(ValueError, "requires --compiler-wrapper"):
            checker.wrap_compiler(compiler, None, ["--mode=cache"])

    def test_explicit_link_flags_follow_source_and_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            work = {"case": "base", "directory": tmp}
            ctx = {"artifacts": {"c": {"path": str(root / "input.c")}}}
            (root / "input.c").write_text("int main(void) { return 0; }\n", encoding="utf-8")
            compiler = checker.Compiler("/tools/tcc", "tcc", ("/tools/tcc", "-B/private"))

            def fake_compile(argv, directory, *args, **kwargs):
                Path(argv[argv.index("-o") + 1]).write_bytes(b"program")
                log = directory / "compile.log"
                log.write_text("", encoding="utf-8")
                return {"execution": "completed", "exitCode": 0, "log": str(log)}

            with patch.object(checker, "process", side_effect=fake_compile) as process:
                checker.compile_case(work, ctx, threading.Event(),
                                     SimpleNamespace(timeout=30, ldflag=["-lpthread"]), compiler,
                                     ["-std=c99", "-DMODE=1"], {}, shared=False)
            self.assertEqual(process.call_args.args[0], [*compiler.prefix, "-std=c99", "-DMODE=1",
                             str(root / "input.c"), "-o", work["executable"]["path"], "-lpthread"])

    def test_checked_and_explicit_fast_gcc_profiles_remain_distinct(self):
        compiler = checker.Compiler("gcc", "gcc", ("gcc",))
        self.assertIn("-fsanitize=address,undefined", checker.native_flags(compiler, "checked"))
        self.assertNotIn("-fsanitize=address,undefined", checker.native_flags(compiler, "fast"))

    def test_identity_change_or_missing_driver_marks_the_run_stale(self):
        with tempfile.TemporaryDirectory() as tmp:
            wrapper = Path(tmp) / "wrapper"
            target = Path(tmp) / "tcc"
            wrapper.write_bytes(b"wrapper")
            target.write_bytes(b"target")
            outer = checker.Compiler(str(wrapper), "tcc", (str(wrapper), str(target)))
            inner = checker.Compiler(str(target), "tcc", (str(target),))
            wrapper_sha, target_sha = checker.sha(wrapper), checker.sha(target)
            self.assertIsNone(checker.compiler_identity_error(outer, wrapper_sha, inner, target_sha))
            target.write_bytes(b"changed")
            self.assertEqual(checker.compiler_identity_error(outer, wrapper_sha, inner, target_sha),
                             "Underlying compiler changed during the run")
            target.write_bytes(b"target")
            wrapper.unlink()
            self.assertIn("Compiler driver unavailable after the run",
                          checker.compiler_identity_error(outer, wrapper_sha, inner, target_sha))

    def test_pinned_family_needs_cc_and_checked_cannot_disable_sanitizers(self):
        for argv in (["--require-compiler-family", "tcc"],
                     ["--profile", "checked", "--cflag=-fno-sanitize=all"],
                     ["--profile", "checked", "--prof", "fast"],
                     ["--profile", "checked", "--no-s"],
                     ["--wrapper-sha256", "0" * 64],
                     ["--compiler-sha256="],
                     ["--compiler-wrapper", "wrapper", "--wrapper-sha256="]):
            with self.subTest(argv=argv), self.assertRaises(SystemExit) as error:
                checker.main(argv)
            self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
