"""Source-only method links must identify a retained catalogue description."""
from copy import deepcopy
import gzip
import json
from pathlib import Path
import tempfile
import unittest

from build_c_catalog import catalog_dir, ident
from method_source_links import enrich_source_catalogue


class MethodSourceLinksTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        catalogue = Path(__file__).resolve().parents[1]
        cls.repository_catalogue = catalogue
        index = json.loads(gzip.decompress((catalogue / "bindings/index.json.gz").read_bytes()))
        binding = index["unavailable"]["capi_22cb006ea8444816"]  # minmea_scan, variadic
        cls.record = {key: binding[key] for key in ("id", "component", "symbol")}
        cls.record.update(available=False, sources=[dict(binding["source"], role="native_declaration")])
        cls.filename = ident(binding["component"]) + ".lmx"
        cls.component_bytes = (catalog_dir(catalogue) / cls.filename).read_bytes()
        cls.schema_bytes = (catalog_dir(catalogue) / "schema.lmx").read_bytes()

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.project = Path(directory.name)
        self.catalogue = self.project / "docs/core_catalog"
        self.folder = catalog_dir(self.catalogue)
        self.folder.mkdir(parents=True)
        self.component = self.folder / self.filename
        self.component.write_bytes(self.component_bytes)
        self.schema = self.folder / "schema.lmx"
        self.schema.write_bytes(self.schema_bytes)
        self.records = {self.record["id"]: deepcopy(self.record)}

    def test_exact_entry_and_snapshots_are_attached_without_mutating_the_input(self):
        before = deepcopy(self.records)
        snapshots = {}
        output = enrich_source_catalogue(self.records, self.catalogue, snapshots)
        self.assertEqual(self.records, before)
        location = output[self.record["id"]]["source_catalogue"]
        self.assertEqual(location["path"], self.component.relative_to(self.project).as_posix())
        self.assertEqual(location["role"], "description")
        target = self.component.read_text().splitlines()[location["line"] - 1]
        self.assertTrue(target.startswith('        @: ' + self.record["id"] + ' ("minmea_scan";'))
        self.assertEqual(snapshots, {self.schema: self.schema_bytes, self.component: self.component_bytes})

    def test_an_executable_adapter_needs_no_catalogue_fallback(self):
        record = self.records[self.record["id"]]
        record["available"] = True
        record["source_catalogue"] = {"path": "obsolete.lmx", "line": 1, "role": "description"}
        self.schema.unlink()
        snapshots = {}
        output = enrich_source_catalogue(self.records, self.catalogue, snapshots)
        self.assertNotIn("source_catalogue", output[self.record["id"]])
        self.assertEqual(snapshots, {})

    def test_same_id_with_a_different_symbol_is_rejected(self):
        self.records[self.record["id"]]["symbol"] = "different_method"
        with self.assertRaisesRegex(ValueError, "method identity mismatch"):
            enrich_source_catalogue(self.records, self.catalogue)

    def test_a_different_c_declaration_is_rejected(self):
        self.records[self.record["id"]]["sources"][0]["line"] += 1
        with self.assertRaisesRegex(ValueError, "C declaration mismatch"):
            enrich_source_catalogue(self.records, self.catalogue)

    def test_an_unrelated_header_cannot_share_the_catalogue_description(self):
        self.records[self.record["id"]]["sources"].append({
            "path": "unrelated.h", "line": 1, "role": "declaration_documentation",
        })
        with self.assertRaisesRegex(ValueError, "header mismatch"):
            enrich_source_catalogue(self.records, self.catalogue)

    def test_reviewed_argument_layout_header_does_not_redefine_the_c_declaration(self):
        from argument_help import enrich_argument_meanings

        catalogue = self.repository_catalogue
        eid = "capi_2b3a0ea05905e46c"  # mongoc_cursor_set_hint
        help_index = json.loads(gzip.decompress((catalogue / "bindings/help/index.json.gz").read_bytes()))
        supplement = json.loads(gzip.decompress((catalogue / "bindings/argument_help_sources.json.gz").read_bytes()))
        supplement = dict(supplement, entries={eid: supplement["entries"][eid]})
        records = enrich_argument_meanings({eid: help_index["entries"][eid]}, supplement)
        original = deepcopy(records[eid])
        self.assertTrue(any(source["role"] == "reviewed_prepared_object_contents"
                            and source["path"].endswith("/mongoc-cursor-private.h")
                            for source in original["sources"]))
        snapshots = {}
        output = enrich_source_catalogue(records, catalogue, snapshots)
        self.assertEqual(records[eid], original)
        location = output[eid]["source_catalogue"]
        self.assertEqual(location["role"], "description")
        target = snapshots[catalogue.parents[1] / location["path"]].decode().splitlines()[location["line"] - 1]
        self.assertTrue(target.startswith('        @: ' + eid + ' ("mongoc_cursor_set_hint";'))

    def test_component_identity_is_checked_inside_the_file(self):
        self.component.write_text(self.component.read_text().replace("geospatial:minmea", "another:minmea"))
        with self.assertRaisesRegex(ValueError, "component mismatch"):
            enrich_source_catalogue(self.records, self.catalogue)

    def test_a_duplicate_catalogue_entry_cannot_choose_an_arbitrary_line(self):
        content = self.component.read_text()
        entry = next(line for line in content.splitlines()
                     if line.startswith("        @: " + self.record["id"] + " "))
        self.component.write_text(content + entry + "\n")
        with self.assertRaisesRegex(ValueError, "Missing or duplicated source catalogue entry"):
            enrich_source_catalogue(self.records, self.catalogue)

    def test_changed_captured_input_is_rejected(self):
        snapshots = {self.schema: b"different snapshot"}
        with self.assertRaisesRegex(ValueError, "input changed during preparation"):
            enrich_source_catalogue(self.records, self.catalogue, snapshots)


if __name__ == "__main__":
    unittest.main()
