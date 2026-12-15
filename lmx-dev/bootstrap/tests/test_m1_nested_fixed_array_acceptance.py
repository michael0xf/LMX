"""Source-only acceptance for the bounded interim nested [4]char case.

This does not establish any general P0 TYPE-head representation. Native
execution of the true/false paths remains a separate coordinated check.
"""
import unittest
from unittest.mock import patch

from test_m1_nested_fixed_array_trace import probe
from compiler import Backend
from graph import GraphEmitter, _validate_name_plan
from model import binding_token
from syntax import BootstrapError


def source_for(condition):
    return ('P:\n    return: int\n    run:\n'
            f'        if: {condition}\n'
            '            [4]char: encoded\n'
            '            @char: first := @encoded[0]\n'
            "            \\first := 'A'\n"
            "            if: encoded[0] != 'A'\n"
            '                return: 5\n'
            '            return: 1\n'
            '        return: 0\n')


class NestedFixedArrayAcceptance(unittest.TestCase):
    def test_source_graph_and_reached_local_are_separate(self):
        for condition in (0, 1):
            outputs = []
            for capture in (False, True):
                program, entry, field = probe(source_for(condition))
                backend = Backend(program, program.abi)
                with patch.object(GraphEmitter, 'emit', autospec=True,
                                  side_effect=GraphEmitter.emit) as emit:
                    code = backend.compile(entry, [], capture_graph=capture)
                self.assertEqual(emit.call_count, 1)
                outputs.append(code)
                start = code.rindex(f'static int body_{backend.name(entry)}(LmContext *e) {{')
                body = code[start:code.index('\n}', start) + 2]
                self.assertEqual(body.count('lm_array('), 1)
                self.assertLess(body.index(f'if ({condition}) {{'), body.index('lm_array('))
                self.assertNotIn('lm_name', body)
                self.assertNotIn('lookup', body)
                self.assertIsNone(field.physical_place)
                if capture:
                    token = binding_token(field)
                    nodes = backend.graph_result.nodes
                    field_node = nodes[backend.graph_result.field_nodes[
                        (token.source, token.line, token.column)] - 1]
                    self.assertEqual((field_node.head, field_node.type), ('encoded', '[4]scalar:char'))
                    self.assertEqual(field_node.idx, 0)
            self.assertEqual(outputs[0], outputs[1])

    def test_distinct_literal_counts_and_scalar_types_share_the_path(self):
        source = ('P:\n    return: int\n    run:\n        if: 1\n'
                  '            [3]int: numbers\n            [6]char: letters\n'
                  '            @int: first := @numbers[0]\n'
                  '            \\first := 7\n'
                  '            if: numbers[0] != 7\n                return: 8\n'
                  '            return: 1\n        return: 0\n')
        # The helper selects "encoded", so use the common analyzer directly here.
        from model import analyze, resolve
        from flow import validate_entry
        from numeric import NumericABI
        program = analyze([('probe.lm2', source)], abi=NumericABI.for_model('lp64'),
                          target_os='linux', entry=r'P\run')
        entry = resolve(program.roots[0], r'P\run', program)
        validate_entry(program, entry)
        backend = Backend(program, program.abi)
        plans = []
        original = GraphEmitter.render
        def capture(emitter, making, contents):
            plans.append((list(making), list(contents), dict(emitter.arrays)))
            return original(emitter, making, contents)
        with patch.object(GraphEmitter, 'render', capture):
            code = backend.compile(entry, [], capture_graph=True)
        self.assertEqual(len(plans), 1)
        fixed = [op for op in plans[0][1] if op[0] == 'fixed_square_name']
        self.assertEqual(len(fixed), 2)
        self.assertNotEqual(fixed[0][3:], fixed[1][3:])
        nodes = backend.graph_result.nodes
        fields = {f.name: f for f in program.fields_by_occurrence.values()
                  if f.scope is entry and f.name in ('numbers', 'letters')}
        for name, slot, extent, base in (('numbers', 0, 3, 'int'), ('letters', 1, 6, 'char')):
            field = fields[name]
            self.assertEqual((field.type.extent, field.type.target.name), ((extent,), base))
            token = binding_token(field)
            row = nodes[backend.graph_result.field_nodes[(token.source, token.line, token.column)] - 1]
            self.assertEqual((row.idx, row.head, row.type), (0, name, f'[{extent}]scalar:{base}'))
            head = nodes[row.parent - 1]
            self.assertEqual(head.idx, slot)
        start = code.rindex(f'static int body_{backend.name(entry)}(LmContext *e) {{')
        body = code[start:code.index('\n}', start) + 2]
        self.assertEqual(body.count('lm_array('), 2)

    def test_name_plan_refuses_duplicate_fixed_bind(self):
        prefix = [('segment', 0), ('slot', 0), ('structure', 0, 0)]
        fixed = ('fixed_square_name', 1, 2, 3, 4, 5)
        for operations in (prefix + [fixed, fixed], prefix + [('name', 0), fixed],
                           prefix + [fixed, ('name', 0)]):
            with self.subTest(operations=operations), self.assertRaises(BootstrapError):
                _validate_name_plan([], operations, 1)

    def test_while_fixed_head_remains_outside_the_if_slice(self):
        source = ('P:\n    return: int\n    run:\n        while: 0\n'
                  '            [4]char: encoded\n            break\n'
                  '        return: 0\n')
        program, entry, _ = probe(source)
        with self.assertRaisesRegex(BootstrapError, 'fixed TYPE head is outside this graph slice'):
            Backend(program, program.abi).compile(entry, [], capture_graph=True)

    def test_other_head_roles_remain_refused(self):
        for written in ('[n]char: encoded', '[2+2]char: encoded', '[4]@char: encoded'):
            with self.subTest(written=written):
                source = ('P:\n    int: n := 4\n    return: int\n    run:\n'
                          '        if: 1\n            ' + written + '\n'
                          '            return: 1\n        return: 0\n')
                with self.assertRaises(BootstrapError):
                    program, entry, _ = probe(source)
                    Backend(program, program.abi).compile(entry, [], capture_graph=True)

    def test_source_graph_has_its_own_array_and_code_has_its_local(self):
        program, entry, _ = probe(source_for(0))
        backend = Backend(program, program.abi)
        plans = []
        original = GraphEmitter.render
        def capture(emitter, making, contents):
            plans.append((list(making), list(contents), dict(emitter.arrays)))
            return original(emitter, making, contents)
        with patch.object(GraphEmitter, 'render', capture):
            backend.compile(entry, [], capture_graph=False)
        self.assertEqual(len(plans), 1)
        arrays = [op for op in plans[0][1] if op[0] == 'array']
        self.assertEqual(len(arrays), 1)
        source_array = next(key for key, value in plans[0][2].items() if value == arrays[0][2])
        self.assertEqual((source_array[1], source_array[2]), ('char', '4'))


if __name__ == '__main__':
    unittest.main()
