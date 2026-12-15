"""Source-only checks: computed const initializers retain their source graph."""
import re
import unittest
from unittest.mock import patch

from test_m1_const_head_probe import program_for
from compiler import Backend
from graph import GraphEmitter
from model import binding_token
from syntax import BootstrapError


def field_for(program, name):
    return next(field for field in program.fields_by_occurrence.values() if field.name == name)


def body_text(code, backend, entry):
    start = code.rindex(f'static int body_{backend.name(entry)}(LmContext *e) {{')
    return code[start:code.index('\n}', start) + 2]


class ComputedConst(unittest.TestCase):
    def test_cast_initializer_keeps_original_graph_and_value_use(self):
        source = ('P:\n    @char: characters := "abc"\n    return: int\n    run:\n'
                  '        const: @char: text := (cast: (@char) characters)\n'
                  '        return: (cast: (int) text[0])\n')
        output = []
        for capture in (False, True):
            program, entry = program_for(source)
            field = field_for(program, 'text')
            original = field.init
            self.assertEqual((original.kind, original.args[0].kind), ('group', 'cast'))
            backend = Backend(program, program.abi)
            real_emit = GraphEmitter.emit
            with patch.object(GraphEmitter, 'emit', autospec=True, side_effect=real_emit) as emit:
                output.append(backend.compile(entry, [], capture_graph=capture))
            self.assertEqual(emit.call_count, 1)
            self.assertIs(field.init, original)
            self.assertIsNone(field.physical_place)
            with self.assertRaisesRegex(BootstrapError, 'nonterminal graph field access'):
                backend.graph_place(field)
            self.assertIn('local_l_text', body_text(output[-1], backend, entry))
            if capture:
                token = binding_token(field)
                nodes = backend.graph_result.nodes
                node = nodes[backend.graph_result.field_nodes[(token.source, token.line, token.column)] - 1]
                self.assertEqual((node.head, node.type), ('text', 'Structure'))
                children = sorted((n for n in nodes if n.parent == node.id), key=lambda n: n.idx)
                self.assertEqual([(n.idx, n.type, n.value) for n in children],
                                 [(0, 'op', ':='), (1, 'Group', None)])
                self.assertEqual(children[0].start, (field.occurrence.tokens[1].line,
                                                     field.occurrence.tokens[1].column))
                self.assertEqual(children[1].start, (original.token.line, original.token.column))
        self.assertEqual(output[0], output[1])

    def test_effectful_initializer_stays_inside_selected_branch_once(self):
        for condition in (0, 1):
            for dereference in (False, True):
                with self.subTest(condition=condition, dereference=dereference):
                    value = '\\@value' if dereference else 'value'
                    source = ('P:\n    int: calls := 0\n    return: int\n'
                              '    touch:\n        calls += 1\n        return: 9\n'
                              f'    run:\n        if: {condition}\n'
                              '            const: int: value := touch()\n'
                              f'            return: {value}\n        return: calls\n')
                    output = []
                    for capture in (False, True):
                        program, entry = program_for(source)
                        backend = Backend(program, program.abi)
                        output.append(backend.compile(entry, [], capture_graph=capture))
                        body = body_text(output[-1], backend, entry)
                        call = f'invoke_{backend.name(program.roots[0].children["touch"])}('
                        self.assertEqual(body.count(call), 1)
                        self.assertRegex(body, rf'(?s)if \({condition}\) \{{.*{re.escape(call)}.*local_l_value.*return v_')
                        self.assertNotIn('LM_CONST_GRAPH_PLACE_', body)
                        field = field_for(program, 'value')
                        self.assertIsNone(field.physical_place)
                    self.assertEqual(output[0], output[1])

    def test_reached_write_to_const_remains_a_refusal(self):
        source = ('P:\n    return: int\n    run:\n'
                  '        const: int: value := 1 + 2\n'
                  '        value := 4\n        return: value\n')
        with self.assertRaisesRegex(BootstrapError, 'const place is not written'):
            program, entry = program_for(source)
            Backend(program, program.abi).compile(entry, [], capture_graph=True)


if __name__ == '__main__':
    unittest.main()
