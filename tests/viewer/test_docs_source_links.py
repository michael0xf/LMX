"""Local documentation URLs and the source reader's physical-line anchors."""
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
from urllib.parse import quote


TOOLS = Path(__file__).resolve().parents[2] / "tools"
SPEC = importlib.util.spec_from_file_location("docs_source_links", TOOLS / "check_docs.py")
docs = importlib.util.module_from_spec(SPEC)
sys.path.insert(0, str(TOOLS))
try:
    SPEC.loader.exec_module(docs)
finally:
    sys.path.pop(0)


class DocsSourceLinkTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.root = self.base / "repo"
        self.root.mkdir()
        self.put("AGENTS.md", "# Rules\n")
        self.document = self.put("docs/spec/guide.md", "# Guide\n")
        # This larger page must never supply the bounds of a source fragment.
        self.put("html/read.html", '<main id="viewer-only"></main>\n' * 20)
        self.put("src/sample.h", "int one;\n\nint three;\n")

    def put(self, name, text):
        target = self.root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target

    def viewer(self, document="src/sample.h", anchor="line-3"):
        return "../../html/read.html?doc=" + quote(document, safe="") + "&lang=ru&ref=main#" + anchor

    def check(self, target):
        self.document.write_text("[Source](" + target + ")\n", encoding="utf-8")
        docs.check_links(self.root)

    def test_encoded_viewer_query_checks_the_header_line(self):
        name = "third_party/lmx_c99_compact/vendor/stb/stb_ds.h"
        self.put(name, "\n" * 1288 + "int stbds_hm_find_slot(void);\n")
        self.check(self.viewer(name, "line-1289"))

    def test_both_source_line_forms_accept_first_and_last_lines(self):
        for anchor in ("line-1", "line-3", "L1", "L3"):
            with self.subTest(anchor=anchor):
                self.check(self.viewer(anchor=anchor))

    def test_source_line_bounds_are_not_the_viewer_bounds(self):
        for anchor in ("line-0", "line-4", "L0", "L4"):
            with self.subTest(anchor=anchor):
                with self.assertRaisesRegex(AssertionError, "Source line outside 1..3"):
                    self.check(self.viewer(anchor=anchor))

    def test_source_line_count_uses_physical_cr_lf_separators(self):
        self.put("src/sample.h", "first\fsecond\u2028third\nlast")
        self.check(self.viewer(anchor="line-2"))
        with self.assertRaisesRegex(AssertionError, "Source line outside 1..2"):
            self.check(self.viewer(anchor="line-3"))

    def test_viewer_must_exist_even_when_its_document_exists(self):
        (self.root / "html/read.html").unlink()
        with self.assertRaisesRegex(AssertionError, "Broken link"):
            self.check(self.viewer())

    def test_viewer_document_must_be_an_existing_file(self):
        for name in ("src/missing.h", "src"):
            with self.subTest(document=name):
                with self.assertRaisesRegex(AssertionError, "Broken viewer document"):
                    self.check(self.viewer(name))

    def test_viewer_document_cannot_escape_the_repository(self):
        outside = self.base / "outside.h"
        outside.write_text("int outside;\n", encoding="utf-8")
        for name in ("../outside.h", str(outside)):
            with self.subTest(document=name):
                with self.assertRaisesRegex(AssertionError, "repository"):
                    self.check(self.viewer(name, "line-1"))
        (self.root / "src/escape.h").symlink_to(outside)
        with self.assertRaisesRegex(AssertionError, "escapes repository"):
            self.check(self.viewer("src/escape.h", "line-1"))

    def test_empty_or_ambiguous_viewer_document_is_rejected(self):
        for query in ("doc=", "doc=src/sample.h&doc=src/other.h"):
            with self.subTest(query=query):
                with self.assertRaisesRegex(AssertionError, "Ambiguous or empty viewer document"):
                    self.check("../../html/read.html?" + query + "#line-1")

    def test_encoded_source_filename_and_fragment_are_decoded_once(self):
        self.put("src/file name.h", "int first;\nint second;\n")
        self.check(self.viewer("src/file name.h", "line%2D2"))

    def test_ordinary_query_and_explicit_anchor_keep_working(self):
        self.put("docs/spec/manual.md", '<a id="section"></a>\n')
        self.check("manual.md?lang=ru#section")
        self.check("manual.md")
        self.check("https://example.test/missing.html#remote")

    def test_ordinary_anchors_are_still_strict(self):
        self.put("docs/spec/manual.md", "# Heading\nsecond line\n")
        for target in ("manual.md#heading", "manual.md#line-2", "manual.md?lang=ru#missing"):
            with self.subTest(target=target):
                with self.assertRaisesRegex(AssertionError, "Missing anchor"):
                    self.check(target)

    def test_viewer_named_anchor_is_checked_in_the_document(self):
        self.put("src/sample.h", '/* <a id="source-section"></a> */\n')
        self.check(self.viewer(anchor="source-section"))
        for anchor in ("viewer-only", "missing"):
            with self.subTest(anchor=anchor):
                with self.assertRaisesRegex(AssertionError, "Missing anchor"):
                    self.check(self.viewer(anchor=anchor))


if __name__ == "__main__":
    unittest.main()
