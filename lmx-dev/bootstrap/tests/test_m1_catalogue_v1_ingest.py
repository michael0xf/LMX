"""Real bootstrap exports through Runner and the v1 SQLite catalogue, without a compiler."""
from contextlib import closing, contextmanager
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]

from tools.lmx_dev.runner import Runner
from tools.lmx_dev.tree_selection import DEFAULT_TREE as KERNEL3_TREE


@contextmanager
def no_lock(*args, **kwargs):
    yield


class CatalogueV1Ingest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        shutil.copytree(ROOT / 'lmx-dev/bootstrap', self.root / 'lmx-dev/bootstrap',
                        ignore=shutil.ignore_patterns('tests', '__pycache__'))
        tree = self.root / KERNEL3_TREE
        self.source = tree / 'tests/sample.lm2'
        self.source.parent.mkdir(parents=True)
        self.source.write_text('P:\n    int: x := 3\n    return: int\n    run:\n        return: x\n', encoding='utf-8')
        (tree / 'bootstrap-check.json').write_text(json.dumps({
            'format': 'lmx-bootstrap-check-1', 'inputs': ['tests'], 'entry': r'P\run',
            'data_model': 'lp64', 'targetOs': 'linux'}), encoding='utf-8')
        (tree / 'module-ledger.json').write_text('{"modules": []}', encoding='utf-8')
        self.runner = Runner(self.root, self.root / 'build/lmx_dev/config.json')
        self.corrupt_export = False

    def worker(self, argv, cwd, env, log, *_args):
        # Execute the real Python bootstrap worker; only process scheduling and
        # the machine lock are substituted. SQLite ingest remains untouched.
        process = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, timeout=30)
        Path(log).write_bytes(process.stdout + process.stderr)
        if self.corrupt_export and process.returncode == 0:
            request = json.loads(Path(argv[-1]).read_bytes())
            path = Path(request['catalogue_output'])
            export = json.loads(path.read_bytes())
            export['files'][0]['nodes'][-1]['kind'] = 'invalid-kind'
            path.write_text(json.dumps(export), encoding='utf-8')
        return 'completed', process.returncode

    def rows(self, table):
        with closing(sqlite3.connect(self.root / 'build/lmx_dev/catalogue/catalogue.sqlite')) as db:
            return db.execute(f'SELECT * FROM {table} ORDER BY rowid').fetchall()

    def test_syntax_then_static_commit_and_bad_export_rollback(self):
        with patch('tools.lmx_dev.runner.machine_lock', no_lock), \
             patch('tools.lmx_dev.new_sources.execute', side_effect=self.worker):
            syntax = self.runner.run('check:syntax', str(self.source))
            self.assertEqual((syntax['execution'], syntax['result'], syntax['stale']),
                             ('completed', 'passed', False), syntax)
            self.assertEqual(self.rows('file')[0][5], 'syntax')

            static = self.runner.run('check:static', str(self.source))
            self.assertEqual((static['execution'], static['result'], static['stale']),
                             ('completed', 'passed', False), static)
            self.assertFalse(static['executesProgram'])
            self.assertEqual(self.rows('file')[0][5], 'static')
            with closing(sqlite3.connect(self.root / static['catalogue']['path'])) as db:
                kinds = {row[0] for row in db.execute('SELECT DISTINCT kind FROM node')}
                self.assertLessEqual(kinds, {'structure', 'leaf'})
                node = db.execute("SELECT kind, type, value, line, col FROM node WHERE head='x'").fetchone()
                self.assertEqual(node, ('leaf', 'scalar:int', '3', 2, 10))
                self.assertIsNotNone(db.execute("SELECT node FROM decl WHERE name=?", (r'P\x',)).fetchone())

            before = {name: self.rows(name) for name in ('file', 'node', 'decl', 'ref', 'csym')}
            self.corrupt_export = True
            rejected = self.runner.run('check:static', str(self.source))
            self.assertEqual((rejected['execution'], rejected['result']), ('protocolError', 'indeterminate'), rejected)
            self.assertIn('CHECK constraint failed', rejected['message'])
            self.assertEqual(before, {name: self.rows(name) for name in before})

    def test_folded_typed_record_keeps_v1_leaf_evidence(self):
        self.source.write_text('P:\n    int: x := 2 + 2\n    return: int\n    run:\n        return: x\n',
                               encoding='utf-8')
        with patch('tools.lmx_dev.runner.machine_lock', no_lock), \
             patch('tools.lmx_dev.new_sources.execute', side_effect=self.worker):
            result = self.runner.run('check:static', str(self.source))
        self.assertEqual((result['execution'], result['result'], result['stale']),
                         ('completed', 'passed', False), result)
        with closing(sqlite3.connect(self.root / result['catalogue']['path'])) as db:
            node = db.execute("SELECT kind, type, value, line, col, endLine, endCol "
                              "FROM node WHERE head='x'").fetchone()
            self.assertEqual(node, ('leaf', 'scalar:int', '4', 2, 10, 2, 20))


if __name__ == '__main__':
    unittest.main()
