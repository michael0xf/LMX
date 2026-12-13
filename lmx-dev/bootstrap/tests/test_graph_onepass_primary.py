"""Primary translation graph provenance and catalogue consume one built result."""
import hashlib
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))
from catalogue import export_graph
from compiler import Backend
from flow import validate_entry
from graph import GraphEmitter, simple_head_name
from graph_provenance import GraphProvenance
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError, parse_source

SOURCE = "P:\n    int: x := 3, y := 2\n    return: int\n    run:\n        return: x + y\n"
MIXED = ("P:\n    int: source := 3\n    return: int\n    run:\n"
         "        int: a := 1, b := 2\n        @int:\n            q := 0\n            r := 0\n"
         "        if: a > 0\n            int: source := a, inner := source\n"
         "        return: source\n")


def translated(source, model='lp64', name='sample.lm2', entry=r'P\run'):
    p = analyze([(name, source)], abi=NumericABI.for_model(model), target_os='linux', entry=entry)
    method = resolve(p.roots[-1], entry, p)
    validate_entry(p, method)
    backend = Backend(p, p.abi)
    code = backend.compile(method, [], capture_graph=True)
    return p, backend, code


class PrimaryGraphOnce(unittest.TestCase):
    def test_catalogue_consumes_result_and_keeps_baseline_c(self):
        p, backend, code = translated(SOURCE)
        self.assertEqual(hashlib.sha256(code.encode()).hexdigest(),
                         'a8a914fbdfe8248c67d50f3e2dc3d2de40ccb1e865c7573a098ec4bf43e4ce6b')
        result = backend.graph_result
        self.assertIs(result.program, p)
        with patch('catalogue._items', side_effect=AssertionError('second source graph builder')), \
             patch('catalogue.GraphEmitter', side_effect=AssertionError('second graph emitter')):
            export = export_graph([('sample.lm2', SOURCE)], p, backend, phase='translate')
        row = export['files'][0]
        payload = {key: row[key] for key in ('nodes', 'decls', 'refs', 'csym')}
        raw = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         '189c695966b542b76a1b72b3cd31c20abd5285db0c279f9a503611484ecdf6d0')
        self.assertEqual({d['name'] for d in row['decls']} & {r'P\x', r'P\y'}, {r'P\x', r'P\y'})
        heads = [n for n in row['nodes'] if n['head'] == 'int']
        self.assertEqual(len(heads), 1)
        self.assertEqual([(n['head'], n['idx']) for n in row['nodes'] if n['parent'] == heads[0]['id']],
                         [('x', 0), ('y', 1)])

    def test_mixed_heads_and_nested_write_have_real_distinct_slots(self):
        p, backend, _ = translated(MIXED)
        result = backend.graph_result
        nodes = {n['id']: n for n in result.nodes}
        method = resolve(p.roots[0], r'P\run', p)
        head = method.node.children[2].children[0]
        occurrences = p.head_fields(head)
        write_key = (id(head), occurrences[0].ordinal)
        field_key = (id(head), occurrences[1].ordinal)
        original = p.roots[0].fields['source']
        self.assertIs(p.code_head_writes[write_key][0], original)
        self.assertIs(p.code_head_writes[write_key][1], occurrences[0].expression)
        first, second = result.occurrence_places[write_key], result.occurrence_places[field_key]
        self.assertEqual((first.head_node, first.field_slot), (second.head_node, 0))
        self.assertEqual(second.field_slot, 1)
        self.assertEqual(nodes[first.field_node]['runtime_parent'], first.head_node)
        self.assertEqual(nodes[first.field_node]['runtime_slot'], 0)
        self.assertIsNone(p.fields_by_occurrence[field_key].physical_place)
        self.assertNotEqual(first.head_node, original.physical_place.container_slot)
        with patch('catalogue._items', side_effect=AssertionError('second source graph builder')):
            rows = export_graph([('sample.lm2', MIXED)], p, backend, phase='static')['files'][0]['nodes']
        nested = next(row for row in rows if row['head'] == 'int' and row['line'] == 10)
        children = [row for row in rows if row['parent'] == nested['id']]
        self.assertEqual([(row['idx'], row['type']) for row in children], [(0, 'Expression'), (1, 'Structure')])
        self.assertEqual(len([row for row in rows if row['head'] == '@int']), 1)

    def test_identical_heads_are_distinct_occurrences(self):
        source = ("P:\n    int: x := 3\n    return: int\n    run:\n"
                  "        if: x > 0\n            int: x := 7\n"
                  "        if: x < 0\n            int: x := 7\n        return: x\n")
        p, backend, _ = translated(source)
        scope = resolve(p.roots[0], r'P\run', p)
        heads = [scope.node.children[0].children[0], scope.node.children[1].children[0]]
        keys = [(id(head), p.head_fields(head)[0].ordinal) for head in heads]
        result = backend.graph_result
        places = [result.occurrence_places[key] for key in keys]
        self.assertNotEqual(places[0].head_node, places[1].head_node)
        self.assertNotEqual(places[0].field_node, places[1].field_node)
        self.assertIs(p.code_head_writes[keys[0]][0], p.code_head_writes[keys[1]][0])
        nodes = {n['id']: n for n in result.nodes}
        self.assertNotEqual(nodes[places[0].head_node]['runtime_parent'], nodes[places[1].head_node]['runtime_parent'])

    def test_independent_abis_and_syntax_after_translate(self):
        source = ("P:\n    return: int\n    run:\n        if: 4294967295 = 0\n"
                  "            return: 1\n        return: 0\n")
        p1, b1, c1 = translated(source, 'lp64')
        p2, b2, c2 = translated(source, 'ilp32')
        self.assertIsNot(b1.graph_result, b2.graph_result)
        self.assertNotEqual(b1.graph_result.result_id, b2.graph_result.result_id)
        self.assertIs(b1.graph_result.program, p1)
        self.assertIs(b2.graph_result.program, p2)
        self.assertNotEqual(c1, c2)
        values = [[n.get('numeric_target') for n in b.graph_result.nodes if n.get('value') == '4294967295']
                  for b in (b1, b2)]
        self.assertEqual(values, [['long'], ['longlong']])
        syntax = export_graph([('sample.lm2', source)], phase='syntax')
        self.assertEqual(syntax['analysis']['targets'], 0)
        self.assertTrue(syntax['files'][0]['nodes'])

    def test_m2_graph_worker_inline_transport_is_explicit_until_reader_is_ready(self):
        import subprocess
        import tempfile
        root = TESTS.parents[2]
        worker = root / 'tools' / 'lmx_dev' / 'graph_worker.py'
        with tempfile.TemporaryDirectory() as directory:
            d = Path(directory)
            source = d / 'sample.lm2'
            source.write_text(SOURCE, encoding='utf-8')
            output = d / 'result.json'
            request = {'root': str(d), 'sources': ['sample.lm2'], 'phase': 'translate',
                       'data_model': 'lp64', 'target_os': 'linux', 'entry': r'P\run',
                       'operation': 'catalogue_build', 'output': str(output)}
            # The worker uses root for bootstrap imports; add the workspace bootstrap
            # to its environment while keeping the source directory isolated.
            request['root'] = str(root)
            request['sources'] = [source.as_posix()]
            path = d / 'request.json'
            path.write_text(json.dumps(request), encoding='utf-8')
            process = subprocess.run([sys.executable, '-B', str(worker), str(path)], cwd=root,
                                     capture_output=True, text=True)
            self.assertEqual(process.returncode, 0, process.stderr)
            result = json.loads(output.read_text(encoding='utf-8'))
            self.assertEqual(result['result'], 'passed')
            self.assertIn('export', result)
            self.assertNotIn('catalogueArtifact', result)
            self.assertEqual(result['targetCoverage'], result['export']['targetCoverage'])
            self.assertEqual(result['targetCoverage']['entry'], r'P\run')

    def test_worker_reports_primary_and_untranslated_secondary_without_second_walk(self):
        import tempfile
        from tools.lmx_dev import graph_worker
        source = ("P:\n    os:\n        linux:\n            int: selected := 1\n"
                  "        win:\n            int: selected := 2\n    return: int\n"
                  "    run:\n        return: selected\n")
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, 'sample.lm2').write_text(source, encoding='utf-8')
            exports = []
            with patch.object(graph_worker, 'os_targets', side_effect=AssertionError('second source walk')):
                for target, other in (('linux', 'win'), ('win', 'linux')):
                    result = graph_worker.build({'root': directory, 'sources': ['sample.lm2'],
                        'phase': 'translate', 'data_model': 'lp64', 'target_os': target, 'entry': r'P\run'})
                    self.assertEqual(result['result'], 'passed')
                    self.assertEqual(result['export']['analysis']['targets'], 1)
                    coverage = result['targetCoverage']
                    self.assertEqual(coverage, result['export']['targetCoverage'])
                    self.assertEqual(coverage['primary'], {'targetOs': target, 'dataModel': 'lp64'})
                    self.assertEqual((coverage['physicalGraph'], coverage['secondary'], coverage['branchInventory']),
                                     ('primary-only', 'not-translated', 'selected-path-only'))
                    self.assertEqual(coverage['observedOtherOsBranches'], [other])
                    self.assertEqual(coverage['sourceTextHashes']['sample.lm2'], hashlib.sha256(source.encode()).hexdigest())
                    exports.append(result['export']['files'][0]['nodes'])
            values = [[node['value'] for node in rows if node['head'] == 'selected'] for rows in exports]
            self.assertEqual(values, [['1'], ['2']])

    def test_raw_and_text_evidence_uses_one_bom_newline_snapshot(self):
        import tempfile
        from tools.lmx_dev import graph_worker
        raw = b'\xef\xbb\xbfP:\r\n    return: int\r    run:\r\n        return: 0\r'
        normalized = 'P:\n    return: int\n    run:\n        return: 0\n'
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, 'sample.lm2').write_bytes(raw)
            result = graph_worker.build({'root': directory, 'sources': ['sample.lm2'], 'phase': 'translate',
                'data_model': 'lp64', 'target_os': 'linux', 'entry': r'P\run'})
        self.assertEqual(result['result'], 'passed')
        proof = result['targetCoverage']
        self.assertEqual(proof['sourceHashKind'], 'utf8-sig+universal-newlines')
        self.assertEqual(proof['rawSourceHashes']['sample.lm2'], hashlib.sha256(raw).hexdigest())
        self.assertEqual(proof['sourceTextHashes']['sample.lm2'], hashlib.sha256(normalized.encode()).hexdigest())
        self.assertNotEqual(proof['rawSourceHashes']['sample.lm2'], proof['sourceTextHashes']['sample.lm2'])
        self.assertEqual(proof, result['export']['targetCoverage'])

    def test_m2_bootstrap_worker_report_export_and_raw_evidence(self):
        import json
        import subprocess
        import tempfile
        root = TESTS.parents[2]
        worker = root / 'tools' / 'lmx_dev' / 'bootstrap_worker.py'
        raw = b'\xef\xbb\xbfP:\r\n    return: int\r    run:\r\n        return: 0\r'
        with tempfile.TemporaryDirectory() as directory:
            d = Path(directory)
            source = d / 'sample.lm2'
            source.write_bytes(raw)
            for phase in ('static', 'translate', 'syntax'):
                with self.subTest(phase=phase):
                    prefix = d / phase
                    request = {'root': str(root), 'sources': [str(source)], 'phase': phase,
                        'entry': r'P\run', 'data_model': 'lp64', 'target_os': 'linux',
                        'output': str(prefix) + '.c', 'output_manifest': str(prefix) + '.closure.json',
                        'report': str(prefix) + '.report.json', 'catalogue_output': str(prefix) + '.catalogue.json'}
                    request_path = d / (phase + '.request.json')
                    request_path.write_text(json.dumps(request), encoding='utf-8')
                    process = subprocess.run([sys.executable, '-B', str(worker), str(request_path)],
                                             cwd=root, capture_output=True, text=True)
                    self.assertEqual(process.returncode, 0, process.stderr)
                    report = json.loads(Path(request['report']).read_text(encoding='utf-8'))
                    export = json.loads(Path(request['catalogue_output']).read_text(encoding='utf-8'))
                    self.assertEqual(report['result'], 'passed')
                    if phase == 'syntax':
                        self.assertNotIn('targetCoverage', report)
                        self.assertNotIn('targetCoverage', export)
                        continue
                    evidence = report['targetCoverage']
                    self.assertEqual(evidence, export['targetCoverage'])
                    self.assertEqual(evidence['primary'], {'targetOs': 'linux', 'dataModel': 'lp64'})
                    self.assertEqual(evidence['phase'], phase)
                    self.assertEqual(len(evidence['resultId']), 32)
                    self.assertEqual(evidence['entry'], r'P\run')
                    self.assertEqual(evidence['rawSourceHashes']['sample.lm2'], hashlib.sha256(raw).hexdigest())
                    self.assertTrue(evidence['projectionAvailable'])
                    if phase == 'translate':
                        manifest = json.loads(Path(request['output_manifest']).read_text(encoding='utf-8'))
                        self.assertEqual(evidence, manifest['targetCoverage'])
                        self.assertEqual(manifest['sources'][0]['sha256'], hashlib.sha256(raw).hexdigest())

    def test_translate_catalogue_stream_refusal_keeps_old_file(self):
        import tempfile
        import bootstrap
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / 'catalogue.json'
            target.write_bytes(b'old-result\n')
            def refuse_after_chunk(*args, **kwargs):
                yield '{'
                raise ValueError('forced serialization failure')
            with patch.object(bootstrap.json.JSONEncoder, 'iterencode', refuse_after_chunk):
                with self.assertRaisesRegex(ValueError, 'forced serialization failure'):
                    bootstrap.publish_json(target, {'files': [1]})
            self.assertEqual(target.read_bytes(), b'old-result\n')
            self.assertEqual([p.name for p in Path(directory).iterdir()], ['catalogue.json'])

    def test_m2_no_catalogue_static_has_no_dense_graph(self):
        import subprocess
        import tempfile
        root = TESTS.parents[2]
        worker = root / 'tools' / 'lmx_dev' / 'bootstrap_worker.py'
        with tempfile.TemporaryDirectory() as directory:
            d = Path(directory)
            source = d / 'sample.lm2'
            source.write_text(SOURCE, encoding='utf-8')
            request = {'root': str(root), 'sources': [str(source)], 'phase': 'static',
                'entry': r'P\run', 'data_model': 'lp64', 'target_os': 'linux',
                'output': str(d / 'out.c'), 'output_manifest': str(d / 'closure.json'),
                'report': str(d / 'report.json')}
            request_path = d / 'request.json'
            request_path.write_text(json.dumps(request), encoding='utf-8')
            process = subprocess.run([sys.executable, '-B', str(worker), str(request_path)],
                                     cwd=root, capture_output=True, text=True)
            self.assertEqual(process.returncode, 0, process.stderr)
            report = json.loads(Path(request['report']).read_text(encoding='utf-8'))
            self.assertEqual(report['result'], 'passed')
            self.assertFalse(report['targetCoverage']['projectionAvailable'])
            self.assertEqual(report['targetCoverage']['rawSourceHashes']['sample.lm2'],
                             hashlib.sha256(source.read_bytes()).hexdigest())
            self.assertFalse((d / 'out.c').exists())

    def test_m2_worker_refusal_never_attests_a_graph(self):
        import json
        import subprocess
        import tempfile
        root = TESTS.parents[2]
        worker = root / 'tools' / 'lmx_dev' / 'bootstrap_worker.py'
        with tempfile.TemporaryDirectory() as directory:
            d = Path(directory)
            source = d / 'bad.lm2'
            source.write_text('P:\n    return: int\n    run:\n        return: absent_name\n', encoding='utf-8')
            for phase in ('static', 'translate'):
                with self.subTest(phase=phase):
                    prefix = d / phase
                    request = {'root': str(root), 'sources': [str(source)], 'phase': phase,
                        'entry': r'P\run', 'data_model': 'lp64', 'target_os': 'linux',
                        'output': str(prefix) + '.c', 'output_manifest': str(prefix) + '.closure.json',
                        'report': str(prefix) + '.report.json', 'catalogue_output': str(prefix) + '.catalogue.json'}
                    request_path = d / (phase + '.request.json')
                    request_path.write_text(json.dumps(request), encoding='utf-8')
                    process = subprocess.run([sys.executable, '-B', str(worker), str(request_path)],
                                             cwd=root, capture_output=True, text=True)
                    self.assertEqual(process.returncode, 1, process.stderr)
                    report = json.loads(Path(request['report']).read_text(encoding='utf-8'))
                    export = json.loads(Path(request['catalogue_output']).read_text(encoding='utf-8'))
                    self.assertEqual(report['result'], 'rejected')
                    self.assertNotIn('targetCoverage', report)
                    self.assertNotIn('targetCoverage', export)
                    self.assertFalse(Path(request['output']).exists())
                    self.assertFalse(Path(request['output_manifest']).exists())

    def test_worker_labels_observed_os_inventory_as_selected_path_only(self):
        import tempfile
        from tools.lmx_dev import graph_worker
        source = ("P:\n    os:\n        linux:\n            os:\n                linux:\n"
                  "                    int: selected := 1\n                default:\n                    int: selected := 2\n"
                  "        win:\n            os:\n                hidden:\n                    int: selected := 3\n"
                  "                default:\n                    int: selected := 4\n    return: int\n"
                  "    run:\n        return: selected\n")
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, 'sample.lm2').write_text(source, encoding='utf-8')
            result = graph_worker.build({'root': directory, 'sources': ['sample.lm2'], 'phase': 'translate',
                'data_model': 'lp64', 'target_os': 'linux', 'entry': r'P\run'})
        self.assertEqual(result['result'], 'passed')
        coverage = result['targetCoverage']
        self.assertEqual(coverage['branchInventory'], 'selected-path-only')
        self.assertEqual(coverage['observedOtherOsBranches'], ['default', 'win'])
        self.assertNotIn('hidden', coverage['observedOtherOsBranches'])
        self.assertEqual([n['value'] for n in result['export']['files'][0]['nodes']
                          if n['head'] == 'selected'], ['1'])

    def test_without_catalogue_builds_no_dense_provenance(self):
        for source in (SOURCE, MIXED):
            with self.subTest(source=source):
                p, captured, code = translated(source)
                entry = resolve(p.roots[0], r'P\run', p)
                compact = Backend(p, p.abi)
                other = compact.compile(entry, [])
                self.assertEqual(code, other)
                self.assertFalse(compact.graph_result.projection_available)
                self.assertEqual(compact.graph_result.nodes, ())
                self.assertFalse(compact.graph_result.occurrence_places)
                self.assertTrue(captured.graph_result.projection_available)

    def test_failed_graph_does_not_publish_a_result(self):
        p, backend, _ = translated(SOURCE)
        method = resolve(p.roots[0], r'P\run', p)
        with patch.object(GraphEmitter, 'item', side_effect=BootstrapError('forced graph refusal')):
            with self.assertRaisesRegex(BootstrapError, 'forced graph refusal'):
                backend.compile(method, [], capture_graph=True)
        self.assertIsNone(backend.graph_result)

    def test_late_graph_refusal_clears_staged_occurrences(self):
        p, backend, _ = translated(SOURCE)
        entry = resolve(p.roots[0], r'P\run', p)
        original = GraphEmitter.item
        seen = []
        def refuse_second_field(emitter, item, *args, **kwargs):
            if item.kind == 'atom' and getattr(item.value, 'text', None) == 'y':
                seen.append(emitter)
                raise BootstrapError('late graph refusal', item.value)
            return original(emitter, item, *args, **kwargs)
        with patch.object(GraphEmitter, 'item', refuse_second_field):
            with self.assertRaisesRegex(BootstrapError, 'late graph refusal'):
                backend.compile(entry, [], capture_graph=True)
        self.assertEqual(len(seen), 1)
        self.assertIsNone(backend.graph_result)
        self.assertIsNone(seen[0].graph_result)
        self.assertIsNone(seen[0].provenance)
        self.assertFalse(seen[0].nested_places)

    def test_driver_publishes_no_c_or_catalogue_when_graph_refuses(self):
        import contextlib
        import io
        import tempfile
        import bootstrap
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'sample.lm2'
            output = Path(directory) / 'out.c'
            catalogue = Path(directory) / 'catalogue.json'
            source.write_text(SOURCE, encoding='utf-8')
            with patch.object(GraphEmitter, 'item', side_effect=BootstrapError('forced graph refusal')), \
                 patch.object(bootstrap, 'publish') as publish, contextlib.redirect_stderr(io.StringIO()):
                status = bootstrap.main([str(source), '--entry', r'P\run', '-o', str(output),
                                         '--catalogue-output', str(catalogue), '--data-model', 'lp64',
                                         '--target-os', 'linux'])
            self.assertNotEqual(status, 0)
            publish.assert_not_called()
            self.assertFalse(output.exists())
            self.assertFalse(catalogue.exists())

    def test_file_attribution_is_not_runtime_parent(self):
        files = [('a.lm2', 'A:\n    int: a := 1\n'),
                 ('b.lm2', 'B:\n    return: int\n    run:\n        return: 0\n')]
        p = analyze(files, abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'B\run')
        entry = resolve(p.roots[-1], r'B\run', p)
        backend = Backend(p, p.abi)
        backend.compile(entry, [], capture_graph=True)
        result = backend.graph_result
        bnode = next(row for row in result.nodes if row['file'] == 'b.lm2' and row['head'] == 'B')
        self.assertEqual((bnode['runtime_parent'], bnode['runtime_slot']), (result.runtime_root, 1))
        self.assertEqual((bnode['parent'], bnode['idx']), (result.file_roots['b.lm2'], 0))
        rows = export_graph(files, p, backend, phase='translate')['files'][1]['nodes']
        root = next(row for row in rows if row['parent'] is None)
        scope = next(row for row in rows if row['head'] == 'B')
        self.assertEqual((scope['parent'], scope['idx']), (root['id'], 0))

    def test_real_l1_count_write_partial_graph(self):
        kernel = TESTS.parents[1] / 'kernel-2' / 'kernel'
        paths = [kernel / 'layout.lm2', kernel / 'l1_emit_expr.lm2']
        sources = [(p.as_posix(), p.read_text(encoding='utf-8-sig')) for p in paths]
        p = analyze(sources, abi=NumericABI.for_model('lp64'), target_os='linux',
                    entry=r'L1EmitExpr\call_name\write')
        scope = resolve(p.roots[-1], r'L1EmitExpr\call_name\write', p)
        branch = next(stmt for stmt in scope.statements if stmt.line == 299)
        emitter = GraphEmitter(p, Backend(p, p.abi))
        emitter.provenance = GraphProvenance(p)
        root = emitter.provenance.file_roots[branch.source]
        scope_node = emitter.provenance.add(branch.source, root, 0, 'structure', head=scope.name,
                                            type_='Structure', tokens=scope.node.tokens, statement=scope.node)
        emitter.scope_nodes[id(scope)] = scope_node
        emitter.current_scope = scope
        emitter.statement(branch, scope_node, 0, 'CODE')
        head = branch.children[1]
        occurrence = p.head_fields(head)[0]
        key = (id(head), occurrence.ordinal)
        target, expr = p.code_head_writes[key]
        self.assertIs(expr, occurrence.expression)
        self.assertEqual((target.scope.path, target.physical_place.container_slot, target.physical_place.field_slot),
                         (('L1EmitExpr',), 8, 0))
        place = emitter.provenance.occurrence_places[key]
        path = []
        node = place.field_node
        while node != scope_node:
            row = emitter.provenance.rows[node - 1]
            path.append((row['type'], row['idx']))
            node = row['parent']
        self.assertEqual(list(reversed(path)), [('Frame', 0), ('Body', 1), ('Structure', 13),
                                               ('Structure', 1), ('Expression', 0)])
        self.assertIsNone(emitter.graph_result)  # partial real writer, not a completed graph

    def test_bare_contiguous_pointer_head_only(self):
        for spelling, expected in (('@@: x', '@@'), ('@@@: x', '@@@'), ('@ @: x', None),
                                   ('@(2): x', None), ('@[2]int: x', None)):
            with self.subTest(spelling=spelling):
                stmt = parse_source('P:\n    ' + spelling + '\n')[0].children[0]
                self.assertEqual(simple_head_name(stmt), expected)

if __name__ == '__main__':
    unittest.main()
