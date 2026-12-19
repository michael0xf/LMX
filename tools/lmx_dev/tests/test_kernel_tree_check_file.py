"""A source-check receipt and catalogue route with a fake worker and no lock."""
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools.lmx_dev.runner import Runner, public_result
from tools.lmx_dev.graph_tools import GraphTools
from tools.lmx_dev.new_sources import source_set
from tools.lmx_dev.source_catalogue import SourceCatalogue
from tools.lmx_dev.tree_selection import DRAFT_TREE


@contextmanager
def no_lock(*_args, **_kwargs):
    yield


class KernelTreeCheckFile(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        bootstrap = self.root / 'lmx-dev/bootstrap'
        bootstrap.mkdir(parents=True)
        (bootstrap / 'bootstrap.py').write_text('# test producer\n')
        tree = self.root / DRAFT_TREE
        self.source = tree / 'tests/same.lm2'
        self.source.parent.mkdir(parents=True)
        self.source.write_text('P:\n', encoding='utf8')
        (tree / 'bootstrap-check.json').write_text(json.dumps({
            'format': 'lmx-bootstrap-check-1', 'inputs': ['tests'], 'entry': r'P\run',
            'data_model': 'lp64', 'targetOs': 'linux'}), encoding='utf8')
        self.ledger = tree / 'module-ledger.json'
        self.ledger.write_text('{"modules": []}', encoding='utf8')
        self.runner = Runner(self.root, self.root / 'build/lmx_dev/config.json')

    def fake_worker(self, argv, *_args, **_kwargs):
        request = json.loads(Path(argv[-1]).read_text(encoding='utf8'))
        Path(request['report']).write_text(json.dumps({
            'format': 'lmx-bootstrap-validation-1', 'result': 'passed', 'diagnostics': []}), encoding='utf8')
        name = next(iter(request['sourceMapping']))
        export = {'format': 'lmx-source-graph-1', 'files': [{
            'path': name, 'phase': 'syntax', 'nodes': [], 'decls': [], 'refs': [], 'csym': [], 'diagnostics': []}]}
        Path(request['catalogue_output']).write_text(json.dumps(export), encoding='utf8')
        return 'completed', 0

    def test_check_file_routes_to_selected_catalogue_and_records_ledger(self):
        with patch('tools.lmx_dev.runner.machine_lock', no_lock), \
                patch('tools.lmx_dev.new_sources.execute', side_effect=self.fake_worker):
            result = self.runner.run('check:syntax', str(self.source), catalogue=True)  # the catalogue is written when asked
        self.assertEqual((result['execution'], result['result'], result['stale']), ('completed', 'passed', False), result)
        self.assertEqual(result['treeRoot'], DRAFT_TREE)
        self.assertEqual(result['ledgerHash'], hashlib.sha256(self.ledger.read_bytes()).hexdigest())
        self.assertEqual(result['catalogue']['path'], 'build/lmx_dev/catalogue/kernel-draft/catalogue.sqlite')
        self.assertEqual(json.loads(Path(result['receipt']).read_text(encoding='utf8'))['treeRoot'], DRAFT_TREE)
        public = public_result(result)
        self.assertEqual(public['treeRoot'], result['treeRoot'])
        self.assertEqual(public['ledgerHash'], result['ledgerHash'])
        self.assertEqual(public['sourceManifest'], result['sourceManifest'])
        self.assertEqual(public['catalogue']['path'], result['catalogue']['path'])
        selected = SourceCatalogue(self.root, DRAFT_TREE)
        self.assertEqual(selected.query('SELECT path FROM file')['items'],
                         [{'path': DRAFT_TREE + '/tests/same.lm2'}])
        self.assertFalse(SourceCatalogue(self.root).path.exists())

    def test_public_projection_keeps_existing_and_optional_fields(self):
        legacy = {'result': 'passed', 'sourceFiles': ['relative/a.lm2'],
                  'sourceManifest': 'relative/bootstrap-check.json', 'executesProgram': False,
                  'catalogue': {'path': 'build/lmx_dev/catalogue/catalogue.sqlite'},
                  'argv': ['private-command']}
        public = public_result(legacy)
        self.assertEqual(public, {key: value for key, value in legacy.items() if key != 'argv'})
        selected = public_result({**legacy, 'treeRoot': DRAFT_TREE, 'ledgerHash': None})
        self.assertEqual(selected['treeRoot'], DRAFT_TREE)
        self.assertIsNone(selected['ledgerHash'])
        self.assertEqual(selected['sourceFiles'], ['relative/a.lm2'])
        self.assertEqual(selected['catalogue']['path'], 'build/lmx_dev/catalogue/catalogue.sqlite')

    def test_changed_ledger_prevents_catalogue_publication(self):
        def mutate(*args, **kwargs):
            result = self.fake_worker(*args, **kwargs)
            self.ledger.write_text('{"modules": [{"source":"changed"}]}', encoding='utf8')
            return result

        with patch('tools.lmx_dev.runner.machine_lock', no_lock), \
                patch('tools.lmx_dev.new_sources.execute', side_effect=mutate):
            result = self.runner.run('check:syntax', str(self.source), catalogue=True)
        self.assertTrue(result['stale'], result)
        self.assertEqual(result['result'], 'indeterminate')
        self.assertFalse(SourceCatalogue(self.root, DRAFT_TREE).path.exists())

    def test_catalogue_build_pins_selected_ledger_with_fake_worker(self):
        def worker(argv, *_args, **_kwargs):
            request = json.loads(Path(argv[-1]).read_text(encoding='utf8'))
            source_name = request['sources'][0]
            export = {'format': 'lmx-source-graph-1', 'files': [{
                'path': source_name, 'phase': 'syntax', 'nodes': [], 'decls': [], 'refs': [],
                'csym': [], 'diagnostics': []}]}
            Path(request['output']).write_text(json.dumps({'result': 'passed', 'export': export}), encoding='utf8')
            return 'completed', 0

        tools = GraphTools(self.root)
        with patch.object(tools, '_revision', return_value='synthetic'), \
                patch('tools.lmx_dev.graph_tools.machine_lock', no_lock), \
                patch('tools.lmx_dev.graph_tools.execute', side_effect=worker):
            result = tools.catalogue_build(DRAFT_TREE, tree_root=DRAFT_TREE)
        self.assertEqual((result['result'], result['stale']), ('passed', False), result)
        self.assertEqual(result['treeRoot'], DRAFT_TREE)
        self.assertEqual(result['ledgerHash'], hashlib.sha256(self.ledger.read_bytes()).hexdigest())
        self.assertEqual(result['catalogue']['path'], 'build/lmx_dev/catalogue/kernel-draft/catalogue.sqlite')

    def test_source_identity_rejects_nested_manifest_and_cross_tree_link(self):
        nested = self.source.parent / 'bootstrap-check.json'
        nested.write_text((self.source.parent.parent / 'bootstrap-check.json').read_text(), encoding='utf8')
        with self.assertRaisesRegex(ValueError, 'selected tree'):
            source_set(self.root, self.source)
        nested.unlink()
        old = self.root / 'lmx-dev/kernel-3/tests/old.lm2'
        old.parent.mkdir(parents=True)
        old.write_text('Old:\n')
        alias = self.source.parent / 'alias.lm2'
        try:
            alias.symlink_to(old)
        except OSError as error:
            self.skipTest(f'symlinks unavailable: {error}')
        with self.assertRaises(ValueError):
            source_set(self.root, alias)

    def test_legacy_standalone_without_manifest_remains_available(self):
        source = self.root / 'lmx-dev/kernel-3/check.lm2'
        source.parent.mkdir(parents=True)
        source.write_text('Legacy:\n')
        request = source_set(self.root, source)
        self.assertEqual(request['treeRoot'], 'lmx-dev/kernel-3')
        self.assertIsNone(request['manifest'])
        (self.source.parent.parent / 'bootstrap-check.json').unlink()
        with self.assertRaisesRegex(ValueError, 'selected tree'):
            source_set(self.root, self.source)


if __name__ == '__main__':
    unittest.main()
