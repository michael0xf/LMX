"""Input snapshots cover real runtime fixtures without invoking a compiler."""

from pathlib import Path
import sys
import tempfile
from threading import Event
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_kernel_draft as checker


class FixtureInventoryTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.draft = self.root / "lmx-dev/kernel-draft"
        self.tests = self.draft / "tests"
        self.tests.mkdir(parents=True)
        (self.root / "lmx-dev/bootstrap").mkdir(parents=True)
        (self.root / "tools/lmx_dev").mkdir(parents=True)
        self.compiler_driver = self.root / "lmx-dev/c99.py"
        self.compiler_driver.write_text("# Compiler selection\n", encoding="utf-8")
        self.manifest = self.draft / "bootstrap-check.json"
        self.manifest.write_text("{}")
        self.source = self.tests / "acceptance.lm2"
        self.source.write_text("data")
        self.runner = SimpleNamespace(config=self.root / "build/config.json")
        self.root_patch = patch.object(checker, "ROOT", self.root)
        self.root_patch.start()
        self.addCleanup(self.root_patch.stop)
        self.set_patch = patch.object(checker, "source_set", side_effect=self.source_set)
        self.source_set_mock = self.set_patch.start()
        self.addCleanup(self.set_patch.stop)

    def source_set(self, root, source, entry, target):
        return {"manifest": str(self.manifest), "sources": [str(self.source)],
                "entry": entry, "target_os": "linux", "data_model": "lp64"}

    def test_two_trees_watch_only_their_own_same_named_fixture(self):
        new = self.root / "lmx-dev/kernel-3"
        new_tests = new / "tests"
        new_tests.mkdir(parents=True)
        (new_tests / "acceptance.lm2").write_text("new")
        (new / "bootstrap-check.json").write_text("{}")
        for directory, text in ((self.tests, "old"), (new_tests, "new")):
            (directory / "header-p0-expected.txt").write_text(text)

        def closure(root, source, entry, target):
            return {"manifest": str(source.parent.parent / "bootstrap-check.json"), "sources": [str(source)],
                    "entry": entry, "target_os": "linux", "data_model": "lp64"}

        with patch.object(checker, "source_set", side_effect=closure):
            _, old_before = checker.source_inventory(r"L1EmitHeaderCheck\run", self.runner)
            request, new_before = checker.source_inventory(r"L1EmitHeaderCheck\run", self.runner, tree_root="lmx-dev/kernel-3")
            self.assertEqual(request["manifest"], str(new / "bootstrap-check.json"))
            (new_tests / "header-p0-expected.txt").write_text("changed")
            _, old_after = checker.source_inventory(r"L1EmitHeaderCheck\run", self.runner)
            _, new_after = checker.source_inventory(r"L1EmitHeaderCheck\run", self.runner, tree_root="lmx-dev/kernel-3")
        self.assertEqual(old_before, old_after)
        self.assertNotEqual(new_before, new_after)
        self.assertTrue(all("kernel-3" not in name for name in old_before))
        self.assertTrue(any("kernel-3" in name for name in new_before))

    def test_selected_tree_rejects_other_manifest(self):
        new = self.root / "lmx-dev/kernel-3"
        (new / "tests").mkdir(parents=True)
        (new / "tests/acceptance.lm2").write_text("new")
        (new / "bootstrap-check.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "selected tree's bootstrap-check"):
            checker.source_inventory(r"DraftChecks\run", self.runner, tree_root="lmx-dev/kernel-3")

    def test_in_place_fixture_change_during_execution_marks_case_stale(self):
        reference = self.tests / "header-p0-expected.txt"
        extra = self.tests / "header-p0-input.txt"
        reference.write_text("before")
        extra.write_text("same")
        directory = self.root / "build/kernel-draft/run/l1_emit_header"
        directory.mkdir(parents=True)
        binary = directory / "program"
        binary.write_bytes(b"executable")
        request, before = checker.source_inventory(r"L1EmitHeaderCheck\run", self.runner, cwd=directory)
        work = {"case": "l1_emit_header", "entry": request["entry"], "directory": str(directory),
                "executable": {"path": str(binary), "sha256": checker.sha(binary)}}
        ctx = {"before": before, "request": request}

        def changed_fixture(*args, **kwargs):
            reference.write_text("after")
            return {"execution": "completed", "exitCode": 0}

        with patch.object(checker, "process", side_effect=changed_fixture):
            checker.execute_case(work, ctx, self.runner, None, Event(),
                                 SimpleNamespace(timeout=30, no_sanitizers=False), {}, False)
        self.assertEqual(work["result"], "failed")
        self.assertTrue(work["stale"])
        self.assertIn("changed during this case", work["message"])

    def test_failed_native_exit_keeps_its_error_and_records_changed_fixture(self):
        reference = self.tests / "header-p0-expected.txt"
        reference.write_text("before")
        (self.tests / "header-p0-input.txt").write_text("same")
        cwd = self.root / "build/kernel-draft/run/l1_emit_header"
        cwd.mkdir(parents=True)
        binary = cwd / "program"
        binary.write_bytes(b"executable")
        request, before = checker.source_inventory(r"L1EmitHeaderCheck\run", self.runner, cwd=cwd)
        work = {"case": "l1_emit_header", "entry": request["entry"], "directory": str(cwd),
                "executable": {"path": str(binary), "sha256": checker.sha(binary)}}

        def fail_and_change(*args, **kwargs):
            reference.write_text("after")
            return {"execution": "completed", "exitCode": 9}

        with patch.object(checker, "process", side_effect=fail_and_change):
            checker.execute_case(work, {"before": before, "request": request}, self.runner, None, Event(),
                                 SimpleNamespace(timeout=30, no_sanitizers=False), {}, False)
        self.assertEqual(work["result"], "failed")
        self.assertTrue(work["stale"])
        self.assertIn("expected exit 0", work["message"])
        self.assertEqual(work["execution"]["exitCode"], 9)

    def test_one_run_snapshot_hashes_shared_closure_only_once(self):
        entries = [r"DraftChecks\run"] * 53
        original = checker.sha
        with patch.object(checker, "sha", wraps=original) as digest:
            snapshot = checker.run_inventory(entries, self.runner)
        paths = [call.args[0] for call in digest.call_args_list]
        self.assertEqual(paths.count(self.source), 1)
        self.assertEqual(paths.count(self.manifest), 1)
        self.assertEqual(paths.count(self.compiler_driver), 1)
        self.assertIsNone(snapshot[str(Path("lmx-dev/kernel-draft/module-ledger.json"))])
        self.assertEqual(len(snapshot), 4)
        self.assertEqual(self.source_set_mock.call_count, 1)

    def test_unrelated_fixture_does_not_mark_an_individual_case_stale(self):
        reference = self.tests / "header-p0-expected.txt"
        reference.write_text("before")
        _, before = checker.source_inventory(r"DraftChecks\run", self.runner)
        reference.write_text("after")
        _, after = checker.source_inventory(r"DraftChecks\run", self.runner)
        self.assertEqual(before, after)

    def test_fixture_list_becoming_malformed_during_execution_is_stale(self):
        parser_list = self.tests / "parser-set-reference.txt"
        file = self.root / "tests/parser/current/a.lmx"
        file.parent.mkdir(parents=True)
        file.write_bytes(b"source")
        rel, expected = b"tests/parser/current/a.lmx", b"graph"
        parser_list.write_bytes(b"== 0 " + str(len(rel)).encode() + b" " + str(len(expected)).encode()
                                + b" 0 0 0 0 0 0\n" + rel + expected)
        cwd = self.root / "build/kernel-draft/run/parser_set"
        cwd.mkdir(parents=True)
        binary = cwd / "program"
        binary.write_bytes(b"executable")
        request, before = checker.source_inventory(r"ParserSetCheck\run", self.runner, cwd=cwd)
        work = {"case": "parser_set", "entry": request["entry"], "directory": str(cwd),
                "executable": {"path": str(binary), "sha256": checker.sha(binary)}}

        def corrupt_list(*args, **kwargs):
            parser_list.write_bytes(b"incomplete")
            return {"execution": "completed", "exitCode": 0}

        with patch.object(checker, "process", side_effect=corrupt_list):
            checker.execute_case(work, {"before": before, "request": request}, self.runner, None, Event(),
                                 SimpleNamespace(timeout=30, no_sanitizers=False), {}, False)
        self.assertEqual(work["result"], "failed")
        self.assertTrue(work["stale"])
        self.assertIn("Malformed parser-set-reference.txt", work["inputCheckError"])

    def test_listed_sources_are_watched_and_lists_are_read_once(self):
        parser_list = self.tests / "parser-set-reference.txt"
        lexer_list = self.tests / "lexer-reference.txt"
        file = self.root / "tests/parser/current/a.lmx"
        file.parent.mkdir(parents=True)
        file.write_bytes(b"source")
        rel = b"tests/parser/current/a.lmx"
        expected = b"graph"
        parser_list.write_bytes(b"== 0 " + str(len(rel)).encode() + b" " + str(len(expected)).encode()
                                + b" 0 0 0 0 0 0\n" + rel + expected)
        lexer_list.write_bytes(b"12345678 12345678 " + rel + b"\n")
        original = Path.read_bytes
        reads = []

        def recorded(path):
            reads.append(path)
            return original(path)

        with patch.object(Path, "read_bytes", recorded):
            before = checker.run_inventory([r"LexerCheck\run", r"ParserSetCheck\run",
                                            r"PrinterCheck\run"], self.runner)
        self.assertEqual(reads.count(parser_list), 1)
        self.assertEqual(reads.count(lexer_list), 1)
        self.assertIn(str(file.relative_to(self.root)), before)
        file.write_bytes(b"changed")
        after = checker.run_inventory([r"LexerCheck\run", r"ParserSetCheck\run",
                                       r"PrinterCheck\run"], self.runner)
        self.assertNotEqual(before, after)

    def test_cwd_relative_expected_absence_is_watched(self):
        for name in ("parser-stream-reference.txt", "parser-stream-long.txt"):
            (self.tests / name).write_bytes(b"fixture")
        fence = self.root / "tests/parser/current/standalone_fence.lmx"
        fence.parent.mkdir(parents=True)
        fence.write_bytes(b"fixture")
        cwd = self.root / "build/kernel-draft/run/parser_stream"
        cwd.mkdir(parents=True)
        _, before = checker.source_inventory(r"ParserStreamCheck\run", self.runner, cwd=cwd)
        absent = cwd / "parser-stream-absent.lm2"
        self.assertIsNone(before[str(absent.relative_to(self.root))])
        absent.write_bytes(b"unexpected")
        _, after = checker.source_inventory(r"ParserStreamCheck\run", self.runner, cwd=cwd)
        self.assertNotEqual(before, after)
        # Even when the root-wide digest has no cwd paths, the case's finding
        # must make the top-level report stale.
        self.assertTrue(checker.run_is_stale({"source": "same"}, {"source": "same"}, [{"stale": True}]))
        self.assertFalse(checker.run_is_stale({"source": "same"}, {"source": "same"}, [{"stale": False}]))

    def test_run_snapshot_matches_the_union_including_case_cwd(self):
        for name in ("parser-stream-reference.txt", "parser-stream-long.txt"):
            (self.tests / name).write_bytes(b"fixture")
        fence = self.root / "tests/parser/current/standalone_fence.lmx"
        fence.parent.mkdir(parents=True)
        fence.write_bytes(b"fixture")
        cwd = self.root / "build/kernel-draft/run/parser_stream"
        cwd.mkdir(parents=True)
        _, translator = checker.source_inventory(r"FormsCheck\run", self.runner)
        _, case = checker.source_inventory(r"ParserStreamCheck\run", self.runner, cwd=cwd)
        after = checker.run_inventory([r"FormsCheck\run", r"ParserStreamCheck\run"],
                                      self.runner, cwd=cwd)
        self.assertEqual({**translator, **case}, after)

    def test_fixture_symlink_outside_root_is_rejected(self):
        fixture = self.tests / "header-p0-expected.txt"
        original_resolve = Path.resolve

        def resolved(path, *args, **kwargs):
            if path == fixture:
                return self.root.parent / "outside-fixture"
            return original_resolve(path, *args, **kwargs)

        with patch.object(Path, "resolve", resolved):
            with self.assertRaisesRegex(ValueError, "Fixture resolves outside the project"):
                checker.source_inventory(r"L1EmitHeaderCheck\run", self.runner)


if __name__ == "__main__":
    unittest.main()
