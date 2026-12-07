#!/usr/bin/env python3
"""Check the narrow regeneration boundary without extracting native sources."""
import gzip
import json
from pathlib import Path
import tempfile
import unittest

import build_method_help as build
import method_help


class MethodHelpBuildTests(unittest.TestCase):
    def setUp(self):
        scratch = Path(__file__).resolve().parents[3] / "build2/method-help-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temporary.cleanup)
        self.project = Path(self.temporary.name)
        self.root = self.project / "docs/core_catalog"
        self.record = {
            "id": "capi_test", "component": "test:lib", "symbol": "read_bytes",
            "arguments": [{"name": "buffer", "c_type": "char *", "description": "Output buffer."}],
            "argument_contract": "fixed", "signature": "int read_bytes(char *buffer)",
            "summary": "Read bytes.", "details": "", "returns": "Number of bytes.",
            "notes": "", "available": True, "limitations": [],
            "native_build_requirements": [], "return_type": "int",
            "examples": [{"kind": "call_shape", "language": "lm2",
                          "code": "io\\read_bytes(buffer := input_buffer)", "note": "Prepared arguments."}],
            "sources": [{"path": "api.h", "line": 1, "url": "https://example.org/api.h#L1"}],
            "help_anchor": "method-capi_test", "help_file": "bindings/help/test_lib.md",
            "documentation": "declaration_comment",
        }
        self.components = {"test:lib": {"id": "test:lib", "version": "1", "license": "MIT"}}
        self.help_index = {"entries": {"capi_test": self.record}}
        self.translation_document = {
            "format": method_help.TRANSLATION_FORMAT, "language": "ru",
            "translations": {"Output buffer.": "Буфер вывода.", "Read bytes.": "Чтение байтов.",
                             "Number of bytes.": "Количество байтов.",
                             "Prepared arguments.": "Подготовленные аргументы.", "MIT": "MIT"},
        }
        source = self.project / "third_party/lmx_c99_compact/SOURCES.json"
        source.parent.mkdir(parents=True)
        source.write_bytes(build.json_bytes({"components": list(self.components.values())}))
        self.write("bindings/help/index.json.gz", gzip.compress(build.json_bytes(self.help_index), mtime=0))
        self.write("bindings/method_help.ru.json", build.json_bytes(self.translation_document))
        english = method_help.render_help_pages(self.help_index["entries"], self.components, languages=("en",))
        for name, text in english.items():
            self.write(name, text.encode())
        self.write("bindings/test.lm2", b"Native:\n    read:\n        return: c.read_bytes()\n")
        self.write("bindings/verification/generation.json", b'{"runtime":"NOT_RUN","mode":"fixture"}\n')
        self.binding = {
            "format": "lmx.native-bindings.v2", "entries": {"kept": {"data": 42}},
            "old_routes": {"original": "kept"}, "counts": {"entries": 1},
            "generated_files": {**{name: build.digest(text.encode()) for name, text in english.items()},
                                "bindings/test.lm2": build.digest((self.root / "bindings/test.lm2").read_bytes()),
                                "bindings/help/index.json.gz": build.digest((self.root / "bindings/help/index.json.gz").read_bytes())},
        }
        self.write(build.INDEX, gzip.compress(build.json_bytes(self.binding), mtime=0))

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    def snapshot(self):
        return {path.relative_to(self.root).as_posix(): path.read_bytes()
                for path in self.root.rglob("*") if path.is_file()}

    def test_generation_only_changes_russian_help_index_and_own_report(self):
        before = self.snapshot()
        report, changed = build.run(self.root, generate=True)
        self.assertEqual(changed, 3)
        after = self.snapshot()
        for name, content in before.items():
            if name != build.INDEX:
                self.assertEqual(after[name], content, name)
        self.assertEqual(set(after) - set(before), {"bindings/help/test_lib.ru.md", build.REPORT})
        current = json.loads(gzip.decompress(after[build.INDEX]))
        self.assertEqual({key: value for key, value in current.items() if key != "generated_files"},
                         {key: value for key, value in self.binding.items() if key != "generated_files"})
        for name, value in self.binding["generated_files"].items():
            self.assertEqual(current["generated_files"][name], value)
        self.assertIn("Чтение байтов.", after["bindings/help/test_lib.ru.md"].decode())
        self.assertEqual(report["coverage"]["methods"], 1)
        self.assertEqual(report["scope"]["native_compilation"], "NOT_RUN")
        self.assertEqual(build.run(self.root)[1], 0)
        self.assertEqual(build.run(self.root, generate=True)[1], 0)
        self.assertEqual(self.snapshot(), after)

    def test_check_rejects_stale_output_without_writing(self):
        build.run(self.root, generate=True)
        self.write("bindings/help/test_lib.ru.md", b"stale\n")
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "need regeneration"):
            build.run(self.root)
        self.assertEqual(self.snapshot(), before)

    def test_missing_translation_fails_before_any_output_write(self):
        del self.translation_document["translations"]["Read bytes."]
        self.write("bindings/method_help.ru.json", build.json_bytes(self.translation_document))
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "Missing Russian"):
            build.run(self.root, generate=True)
        self.assertEqual(self.snapshot(), before)

    def test_changed_english_record_cannot_overwrite_original_edition(self):
        self.record["summary"] = "Changed source."
        self.translation_document["translations"]["Changed source."] = "Изменённый источник."
        self.write("bindings/help/index.json.gz", gzip.compress(build.json_bytes(self.help_index), mtime=0))
        self.write("bindings/method_help.ru.json", build.json_bytes(self.translation_document))
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "English method help differs"):
            build.run(self.root, generate=True)
        self.assertEqual(self.snapshot(), before)


if __name__ == "__main__":
    unittest.main()
