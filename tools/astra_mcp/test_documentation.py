"""Document checks exercise the current JS route, never bootstrap or execution."""
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

from tools.astra_mcp.documentation_backend import check_examples, check_file, fences, local_file, read_rule

ROOT = Path(__file__).resolve().parents[2]


@unittest.skipUnless(shutil.which("node"), "Node.js is required for the documentation parser")
class DocumentationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        (self.root / "lmx-dev").mkdir()
        (self.root / "lmx-dev/js-parser").symlink_to(ROOT / "lmx-dev/js-parser", target_is_directory=True)

    def tearDown(self):
        self.directory.cleanup()

    def test_commander_guide_calls_work_on_the_referenced_files(self):
        for lang in ("ru", "en"):
            with self.subTest(language=lang):
                guide = (ROOT / f"html/commander.{lang}.md").read_text(encoding="utf-8")
                call = json.loads(re.search(r'^```json\n(.*?)^```$', guide, re.M | re.S)[1])
                self.assertEqual(call["name"], "check_file")
                self.assertEqual(call["arguments"], {
                    "phase": "syntax", "file": "docs/com.mtk.map/lmx_commander/menus.lmx"})
                self.assertEqual(check_file(ROOT, call["arguments"]["file"])["result"], "accepted")
                params = [json.loads(x) for x in re.findall(r'`(\{[^\n`]+\})`', guide)]
                spec = next(p for p in params if p.get("topic") == "runtime.agent_api")
                self.assertEqual(read_rule(ROOT, spec)["status"], "found")
                files = [f"html/commander-service.{lang}.md"]
                self.assertIn({"files": files}, params)
                result = check_examples(ROOT, files)
                self.assertEqual(result["total"], 2)
                self.assertEqual(result["result"], "accepted")

    def test_foreign_fences_are_not_validated_as_lmx(self):
        text = "~~~python\na-b\n~~~\n\n~~~lmx\ni :int (2 + 2)\n~~~\n"
        (self.root / "example.md").write_text(text)
        result = check_examples(self.root, ["example.md"])
        self.assertEqual(result["total"], 1)
        self.assertEqual(result["result"], "accepted")
        self.assertEqual(result["results"][0]["documentLine"], 6)
        self.assertEqual(result["parser"], "lmx-dev/js-parser")

    def test_adjacency_violation_is_rejected_but_not_executed(self):
        (self.root / "bad.lmx").write_text("value := a-b\n")
        result = check_file(self.root, "bad.lmx")
        self.assertEqual(result["result"], "rejected")
        self.assertIn("requires spaces", result["results"][0]["errors"][0]["message"])
        self.assertIn("no name/type/runtime admission", result["scope"])

    def test_negative_examples_keep_diagnostics_and_their_label(self):
        (self.root / "negative.md").write_text("Ошибка записи:\n~~~lmx\na-b\n~~~\n")
        result = check_examples(self.root, ["negative.md"])
        self.assertTrue(result["results"][0]["intentionalInvalidExample"])
        self.assertTrue(result["results"][0]["errors"])

    def test_pagination_preserves_document_offsets(self):
        (self.root / "page.md").write_text("~~~lmx\na :int 1\n~~~\n\n~~~lmx\nb :int 2\n~~~\n")
        result = check_examples(self.root, ["page.md"], limit=1)
        self.assertEqual(result["nextOffset"], 1)
        second = check_examples(self.root, ["page.md"], offset=1, limit=1)
        self.assertEqual(second["results"][0]["documentLine"], 6)
        self.assertIsNone(second["nextOffset"])

    def test_unsupported_source_forms_are_not_language_rejections(self):
        (self.root / "dotted.lmx").write_text("Point:\n. int:\n.. x := 4\n")
        result = check_file(self.root, "dotted.lmx")
        self.assertEqual(result["result"], "indeterminate")
        self.assertFalse(result["results"][0]["errors"])
        self.assertTrue(result["results"][0]["unsupported"])

    def test_named_signatures_accept_without_expression_walk(self):
        (self.root / "sig.lmx").write_text(
            "Application:\n"
            "    AngleInput:\n"
            "        int: k\n"
            "        return: int\n"
            "    Angle :: @AngleInput\n"
            "    RealFunction :: (double: radians; return: double)\n"
            "    KeyRule :: @KeyInput\n"
            "    RealFunction :: double -> double\n"
        )
        result = check_file(self.root, "sig.lmx")
        self.assertEqual(result["result"], "accepted")
        self.assertFalse(result["results"][0]["unsupported"])

    def test_documents_cannot_escape_the_requested_repository(self):
        with self.assertRaises(ValueError):
            local_file(self.root, "../outside.md")
        with self.assertRaises(ValueError):
            fences("~~~lmx\nx :int 1\n", "unclosed.md")


if __name__ == "__main__":
    unittest.main()