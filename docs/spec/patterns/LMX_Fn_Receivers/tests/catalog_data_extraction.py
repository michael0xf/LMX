"""Build-time metadata checks; these do not execute or validate LMX programs."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from catalog_data import owner_data


class OwnerDataExtraction(unittest.TestCase):
    def test_one_head_keeps_argument_order_and_initializer_boundaries(self):
        text = 'Owner:\n    int: a b c := 1\n    @: x := f(a, b), y := "a, b"\n    return: int'
        self.assertEqual(owner_data(text)['declared_inputs'],
                         ['int: a', 'int: b', 'int: c := 1', '@: x := f(a, b)', '@: y := "a, b"'])

    def test_method_code_is_not_owner_data(self):
        text = '''Owner:
    context:
        @: first
        int: count
    required: first count
    return: @
    before:
        throws: Failure
        context: int: local := 0
        if: local = 0
            throw: Failure()
        return: first
    after:
        context:
            @: localRecord
        return: localRecord
'''
        data = owner_data(text)
        self.assertEqual(data['declared_inputs'], ['@: first', 'int: count'])
        self.assertEqual(data['required'], ['first count'])
        self.assertEqual(data['result_declaration'], '@')
        for forbidden in ('before:', 'after:', 'throws:', 'if:', 'throw:', 'local'):
            self.assertNotIn(forbidden, data['source_declaration'])

    def test_method_order_and_header_position_do_not_change_contract(self):
        a = '    first:\n        int: local := 1\n        return: local\n'
        b = '    second:\n        throws: Failure\n        throw: Failure()\n'
        header = '    context: @: value\n    required: value\n    return: @\n'
        expected = owner_data('Owner:\n' + header + a + b)
        self.assertEqual(expected, owner_data('Owner:\n' + b + header + a))
        self.assertEqual(expected, owner_data('Owner:\n' + a + b + header))

    def test_only_data_modifiers_expose_inputs(self):
        data = owner_data('''Owner:
    context:
        @: value
        helper:
            context: int: hidden := 1
            throws: Failure
            return: hidden
        const: int: READY := 1
    const:
        int: LIMIT := 1
    Nested:
        int: notAnInput
    run:
        int: local := 2
''')
        self.assertEqual(data['declared_inputs'], ['@: value'])
        self.assertNotIn('hidden', data['source_declaration'])
        self.assertNotIn('notAnInput', data['source_declaration'])
        self.assertNotIn('local', data['source_declaration'])

    def test_explicit_copy_sources_are_recorded_without_expansion(self):
        data = owner_data('''Owner:
    copy: Header
    copy(OtherHeader)
    context: copy: DynamicHeader
    run:
        copy: LocalBody
        context: copy(OtherLocal)
''')
        self.assertEqual(data['declared_inputs'], [])
        self.assertEqual(data['declaration_copies'],
                         ['copy: Header', 'copy(OtherHeader)', 'context: copy: DynamicHeader'])
        self.assertEqual(data['result_declaration'], 'inherited via declaration_copies')
        self.assertNotIn('Local', data['source_declaration'])

    def test_computed_context_header_is_a_typed_input(self):
        data = owner_data("Owner:\n    lmx: T\n    context: T: x\n    return: T\n    run:\n        context: int: local\n        return: x\n")
        self.assertEqual(data['declared_inputs'], ['lmx: T', 'context: T: x'])
        self.assertEqual(data['computed_type_inputs'], ['context: T: x'])
        self.assertNotIn('local', data['source_declaration'])

    def test_bare_context_is_not_a_declaration(self):
        with self.assertRaisesRegex(ValueError, 'typed declaration'):
            owner_data("Owner:\n    context: x\n")

    def test_typed_context_keeps_its_declared_type(self):
        data = owner_data("Owner:\n    context: int: x\n    run:\n        return\n")
        self.assertEqual(data['declared_inputs'], ['context: int: x'])
        self.assertEqual(data['computed_type_inputs'], [])

    def test_single_declarations_keep_type_roles_and_source_order(self):
        data = owner_data("Owner:\n    Common :lmx\n    previous :Common\n    next :Common\n    depth :int\n    required: next\n    return: Common\n    run:\n        required: previous\n        return: previous\n")
        self.assertEqual(data['declared_inputs'], ['Common :lmx', 'previous :Common', 'next :Common', 'depth :int'])
        self.assertEqual(data['computed_type_inputs'], ['previous :Common', 'next :Common'])
        self.assertEqual(data['required'], ['next'])
        self.assertEqual(data['result_declaration'], 'Common')

    def test_retired_priority_marker_is_not_an_input(self):
        with self.assertRaisesRegex(ValueError, 'retired operatorPriority'):
            owner_data('Owner:\n    operatorPriority: "*"\n')

    def test_no_return_and_no_copy_is_void(self):
        self.assertEqual(owner_data('Owner:\n    run:\n        return\n')
                         ['result_declaration'], 'void')

    def test_real_catalogue_has_no_code_as_input(self):
        rows = json.loads((ROOT / 'catalog.json').read_text())
        expected = {
            r'RxOptionalOperand\optional': ['T :lmx', 'left :@'],
            r'FxStdCut\drop': ['items :@', 'count :int'],
            r'FxTextTrim\trimEnd': ['[]char: text', '[]char: chars := " \\t\\r\\n\\v\\f"',
                                     '@: predicate := 0', '@: same := 0'],
        }
        seen = set()
        for row in rows:
            for variant in row['variants']:
                api = variant['api']
                declared = variant['implementation_contract']['declared_inputs']
                for value in declared:
                    self.assertNotRegex(value, r'^(?:throws|if|throw|return|while):')
                if api in expected:
                    self.assertEqual(declared, expected[api])
                    seen.add(api)
        self.assertEqual(seen, set(expected))


if __name__ == '__main__':
    unittest.main()
