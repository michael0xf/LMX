"""Direct qualified CODE locals; source-only graph and generated-C controls."""
import re
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from compiler import Backend
from flow import validate_entry
from graph import GraphEmitter
from model import analyze, binding_token, resolve
from numeric import NumericABI
from syntax import BootstrapError


A = ('A:\n    Host :: @A\\host\n    host:\n        return: int\n'
     '        action:\n            return: 5\n')
B = A.replace('A:', 'B:', 1).replace('@A\\host', '@B\\host')
P = ('P:\n    @A\\Host: arg := @A\\host\\action\n'
     '    @B\\Host: other := @B\\host\\action\n    int: calls := 0\n'
     '    produce:\n        return: @A\\Host\n        run:\n'
     '            calls += 1\n            return: arg\n'
     '    return: int\n    run:\n'
     '        @A\\Host: first := produce\\run()\n'
     '        @B\\Host: second := other\n'
     '        if: @first != @first\n            return: 7\n'
     '        if: @second != @second\n            return: 8\n'
     '        return: calls\n')


def bind(source=P):
    program = analyze([('a.lm2', A), ('b.lm2', B), ('p.lm2', source)],
                      abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'P\run')
    root = next(r for r in program.roots if r.name == 'P')
    entry = resolve(root, r'P\run', program)
    validate_entry(program, entry)
    return program, root, entry


class QualifiedCodeLocals(unittest.TestCase):
    def test_input_entry_is_the_selected_binding_for_action(self):
        source = ('P:\n    @A\\Host: entry := @A\\host\\action\n'
                  '    return: int\n    run:\n'
                  '        @A\\Host: action := entry\n        return: 0\n')
        program, root, method = bind(source)
        action = next(f for f in program.fields_by_occurrence.values()
                      if f.scope is method and f.name == 'action')
        original_entry = root.fields['entry']
        self.assertIs(resolve(method, action.init.value, program, token=action.init.token), original_entry)
        self.assertIs(action.occurrence.expression.args[1], action.init)
        self.assertIs(action.type.target.target, original_entry.type.target.target)
        backend = Backend(program, program.abi)
        code = backend.compile(method, [], capture_graph=True)
        start = code.rindex(f'static int body_{backend.name(method)}(LmContext *e) {{')
        body = code[start:code.index('\n}', start) + 2]
        self.assertIn('local_l_action', body)
        self.assertNotIn('lm_name', body)
        self.assertNotIn('lookup', body)
        target = resolve(root, r'A\host\action', program)
        self.assertNotIn(f'call_{backend.name(target)}(', body)

    def test_two_bound_local_heads_and_source_graph(self):
        outputs = []
        for capture in (False, True):
            program, root, entry = bind()
            fields = {f.name: f for f in program.fields_by_occurrence.values()
                      if f.scope is entry and f.name in ('first', 'second')}
            first, second = fields['first'], fields['second']
            self.assertEqual([first.type.target.target.path, second.type.target.target.path],
                             [('A', 'host'), ('B', 'host')])
            self.assertIsNot(first.type.target.target, second.type.target.target)
            self.assertIs(resolve(entry, 'other', program), root.fields['other'])
            self.assertEqual((first.init.kind, second.init.kind, second.init.value), ('call', 'name', 'other'))
            layout = program.owner_layouts[id(entry)]
            for field, start in ((first, 0), (second, 3)):
                occurrence = field.occurrence
                span = layout.spans[id(occurrence.owner)]
                self.assertEqual((span.first, span.width), (start, 3))
                self.assertEqual((field.physical_place.container_slot, field.physical_place.field_slot),
                                 (start + 2, 0))
                self.assertIs(field.physical_place.owner, entry)
                self.assertIs(occurrence.expression.args[1], field.init)
                self.assertEqual([t.text for t in occurrence.owner.tokens[:5]],
                                 ['@', 'A' if field is first else 'B', '\\', 'Host', ':'])
            backend = Backend(program, program.abi)
            with patch.object(GraphEmitter, 'emit', autospec=True, side_effect=GraphEmitter.emit) as emit:
                code = backend.compile(entry, [], capture_graph=capture)
            self.assertEqual(emit.call_count, 1)
            outputs.append(code)
            start = code.rindex(f'static int body_{backend.name(entry)}(LmContext *e) {{')
            body = code[start:code.index('\n}', start) + 2]
            producer = resolve(root, r'P\produce\run', program)
            self.assertEqual(body.count(f'invoke_complete_{backend.name(producer)}('), 1)
            self.assertNotIn('lm_name', body)
            self.assertNotIn('lookup', body)
            self.assertIsNot(first, second)
            self.assertIn(id(first), backend.addressed_code_locals)
            self.assertIn(id(second), backend.addressed_code_locals)
            if capture:
                result = backend.graph_result
                method_id = result.statement_nodes[('p.lm2', 11, 5)]
                nodes = sorted((n for n in result.nodes if n.parent == method_id), key=lambda n: n.idx)
                self.assertEqual([(n.idx, n.value, n.head) for n in nodes[:6]],
                                 [(0, '@A', ''), (1, '\\', ''), (2, None, 'Host'),
                                  (3, '@B', ''), (4, '\\', ''), (5, None, 'Host')])
                for field, head in ((first, nodes[2]), (second, nodes[5])):
                    token = binding_token(field)
                    node = result.nodes[result.field_nodes[(token.source, token.line, token.column)] - 1]
                    self.assertEqual((node.parent, node.idx, node.head, node.type),
                                     (head.id, 0, field.name, 'Structure'))
                    children = sorted((n for n in result.nodes if n.parent == node.id), key=lambda n: n.idx)
                    self.assertEqual((children[0].idx, children[0].value), (0, ':='))
        self.assertEqual(outputs[0], outputs[1])

    def test_nested_false_branch_is_not_silently_promoted_to_direct(self):
        source = P.replace('        @A\\Host: first := produce\\run()\n',
                           '        if: 0\n            @A\\Host: first := produce\\run()\n')
        source = source.replace('        if: @first != @first\n            return: 7\n', '')
        program, _, entry = bind(source)
        with self.assertRaisesRegex(BootstrapError, 'physical TYPE-head field place is not bound'):
            Backend(program, program.abi).compile(entry, [], capture_graph=True)

    def test_direct_local_keeps_false_branch_inside_its_producer(self):
        source = P.replace('            calls += 1\n',
                           '            if: 0\n                calls += 1\n')
        program, root, entry = bind(source)
        backend = Backend(program, program.abi)
        code = backend.compile(entry, [], capture_graph=True)
        producer = resolve(root, r'P\produce\run', program)
        start = code.rindex(f'static Lmx * body_{backend.name(producer)}(LmContext *e) {{')
        body = code[start:code.index('\n}', start) + 2]
        self.assertLess(body.index('if (0) {'), body.index(backend.field_name(root.fields['calls'])))
        self.assertNotIn('lm_name', body)

    def test_existing_data_field_write_is_not_promoted_to_new_local(self):
        source = P.replace('        @A\\Host: first := produce\\run()\n',
                           '        @A\\Host: arg := produce\\run()\n')
        source = source.replace('        if: @first != @first\n            return: 7\n', '')
        program, _, entry = bind(source)
        with self.assertRaisesRegex(BootstrapError, 'composite TYPE head'):
            Backend(program, program.abi).compile(entry, [], capture_graph=True)


if __name__ == '__main__':
    unittest.main()
