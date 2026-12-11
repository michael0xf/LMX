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

    def atomic_report(self):
        compiler = {**self.compiler, "family": "tcc", "underlying": self.underlying,
                    "compileFlags": ["-std=c99"], "linkFlags": ["-pthread"]}
        provider = {"path": "/pinned/libatomic.so.1.2.0", "sha256": "a" * 64, "soname": "libatomic.so.1"}
        return {"compiler": compiler, "target": {"targetOs": "linux", "dataModel": "lp64"},
                "atomicProvider": provider}

    def test_mutant_policy_follows_its_own_c_not_the_recorded_case(self):
        report = self.atomic_report()
        marked = b"/* LMX atomic operations used by this translation unit. */\nint x;\n"
        Path(self.source).write_bytes(marked)
        new_source = self.directory / "new.c"
        new_source.write_text("int x;\n", encoding="utf-8")
        compilation = {"atomicMarker": True, "compileFlags": ["-std=c99", "-DLMX_USE_LIBATOMIC=1"],
                       "linkFlags": ["-pthread", report["atomicProvider"]["path"]]}
        compilation["argv"] = [*self.prefix, *compilation["compileFlags"], self.source, "-o", self.executable,
                               *compilation["linkFlags"]]
        case = self.case(compilation["argv"])
        case["compilation"].update(compilation)
        case["artifacts"]["c"]["sha256"] = hashlib.sha256(marked).hexdigest()
        with patch.object(run_probes.atomic_provider, "check_provider"):
            command = mutation.mutation_compile_argv(report, case, new_source, "new.exe")
            self.assertEqual(command, [*self.prefix, "-std=c99", str(new_source), "-o", "new.exe", "-pthread"])
            case["compilation"]["atomicMarker"] = False
            with self.assertRaisesRegex(ValueError, "policy differs"):
                mutation.mutation_compile_argv(report, case, new_source, "new.exe")
            case["compilation"]["atomicMarker"] = True
            Path(self.source).write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "recorded SHA"):
                mutation.mutation_compile_argv(report, case, new_source, "new.exe")

            plain = b"int x;\n"
            Path(self.source).write_bytes(plain)
            new_source.write_bytes(marked)
            case["artifacts"]["c"]["sha256"] = hashlib.sha256(plain).hexdigest()
            case["compilation"].update(atomicMarker=False, compileFlags=["-std=c99"], linkFlags=["-pthread"],
                                       argv=[*self.prefix, "-std=c99", self.source, "-o", self.executable,
                                             "-pthread"])
            command = mutation.mutation_compile_argv(report, case, new_source, "new.exe")
            self.assertEqual(command, [*self.prefix, "-std=c99", "-DLMX_USE_LIBATOMIC=1", str(new_source),
                                       "-o", "new.exe", "-pthread", report["atomicProvider"]["path"]])

    def test_marked_unit_without_provider_refuses_before_compile(self):
        report = self.atomic_report()
        del report["atomicProvider"]
        source = self.directory / "marked.c"
        source.write_bytes(b"/* LMX atomic operations used by this translation unit. */\n")
        with self.assertRaisesRegex(ValueError, "explicit pinned atomic provider"):
            run_probes.atomic_policy(report, source, ["-std=c99"], [])

        report_path = self.directory / "report.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        printed = self.directory / "lower-run.log"
        printed.write_text("=== run\nmarked\nexpected 7\n=== c\n"
                           "/* LMX atomic operations used by this translation unit. */\nint lmx_probe(void) { return 7; }\n"
                           "=== end\n", encoding="utf-8")
        with patch.object(run_probes.subprocess, "run") as compiler, \
                self.assertRaisesRegex(SystemExit, "explicit pinned atomic provider"):
            run_probes.main([str(printed), str(self.directory / "out"), "--compiler-report", str(report_path)])
        compiler.assert_not_called()

    def test_exact_marker_and_reserved_manual_define(self):
        report = self.atomic_report()
        source = self.directory / "near.c"
        source.write_bytes(b" /* LMX atomic operations used by this translation unit. */\n")
        with patch.object(run_probes.atomic_provider, "check_provider"):
            marker, _, flags, links = run_probes.atomic_policy(report, source, ["-std=c99"], ["-pthread"])
            self.assertFalse(marker)
            self.assertEqual((flags, links), (["-std=c99"], ["-pthread"]))
            for manual in (["-DLMX_USE_LIBATOMIC=1"], ["-D", "LMX_USE_LIBATOMIC=1"]):
                with self.subTest(manual=manual), self.assertRaisesRegex(ValueError, "reserved"):
                    run_probes.atomic_policy(report, source, manual, [])
            for manual in (["-latomic"], ["-l", "atomic"], ["-l:libatomic.so.1"],
                           ["-Wl,-latomic"], ["-Wl,-l,atomic"], ["/elsewhere/libatomic.so.1"]):
                with self.subTest(manual=manual), self.assertRaisesRegex(ValueError, "Manual libatomic"):
                    run_probes.atomic_policy(report, source, ["-std=c99"], manual)

    def test_atomic_report_without_per_case_policy_is_refused(self):
        report = self.atomic_report()
        argv = [*self.prefix, "-std=c99", self.source, "-o", self.executable, "-pthread"]
        with self.assertRaisesRegex(ValueError, "requires a per-case"):
            mutation.mutation_compile_argv(report, self.case(argv), "new.c", "new.exe")

    def test_tcc_windows_keeps_boolean_marker_but_bad_target_is_refused(self):
        report = self.atomic_report()
        del report["atomicProvider"]
        report["target"] = {"targetOs": "win", "dataModel": "llp64"}
        source = self.directory / "plain.c"
        source.write_bytes(b"int x;\n")
        marker, _, flags, links = run_probes.atomic_policy(report, source, ["-std=c99"], [])
        self.assertIs(marker, False)
        self.assertEqual((flags, links), (["-std=c99"], []))
        report["target"] = {}
        with self.assertRaisesRegex(ValueError, "lacks a valid target"):
            run_probes.atomic_policy(report, source, ["-std=c99"], [])

    def test_unmarked_tcc_linux_ilp32_does_not_require_elf64(self):
        report = self.atomic_report()
        del report["atomicProvider"]
        report["target"] = {"targetOs": "linux", "dataModel": "ilp32"}
        report_path = self.directory / "report.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        source = self.directory / "lower-run.log"
        source.write_text("=== run\nplain\nexpected 7\n=== c\nint lmx_probe(void) { return 7; }\n=== end\n",
                          encoding="utf-8")

        def fake_run(argv, **kwargs):
            if len(argv) > 1:
                Path(argv[argv.index("-o") + 1]).write_bytes(b"non-ELF mock")
                return SimpleNamespace(returncode=0, stdout="", stderr="")
            return SimpleNamespace(returncode=0, stdout="7\n", stderr="")

        with patch.object(run_probes.subprocess, "run", side_effect=fake_run), \
                patch.object(run_probes.atomic_provider, "inspect_elf") as inspect:
            self.assertEqual(run_probes.main([str(source), str(self.directory / "out"),
                                              "--compiler-report", str(report_path)]), 0)
        inspect.assert_not_called()

    def test_checked_gcc_keeps_its_explicit_flags_without_provider_policy(self):
        report = self.atomic_report()
        del report["atomicProvider"]
        report["compiler"]["family"] = "gcc"
        source = self.directory / "marked.c"
        source.write_bytes(b"/* LMX atomic operations used by this translation unit. */\n")
        marker, _, flags, links = run_probes.atomic_policy(report, source, ["-std=c99"], ["-latomic"])
        self.assertIsNone(marker)
        self.assertEqual((flags, links), (["-std=c99"], ["-latomic"]))

    def test_changed_atomic_loader_receipt_refuses_and_saves_evidence(self):
        report = self.atomic_report()
        report_path = self.directory / "report.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        source = self.directory / "lower-run.log"
        source.write_text("=== run\nmarked\nexpected 7\n=== c\n"
                          "/* LMX atomic operations used by this translation unit. */\nint lmx_probe(void) { return 7; }\n"
                          "=== end\n", encoding="utf-8")
        work = self.directory / "out"

        def fake_run(argv, **kwargs):
            if len(argv) > 1:
                Path(argv[argv.index("-o") + 1]).write_bytes(b"executable")
                return SimpleNamespace(returncode=0, stdout="", stderr="")
            return SimpleNamespace(returncode=0, stdout="7\n", stderr="")

        with patch.object(run_probes.subprocess, "run", side_effect=fake_run), \
                patch.object(run_probes.atomic_provider, "check_provider"), \
                patch.object(run_probes.atomic_provider, "inspect_elf", return_value={}), \
                patch.object(run_probes.atomic_provider, "loader_preflight", side_effect=[
                    ({"LD_LIBRARY_PATH": "/safe"}, {"resolvedPath": "/before"}),
                    ({"LD_LIBRARY_PATH": "/safe"}, {"resolvedPath": "/after"})]), \
                self.assertRaisesRegex(SystemExit, "loader receipt changed"):
            run_probes.main([str(source), str(work), "--compiler-report", str(report_path)])
        receipt = json.loads((work / "marked.receipt.json").read_text())
        self.assertEqual(receipt["executionExit"], 0)
        self.assertTrue(receipt["stale"])
        self.assertIn("atomic loader receipt changed during execution", receipt["postflightErrors"])

    def test_compiler_launch_failure_still_checks_changed_probe_source(self):
        report = self.atomic_report()
        report_path = self.directory / "report.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        source = self.directory / "lower-run.log"
        source.write_text("=== run\nplain\nexpected 7\n=== c\nint lmx_probe(void) { return 7; }\n=== end\n",
                          encoding="utf-8")
        work = self.directory / "out"

        def fail_after_edit(argv, **kwargs):
            (work / "plain.c").write_text("changed\n", encoding="utf-8")
            raise OSError("primary compiler launch failure")

        with patch.object(run_probes.subprocess, "run", side_effect=fail_after_edit), \
                patch.object(run_probes.atomic_provider, "check_provider"), \
                self.assertRaisesRegex(SystemExit, "primary compiler launch failure"):
            run_probes.main([str(source), str(work), "--compiler-report", str(report_path)])
        receipt = json.loads((work / "plain.receipt.json").read_text())
        self.assertIn("primary compiler launch failure", receipt["compilationError"])
        self.assertTrue(receipt["stale"])
        self.assertTrue(any("recorded SHA" in error for error in receipt["compilePostflightErrors"]))

    def test_mutation_compiler_exception_preserves_primary_and_postflight(self):
        source = self.directory / "mutant.c"
        source.write_bytes(b"original\n")
        source_sha = hashlib.sha256(source.read_bytes()).hexdigest()
        receipt_path = self.directory / "mutation-receipt.json"
        receipt = {"argv": ["compiler"]}

        def fail_after_edit():
            source.write_bytes(b"changed\n")
            raise OSError("primary mutant compiler failure")

        with self.assertRaisesRegex(OSError, "primary mutant compiler failure"):
            mutation.mutation_compile_phase(fail_after_edit, source, source_sha, None, receipt, receipt_path)
        saved = json.loads(receipt_path.read_text())
        self.assertIn("primary mutant compiler failure", saved["compilationError"])
        self.assertTrue(saved["stale"])
        self.assertTrue(any("recorded SHA" in error for error in saved["compilePostflightErrors"]))

    def test_probe_execution_exception_preserves_primary_and_postflight(self):
        report = self.atomic_report()
        report_path = self.directory / "report.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        source = self.directory / "lower-run.log"
        source.write_text("=== run\nplain\nexpected 7\n=== c\nint lmx_probe(void) { return 7; }\n=== end\n",
                          encoding="utf-8")
        work = self.directory / "out"
        primary = OSError("primary probe execution failure")

        def fake_run(argv, **kwargs):
            if len(argv) > 1:
                Path(argv[argv.index("-o") + 1]).write_bytes(b"executable")
                return SimpleNamespace(returncode=0, stdout="", stderr="")
            (work / "plain.c").write_text("changed\n", encoding="utf-8")
            (work / "plain.exe").write_bytes(b"changed executable")
            raise primary

        with patch.object(run_probes.subprocess, "run", side_effect=fake_run), \
                patch.object(run_probes.atomic_provider, "check_provider"), \
                patch.object(run_probes.atomic_provider, "inspect_elf", return_value={}), \
                self.assertRaises(OSError) as error:
            run_probes.main([str(source), str(work), "--compiler-report", str(report_path)])
        self.assertIs(error.exception, primary)
        receipt = json.loads((work / "plain.receipt.json").read_text())
        self.assertIn("primary probe execution failure", receipt["executionError"])
        self.assertIsNone(receipt["executionExit"])
        self.assertTrue(receipt["stale"])
        self.assertTrue(any("recorded SHA" in item for item in receipt["postflightErrors"]))
        self.assertIn("executable changed during execution", receipt["postflightErrors"])

    def test_mutant_execution_exception_preserves_primary_and_postflight(self):
        source = self.directory / "mutant.c"
        source.write_bytes(b"original\n")
        executable = self.directory / "mutant"
        executable.write_bytes(b"executable")
        source_sha = hashlib.sha256(source.read_bytes()).hexdigest()
        exe_sha = hashlib.sha256(executable.read_bytes()).hexdigest()
        receipt = {"executableSha256": exe_sha, "stale": False}
        receipt_path = self.directory / "mutation-receipt.json"
        primary = OSError("primary mutant execution failure")

        def fail_after_edit():
            source.write_bytes(b"changed\n")
            executable.write_bytes(b"changed executable")
            raise primary

        with self.assertRaises(OSError) as error:
            mutation.mutation_execution_phase(fail_after_edit, source, source_sha, executable, None, False,
                                              self.directory, {}, receipt, receipt_path)
        self.assertIs(error.exception, primary)
        saved = json.loads(receipt_path.read_text())
        self.assertIn("primary mutant execution failure", saved["executionError"])
        self.assertIsNone(saved["executionExit"])
        self.assertTrue(saved["stale"])
        self.assertTrue(any("recorded SHA" in item for item in saved["postflightErrors"]))
        self.assertIn("Mutant executable changed during the run", saved["postflightErrors"])

    def test_failed_compiler_exit_and_changed_probe_keep_both_diagnostics(self):
        report = self.atomic_report()
        report_path = self.directory / "report.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        source = self.directory / "lower-run.log"
        source.write_text("=== run\nplain\nexpected 7\n=== c\nint lmx_probe(void) { return 7; }\n=== end\n",
                          encoding="utf-8")
        work = self.directory / "out"

        def fail_after_edit(argv, **kwargs):
            (work / "plain.c").write_text("changed\n", encoding="utf-8")
            return SimpleNamespace(returncode=2, stdout="", stderr="original compiler diagnostic")

        with patch.object(run_probes.subprocess, "run", side_effect=fail_after_edit), \
                patch.object(run_probes.atomic_provider, "check_provider"), \
                self.assertRaisesRegex(SystemExit, r"C compilation failed \(2\)"):
            run_probes.main([str(source), str(work), "--compiler-report", str(report_path)])
        receipt = json.loads((work / "plain.receipt.json").read_text())
        self.assertEqual(receipt["compilationExit"], 2)
        self.assertEqual(receipt["compilationStderr"], "original compiler diagnostic")
        self.assertTrue(any("recorded SHA" in error for error in receipt["compilePostflightErrors"]))

    def test_reference_fixture_pinned_in_structured_and_optional_in_legacy(self):
        fixture = self.directory / "lower-reference.txt"
        fixture.write_bytes(b"reference\n")
        reference = Path("lmx-dev/kernel-draft/tests/lower-reference.txt")
        digest = hashlib.sha256(fixture.read_bytes()).hexdigest()
        structured = {"compiler": {"compileFlags": []}, "inputsAfter": {reference.as_posix(): digest}}
        self.assertEqual(mutation.check_reference_fixture(structured, fixture, reference), (digest, True))
        windows_key = reference.as_posix().replace("/", "\\")
        windows_report = {"compiler": {"compileFlags": []}, "inputsAfter": {windows_key: digest}}
        self.assertEqual(mutation.check_reference_fixture(windows_report, fixture, reference), (digest, True))
        ambiguous = {"compiler": {"compileFlags": []},
                     "inputsAfter": {reference.as_posix(): digest, windows_key: digest}}
        with self.assertRaisesRegex(ValueError, "Ambiguous duplicate"):
            mutation.check_reference_fixture(ambiguous, fixture, reference)
        with self.assertRaisesRegex(ValueError, "does not pin"):
            mutation.check_reference_fixture({"compiler": {"compileFlags": []}}, fixture, reference)
        self.assertEqual(mutation.check_reference_fixture({"compiler": {}}, fixture, reference), (digest, False))
        fixture.write_bytes(b"changed\n")
        with self.assertRaisesRegex(ValueError, "differs"):
            mutation.check_reference_fixture(structured, fixture, reference)

    def test_probe_log_snapshot_requires_hash_for_structured_and_checks_it_for_legacy(self):
        log = self.directory / "lower-run.log"
        log.write_bytes(b"=== run\nprobe\n")
        digest = hashlib.sha256(log.read_bytes()).hexdigest()
        case = {"execution": {"log": str(log), "logSha256": digest}}
        structured = {"compiler": {"compileFlags": []}}
        snapshot = self.directory / "snapshot.log"
        self.assertEqual(mutation.snapshot_probe_log(structured, case, snapshot), (digest, True))
        self.assertEqual(snapshot.read_bytes(), log.read_bytes())
        with self.assertRaisesRegex(ValueError, "already exists"):
            mutation.snapshot_probe_log(structured, case, snapshot)
        unpinned = {"execution": {"log": str(log)}}
        with self.assertRaisesRegex(ValueError, "does not pin"):
            mutation.snapshot_probe_log(structured, unpinned, self.directory / "missing.log")
        self.assertEqual(mutation.snapshot_probe_log({"compiler": {}}, unpinned,
                                                     self.directory / "legacy.log"), (digest, False))
        wrong = {"execution": {"log": str(log), "logSha256": "0" * 64}}
        for report in (structured, {"compiler": {}}):
            with self.subTest(report=report), self.assertRaisesRegex(ValueError, "differs"):
                mutation.snapshot_probe_log(report, wrong, self.directory / "wrong.log")
        invalid = {"execution": {"log": str(log), "logSha256": "invalid"}}
        with self.assertRaisesRegex(ValueError, "Invalid lower-run log SHA"):
            mutation.snapshot_probe_log(structured, invalid, self.directory / "invalid.log")
        with self.assertRaisesRegex(ValueError, "path is missing"):
            mutation.snapshot_probe_log(structured, {"execution": {}}, self.directory / "no-path.log")

        def copy_different_bytes(source, destination):
            Path(destination).write_bytes(b"changed during copy\n")

        with patch.object(mutation.shutil, "copyfile", side_effect=copy_different_bytes), \
                self.assertRaisesRegex(ValueError, "changed while it was copied"):
            mutation.snapshot_probe_log(structured, case, self.directory / "changed-copy.log")

    def test_probe_log_snapshot_uses_windows_and_linux_paths_without_rewriting(self):
        digest = "a" * 64
        report = {"compiler": {"compileFlags": []}}
        for index, raw_path in enumerate((r"C:\LMX\build\lower-run.log", "/opt/apps/LMX/build/lower-run.log")):
            events = []

            def fake_sha(path):
                events.append(("sha", path))
                return digest

            def fake_copy(source, destination):
                events.append(("copy", source, destination))

            destination = self.directory / f"snapshot-{index}.log"
            case = {"execution": {"log": raw_path, "logSha256": digest}}
            with self.subTest(path=raw_path), patch.object(mutation, "sha", side_effect=fake_sha), \
                    patch.object(mutation.shutil, "copyfile", side_effect=fake_copy):
                self.assertEqual(mutation.snapshot_probe_log(report, case, destination), (digest, True))
            self.assertEqual(events, [("sha", Path(raw_path)), ("copy", Path(raw_path), destination),
                                      ("sha", destination)])

    def test_probe_units_get_individual_flags_and_loader_receipts(self):
        report = self.atomic_report()
        report_path = self.directory / "report.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        source = self.directory / "lower-run.log"
        source.write_text("=== run\nmarked\nexpected 7\n=== c\n"
                          "/* LMX atomic operations used by this translation unit. */\nint lmx_probe(void) { return 7; }\n"
                          "=== run\nplain\nexpected 7\n=== c\nint lmx_probe(void) { return 7; }\n=== end\n",
                          encoding="utf-8")
        work = self.directory / "out"
        commands, run_envs = [], []

        def fake_run(argv, **kwargs):
            if len(argv) > 1:
                commands.append(argv)
                Path(argv[argv.index("-o") + 1]).write_bytes(b"executable")
                return SimpleNamespace(returncode=0, stdout="", stderr="")
            run_envs.append(kwargs.get("env"))
            return SimpleNamespace(returncode=0, stdout="7\n", stderr="")

        def fake_preflight(executable, provider, case_dir, environment):
            return {**environment, "LD_LIBRARY_PATH": str(case_dir)}, {"resolvedPath": provider["path"]}

        with patch.object(run_probes.subprocess, "run", side_effect=fake_run), \
                patch.object(run_probes.atomic_provider, "check_provider"), \
                patch.object(run_probes.atomic_provider, "inspect_elf", return_value={}) as inspect, \
                patch.object(run_probes.atomic_provider, "loader_preflight", side_effect=fake_preflight) as loader:
            self.assertEqual(run_probes.main([str(source), str(work), "--compiler-report", str(report_path)]), 0)
        self.assertIn("-DLMX_USE_LIBATOMIC=1", commands[0])
        self.assertEqual(commands[0][-1], report["atomicProvider"]["path"])
        self.assertNotIn("-DLMX_USE_LIBATOMIC=1", commands[1])
        self.assertNotIn(report["atomicProvider"]["path"], commands[1])
        self.assertEqual([call.args[2] for call in inspect.call_args_list], [True, False])
        self.assertEqual(loader.call_count, 2)
        self.assertIn("LD_LIBRARY_PATH", run_envs[0])
        self.assertIsNone(run_envs[1])
        self.assertTrue(json.loads((work / "marked.receipt.json").read_text())["atomicMarker"])
        self.assertFalse(json.loads((work / "plain.receipt.json").read_text())["atomicMarker"])


if __name__ == "__main__":
    unittest.main()
