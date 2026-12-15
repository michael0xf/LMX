#!/usr/bin/env python3
"""Host tests for source provenance; these tests do not parse or execute LMX."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sync = module('spec_fixture_sync', HERE / 'sync_from_sources.py')
checker = module('spec_fixture_checker', HERE / 'check_sync.py')


class SourceIdentityTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name) / 'baseline'
        self.root = Path(self.temporary.name) / 'current'

    def prepare(self, docs=None, select=True):
        docs = docs or {'docs/spec/Example.md': '# Example\n\n```lmx\nreturn: 1\n```\n'}
        extractor_relative = Path('tests/doc_examples/tools/author/audit_merged_catalogue.py')
        extractor_path = self.base / extractor_relative
        extractor_path.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / extractor_relative, extractor_path)
        _, fences = sync.extractor(self.base)
        origins = []
        for doc, text in docs.items():
            path = self.base / doc
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
            blocks, _, _ = fences.fenced_blocks(path, self.base)
            origins.append(sync.origin(doc, sync.sha(path.read_bytes()), blocks[0]))
        source = sync.DIRECTORY / 'src/Original.b01.lm3'
        (self.base / source).parent.mkdir(parents=True)
        (self.base / source).write_bytes(b'return: 1\n')
        fixture = {'id': 'Original.b01', 'source': source.as_posix(),
                   'sha256': sync.sha(b'return: 1\n'), 'fixture_kind': 'complete_example',
                   'origins': origins, 'ordinary_call': 'Example\\run()',
                   'normative_observations': [{'expected': 1}],
                   'authority': list(docs),
                   **{field: 'NOT_RUN' for field in sync.EXECUTION_FIELDS}}
        manifest = {'schema': 'lmx-spec-revision-example-mirrors-v1',
                    'revision': 'baseline', 'source_places': len(docs),
                    'distinct_fixtures': 1, 'extractor_sha256': sync.sha(extractor_path.read_bytes()),
                    'fixtures': [fixture],
                    **{field: 'NOT_RUN' for field in sync.EXECUTION_FIELDS}}
        (self.base / sync.DIRECTORY / 'manifest.json').write_bytes(sync.encoded(manifest))
        shutil.copytree(self.base, self.root)
        selection = {'scope': 'Explicit test documents only.',
                     'documents': [{'doc': doc, 'blocks': 'all', 'fixture_kind': 'fragment'}
                                   for doc in docs] if select else []}
        (self.root / sync.DIRECTORY / 'source_selection.json').write_bytes(sync.encoded(selection))

    def synchronize(self):
        report = sync.synchronize(self.root, self.base, '2026-12-01')
        self.assertEqual(report['status'], 'PASS')
        checked = checker.check(self.root)
        self.assertEqual(checked['status'], 'PASS', checked['issues'])
        manifest = json.loads((self.root / sync.DIRECTORY / 'manifest.json').read_text())
        return manifest

    def test_moved_text_keeps_identity_and_never_uses_old_ordinal(self):
        self.prepare(select=False)
        (self.root / 'docs/spec/Example.md').write_text(
            '# Different\n```lmx\nreturn: 99\n```\n# Original\n```lmx\nreturn: 1\n```\n')
        manifest = self.synchronize()
        self.assertEqual(len(manifest['fixtures']), 1)
        fixture = manifest['fixtures'][0]
        self.assertEqual(fixture['id'], 'Original.b01')
        self.assertEqual(fixture['origins'][0]['block'], 2)
        self.assertEqual((self.root / fixture['source']).read_bytes(), b'return: 1\n')
        self.assertEqual(fixture['normative_observations'], [{'expected': 1}])

    def test_changed_code_gets_new_id_and_no_inherited_observation(self):
        self.prepare()
        (self.root / 'docs/spec/Example.md').write_text('```lmx\nreturn: 2\n```\n')
        manifest = self.synchronize()
        self.assertEqual(manifest['retired_fixtures'], 1)
        fixture = manifest['fixtures'][0]
        self.assertNotEqual(fixture['id'], 'Original.b01')
        self.assertEqual(fixture['normative_observations'], [])
        self.assertIsNone(fixture['ordinary_call'])
        retired = json.loads((self.root / sync.DIRECTORY / 'retired_manifest.json').read_text())
        old = retired['fixtures'][0]['fixture']
        self.assertEqual(old['normative_observations'], [{'expected': 1}])
        self.assertEqual((self.root / old['source']).read_bytes(), b'return: 1\n')
        for field in sync.EXECUTION_FIELDS:
            self.assertEqual(fixture[field], 'NOT_RUN')

    def test_unselected_replacement_is_only_retired(self):
        self.prepare(select=False)
        (self.root / 'docs/spec/Example.md').write_text('```lmx\nreturn: 9\n```\n')
        manifest = self.synchronize()
        self.assertEqual(manifest['fixtures'], [])
        self.assertEqual(manifest['source_places'], 0)
        self.assertEqual(manifest['retired_fixtures'], 1)

    def test_equal_language_mirrors_relocate_independently(self):
        self.prepare({'docs/spec/Example.en.md': '```lmx\nreturn: 1\n```\n',
                      'docs/spec/Example.ru.md': '```lmx\nreturn: 1\n```\n'}, select=False)
        (self.root / 'docs/spec/Example.en.md').write_text(
            '```lmx\nreturn: 0\n```\n```lmx\nreturn: 1\n```\n')
        manifest = self.synchronize()
        self.assertEqual(manifest['distinct_fixtures'], 1)
        self.assertEqual([(o['doc'], o['block']) for o in manifest['fixtures'][0]['origins']],
                         [('docs/spec/Example.en.md', 2), ('docs/spec/Example.ru.md', 1)])

    def test_cli_check_preserves_current_revision_without_a_flag(self):
        self.prepare()
        sync.synchronize(self.root, self.base, 'reviewed-snapshot')
        checked = subprocess.run(
            [sys.executable, '-B', str(HERE / 'sync_from_sources.py'),
             '--root', str(self.root), '--baseline', str(self.base), '--check'],
            text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(checked.stdout)['changed'], [])

    def test_rerun_is_stable_and_later_change_keeps_intermediate_history(self):
        self.prepare()
        source = self.root / 'docs/spec/Example.md'
        source.write_text('```lmx\nreturn: 2\n```\n')
        first = self.synchronize()
        first_id = first['fixtures'][0]['id']
        self.assertEqual(sync.synchronize(self.root, self.base, '2026-12-01', True)['status'], 'PASS')
        source.write_text('```lmx\nreturn: 3\n```\n')
        later = self.synchronize()
        self.assertEqual(later['retired_fixtures'], 2)
        self.assertNotEqual(later['fixtures'][0]['id'], first_id)
        self.assertEqual(len(later['history_manifests']), 2)
        self.assertEqual(sync.synchronize(self.root, self.base, '2026-12-01', True)['status'], 'PASS')
        self.assertEqual((self.base / 'docs/spec/Example.md').read_text(),
                         '# Example\n\n```lmx\nreturn: 1\n```\n')

    def test_checker_detects_tampered_retired_code(self):
        self.prepare()
        (self.root / 'docs/spec/Example.md').write_text('```lmx\nreturn: 2\n```\n')
        self.synchronize()
        path = self.root / sync.DIRECTORY / 'retired/src/Original.b01.lm3'
        path.write_bytes(b'return: 7\n')
        report = checker.check(self.root)
        self.assertEqual(report['status'], 'FAIL')
        self.assertIn('retired_fixture_missing_or_changed', [entry['kind'] for entry in report['issues']])

    def test_reviewed_hash_selection_does_not_follow_an_unrelated_block(self):
        self.prepare()
        selection_path = self.root / sync.DIRECTORY / 'source_selection.json'
        selection = json.loads(selection_path.read_text())
        selection['documents'][0]['code_sha256'] = [sync.sha(b'return: 2\n')]
        selection_path.write_bytes(sync.encoded(selection))
        source = self.root / 'docs/spec/Example.md'
        source.write_text('```lmx\nreturn: 99\n```\n```lmx\nreturn: 2\n```\n')
        manifest = self.synchronize()
        self.assertEqual(manifest['distinct_fixtures'], 1)
        self.assertEqual(manifest['fixtures'][0]['origins'][0]['block'], 2)
        source.write_text('```lmx\nreturn: 99\n```\n```lmx\nreturn: 3\n```\n')
        with self.assertRaisesRegex(ValueError, 'reviewed code hashes'):
            sync.plan(self.root, self.base, '2026-12-01')


if __name__ == '__main__':
    unittest.main()
