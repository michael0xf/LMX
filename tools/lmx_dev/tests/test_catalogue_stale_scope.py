"""Stale diagnostics describe the requested tree without changing SQL visibility."""
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from tools.lmx_dev.graph_tools import GraphTools
from tools.lmx_dev.source_catalogue import SCHEMA, producer_hash
from tools.lmx_dev.tree_selection import DEFAULT_TREE, DRAFT_TREE


class CatalogueStaleScopeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        (self.root / DEFAULT_TREE / 'kernel').mkdir(parents=True)
        (self.root / DRAFT_TREE / 'kernel').mkdir(parents=True)
        (self.root / 'lmx-dev/bootstrap').mkdir(parents=True)
        self.tools = GraphTools(self.root)
        self.producer = producer_hash(self.root)
        path = self.tools.catalogue.path
        path.parent.mkdir(parents=True)
        self.db = sqlite3.connect(path)
        self.addCleanup(self.db.close)
        self.db.executescript(SCHEMA)

    def add(self, name, *, stale=False, foreign_dependency=None):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b'indexed source')
        source_hash = hashlib.sha256(path.read_bytes()).hexdigest()
        sources = {name: source_hash}
        if foreign_dependency:
            sources[foreign_dependency] = 'changed dependency'
        self.db.execute(
            'INSERT INTO file(path,sha256,producer,indexedAt,phase,closure) VALUES(?,?,?,?,?,?)',
            (name, source_hash, self.producer, 'test', 'syntax', json.dumps({'sources': sources})),
        )
        if stale:
            path.write_bytes(b'changed source')

    def test_selected_tree_stale_summary_is_bounded_and_sql_scope_is_unchanged(self):
        own = [f'{DEFAULT_TREE}/kernel/stale-{i}.lm2' for i in range(4)]
        for name in own:
            self.add(name, stale=True)
        dependency = f'{DEFAULT_TREE}/kernel/stale-dependency.lm2'
        self.add(dependency, foreign_dependency='lmx-dev/bootstrap/dependency.lm2')
        for i in range(105):
            self.add(f'lmx-dev/bootstrap/stale-{i:03}.lm2', stale=True)
        current = [f'{DEFAULT_TREE}/kernel/current-{i}.lm2' for i in range(4)]
        foreign_current = 'lmx-dev/bootstrap/current.lm2'
        for name in current:
            self.add(name)
        self.add(foreign_current)
        self.db.commit()

        with patch.object(self.tools, '_revision', return_value='test-revision'):
            result = self.tools.query_catalogue(sql='SELECT path FROM file ORDER BY path', limit=3)
            next_page = self.tools.query_catalogue(sql='SELECT path FROM file ORDER BY path', offset=3, limit=3)
            named = self.tools.query_catalogue(query='forms', parameters={'head': 'absent'}, limit=3)
            denied = self.tools.query_catalogue(sql='SELECT * FROM main.file', limit=3)

        self.assertEqual(result['result'], 'passed')
        self.assertEqual(result['treeRoot'], DEFAULT_TREE)
        self.assertEqual(result['items'], [{'path': name} for name in [foreign_current, *current[:2]]])
        self.assertTrue(result['truncated'])
        self.assertEqual(result['nextOffset'], 3)
        self.assertNotIn('total', result)
        self.assertEqual(next_page['items'], [{'path': name} for name in current[2:]])
        self.assertFalse(next_page['truncated'])
        self.assertIsNone(next_page['nextOffset'])
        self.assertEqual(result['staleFiles'], 5)
        self.assertEqual(result['stalePaths'], sorted(own + [dependency])[:3])
        self.assertTrue(result['stalePathsTruncated'])
        self.assertEqual(named['staleFiles'], 5)
        self.assertEqual(named['stalePaths'], result['stalePaths'])
        self.assertFalse(named['truncated'])
        self.assertIsNone(named['nextOffset'])
        self.assertEqual(next_page['stalePaths'], result['stalePaths'])
        self.assertEqual(denied['result'], 'rejected')
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM file').fetchone()[0], 115)

        # A missing selected-tree source is still stale; unrelated legacy rows
        # remain in the database but never enter its diagnostic summary.
        missing = f'{DEFAULT_TREE}/kernel/missing.lm2'
        self.add(missing)
        (self.root / missing).unlink()
        self.db.commit()
        with patch.object(self.tools, '_revision', return_value='test-revision'):
            result = self.tools.query_catalogue(sql='SELECT path FROM file', offset=20, limit=3)
        self.assertEqual(result['items'], [])
        self.assertEqual(result['staleFiles'], 6)
        self.assertEqual(result['stalePaths'], sorted(own + [dependency, missing])[:3])

    def test_alternate_tree_reports_its_own_stale_source(self):
        self.db.close()
        catalogue = self.tools.catalogue.__class__(self.root, DRAFT_TREE)
        catalogue.path.parent.mkdir(parents=True)
        self.db = sqlite3.connect(catalogue.path)
        self.addCleanup(self.db.close)
        self.db.executescript(SCHEMA)
        selected = f'{DRAFT_TREE}/kernel/stale.lm2'
        self.add(selected, stale=True)
        self.add(f'{DEFAULT_TREE}/kernel/foreign.lm2', stale=True)
        self.db.commit()
        with patch.object(self.tools, '_revision', return_value='test-revision'):
            result = self.tools.query_catalogue(sql='SELECT path FROM file', tree_root=DRAFT_TREE, limit=3)
        self.assertEqual(result['result'], 'passed')
        self.assertEqual(result['items'], [])
        self.assertEqual(result['staleFiles'], 1)
        self.assertEqual(result['stalePaths'], [selected])
        self.assertFalse(result['stalePathsTruncated'])


if __name__ == '__main__':
    unittest.main()
