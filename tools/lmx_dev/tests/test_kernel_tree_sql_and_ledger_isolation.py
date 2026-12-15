"""Raw SQL and ledger freshness remain isolated by the selected kernel tree."""
import hashlib
import json
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest

from tools.lmx_dev.source_catalogue import SourceCatalogue, producer_hash
from tools.lmx_dev.tree_selection import DEFAULT_TREE, DRAFT_TREE


class KernelTreeSqlAndLedgerIsolation(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.catalogues = {}
        for tree, marker in ((DEFAULT_TREE, "draft"), (DRAFT_TREE, "kernel-draft")):
            tree_root = self.root / tree
            tests = tree_root / "tests"
            tests.mkdir(parents=True)
            source = tests / "same.lm2"
            source.write_text(marker + "\n", encoding="utf-8")
            ledger = tree_root / "module-ledger.json"
            ledger.write_text(json.dumps({"modules": [{"source": marker, "new": tree}]}), encoding="utf-8")
            catalogue = SourceCatalogue(self.root, tree)
            name = tree + "/tests/same.lm2"
            source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
            export = {"format": "lmx-source-graph-1", "files": [{
                "path": name, "nodes": [], "decls": [], "refs": [], "csym": [], "diagnostics": []
            }]}
            catalogue.ingest(export, {}, {name: source_hash}, producer_hash(self.root), "syntax")
            self.catalogues[tree] = catalogue

    def _stored_ledger_hash(self, catalogue):
        with closing(sqlite3.connect(catalogue.path)) as db:
            row = db.execute("SELECT value FROM metadata WHERE key='ledgerHash'").fetchone()
        return row[0]

    def test_ledger_hash_reads_only_selected_tree_and_tracks_its_changes(self):
        draft = self.catalogues[DEFAULT_TREE]
        kernel2 = self.catalogues[DRAFT_TREE]
        draft_ledger = draft.tree.ledger
        kernel2_ledger = kernel2.tree.ledger

        self.assertEqual(self._stored_ledger_hash(draft), hashlib.sha256(draft_ledger.read_bytes()).hexdigest())
        self.assertEqual(self._stored_ledger_hash(kernel2), hashlib.sha256(kernel2_ledger.read_bytes()).hexdigest())
        initial = kernel2.query("SELECT module FROM ledger")
        self.assertFalse(initial["ledgerStale"])
        self.assertEqual(initial["items"], [{"module": "kernel-draft"}])

        # A mutation in the other tree must not stale K2's indexed ledger.
        draft_ledger.write_text('{"modules": [{"source": "draft changed"}]}', encoding="utf-8")
        selected_after_foreign_change = kernel2.query("SELECT module FROM ledger")
        self.assertFalse(selected_after_foreign_change["ledgerStale"])
        self.assertEqual(selected_after_foreign_change["items"], initial["items"])
        draft_after_own_change = draft.query("SELECT module FROM ledger")
        self.assertTrue(draft_after_own_change["ledgerStale"])
        self.assertEqual(draft_after_own_change["items"], [])

        # A later change to the selected K2 ledger hides its stale rows as well.
        kernel2_ledger.write_text('{"modules": [{"source": "kernel2 changed"}]}', encoding="utf-8")
        selected_after_own_change = kernel2.query("SELECT module FROM ledger")
        self.assertTrue(selected_after_own_change["ledgerStale"])
        self.assertEqual(selected_after_own_change["items"], [])

    def test_catalogue_sql_rejects_attach_foreign_reads_and_writes(self):
        catalogue = self.catalogues[DRAFT_TREE]
        before = catalogue.query("SELECT path FROM file")
        foreign_db = self.root / "foreign.sqlite"

        with self.assertRaisesRegex(ValueError, "Only a SELECT query"):
            catalogue.query(f"ATTACH DATABASE '{foreign_db.as_posix()}' AS foreign_tree")
        self.assertFalse(foreign_db.exists())
        foreign_read = catalogue.query("SELECT * FROM foreign_tree.file")
        self.assertEqual(foreign_read["result"], "rejected")
        main_read = catalogue.query("SELECT * FROM main.file")
        self.assertEqual(main_read["result"], "rejected")

        with self.assertRaisesRegex(ValueError, "Only a SELECT query"):
            catalogue.query("INSERT INTO file(path,sha256,producer,indexedAt,phase,closure) VALUES('x','x','x','x','syntax','{}')")
        with self.assertRaisesRegex(ValueError, "Only a SELECT query"):
            catalogue.query("UPDATE ledger SET module='tampered'")
        self.assertEqual(catalogue.query("SELECT path FROM file")["items"], before["items"])
        self.assertEqual(catalogue.query("SELECT module FROM ledger")["items"], [{"module": "kernel-draft"}])


if __name__ == "__main__":
    unittest.main()
