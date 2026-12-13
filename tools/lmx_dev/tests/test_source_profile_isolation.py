"""Profile claims are explicit and mixed manifest builds stop before the worker."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools.lmx_dev.graph_tools import GraphTools
from tools.lmx_dev.new_sources import source_set
from tools.lmx_dev.runner import public_result
from tools.lmx_dev.source_catalogue import SourceCatalogue, producer_hash
from tools.lmx_dev.tree_selection import DEFAULT_TREE


class SourceProfileBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.tools = GraphTools(self.root)

    def manifest(self, folder, model, target_os, entry="Package\\run"):
        directory = self.root / folder
        directory.mkdir(parents=True)
        (directory / "unit.lm2").write_text("Package:\n", encoding="utf-8")
        (directory / "bootstrap-check.json").write_text(json.dumps({
            "format": "lmx-bootstrap-check-1",
            "inputs": ["unit.lm2"],
            "entry": entry,
            "data_model": model,
            "targetOs": target_os,
        }), encoding="utf-8")
        return (directory / "bootstrap-check.json").relative_to(self.root).as_posix()

    def test_mixed_manifest_profiles_refuse_before_worker_or_catalogue_write(self):
        first = self.manifest("src/first", "lp64", "linux")
        second = self.manifest("src/second", "llp64", "win")
        with patch.object(self.tools, "_work", side_effect=AssertionError("worker must not start")) as work:
            with self.assertRaisesRegex(ValueError, "different data_model/target_os profiles"):
                self.tools.catalogue_build([first, second], phase="syntax", tree_root=DEFAULT_TREE)
        work.assert_not_called()

    def test_same_profile_manifests_form_one_profiled_scope(self):
        first = self.manifest("src/first", "lp64", "linux")
        second = self.manifest("src/second", "lp64", "linux")
        sources, entry, profile, manifests = self.tools._scope([first, second], DEFAULT_TREE)
        self.assertEqual(profile, {"data_model": "lp64", "target_os": "linux"})
        self.assertEqual(entry, "Package\\run")
        self.assertEqual(len(sources), 2)
        self.assertEqual(len(manifests), 2)

    def test_check_file_projection_retains_selected_profile_pair(self):
        answer = public_result({"execution": "completed", "result": "passed",
                                "dataModel": "llp64", "targetOs": "win"})
        self.assertEqual((answer["dataModel"], answer["targetOs"]), ("llp64", "win"))
        legacy = public_result({"execution": "completed", "result": "passed"})
        self.assertNotIn("dataModel", legacy)
        self.assertNotIn("targetOs", legacy)

    def test_distinct_manifest_entries_refuse_in_both_orders_before_worker(self):
        first = self.manifest("src/first", "lp64", "linux", "A\\run")
        second = self.manifest("src/second", "lp64", "linux", "B\\run")
        catalogue = SourceCatalogue(self.root, DEFAULT_TREE)
        names = [
            (self.root / "src/first/unit.lm2").relative_to(self.root).as_posix(),
            (self.root / "src/second/unit.lm2").relative_to(self.root).as_posix(),
        ]
        hashes = {name: hashlib.sha256((self.root / name).read_bytes()).hexdigest() for name in names}
        export = {"format": "lmx-source-graph-1", "files": [
            {"path": name, "phase": "syntax", "nodes": [], "decls": [], "refs": [],
             "csym": [], "diagnostics": []} for name in names
        ]}
        catalogue.ingest(export, {name: name for name in names}, hashes,
                         producer_hash(self.root), "syntax")
        original_database = catalogue.path.read_bytes()
        for scope in ([first, second], [second, first]):
            with self.subTest(scope=scope), patch.object(
                    self.tools, "_work", side_effect=AssertionError("worker must not start")) as work:
                with self.assertRaisesRegex(ValueError, "different entries"):
                    self.tools.catalogue_build(scope, phase="static", tree_root=DEFAULT_TREE)
                work.assert_not_called()
                self.assertEqual(catalogue.path.read_bytes(), original_database)
                self.assertEqual(catalogue.query("SELECT path FROM file ORDER BY path")["items"],
                                 [{"path": name} for name in names])

    def test_explicit_common_entry_is_order_independent_and_syntax_needs_no_entry(self):
        first = self.manifest("src/first", "lp64", "linux", "A\\run")
        second = self.manifest("src/second", "lp64", "linux", "B\\run")
        expected = {"data_model": "lp64", "target_os": "linux"}
        for scope in ([first, second], [second, first]):
            with self.subTest(scope=scope):
                sources, entry, profile, _ = self.tools._scope(scope, DEFAULT_TREE, "Common\\run")
                self.assertEqual(entry, "Common\\run")
                self.assertEqual(profile, expected)
                self.assertEqual(sources, sorted([
                    "src/first/unit.lm2", "src/second/unit.lm2",
                ]))
                with patch.object(self.tools, "_work", return_value={"result": "passed"}) as work:
                    self.tools.catalogue_build(scope, phase="static", entry="Common\\run",
                                               tree_root=DEFAULT_TREE)
                self.assertEqual(work.call_args.args[1], sources)
                self.assertEqual(work.call_args.args[2]["entry"], "Common\\run")
                syntax_sources, syntax_entry, _, _ = self.tools._scope(
                    scope, DEFAULT_TREE, require_entry=False)
                self.assertEqual(syntax_entry, "")
                self.assertEqual(syntax_sources, sources)

    def test_explicit_outer_manifest_does_not_reselect_nested_manifest(self):
        outer = self.root / "src/outer"
        nested = outer / "nested"
        nested.mkdir(parents=True)
        nested_source = nested / "unit.lm2"
        nested_source.write_text("Child:\n", encoding="utf-8")
        outer_source = outer / "other.lm2"
        outer_source.write_text("Parent:\n", encoding="utf-8")
        inner_manifest = nested / "bootstrap-check.json"
        inner_manifest.write_text(json.dumps({
            "format": "lmx-bootstrap-check-1", "inputs": ["unit.lm2"],
            "entry": "Child\\run", "data_model": "llp64", "targetOs": "win",
        }), encoding="utf-8")
        outer_manifest = outer / "bootstrap-check.json"
        outer_manifest.write_text(json.dumps({
            "format": "lmx-bootstrap-check-1", "inputs": ["nested", "other.lm2"],
            "entry": "Parent\\run", "data_model": "lp64", "targetOs": "linux",
        }), encoding="utf-8")
        outer_name = outer_manifest.relative_to(self.root).as_posix()
        expected_sources = sorted([
            nested_source.relative_to(self.root).as_posix(),
            outer_source.relative_to(self.root).as_posix(),
        ])

        with patch.object(self.tools, "_work", return_value={"result": "passed"}) as work:
            self.tools.catalogue_build(outer_name, phase="static", tree_root=DEFAULT_TREE)
        request = work.call_args.args[2]
        self.assertEqual(work.call_args.args[1], expected_sources)
        self.assertEqual(request["entry"], "Parent\\run")
        self.assertEqual((request["data_model"], request["target_os"]), ("lp64", "linux"))

        nearest = source_set(self.root, nested_source)
        self.assertEqual(nearest["manifest"], str(inner_manifest))
        self.assertEqual(nearest["sources"], [str(nested_source.resolve())])
        self.assertEqual((nearest["entry"], nearest["data_model"], nearest["target_os"]),
                         ("Child\\run", "llp64", "win"))


if __name__ == "__main__":
    unittest.main()
