"""Source-only checks: tree selection, catalogue isolation and input snapshots."""
import hashlib
import json
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from tools.lmx_dev.source_catalogue import SourceCatalogue, producer_hash
from tools.lmx_dev.graph_tools import GraphTools
from tools.lmx_dev.tree_selection import DEFAULT_TREE, DRAFT_TREE, select_tree


class KernelTreeSelection(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        for tree in (DEFAULT_TREE, DRAFT_TREE):
            source = self.root / tree / 'tests' / 'same.lm2'
            source.parent.mkdir(parents=True)
            source.write_text('Old:\n' if tree == DEFAULT_TREE else 'New:\n', encoding='utf8')
            (self.root / tree / 'module-ledger.json').write_text(
                json.dumps({'modules': [{'source': tree, 'new': tree}]}), encoding='utf8')

    def test_only_two_tree_names_are_allowed(self):
        self.assertEqual(select_tree(self.root, './lmx-dev/kernel-draft/').name, DRAFT_TREE)
        self.assertEqual(select_tree(self.root).name, DEFAULT_TREE)
        for value in ('../lmx-dev/kernel-draft', '/lmx-dev/kernel-draft', 'lmx-dev/other',
                      'lmx-dev/kernel-draft/../kernel-draft', 'C:/lmx-dev/kernel-draft', ''):
            with self.subTest(value=value), self.assertRaises(ValueError):
                select_tree(self.root, value)

    def test_two_catalogues_and_ledgers_are_isolated_even_for_raw_sql(self):
        producer = producer_hash(self.root)
        catalogues = [SourceCatalogue(self.root, tree) for tree in (DEFAULT_TREE, DRAFT_TREE)]
        for catalogue in catalogues:
            name = catalogue.tree.name + '/tests/same.lm2'
            data = (self.root / name).read_bytes()
            export = {'format': 'lmx-source-graph-1', 'files': [{
                'path': name, 'nodes': [], 'decls': [], 'refs': [], 'csym': [], 'diagnostics': []}]}
            catalogue.ingest(export, {}, {name: hashlib.sha256(data).hexdigest()}, producer, 'syntax')
        for catalogue in catalogues:
            answer = catalogue.query('SELECT path FROM file')
            self.assertEqual(answer['result'], 'passed')
            self.assertEqual(answer['items'], [{'path': catalogue.tree.name + '/tests/same.lm2'}])
            ledger = catalogue.query('SELECT module FROM ledger')
            self.assertEqual(ledger['items'], [{'module': catalogue.tree.name}])
            self.assertEqual(catalogue.query('SELECT * FROM main.file')['result'], 'rejected')
        # A legacy catalogue created before this selector existed may already
        # contain a foreign tree row. Raw SELECT must still hide it.
        foreign = DRAFT_TREE + '/tests/same.lm2'
        with closing(sqlite3.connect(catalogues[0].path)) as db:
            with db:
                db.execute('INSERT INTO file(path,sha256,producer,indexedAt,phase,closure) VALUES(?,?,?,?,?,?)',
                           (foreign, hashlib.sha256((self.root / foreign).read_bytes()).hexdigest(),
                            producer, 'before-selector', 'syntax', '{"sources":{}}'))
        visible = catalogues[0].query('SELECT path FROM file')
        self.assertEqual(visible['items'], [{'path': DEFAULT_TREE + '/tests/same.lm2'}])
        # The foreign row is hidden from SQL, but is not a stale file of this tree.
        self.assertEqual(visible['staleFiles'], 0)
        self.assertEqual(visible['stalePaths'], [])
        (self.root / DRAFT_TREE / 'tests/same.lm2').write_text('Changed:\n', encoding='utf8')
        self.assertEqual(len(catalogues[0].query('SELECT path FROM file')['items']), 1)
        self.assertEqual(catalogues[1].query('SELECT path FROM file')['items'], [])

    def test_export_cannot_smuggle_other_tree_or_closure_hash(self):
        catalogue = SourceCatalogue(self.root, DRAFT_TREE)
        old = DEFAULT_TREE + '/tests/same.lm2'
        export = {'format': 'lmx-source-graph-1', 'files': []}
        with self.assertRaises(ValueError):
            catalogue.ingest(export, {}, {old: '0' * 64}, producer_hash(self.root), 'syntax')
        catalogue = SourceCatalogue(self.root, DEFAULT_TREE)
        with self.assertRaises(ValueError):
            catalogue.ingest(export, {}, {DRAFT_TREE + '/tests/same.lm2': '0' * 64},
                             producer_hash(self.root), 'syntax')

    def test_catalogue_scope_rejects_opposite_tree(self):
        tools = GraphTools(self.root)
        with self.assertRaises(ValueError):
            tools._scope(DEFAULT_TREE, DRAFT_TREE)
        with self.assertRaises(ValueError):
            tools._scope(DRAFT_TREE, DEFAULT_TREE)
        selected, _, _, _ = tools._scope(DRAFT_TREE, DRAFT_TREE)
        self.assertEqual(selected, [DRAFT_TREE + '/tests/same.lm2'])

    def test_ledger_change_during_ingestion_rolls_back_rows(self):
        catalogue = SourceCatalogue(self.root, DRAFT_TREE)
        name = DRAFT_TREE + '/tests/same.lm2'
        source_hash = hashlib.sha256((self.root / name).read_bytes()).hexdigest()
        ledger_hash = hashlib.sha256(catalogue.tree.ledger.read_bytes()).hexdigest()
        export = {'format': 'lmx-source-graph-1', 'files': [{
            'path': name, 'nodes': [], 'decls': [], 'refs': [], 'csym': [], 'diagnostics': []}]}
        original = catalogue._ledger

        def change(db, expected):
            original(db, expected)
            catalogue.tree.ledger.write_text('{"modules": [{"source": "changed"}]}', encoding='utf8')

        with patch.object(catalogue, '_ledger', side_effect=change):
            with self.assertRaisesRegex(ValueError, 'ledger changed during'):
                catalogue.ingest(export, {}, {name: source_hash}, producer_hash(self.root), 'syntax',
                                 {'ledgerHash': ledger_hash})
        with closing(sqlite3.connect(catalogue.path)) as db:
            self.assertEqual(db.execute('SELECT count(*) FROM file').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM ledger').fetchone()[0], 0)

    def test_tree_root_symlink_to_other_tree_is_rejected(self):
        selected = self.root / DRAFT_TREE
        selected.rename(selected.with_name('saved'))
        try:
            selected.symlink_to(self.root / DEFAULT_TREE, target_is_directory=True)
        except OSError as error:
            self.skipTest(f'symlinks unavailable: {error}')
        with self.assertRaises(ValueError):
            select_tree(self.root, DRAFT_TREE)

    def test_output_and_database_reject_aliases_in_both_directions(self):
        build = self.root / 'build'
        build.mkdir()
        draft = build / 'kernel-3'
        new = build / 'kernel-draft'
        draft.mkdir()
        try:
            new.symlink_to(draft, target_is_directory=True)
        except OSError as error:
            self.skipTest(f'symlinks unavailable: {error}')
        with self.assertRaises(ValueError):
            _ = select_tree(self.root, DRAFT_TREE).output
        new.unlink()
        draft.rmdir()
        new.mkdir()
        draft.symlink_to(new, target_is_directory=True)
        with self.assertRaises(ValueError):
            _ = select_tree(self.root, DEFAULT_TREE).output
        catalogue_dir = build / 'lmx_dev/catalogue'
        catalogue_dir.mkdir(parents=True)
        default_db = catalogue_dir / 'catalogue.sqlite'
        default_db.write_bytes(b'placeholder')
        k2_dir = catalogue_dir / 'kernel-draft'
        k2_dir.mkdir()
        (k2_dir / 'catalogue.sqlite').symlink_to(default_db)
        with self.assertRaises(ValueError):
            SourceCatalogue(self.root, DRAFT_TREE)
        (k2_dir / 'catalogue.sqlite').unlink()
        default_db.unlink()
        (k2_dir / 'catalogue.sqlite').write_bytes(b'placeholder')
        default_db.symlink_to(k2_dir / 'catalogue.sqlite')
        with self.assertRaises(ValueError):
            SourceCatalogue(self.root, DEFAULT_TREE)


if __name__ == '__main__':
    unittest.main()
