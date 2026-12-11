"""Replay structured and legacy compiler receipts without running a compiler."""

import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_probes
import verify_signature_mutation as mutation


class CompilerReplayTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        self.driver = self.directory / "compiler-wrapper"
        self.driver.write_bytes(b"wrapper")
        self.prefix = [str(self.driver), "compiler-subcommand", "-B/private"]
        self.compiler = {"path": str(self.driver), "prefix": self.prefix,
                         "sha256": hashlib.sha256(b"wrapper").hexdigest()}
        self.underlying = {"path": str(self.driver), "sha256": self.compiler["sha256"], "prefixIndex": 0}
        self.source = str(self.directory / "old.c")
        self.executable = str(self.directory / "old.exe")

    def case(self, argv):
        return {"compilation": {"argv": argv}, "artifacts": {"c": {"path": self.source}},
                "executable": {"path": self.executable}}

    def test_structured_replaces_only_input_and_output(self):
        compiler = {**self.compiler, "underlying": self.underlying,
                    "compileFlags": ["-std=c99", "-DMODE=1"], "linkFlags": ["-lpthread"]}
        recorded = [*self.prefix, *compiler["compileFlags"], self.source, "-o", self.executable, "-lpthread"]
        new_source = self.directory / "mutant.c"
        new_executable = self.directory / "mutant.exe"
        command = mutation.mutation_compile_argv({"compiler": compiler}, self.case(recorded),
                                                 new_source, new_executable)
        self.assertEqual(command, [*self.prefix, "-std=c99", "-DMODE=1", str(new_source), "-o",
                                   str(new_executable), "-lpthread"])
        for bad in (recorded[:-1], recorded[:-4] + ["other.c", "-o", self.executable, "-lpthread"],
                    ["/wrong"] + recorded[1:]):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "structured"):
                mutation.mutation_compile_argv({"compiler": compiler}, self.case(bad), new_source, new_executable)

    def test_legacy_requires_known_prefix_and_suffix(self):
        report = {"compiler": self.compiler}
        argv = [*self.prefix, "-std=c99", "-fsanitize=address,undefined", self.source, "-o", self.executable]
        command = mutation.mutation_compile_argv(report, self.case(argv), "new.c", "new.exe")
        self.assertEqual(command, [*self.prefix, "-std=c99", "-fsanitize=address,undefined", "new.c", "-o", "new.exe"])
        for bad in (argv[:-1], ["/wrong"] + argv[1:], argv[:-3] + ["wrong.c", "-o", self.executable]):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "Legacy"):
                mutation.mutation_compile_argv(report, self.case(bad), "new.c", "new.exe")

    def test_wrong_or_unavailable_driver_is_refused(self):
        report = {"compiler": self.compiler}
        self.driver.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "differs"):
            run_probes.report_compiler(report)
        self.driver.unlink()
        with self.assertRaisesRegex(ValueError, "unavailable"):
            run_probes.report_compiler(report)

    def test_wrapped_compiler_checks_underlying_identity_and_prefix_index(self):
        underlying = self.directory / "tcc"
        underlying.write_bytes(b"tinycc")
        prefix = [str(self.driver), "--some-wrapper-arg", str(underlying), "-B/private"]
        entry = {"path": str(underlying), "sha256": hashlib.sha256(b"tinycc").hexdigest(), "prefixIndex": 2}
        report = {"compiler": {**self.compiler, "prefix": prefix, "underlying": entry,
                               "compileFlags": ["-std=c99"], "linkFlags": ["-lpthread"]}}
        self.assertEqual(run_probes.report_compiler(report), (prefix, ["-std=c99"], ["-lpthread"]))
        for bad_index in (0, -1, len(prefix), True, "2"):
            with self.subTest(index=bad_index), self.assertRaisesRegex(ValueError, "prefix index"):
                invalid = {**report["compiler"], "underlying": {**entry, "prefixIndex": bad_index}}
                run_probes.report_compiler({"compiler": invalid})
        invalid = {**report["compiler"], "underlying": {**entry, "path": str(self.driver)}}
        with self.assertRaisesRegex(ValueError, "prefix index"):
            run_probes.report_compiler({"compiler": invalid})
        underlying.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "Underlying compiler differs"):
            run_probes.report_compiler(report)
        underlying.unlink()
        with self.assertRaisesRegex(ValueError, "underlying compiler is unavailable"):
            run_probes.report_compiler(report)

    def test_structured_report_rejects_removed_underlying(self):
        compiler = {**self.compiler, "compileFlags": ["-std=c99"], "linkFlags": []}
        with self.assertRaisesRegex(ValueError, "Missing underlying compiler identity"):
            run_probes.report_compiler({"compiler": compiler})
        self.assertEqual(run_probes.report_compiler({"compiler": self.compiler}), (self.prefix, None, None))

    def test_legacy_cli_and_report_keep_historical_probe_flags(self):
        self.assertEqual(run_probes.probe_compiler(["ccache", "gcc"]),
                         (["ccache", "gcc"], run_probes.LEGACY_FLAGS, []))
        self.assertEqual(run_probes.probe_compiler([], {"LMX_GCC": "host-gcc"}),
                         (["host-gcc"], run_probes.LEGACY_FLAGS, []))
        report = self.directory / "report.json"
        report.write_text(json.dumps({"compiler": self.compiler}), encoding="utf-8")
        self.assertEqual(run_probes.probe_compiler(["--compiler-report", str(report)]),
                         (self.prefix, run_probes.LEGACY_FLAGS, []))

    def test_report_drives_probe_compile_and_link_arguments(self):
        compiler = {**self.compiler, "underlying": self.underlying,
                    "compileFlags": ["-std=c99", "-DMODE=1"], "linkFlags": ["-lpthread"]}
        report = self.directory / "report.json"
        report.write_text(json.dumps({"compiler": compiler}), encoding="utf-8")
        source = self.directory / "lower-run.log"
        source.write_text("=== run\nprobe\nexpected 7\n=== c\nint lmx_probe(void) { return 7; }\n=== end\n", encoding="utf-8")
        work = self.directory / "out"
        with patch.object(run_probes.subprocess, "run", side_effect=[
                SimpleNamespace(returncode=0, stdout="", stderr=""),
                SimpleNamespace(returncode=0, stdout="7\n", stderr="")]) as run:
            self.assertEqual(run_probes.main([str(source), str(work), "--compiler-report", str(report)]), 0)
        command = run.call_args_list[0].args[0]
        self.assertEqual(command, [*self.prefix, "-std=c99", "-DMODE=1", str(work / "probe.c"),
                                   "-o", str(work / "probe.exe"), "-lpthread"])

    def test_changed_report_is_refused_after_probes(self):
        compiler = {**self.compiler, "underlying": self.underlying, "compileFlags": ["-std=c99"], "linkFlags": []}
        report = self.directory / "report.json"
        report.write_text(json.dumps({"compiler": compiler}), encoding="utf-8")
        source = self.directory / "lower-run.log"
        source.write_text("=== run\nprobe\nexpected 7\n=== c\nint lmx_probe(void) { return 7; }\n=== end\n", encoding="utf-8")

        def fake_run(argv, **kwargs):
            if len(argv) > 1:
                report.write_text(json.dumps({"compiler": compiler}, indent=2), encoding="utf-8")
                return SimpleNamespace(returncode=0, stdout="", stderr="")
            return SimpleNamespace(returncode=0, stdout="7\n", stderr="")

        with patch.object(run_probes.subprocess, "run", side_effect=fake_run), \
                self.assertRaisesRegex(SystemExit, "Compiler report changed"):
            run_probes.main([str(source), str(self.directory / "out"), "--compiler-report", str(report)])


if __name__ == "__main__":
    unittest.main()
