"""Independent document findings, using the actual canonical renderers."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from tools.lmx_dev.docs_audit import DocsAudit, GENERATED


ROOT = Path(__file__).resolve().parents[3]


def put(root, name, text):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class DocumentFixture(unittest.TestCase):
    def setUp(self):
        area = ROOT / "build2/lmx_dev/test-trees"
        area.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="docs-", dir=area)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in ("build_docs.py", "build_semantics.py"):
            source = ROOT / "tools" / name
            raw = source.read_bytes() if source.is_file() else subprocess.check_output(
                ["git", "show", "HEAD:tools/" + name], cwd=ROOT)
            target = self.root / "tools" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
        # These tiny processes test orchestration independently of the large
        # project's other contracts; both canonical renderers above are real.
        put(self.root, "tools/check_docs.py", "print('fixture document checks passed')\n")
        put(self.root, "docs/spec/tools/verify_documentation.py",
            "import json,pathlib,sys\n"
            "p=pathlib.Path(sys.argv[sys.argv.index('--report')+1])\n"
            "p.write_text(json.dumps({'status':'PASS','errors':[]})+'\\n')\n"
            "print('fixture integrated verification passed')\n")
        for name in ("l1", "older"):
            put(self.root, f"provenance/semantics-sources/{name}.txt", "source excerpt\n")
        put(self.root, "provenance/semantics-book.md",
            "@@ scope | Область | Scope | fixture\n[RU]\nТекст правила.\n[EN]\nRule text.\n")
        for lang in ("ru", "en"):
            put(self.root, f"docs/spec/LMX_semantics.{lang}.md", "# Semantics\n")
        semantics = load(self.root / "tools/build_semantics.py", "audit_test_semantics")
        semantics.ROOT = self.root
        semantics.SOURCE_PATHS = {name: self.root / f"provenance/semantics-sources/{name}.txt"
                                  for name in ("l1", "older")}
        semantics.build(check=False)
        data = {"sections": [{"id": "syntax", "number": 1, "examples": [],
                              "ru": {"title": "Правило", "text": "Текст."},
                              "en": {"title": "Rule", "text": "Text."}}],
                "intro": {"id": "boundary", "ru": {"title": "Введение", "text": "Отступ."},
                          "en": {"title": "Introduction", "text": "Indentation."}}}
        put(self.root, "provenance/grammar.json", json.dumps(data, ensure_ascii=False) + "\n")
        grammar = load(self.root / "tools/build_docs.py", "audit_test_grammar")
        for lang in ("ru", "en"):
            put(self.root, f"docs/spec/LMX_grammar.{lang}.md", grammar.render(data, lang))
        self.guide = put(self.root, "docs/short/README.md", self.guide_text(2599))
        catalogue = {"documents": {"docs/short/README.md": "explanation"},
                     "rules": [{"id": "guide.rules", "source": "docs/short/README.md#simple-rules"}]}
        put(self.root, "tools/lmx_dev/catalogue.json", json.dumps(catalogue) + "\n")
        manifest = {"files": [{"path": name.removeprefix("docs/spec/"),
                               "bytes": len((self.root / name).read_bytes()),
                               "sha256": hashlib.sha256((self.root / name).read_bytes()).hexdigest()}
                              for name in GENERATED]}
        self.manifest = put(self.root, "docs/spec/ARCHIVE_MANIFEST.json", json.dumps(manifest, indent=2) + "\n")
        self.audit = DocsAudit(self.root)

    @staticmethod
    def guide_text(size):
        head = '<a id="simple-rules"></a>\n## Simple rules\n\n'
        return head + "x" * (size - len(head) - 1) + "\n"

    def test_current_inputs_pass_without_lock_or_document_writes(self):
        before = {p.relative_to(self.root).as_posix(): p.read_bytes()
                  for p in self.root.rglob("*") if p.is_file()}
        (self.root / "build2/lmx_dev/machine.lock.d").mkdir(parents=True)
        result = self.audit.run()
        self.assertEqual(result["result"], "passed", result)
        self.assertFalse(result["takesMachineLock"])
        self.assertFalse(result["executesProgram"])
        self.assertEqual({name: (self.root / name).read_bytes() for name in before}, before)
        self.assertEqual(next(row for row in result["items"] if row.get("ruleId") == "guide.rules")["characters"], 2599)

    def test_four_independent_regressions_are_reported_together(self):
        for kind in ("semantics", "grammar"):
            p = self.root / f"docs/spec/LMX_{kind}.en.md"
            p.write_text(p.read_text().replace("Rule", "Changed rule", 1), encoding="utf-8")
        self.guide.write_bytes(self.guide_text(2909).encode("utf-8"))
        data = json.loads(self.manifest.read_text())
        data["files"][1]["sha256"] = "0" * 64
        self.manifest.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        result = self.audit.run()
        self.assertEqual(result["result"], "rejected", result)
        failures = {row["check"] for row in result["items"] if row["status"] == "fail"}
        self.assertTrue({"render-semantics", "render-grammar", "catalogue", "manifest"} <= failures)
        sources = {row.get("source") for row in result["items"]}
        self.assertTrue({"provenance/semantics-book.md", "provenance/grammar.json"} <= sources)
        guide = next(row for row in result["items"] if row.get("ruleId") == "guide.rules")
        self.assertEqual((guide["characters"], guide["budget"]), (2909, 2600))

    def test_read_only_git_and_validators_disable_lazy_fetch(self):
        put(self.root, "tools/check_docs.py",
            "import os\n"
            "assert os.environ['GIT_NO_LAZY_FETCH'] == '1'\n"
            "assert os.environ['GIT_OPTIONAL_LOCKS'] == '0'\n"
            "print('offline validator passed')\n")
        with patch.dict(os.environ, {"GIT_NO_LAZY_FETCH": "0", "GIT_OPTIONAL_LOCKS": "1"}):
            with patch("tools.lmx_dev.docs_audit.subprocess.run", wraps=subprocess.run) as run:
                result = self.audit.run()
                git_calls = [call for call in run.call_args_list if call.args[0][0] == "git"]
        self.assertEqual(result["result"], "passed", result)
        self.assertGreaterEqual(len(git_calls), 5)
        for call in git_calls:
            self.assertEqual(call.kwargs["env"]["GIT_NO_LAZY_FETCH"], "1")
            self.assertEqual(call.kwargs["env"]["GIT_OPTIONAL_LOCKS"], "0")

    def test_generated_warning_and_saved_continuation(self):
        result = self.audit.run(["docs/spec/LMX_grammar.en.md"], limit=1)
        self.assertEqual(result["result"], "passed", result)
        row = next(row for row in result["items"] if row["check"] == "generated-source")
        self.assertEqual(row["source"], "provenance/grammar.json")
        result = self.audit.run(limit=1)
        report = json.loads((self.root / result["report"]).read_bytes())
        self.guide.write_text("Changed after saved report\n")
        again = self.audit.run(report_id=result["reportId"], limit=1)
        self.assertEqual(again["revisionBefore"], report["revisionBefore"])
        self.assertEqual(again["result"], "passed")

    def test_byte_locations_and_missing_anchor(self):
        path = put(self.root, "docs/note.md", "ok\n")
        path.write_bytes(b"\xef\xbb\xbfstart\r\nnext\x08\n")
        result = self.audit.run(["docs/note.md"])
        rows = [row for row in result["items"] if row["check"] == "bytes"]
        self.assertEqual([row["line"] for row in rows], [1, 1, 2])
        self.guide.write_text("# A different heading\n")
        check, rows = self.audit.catalogue_check([], 2600)
        self.assertEqual(check["status"], "fail")
        self.assertIn("cannot be resolved", rows[0]["message"])

    def test_fixed_override_does_not_change_default_reply_limit(self):
        self.guide.write_bytes(self.guide_text(3000).encode("utf-8"))
        config = self.root / "tools/lmx_dev/catalogue.json"
        data = json.loads(config.read_text()); data["rules"][0]["budget"] = 3500
        config.write_text(json.dumps(data))
        check, rows = self.audit.catalogue_check([], 2600)
        self.assertEqual(check["status"], "pass")
        self.assertEqual(rows[0]["defaultReplyStatus"], "sectionTooLarge")
        self.assertEqual(rows[0]["continuation"], {"topic": "guide.rules", "max_chars": 3000})

    def test_input_and_continuation_paths_cannot_escape(self):
        with self.assertRaises(ValueError): self.audit.run(["../outside.md"])
        with self.assertRaises(ValueError): self.audit.run(report_id="../../secret")
        with self.assertRaises(ValueError): self.audit.run(budget=True)


if __name__ == "__main__":
    unittest.main()
