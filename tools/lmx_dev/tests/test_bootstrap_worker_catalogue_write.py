"""Catalogue JSON output is streamed with the same bytes and refusal facts."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools/lmx_dev"))
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))

import bootstrap_worker as worker
from catalogue import export_graph
from syntax import BootstrapError, parse_source


class BootstrapWorkerCatalogueWrite(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.source = self.root / "fixtures" / "sample-é.lm2"
        self.source.parent.mkdir(parents=True)
        self.source.write_text('Root:\n    label: "ёж"\n', encoding="utf-8")
        (self.root / "out").mkdir()

    def _write_request(self, phase):
        request = {
            "root": str(self.root),
            "phase": phase,
            "sources": [str(self.source)],
            "catalogue_output": str(self.root / "out/catalogue.json"),
            "report": str(self.root / "out/report.json"),
            "producer": "synthetic-producer-sha",
        }
        request_path = self.root / "request.json"
        request_path.write_text(json.dumps(request), encoding="utf-8")
        return request_path, request

    def _run(self, request_path):
        with patch.object(sys, "argv", ["bootstrap_worker.py", str(request_path)]), \
                patch.object(sys, "path", list(sys.path)):
            return worker.main()

    def test_small_catalogue_preserves_json_bytes_order_utf8_and_final_lf(self):
        request = {"phase": "syntax", "producer": "synthetic-producer-sha",
                   "catalogue_output": str(self.root / "out/direct.json")}
        payload = {
            "format": "lmx-source-graph-1",
            "files": [
                {"path": "first.lm2", "nodes": [{"id": 0, "value": "ёж"}], "decls": [], "refs": []},
                {"path": "second.lm2", "nodes": [{"id": 1, "value": "café"}], "decls": [], "refs": []},
            ],
            "analysis": {"targets": 0},
            "coverage": "синтетическая проверка",
        }
        expected = dict(payload, producer=request["producer"])
        expected_bytes = (json.dumps(expected, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

        with patch("catalogue.export_graph", return_value=payload), \
                patch.object(worker.json, "dumps", side_effect=AssertionError("whole-output dumps used")):
            worker.save_catalogue(request, [("unused.lm2", "")], phase="syntax")

        actual = Path(request["catalogue_output"]).read_bytes()
        self.assertEqual(actual, expected_bytes)
        self.assertTrue(actual.endswith(b"\n"))
        self.assertNotIn(b"\\u0451", actual)
        self.assertEqual([row["path"] for row in json.loads(actual)["files"]], ["first.lm2", "second.lm2"])
        self.assertEqual(list(self.root.glob("out/.direct.json.*.tmp")), [])

    def test_large_catalogue_crosses_multiple_buffers_with_same_json_bytes(self):
        request = {"phase": "syntax", "producer": "synthetic-producer-sha",
                   "catalogue_output": str(self.root / "out/large.json")}
        payload = {
            "format": "lmx-source-graph-1",
            "files": [{"path": "large.lm2", "nodes": [
                {"id": index, "kind": "leaf", "value": "значение-" + str(index) + "x" * 120}
                for index in range(800)], "decls": [], "refs": [], "csym": [], "diagnostics": []}],
            "analysis": {"targets": 0, "nodes": 800},
            "coverage": "multi-buffer synthetic output",
        }
        expected = dict(payload, producer=request["producer"])
        expected_text = json.dumps(expected, ensure_ascii=False, indent=2) + "\n"
        expected_bytes = expected_text.encode("utf-8")
        self.assertGreater(len(expected_bytes), 64 * 1024)
        chunk_lengths = []
        original_iterencode = worker.json.JSONEncoder.iterencode

        def count_encoded_chunks(encoder, value, _one_shot=False):
            for chunk in original_iterencode(encoder, value, _one_shot):
                chunk_lengths.append(len(chunk))
                yield chunk

        with patch("catalogue.export_graph", return_value=payload), \
                patch.object(worker.json.JSONEncoder, "iterencode", count_encoded_chunks):
            worker.save_catalogue(request, [("large.lm2", "")], phase="syntax")

        actual = Path(request["catalogue_output"]).read_bytes()
        self.assertEqual(actual, expected_bytes)
        self.assertGreater(len(chunk_lengths), 2)
        self.assertEqual(sum(chunk_lengths), len(expected_text) - 1)
        self.assertEqual(list(self.root.glob("out/.large.json.*.tmp")), [])

    def test_serialization_failure_after_flush_keeps_old_catalogue_and_removes_temporary_file(self):
        request = {"phase": "syntax", "producer": "new-producer",
                   "catalogue_output": str(self.root / "out/catalogue.json")}
        target = Path(request["catalogue_output"])
        old_bytes = b'{"format":"old catalogue"}\n'
        target.write_bytes(old_bytes)
        payload = {"format": "lmx-source-graph-1", "files": [{"nodes": []}]}
        flushed = []

        def fail_after_first_flush(_data, stream, **_kwargs):
            stream.write('{"format": ')
            stream.flush()
            flushed.append(True)
            raise RuntimeError("injected encoder failure")

        with patch("catalogue.export_graph", return_value=payload), \
                patch.object(worker.json, "dump", fail_after_first_flush), \
                self.assertRaisesRegex(RuntimeError, "injected encoder failure"):
            worker.save_catalogue(request, [("unused.lm2", "")], phase="syntax")

        self.assertEqual(flushed, [True])
        self.assertEqual(target.read_bytes(), old_bytes)
        self.assertEqual(list(self.root.glob("out/.catalogue.json.*.tmp")), [])

    def test_short_syntax_success_writes_catalogue_and_report(self):
        request_path, request = self._write_request("syntax")
        self.assertEqual(self._run(request_path), 0)

        report = json.loads(Path(request["report"]).read_bytes())
        catalogue = json.loads(Path(request["catalogue_output"]).read_bytes())
        source_name = self.source.name
        expected = export_graph([(source_name, self.source.read_text(encoding="utf-8"))],
                                trees={source_name: parse_source(self.source.read_text(encoding="utf-8"), source_name)},
                                phase="syntax")
        expected["producer"] = request["producer"]
        self.assertEqual(report["result"], "passed")
        self.assertEqual(Path(request["catalogue_output"]).read_bytes(),
                         (json.dumps(expected, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        self.assertEqual(catalogue["producer"], request["producer"])
        self.assertEqual(catalogue["files"][0]["path"], source_name)

    def test_semantic_refusal_fallback_keeps_diagnostic_in_syntax_catalogue(self):
        request_path, request = self._write_request("static")
        refusal = BootstrapError("synthetic semantic refusal", source=self.source.name, line=2, column=12)
        with patch.object(worker, "check_static", side_effect=refusal), \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self._run(request_path), 1)

        report = json.loads(Path(request["report"]).read_bytes())
        catalogue = json.loads(Path(request["catalogue_output"]).read_bytes())
        self.assertEqual(report["result"], "rejected")
        self.assertEqual(report["diagnostics"][0]["message"], "synthetic semantic refusal")
        self.assertEqual(catalogue["producer"], request["producer"])
        self.assertEqual(catalogue["files"][0]["diagnostics"], report["diagnostics"])
        self.assertEqual(catalogue["files"][0]["path"], self.source.name)


if __name__ == "__main__":
    unittest.main()
