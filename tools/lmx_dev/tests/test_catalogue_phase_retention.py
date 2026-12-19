"""A clean syntax inventory keeps the semantic result of the same inputs, profile and entry, and replaces it in every other case."""
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import unittest

from tools.lmx_dev.graph_tools import GraphTools
from tools.lmx_dev.tree_selection import DEFAULT_TREE

ROOT = Path(__file__).resolve().parents[3]
SOURCE = '''include: "<stdio.h>"
P:
    x :int 1
    return: int
    run:
        c.puts("would execute")
        return: x
    other:
        return: x + 1
'''


class PhaseRetentionTests(unittest.TestCase):
    def setUp(self):
        folder = ROOT / 'build/lmx_dev/test_phase_retention'; folder.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=folder); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / 'lmx-dev/bootstrap', self.root / 'lmx-dev/bootstrap', ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copytree(ROOT / 'tools/lmx_dev', self.root / 'tools/lmx_dev',
                        ignore=shutil.ignore_patterns('__pycache__', 'tests', 'previous-lmx-implementation'))
        (self.root / 'lmx-dev/sample').mkdir(parents=True)
        self.path = self.root / 'lmx-dev/sample/probe.lm2'; self.path.write_text(SOURCE)
        self.manifest = self.path.parent / 'bootstrap-check.json'
        self.write_manifest()
        self.git('init', '-q', '-b', 'main'); self.git('config', 'user.email', 'phase@example.invalid'); self.git('config', 'user.name', 'Phase test')
        self.git('add', 'lmx-dev/sample/probe.lm2'); self.git('commit', '-qm', 'base')
        self.tools = GraphTools(self.root)

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.root, text=True).strip()

    def write_manifest(self, **change):
        data = {'format': 'lmx-bootstrap-check-1', 'inputs': ['probe.lm2'], 'entry': 'P\\run', 'data_model': 'lp64', 'targetOs': 'linux'}
        data.update(change)
        self.manifest.write_text(json.dumps(data))

    def build(self, phase, **options):
        return self.tools.catalogue_build('lmx-dev/sample', phase=phase, **options)

    def facts(self):
        """phase, declarations, references, C symbols, nodes and the row identity of the one file of the catalogue, from the live views."""
        answer = self.tools.query_catalogue(sql='SELECT (SELECT phase FROM file) AS phase,(SELECT COUNT(*) FROM decl) AS decl,'
                                                '(SELECT COUNT(*) FROM ref) AS ref,(SELECT COUNT(*) FROM csym) AS csym,'
                                                '(SELECT COUNT(*) FROM node) AS node,(SELECT COUNT(*) FROM diag) AS diag')
        self.assertEqual(answer['result'], 'passed', answer)
        return answer['items'][0]

    def stored(self):
        db = sqlite3.connect(self.tools.catalogue.path)
        try:
            return db.execute('SELECT phase,producer,indexedAt,closure FROM file').fetchall()
        finally:
            db.close()

    def translated(self):
        built = self.build('translate')
        self.assertEqual(built['result'], 'passed', built)
        self.built = built
        first = self.facts()
        self.assertEqual(first['phase'], 'translate')
        self.assertGreater(first['decl'], 0); self.assertGreater(first['ref'], 0); self.assertGreater(first['csym'], 0)
        return first

    # -- kept
    def test_clean_syntax_keeps_translate_with_its_facts_origin_and_the_syntax_receipt(self):
        first = self.translated()
        origin = self.stored()
        syntax = self.build('syntax')
        self.assertEqual(syntax['result'], 'passed', syntax)
        self.assertEqual(syntax['items'][0]['phase'], 'syntax')            # the receipt of this run stays syntax
        receipt = json.loads((self.root / syntax['runDirectory'] / 'receipt.json').read_text())
        self.assertEqual(receipt['items'][0]['phase'], 'syntax'); self.assertFalse(receipt['executesProgram'])
        self.assertEqual(self.facts(), first)                              # translate, the same declarations, references, C symbols, nodes
        self.assertEqual(self.stored(), origin)                            # origin: phase, producer, indexedAt and closure are not rewritten
        self.assertEqual(syntax['catalogue']['filesUpdated'], 0)
        self.build('syntax')                                               # repeated: the same
        self.assertEqual(self.facts(), first)

    def test_clean_syntax_keeps_static(self):
        self.assertEqual(self.build('static')['result'], 'passed')
        self.assertEqual(self.facts()['phase'], 'static')
        self.build('syntax')
        self.assertEqual(self.facts()['phase'], 'static')

    # -- replaced
    def test_changed_bytes_replace_the_result(self):
        self.translated()
        self.path.write_text(SOURCE + '# changed\n')
        self.build('syntax')
        now = self.facts()
        self.assertEqual((now['phase'], now['decl'], now['ref'], now['csym']), ('syntax', 0, 0, 0))

    def test_changed_manifest_entry_replaces_the_result(self):
        self.translated()
        self.write_manifest(entry='P\\other')
        self.build('syntax')
        self.assertEqual(self.facts()['phase'], 'syntax')

    def test_changed_manifest_profile_replaces_the_result(self):
        self.translated()
        self.write_manifest(data_model='llp64', targetOs='win')
        self.build('syntax')
        self.assertEqual(self.facts()['phase'], 'syntax')

    def test_changed_producer_replaces_the_result(self):
        self.translated()
        producer = self.root / 'lmx-dev/bootstrap/syntax.py'
        producer.write_text(producer.read_text() + '\n# changed producer\n')
        self.build('syntax')
        self.assertEqual(self.facts()['phase'], 'syntax')

    def test_an_explicit_entry_that_the_manifest_does_not_name_is_not_proved(self):
        built = self.build('translate', entry='P\\other')
        self.assertEqual(built['result'], 'passed', built)
        self.assertEqual(self.facts()['phase'], 'translate')
        self.build('syntax')                                               # the manifest names P\run: nothing proves the other entry
        self.assertEqual(self.facts()['phase'], 'syntax')

    def test_a_wider_source_set_replaces_the_result(self):
        self.translated()
        (self.path.parent / 'extra.lm2').write_text('Extra:\n    return: int\n')
        self.write_manifest(inputs=['probe.lm2', 'extra.lm2'])
        self.build('syntax')
        self.assertEqual(self.facts()['phase'], 'syntax')

    def test_a_fresh_syntax_error_replaces_the_result(self):
        self.translated()
        self.path.write_text('P:\n    return: (\n')
        answer = self.build('syntax')
        self.assertEqual(answer['result'], 'rejected', answer)
        now = self.facts()
        self.assertEqual(now['phase'], 'syntax'); self.assertGreater(now['diag'], 0); self.assertEqual(now['csym'], 0)

    def test_a_fresh_semantic_refusal_of_the_same_entry_replaces_the_result(self):
        self.translated()
        self.path.write_text(SOURCE.replace('return: x + 1', 'return: absent'))
        refused = self.build('translate', entry='P\\other')
        self.assertEqual(refused['result'], 'rejected', refused)
        now = self.facts()                                                 # the refusal is stored as its diagnostics, the old facts are gone
        self.assertEqual((now['phase'], now['csym']), ('syntax', 0)); self.assertGreater(now['diag'], 0)

    # -- the claimed entry is only a comparison key
    def test_ambiguous_manifest_entries_claim_nothing(self):
        for name, entry in (('one', 'A\\run'), ('two', 'B\\run')):
            folder = self.root / 'lmx-dev' / name; folder.mkdir()
            (folder / 'unit.lm2').write_text(entry.split('\\')[0] + ':\n    return: int\n    run:\n        return: 0\n')
            (folder / 'bootstrap-check.json').write_text(json.dumps({'format': 'lmx-bootstrap-check-1', 'inputs': ['unit.lm2'],
                                                                     'entry': entry, 'data_model': 'lp64', 'targetOs': 'linux'}))
        def claimed(*scope):
            return self.tools._selection(list(scope), DEFAULT_TREE, '', False)[4]
        self.assertEqual(claimed('lmx-dev/one'), 'A\\run')
        self.assertEqual(claimed('lmx-dev/one', 'lmx-dev/two'), '')                      # two entries: nothing is claimed
        self.assertEqual(claimed('lmx-dev/sample'), 'P\\run')
        self.assertEqual(claimed('lmx-dev/sample/bootstrap-check.json'), 'P\\run')
        self.assertEqual(claimed('lmx-dev/sample/probe.lm2'), '')                         # a bare source names no manifest

    def test_scope_keeps_its_four_values_and_no_entry_for_syntax(self):
        # the syntax scope asks for no entry (test_source_profile_isolation pins this for several inputs); the claim is a fifth value of _selection only
        names, entry, model, manifests = self.tools._scope(['lmx-dev/sample'], DEFAULT_TREE, '', False)
        self.assertEqual((names, entry, model), (['lmx-dev/sample/probe.lm2'], '', {'data_model': 'lp64', 'target_os': 'linux'}))
        self.assertEqual(len(manifests), 1)
        self.assertEqual(self.tools._scope(['lmx-dev/sample'], DEFAULT_TREE, '', True)[1], 'P\\run')

    def test_the_syntax_claim_is_read_once_with_the_sources_and_the_profile(self):
        from unittest.mock import patch
        from tools.lmx_dev import graph_tools
        real = graph_tools.source_set
        with patch.object(graph_tools, 'source_set', wraps=real) as reads, \
                patch.object(self.tools, '_work', return_value={'result': 'passed'}) as work:
            self.tools.catalogue_build('lmx-dev/sample', phase='syntax')
        self.assertEqual(reads.call_count, 1)                                              # one reading: no second pass for the entry
        request = work.call_args.args[2]
        self.assertEqual((request['entry'], request['data_model'], request['target_os']), ('P\\run', 'lp64', 'linux'))
        self.assertEqual(work.call_args.args[1], ['lmx-dev/sample/probe.lm2'])

    def test_a_successful_static_keeps_translate(self):
        self.translated()
        self.assertEqual(self.build('static')['result'], 'passed')
        self.assertEqual(self.facts()['phase'], 'translate')

    def test_only_an_accepted_request_of_the_same_closure_keeps_the_result(self):
        """The closure of every case is the unchanged closure of the translate; what differs is the report the export comes with."""
        first = self.translated()
        origin = self.stored()
        run = self.root / self.built['runDirectory']
        request = json.loads((run / 'request.json').read_text())
        export = json.loads((run / 'catalogue.json').read_text())
        self.assertEqual(request['phase'], 'translate')
        refusal = [{'phase': 'translate', 'code': 'bootstrap', 'message': 'a new real refusal', 'line': 1, 'column': 1}]
        rejected = [{'phase': 'syntax', 'code': 'bootstrap', 'message': 'a rejected syntax', 'line': 1, 'column': 1}]
        # (name, requested phase, diagnostics of the file, verdict the caller gives (None: an old caller gives none), kept)
        cases = [('clean syntax, verdict passed', 'syntax', [], 'passed', True),
                 ('old caller, clean syntax, no verdict', 'syntax', [], None, True),
                 ('rejected syntax, the same phase, the file holds the diagnostic', 'syntax', rejected, 'rejected', False),
                 ('rejected syntax, the same phase, another file of the report holds it', 'syntax', [], 'rejected', False),
                 ('old caller, syntax with a diagnostic, no verdict', 'syntax', rejected, None, False),
                 ('semantic refusal that exports syntax facts', 'translate', refusal, 'rejected', False),
                 ('old caller, semantic refusal, no verdict', 'translate', refusal, None, False),
                 ('unsupported lowering reported notRun', 'translate', [], 'notRun', False)]
        for number, (name, phase, diagnostics, verdict, kept) in enumerate(cases):
            with self.subTest(name):
                if number:
                    self.translated()                                          # the translate result stands again before each case
                first, origin = self.facts(), self.stored()
                changed = json.loads(json.dumps(export))
                for item in changed['files']:
                    item.update(phase='syntax', decls=[], refs=[], csym=[], diagnostics=diagnostics)
                path = self.root / ('case%d.json' % number)
                path.write_text(json.dumps(changed))
                given = dict(request, phase=phase)
                if verdict is not None:
                    given['catalogueResult'] = verdict
                updated = self.tools.ingest_export(path, given)['filesUpdated']
                now = self.facts()
                if kept:
                    self.assertEqual(updated, 0)
                    self.assertEqual(now, first); self.assertEqual(self.stored(), origin)
                else:
                    self.assertEqual(updated, 1)
                    self.assertEqual((now['phase'], now['decl'], now['ref'], now['csym']), ('syntax', 0, 0, 0))
                    self.assertEqual(now['diag'], len(diagnostics))              # its diagnostic stays, and only its own

    def test_both_calling_paths_give_the_ingest_the_verdict_of_their_own_report(self):
        from unittest.mock import patch
        from tools.lmx_dev.runner import Runner
        seen = []
        original = GraphTools.ingest_export

        def record(tools, path, request):
            seen.append(request.get('catalogueResult'))
            return original(tools, path, request)
        with patch.object(GraphTools, 'ingest_export', autospec=True, side_effect=record):
            self.assertEqual(self.build('translate')['result'], 'passed')                              # GraphTools payload
            runner = Runner(self.root, self.root / 'build/lmx_dev/config.json')
            answer = runner.run('check:syntax', str(self.path), catalogue=True)                           # new_sources report, the catalogue asked
            self.assertEqual(answer['result'], 'passed', answer)
        self.assertEqual(seen, ['passed', 'passed'])
        self.assertEqual(self.facts()['phase'], 'translate')          # the check route kept it too: the same closure

    def test_a_manifest_edited_during_the_syntax_run_publishes_nothing(self):
        from unittest.mock import patch
        from tools.lmx_dev import graph_tools
        self.translated()
        origin = self.stored()
        real = graph_tools.execute

        def edited(*arguments, **options):
            outcome = real(*arguments, **options)
            self.write_manifest(entry='P\\other')                                           # the manifest changes while the run is open
            return outcome
        with patch.object(graph_tools, 'execute', side_effect=edited):
            answer = self.build('syntax')
        self.assertTrue(answer['stale'], answer)
        self.assertNotIn('catalogue', answer)                                              # nothing was published by this run
        self.assertEqual(self.stored(), origin)                                            # the stored rows are as they were

    def test_a_manifest_edited_before_the_work_starts_publishes_nothing(self):
        """The edit comes after the scope was read and before _work takes its snapshot, so the snapshot already holds the new manifest."""
        from unittest.mock import patch
        self.translated()
        origin = self.stored()
        for phase in ('syntax', 'translate'):
            with self.subTest(phase=phase):
                real = self.tools._work

                def edited(*arguments, **options):
                    self.write_manifest(entry='P\\other')
                    return real(*arguments, **options)
                with patch.object(self.tools, '_work', side_effect=edited):
                    answer = self.build(phase)
                self.assertTrue(answer['stale'], answer)
                self.assertNotIn('catalogue', answer)
                self.assertEqual(self.stored(), origin)
                request = json.loads((self.root / answer['runDirectory'] / 'request.json').read_text())
                self.assertEqual(request['phase'], phase)                                  # the phase asked for is the phase of the run
                self.write_manifest()                                                      # the manifest of the translate again

    def test_an_unchanged_selection_is_not_stale_and_the_caller_override_is_kept_apart(self):
        built = self.build('translate', entry='P\\other')                                   # an override the manifest does not name
        self.assertEqual(built['result'], 'passed', built)
        self.assertFalse(built['stale'], built)
        self.assertFalse(self.build('syntax')['stale'])

    def test_the_syntax_worker_is_not_given_a_semantic_phase(self):
        self.translated()
        answer = self.build('syntax')
        request = json.loads((self.root / answer['runDirectory'] / 'request.json').read_text())
        self.assertEqual(request['phase'], 'syntax'); self.assertFalse(answer['executesProgram'])
        self.assertEqual(list((self.root / answer['runDirectory']).glob('*.c')), [])


if __name__ == '__main__':
    unittest.main()
