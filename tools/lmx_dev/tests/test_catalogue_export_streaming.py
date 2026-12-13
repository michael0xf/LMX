"""Streaming source-graph export ingestion through the public GraphTools entry."""
from copy import deepcopy
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from tools.lmx_dev.graph_tools import GraphTools
from tools.lmx_dev.source_catalogue import SourceCatalogue, producer_hash
from tools.lmx_dev.tree_selection import DEFAULT_TREE, KERNEL2_TREE


class CatalogueExportStreaming(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        bootstrap = self.root / "lmx-dev/bootstrap"
        bootstrap.mkdir(parents=True)
        (bootstrap / "bootstrap.py").write_text("# synthetic producer\n", encoding="utf-8")
        for tree in (DEFAULT_TREE, KERNEL2_TREE):
            path = self.root / tree
            (path / "tests").mkdir(parents=True)
            (path / "module-ledger.json").write_text('{"modules":[]}\n', encoding="utf-8")
            for name in ("a.lm2", "b.lm2", "c.lm2", "empty.lm2", "quote.lm2", "backslash.lm2"):
                (path / "tests" / name).write_text(f"Source {name}\n", encoding="utf-8")

    @staticmethod
    def _node(node_id, parent, index, head, value=None, kind="structure"):
        return {"id": node_id, "parent": parent, "idx": index, "kind": kind, "head": head,
                "type": None, "value": value, "line": index + 1, "col": 1,
                "endLine": index + 1, "endCol": 8, "context": "DATA"}

    @classmethod
    def _file(cls, path, nodes, decls=(), refs=()):
        return {"path": path, "phase": "syntax", "nodes": nodes, "decls": list(decls),
                "refs": list(refs), "csym": [], "diagnostics": []}

    def _cross_file_export(self):
        return {
            "format": "lmx-source-graph-1",
            "files": [
                self._file("a.lm2", [
                    self._node(1, None, 0, "Root"),
                    self._node(2, 1, 0, "target", "old-target", kind="leaf"),
                ], decls=[{"id": 11, "node": 2, "name": "target", "type": "int", "scope": 1, "role": "field"}],
                    refs=[{"node": 2, "name": "future", "decl": 31, "via": "value"}]),
                self._file("b.lm2", [
                    self._node(3, 1, 0, "consumer", "consumer-value", kind="leaf"),
                ], decls=[{"id": 21, "node": 3, "name": "consumer", "type": "int", "scope": 1, "role": "field"}],
                    refs=[{"node": 3, "name": "target", "decl": 11, "via": "value"}]),
                self._file("c.lm2", [
                    self._node(4, 1, 0, "future", "future-value", kind="leaf"),
                ], decls=[{"id": 31, "node": 4, "name": "future", "type": "int", "scope": 1, "role": "field"}]),
            ],
            "analysis": {"targets": 0},
            "coverage": "synthetic cross-file ID relationships",
            "producer": "synthetic-producer",
        }

    def _request(self, tree, names=()):
        mapping = {name: f"{tree}/tests/{name}" for name in names}
        hashes = {
            target: hashlib.sha256((self.root / target).read_bytes()).hexdigest()
            for target in mapping.values()
        }
        ledger = self.root / tree / "module-ledger.json"
        return {"treeRoot": tree, "phase": "syntax", "sourceMapping": mapping,
                "sourceHashes": hashes, "producer": producer_hash(self.root),
                "ledgerHash": hashlib.sha256(ledger.read_bytes()).hexdigest()}

    def _write_export(self, name, export, style="pretty"):
        path = self.root / "exports" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if style == "pretty":
            text = json.dumps(export, ensure_ascii=False, indent=2) + "\n"
        elif style == "compact":
            text = json.dumps(export, ensure_ascii=False) + "\n"
        else:
            raise AssertionError(style)
        path.write_bytes(text.encode("utf-8"))
        return path

    def _query(self, catalogue, sql):
        result = catalogue.query(sql)
        self.assertEqual(result["result"], "passed", result)
        self.assertEqual(result["staleFiles"], 0, result)
        return result["items"]

    def _relationship_snapshot(self, tree):
        catalogue = SourceCatalogue(self.root, tree)
        parents = self._query(catalogue, """
            SELECT f.path AS child_file, n.head AS head, pf.path AS parent_file
            FROM node n JOIN file f ON f.id=n.file
            LEFT JOIN node p ON p.id=n.parent LEFT JOIN file pf ON pf.id=p.file
            WHERE n.head IN ('consumer','future') ORDER BY n.head
        """)
        scopes = self._query(catalogue, """
            SELECT d.name AS name, sf.path AS scope_file
            FROM decl d JOIN node dn ON dn.id=d.node
            LEFT JOIN node sn ON sn.id=d.scope LEFT JOIN file sf ON sf.id=sn.file
            WHERE d.name IN ('consumer','future') ORDER BY d.name
        """)
        refs = self._query(catalogue, """
            SELECT rf.path AS source_file, r.name AS name, target.name AS declared_name,
                   df.path AS declaration_file
            FROM ref r JOIN node rn ON rn.id=r.node JOIN file rf ON rf.id=rn.file
            LEFT JOIN decl target ON target.id=r.decl
            LEFT JOIN node dn ON dn.id=target.node LEFT JOIN file df ON df.id=dn.file
            ORDER BY rf.path, r.name
        """)
        prefix = tree + "/"
        for rows in (parents, scopes, refs):
            for row in rows:
                for key, value in row.items():
                    if isinstance(value, str) and value.startswith(prefix):
                        row[key] = value[len(prefix):]
        return parents, scopes, refs

    def test_pretty_and_compact_exports_keep_cross_file_graph_links(self):
        export = self._cross_file_export()
        for tree, style in ((DEFAULT_TREE, "pretty"), (KERNEL2_TREE, "compact")):
            with self.subTest(tree=tree, style=style):
                path = self._write_export(tree.replace("/", "-") + ".json", export, style)
                result = GraphTools(self.root).ingest_export(path, self._request(tree, ("a.lm2", "b.lm2", "c.lm2")))
                self.assertEqual(result["filesUpdated"], 3)

        default_rows = self._relationship_snapshot(DEFAULT_TREE)
        kernel2_rows = self._relationship_snapshot(KERNEL2_TREE)
        self.assertEqual(default_rows, kernel2_rows)
        parents, scopes, refs = default_rows
        self.assertEqual(parents, [
            {"child_file": "tests/b.lm2", "head": "consumer", "parent_file": "tests/a.lm2"},
            {"child_file": "tests/c.lm2", "head": "future", "parent_file": "tests/a.lm2"},
        ])
        self.assertEqual(scopes, [
            {"name": "consumer", "scope_file": "tests/a.lm2"},
            {"name": "future", "scope_file": "tests/a.lm2"},
        ])
        self.assertEqual(refs, [
            {"source_file": "tests/a.lm2", "name": "future", "declared_name": "future",
             "declaration_file": "tests/c.lm2"},
            {"source_file": "tests/b.lm2", "name": "target", "declared_name": "target",
             "declaration_file": "tests/a.lm2"},
        ])

    def test_malformed_tail_after_file_writes_rolls_back_rows_and_claims(self):
        original = self._cross_file_export()
        original_path = self._write_export("original.json", original, "compact")
        request = self._request(KERNEL2_TREE, ("a.lm2", "b.lm2", "c.lm2"))
        tools = GraphTools(self.root)
        self.assertEqual(tools.ingest_export(original_path, request)["filesUpdated"], 3)
        catalogue = SourceCatalogue(self.root, KERNEL2_TREE)

        tables = ("file", "node", "decl", "ref", "diag", "csym", "ledger", "metadata")

        def snapshot():
            with closing(sqlite3.connect(catalogue.path)) as db:
                return {table: db.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall()
                        for table in tables}

        before = snapshot()
        source_before = {name: (self.root / name).read_bytes() for name in request["sourceHashes"]}
        ledger = self.root / KERNEL2_TREE / "module-ledger.json"
        ledger_before = ledger.read_bytes()
        changed = deepcopy(original)
        changed["files"][0]["nodes"][1]["value"] = "replacement-must-rollback"
        text = json.dumps(changed, ensure_ascii=False) + "\n"
        self.assertTrue(text.endswith("}\n"))
        malformed = text[:-2] + "!\n"
        bad_path = self.root / "exports/malformed-tail.json"
        bad_path.write_text(malformed, encoding="utf-8", newline="\n")

        statements = []
        real_connect = sqlite3.connect

        def traced_connect(*args, **kwargs):
            db = real_connect(*args, **kwargs)
            db.set_trace_callback(statements.append)
            return db

        with patch("tools.lmx_dev.source_catalogue.sqlite3.connect", side_effect=traced_connect):
            with self.assertRaises(ValueError):
                tools.ingest_export(bad_path, request)

        inserts = [statement for statement in statements if statement.lstrip().upper().startswith("INSERT INTO FILE")]
        self.assertEqual(len(inserts), 3, statements)
        self.assertEqual(snapshot(), before)
        self.assertEqual(ledger.read_bytes(), ledger_before)
        self.assertEqual({name: (self.root / name).read_bytes() for name in request["sourceHashes"]}, source_before)
        visible = catalogue.query("SELECT path,sha256 FROM file ORDER BY path")
        self.assertEqual(visible["result"], "passed", visible)
        self.assertEqual(visible["staleFiles"], 0, visible)
        self.assertEqual(len(visible["items"]), 3)

    def test_small_chunks_split_escaped_quote_and_backslash_safely(self):
        cases = (
            ("quote.lm2", ' quote "token" suffix', r'\"token'),
            ("backslash.lm2", r" backslash \tail", r"\\tail"),
        )
        tools = GraphTools(self.root)
        for name, suffix, marker in cases:
            with self.subTest(name=name):
                chosen = None
                for padding in range(512):
                    value = "x" * padding + suffix
                    export = {"format": "lmx-source-graph-1", "files": [self._file(
                        name, [self._node(1, None, 0, "quoted", value, kind="leaf")])],
                        "analysis": {"targets": 0}, "coverage": "chunk-boundary escape"}
                    text = json.dumps(export, ensure_ascii=False) + "\n"
                    offset = text.index(marker)
                    if offset >= 64 and offset % 64 == 63:
                        chosen = (export, value, text, offset)
                        break
                self.assertIsNotNone(chosen, f"could not align {marker!r} to a chunk edge")
                export, value, text, offset = chosen
                path = self.root / "exports" / (name + ".json")
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(text.encode("utf-8"))
                request = self._request(KERNEL2_TREE, (name,))
                with patch("tools.lmx_dev.catalogue_export._CHUNK", 64):
                    result = tools.ingest_export(path, request)
                self.assertEqual(result["filesUpdated"], 1)
                self.assertEqual(offset % 64, 63)
                query = SourceCatalogue(self.root, KERNEL2_TREE).query(
                    "SELECT n.value FROM node n JOIN file f ON f.id=n.file WHERE f.path=:path",
                    {"path": f"{KERNEL2_TREE}/tests/{name}"})
                self.assertEqual(query["result"], "passed", query)
                self.assertEqual(query["items"], [{"value": value}])

    def test_empty_canonical_files_array_is_accepted(self):
        export = {"format": "lmx-source-graph-1", "files": [],
                  "analysis": {"targets": 0}, "coverage": "empty synthetic export"}
        path = self._write_export("empty.json", export, "pretty")
        request = self._request(KERNEL2_TREE)
        result = GraphTools(self.root).ingest_export(path, request)
        self.assertEqual(result["filesUpdated"], 0)
        catalogue = SourceCatalogue(self.root, KERNEL2_TREE)
        self.assertEqual(catalogue.query("SELECT path FROM file")["items"], [])
        with closing(sqlite3.connect(catalogue.path)) as db:
            self.assertEqual(db.execute("SELECT value FROM metadata WHERE key='ledgerHash'").fetchone()[0],
                             request["ledgerHash"])

    def test_legacy_unsorted_header_uses_compatibility_fallback(self):
        file_record = self._file("a.lm2", [self._node(1, None, 0, "legacy", "legacy-value", kind="leaf")])
        export = {"files": [file_record], "analysis": {"targets": 0}, "coverage": "old key order",
                  "format": "lmx-source-graph-1"}
        path = self._write_export("legacy-unsorted.json", export, "pretty")
        result = GraphTools(self.root).ingest_export(path, self._request(DEFAULT_TREE, ("a.lm2",)))
        self.assertEqual(result["filesUpdated"], 1)
        rows = SourceCatalogue(self.root, DEFAULT_TREE).query(
            "SELECT n.value FROM node n JOIN file f ON f.id=n.file WHERE f.path=:path",
            {"path": f"{DEFAULT_TREE}/tests/a.lm2"})
        self.assertEqual(rows["result"], "passed", rows)
        self.assertEqual(rows["items"], [{"value": "legacy-value"}])


if __name__ == "__main__":
    unittest.main()
