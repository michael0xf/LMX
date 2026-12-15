"""Guard the metadata boundary of the scoped reading-link projection."""
from copy import deepcopy
import gzip
import json
from pathlib import Path
import tempfile
import unittest

import reading_metadata as metadata


class ReadingMetadataTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.project = Path(self.temporary.name)
        native = b'{"status":"retained-native-evidence","source_revision":"source-revision"}\n'
        self.write(metadata.NATIVE_REPORT, native)
        generated = {
            "bindings/help/demo.md": b"# Demo\n\n**Further reading:** [C](https://example.test/c)\n",
            "bindings/help/demo.ru.md": "# Пример\n\n**По теме:** [C](https://example.test/c)\n".encode(),
            "bindings/native.lm2": b"Native:\n    return: int\n",
            "bindings/help/index.json.gz": gzip.compress(b'{"source_revision":"unchanged"}', mtime=0),
            "bindings/help/coverage.json": b'{"methods":1,"source_revision":"unchanged"}\n',
            "bindings/help/implementations.json.gz": gzip.compress(b'{"source_scan":"retained"}', mtime=0),
        }
        for name, content in generated.items():
            self.write(metadata.CATALOG + name, content)
        for name in metadata.INPUT_PATHS:
            self.write(name, ("fixture input " + name + "\n").encode())
        self.write("html/operators/demo.en.md", b"# Demo compact\nold references\n")
        self.binding = {"format": "fixture", "source_revision": "unchanged",
                        "entries": {"capi_demo": {"type": "retained native contract"}},
                        "generated_files": {name: metadata._digest(content) for name, content in generated.items()}}
        index_bytes = gzip.compress(metadata._json_bytes(self.binding), mtime=0)
        self.write(metadata.INDEX, index_bytes)
        contracts = metadata._contracts(self.binding)
        self.report = {
            "format": "lmx.method-help-translations-report.v2", "status": "HELP_OUTPUTS_MATCH_RETAINED_INPUTS",
            "languages": ["en", "ru"],
            "inputs": {
                "bindings/index.json.gz:contracts": contracts,
                "bindings/help/index.json.gz": metadata._digest(generated["bindings/help/index.json.gz"]),
                "tools/method_help.py": "1" * 64,
                # Historical scan facts are retained without pretending this
                # sparse checkout has rescanned that original C source.
                "project:third_party/not_materialized.c": "2" * 64,
            },
            "outputs": {**{name: metadata._digest(content) for name, content in generated.items()
                           if name != "bindings/native.lm2"},
                        "bindings/index.json.gz": metadata._digest(index_bytes)},
            "bilingual_generation": {"status": "RENDERED_FROM_RETAINED_HELP_AND_BINDING_CONTRACTS", "pages": 2},
            "coverage": {"methods": 1, "source_revision": "unchanged"},
            "scope": {"header_extraction": "NOT_RUN", "implementation_lookup": "RETAINED_SOURCE_BODY_SCAN",
                      "runtime": "NOT_RUN"},
            "preserved": {"bindings_index_except_generated_files_sha256": contracts,
                          "native_generation_report_sha256": metadata._digest(native)},
        }
        self.write(metadata.REPORT, metadata._json_bytes(self.report, pretty=True))
        self.replacements = {
            metadata.CATALOG + "bindings/help/demo.md": "# Demo\n\n[Explore: Memory](reading.html)\n",
            metadata.CATALOG + "bindings/help/demo.ru.md": "# Пример\n\n[По теме: Memory](reading.html)\n",
            "html/operators/demo.en.md": '# Demo compact\n<a id="reading-method-capi_demo"></a>\n[Explore: Memory](reading.html)\n',
        }

    def write(self, name, content):
        path = self.project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8") if isinstance(content, str) else content)

    def prepare(self, **options):
        return metadata.prepare_reading_metadata(self.project, self.replacements, **options)

    def test_only_help_hashes_change_and_previous_scan_is_not_claimed_as_new(self):
        before = (self.project / metadata.INDEX).read_bytes()
        outputs = self.prepare()
        self.assertEqual((self.project / metadata.INDEX).read_bytes(), before)
        self.assertFalse((self.project / metadata.RECEIPT).exists())
        binding = json.loads(gzip.decompress(outputs[metadata.INDEX]))
        self.assertEqual({key: value for key, value in binding.items() if key != "generated_files"},
                         {key: value for key, value in self.binding.items() if key != "generated_files"})
        for name, previous in self.binding["generated_files"].items():
            if not name.endswith(".md"):
                self.assertEqual(binding["generated_files"][name], previous)
        report = json.loads(outputs[metadata.REPORT])
        receipt = json.loads(outputs[metadata.RECEIPT])
        self.assertEqual(report["status"], metadata.STATUS)
        self.assertEqual(report["scope"]["full_help_regeneration"], "NOT_RUN")
        self.assertIn("NOT_RUN", report["scope"]["implementation_lookup"])
        self.assertEqual(report["coverage"], self.report["coverage"])
        self.assertEqual(report["preserved"], self.report["preserved"])
        self.assertEqual(receipt["retained_render"]["scope"], self.report["scope"])
        self.assertEqual(receipt["retained_render"]["status"], self.report["status"])
        checked = metadata.validate_reading_metadata(self.project, overlays={**self.replacements, **outputs})
        self.assertEqual(checked["status"], "SCOPED_READING_METADATA_PASS")
        self.assertEqual(checked["generated_file_hashes_checked"], len(self.binding["generated_files"]))
        self.assertEqual(checked["ordinary_full_render_check"], "NOT_CLAIMED")

    def test_publication_round_trip_is_idempotent_and_has_no_self_hash_cycle(self):
        # The caller may already have written the scoped Markdown replacements.
        for name, content in self.replacements.items():
            self.write(name, content)
        first = self.prepare()
        for name, content in first.items():
            self.write(name, content)
        self.assertEqual(self.prepare(), first)
        metadata.validate_reading_metadata(self.project)
        receipt = json.loads(first[metadata.RECEIPT])
        self.assertNotIn(metadata.RECEIPT, receipt["metadata_outputs"])
        self.assertNotIn(metadata.RECEIPT, receipt["inputs"])
        report = json.loads(first[metadata.REPORT])
        self.assertNotIn(metadata.REPORT[len(metadata.CATALOG):], report["outputs"])
        self.assertEqual(report["reading_projection"]["receipt"], metadata.RECEIPT[len(metadata.CATALOG):])

    def test_explicit_retirement_restores_report_inputs_and_remains_idempotent(self):
        original = metadata.CATALOG + "reading/art/original.png"
        added = metadata.CATALOG + "reading/art/added.png"
        assets = {original: b"former original artwork", added: b"former added artwork"}
        original_key = metadata._report_key(original)
        self.report["inputs"][original_key] = "a" * 64
        self.write(metadata.REPORT, metadata._json_bytes(self.report, pretty=True))
        for name, content in assets.items():
            self.write(name, content)
        first = self.prepare(additional_inputs=assets)
        first_receipt = json.loads(first[metadata.RECEIPT])
        for name, content in {**self.replacements, **first}.items():
            self.write(name, content)
        for name in assets:
            (self.project / name).unlink()
        # Omitting the explicit retirement still treats a missing prior input
        # as a broken generation, even though it is no longer requested.
        with self.assertRaises(FileNotFoundError):
            self.prepare()
        outputs = self.prepare(retired_inputs=assets)
        receipt = json.loads(outputs[metadata.RECEIPT])
        report = json.loads(outputs[metadata.REPORT])
        retired = {name: metadata._digest(content) for name, content in assets.items()}
        self.assertEqual(receipt["retired_inputs"], retired)
        self.assertEqual(receipt["retired_inputs_sha256"], metadata._semantic_digest(retired))
        self.assertFalse(set(assets) & set(receipt["inputs"]))
        self.assertEqual(receipt["retained_render"], first_receipt["retained_render"])
        self.assertEqual(report["inputs"][original_key], "a" * 64)
        self.assertNotIn(metadata._report_key(added), report["inputs"])
        metadata.validate_reading_metadata(self.project, overlays=outputs)
        for name, content in outputs.items():
            self.write(name, content)
        self.assertEqual(self.prepare(), outputs)
        self.assertEqual(self.prepare(retired_inputs=assets), outputs)
        metadata.validate_reading_metadata(self.project)
        with self.assertRaisesRegex(ValueError, "still exists"):
            metadata.validate_reading_metadata(self.project, overlays={added: b"reintroduced artwork"})
        bad_receipt = deepcopy(receipt)
        bad_receipt["retired_inputs"][added] = "b" * 64
        with self.assertRaisesRegex(ValueError, "ledger hash differs"):
            metadata.validate_reading_metadata(self.project, overlays={
                metadata.RECEIPT: metadata._json_bytes(bad_receipt, pretty=True)})
        # The retained-boundary check restores overridden keys while comparing;
        # a retired key must additionally contain its real baseline value now.
        bad_report = deepcopy(report)
        bad_report["inputs"][original_key] = "b" * 64
        bad_report_bytes = metadata._json_bytes(bad_report, pretty=True)
        bad_receipt = deepcopy(receipt)
        bad_receipt["metadata_outputs"][metadata.REPORT] = metadata._digest(bad_report_bytes)
        with self.assertRaisesRegex(ValueError, "restore its retained value"):
            metadata.validate_reading_metadata(self.project, overlays={
                metadata.REPORT: bad_report_bytes,
                metadata.RECEIPT: metadata._json_bytes(bad_receipt, pretty=True)})

    def test_retirement_rejects_unknown_existing_and_required_inputs(self):
        asset = metadata.CATALOG + "reading/art/former.png"
        unknown = metadata.CATALOG + "reading/art/unknown.png"
        with self.assertRaisesRegex(ValueError, "not a prior projection input"):
            self.prepare(retired_inputs=[unknown])
        self.write(asset, b"prior artwork")
        first = self.prepare(additional_inputs=[asset])
        for name, content in {**self.replacements, **first}.items():
            self.write(name, content)
        with self.assertRaisesRegex(ValueError, "still exists"):
            self.prepare(retired_inputs=[asset])
        with self.assertRaisesRegex(ValueError, "not a prior projection input"):
            self.prepare(retired_inputs=[unknown])
        (self.project / asset).unlink()
        with self.assertRaisesRegex(ValueError, "still required"):
            self.prepare(additional_inputs=[asset], retired_inputs=[asset])
        required = metadata.INPUT_PATHS[0]
        (self.project / required).unlink()
        with self.assertRaisesRegex(ValueError, "still required"):
            self.prepare(retired_inputs=[required])

    def test_validator_rejects_stale_projection_input_and_published_output(self):
        prepared = self.prepare()
        overlay = {**self.replacements, **prepared}
        bad_input = {**overlay, metadata.INPUT_PATHS[0]: b"changed taxonomy"}
        with self.assertRaisesRegex(ValueError, "hash differs.*topics.json"):
            metadata.validate_reading_metadata(self.project, overlays=bad_input)
        name = metadata.CATALOG + "bindings/help/demo.md"
        with self.assertRaisesRegex(ValueError, "hash differs.*demo.md"):
            metadata.validate_reading_metadata(self.project, overlays={**overlay, name: b"unrecorded change"})

    def test_even_rehashed_metadata_cannot_change_contracts_or_retained_input_evidence(self):
        prepared = self.prepare()
        for kind in ("contracts", "retained_input"):
            overlay = {**self.replacements, **prepared}
            report = json.loads(overlay[metadata.REPORT])
            receipt = json.loads(overlay[metadata.RECEIPT])
            if kind == "contracts":
                binding = json.loads(gzip.decompress(overlay[metadata.INDEX]))
                binding["entries"]["capi_demo"]["type"] = "changed contract"
                overlay[metadata.INDEX] = gzip.compress(metadata._json_bytes(binding), mtime=0)
                report["outputs"]["bindings/index.json.gz"] = metadata._digest(overlay[metadata.INDEX])
                receipt["metadata_outputs"][metadata.INDEX] = metadata._digest(overlay[metadata.INDEX])
            else:
                report["inputs"]["project:third_party/not_materialized.c"] = "3" * 64
            overlay[metadata.REPORT] = metadata._json_bytes(report, pretty=True)
            receipt["metadata_outputs"][metadata.REPORT] = metadata._digest(overlay[metadata.REPORT])
            overlay[metadata.RECEIPT] = metadata._json_bytes(receipt, pretty=True)
            with self.assertRaisesRegex(ValueError, "binding contracts|retained input hash"):
                metadata.validate_reading_metadata(self.project, overlays=overlay)

    def test_unrelated_outputs_and_recursive_inputs_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "only full-help or compact"):
            metadata.prepare_reading_metadata(self.project, {metadata.CATALOG + "bindings/native.lm2": b"changed"})
        with self.assertRaisesRegex(ValueError, "own inputs"):
            metadata.prepare_reading_metadata(self.project, self.replacements, additional_inputs=[metadata.RECEIPT])


if __name__ == "__main__":
    unittest.main()
