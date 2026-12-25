"""Cross-file checks for the authored paired examples and their source links."""
import json
from pathlib import Path, PureWindowsPath
import re
import tempfile
import unittest
from urllib.parse import parse_qs, urlsplit

from implementation_help import source_path, source_viewer_url
from worked_examples import load_examples, render_example


class WorkedExamplesTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.project = Path(self.temporary.name)
        self.catalog = self.project / "docs/core_catalog"
        (self.catalog / "examples").mkdir(parents=True)
        (self.catalog / "help").mkdir()
        self.row = {"id": "sample", "component": "test:library", "method": "capi_sample", "methods": [],
                    "title": {"ru": "Сумма", "en": "Sum"}, "ru": ["Сложим числа.", "Сумма равна трём."],
                    "en": ["Add two numbers.", "The sum is three."],
                    "c99": "docs/core_catalog/examples/sample.c", "lmx": "docs/core_catalog/examples/sample.lm3",
                    "build": {}, "stdout": ""}
        # The example loader checks for LF before it inspects the source.
        (self.project / self.row["c99"]).write_bytes(b"#include <assert.h>\nint main(void) { assert(1+2==3); return 0; }\n")
        (self.project / self.row["lmx"]).write_bytes(b"int: result := sample\\sum(1 2)\n")
        self.records = {"capi_sample": {"available": True, "component": "test:library", "binding_path": "sample\\sum"}}
        self.save()

    def save(self):
        (self.catalog / "help/worked_data.json").write_text(json.dumps([self.row]))

    def test_both_editions_read_the_standalone_bytes_and_end_with_two_viewer_links(self):
        snapshots = {}
        example, = load_examples(self.catalog, self.records, snapshots)
        self.assertEqual(snapshots[self.project / self.row["lmx"]], b"int: result := sample\\sum(1 2)\n")
        for lang in ("ru", "en"):
            for document in ("docs/core_catalog/bindings/help/test_library.md", "html/operators/test.en.md"):
                lines = render_example(example, lang, document)
                self.assertIn("int: result := sample\\sum(1 2)", lines)
                footer = lines[-2]
                urls = re.findall(r"\]\(([^)]+)\)", footer)
                self.assertEqual(len(urls), 2)
                for key, url in zip(("c99", "lmx"), urls):
                    parsed = urlsplit(url)
                    self.assertTrue(parsed.path.endswith("html/read.html") or parsed.path == "../read.html")
                    self.assertEqual(parse_qs(parsed.query), {"doc": [example[key]], "lang": [lang], "ref": ["main"]})
                    self.assertEqual(parsed.fragment, "line-1")

    def test_changed_standalone_code_cannot_keep_an_obsolete_method_association(self):
        (self.project / self.row["lmx"]).write_bytes(b"int: result := different\\operation(1 2)\n")
        with self.assertRaisesRegex(ValueError, "does not call"):
            load_examples(self.catalog, self.records)

    def test_l3_rejects_a_foreign_door_but_allows_its_name_in_text(self):
        path = self.project / self.row["lmx"]
        path.write_bytes(b'[]char: label := "c.name"\nint: result := sample\\sum(1 2)\n')
        self.assertEqual(len(load_examples(self.catalog, self.records)), 1)
        with path.open("ab") as stream:
            stream.write(b"c.puts(label)\n")
        with self.assertRaisesRegex(ValueError, "L3 example must use LMX adapters"):
            load_examples(self.catalog, self.records)

    def test_callback_evidence_comes_from_the_used_authored_adapter(self):
        extension = self.catalog / "bindings/extensions/sample.lm2"
        extension.parent.mkdir(parents=True)
        extension.write_bytes(b"SampleNative:\n    callback:\n        return: c.sample_callback\n")
        (self.project / self.row["lmx"]).write_bytes(
            b'include: "../bindings/extensions/sample.lm2"\n'
            b'int: result := sample\\sum(1 2)\n'
            b'SampleNative\\callback()\n')
        self.row["methods"] = ["capi_callback"]
        self.records["capi_callback"] = {"available": True, "component": "test:library",
                                         "binding_path": "sample\\callback", "symbol": "sample_callback"}
        self.save()
        snapshots = {}
        example, = load_examples(self.catalog, self.records, snapshots)
        self.assertIn(extension, snapshots)
        self.assertEqual(example["support"], ["docs/core_catalog/bindings/extensions/sample.lm2"])
        extension.write_bytes(b"SampleNative:\n    callback:\n        return: c.unrelated_callback\n")
        with self.assertRaisesRegex(ValueError, "does not call"):
            load_examples(self.catalog, self.records)

    def test_missing_or_outside_source_is_rejected_before_rendering(self):
        self.row["c99"] = "../sample.c"
        self.save()
        with self.assertRaisesRegex(ValueError, "repository path"):
            load_examples(self.catalog, self.records)

    def test_viewer_accepts_lmx_without_loosening_native_implementation_paths(self):
        url = source_viewer_url("docs/core_catalog/examples/sample.lm2", 1, "html/operators/test.ru.md", "ru")
        self.assertNotIn("ref=", url)
        windows_path = PureWindowsPath(r"html\operators\test.ru.md")
        self.assertTrue(source_viewer_url("docs/core_catalog/examples/sample.lm2", 1,
                                          windows_path, "ru").startswith("../read.html?"))
        self.assertTrue(source_viewer_url("docs/core_catalog/examples/sample.lm2", 1,
                                          r"html\operators\test.ru.md", "ru").startswith("../read.html?"))
        with self.assertRaisesRegex(ValueError, "implementation source path"):
            source_path("docs/core_catalog/examples/sample.lm2")
        with self.assertRaisesRegex(ValueError, "revision"):
            source_viewer_url("docs/core_catalog/examples/sample.c", 1, "html/test.md", revision="../main")


if __name__ == "__main__":
    unittest.main()
