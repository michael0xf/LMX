"""M1: actual method/requirement consumers over written DATA fields.

Known gaps are expected failures. These tests do not execute LMX or CODE.
"""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import Type, analyze, method_parameters
from numeric import NumericABI
from requirements import Requirements


ABI = NumericABI.for_model('lp64')
LAYOUT = Path(__file__).resolve().parent / 'fixtures/header_operators_layout.lm2'


def program(source, *, layout=False):
    inputs = [('case.lm2', source)]
    if layout:
        inputs.insert(0, ('layout.lm2', LAYOUT.read_text(encoding='utf-8')))
    return analyze(inputs, abi=ABI, target_os='linux')


def package(model):
    return next(root for root in model.roots if root.name == 'P')


def scope_with_fields(vertical=False):
    fields = '    int:\n        a\n        b\n' if vertical else '    int: a b\n'
    return 'P:\n' + fields + '    return: int\n    run:\n        return: 0\n'


class VerticalParameters(unittest.TestCase):
    def test_written_fields_keep_owner_and_slot_in_each_form(self):
        for vertical in (False, True):
            with self.subTest(vertical=vertical):
                model = program(scope_with_fields(vertical))
                owner = package(model)
                head = owner.node.children[0]
                occurrences = model.head_fields(head)
                self.assertEqual([item.ordinal for item in occurrences], [0, 1])
                fields = [model.fields_by_occurrence[(id(head), item.ordinal)] for item in occurrences]
                self.assertEqual([item.name for item in fields], ['a', 'b'])
                self.assertTrue(all(item.occurrence is occurrence and occurrence.owner is head
                                    for item, occurrence in zip(fields, occurrences)))
                places = [model.head_occurrence_places[(id(head), item.ordinal)] for item in occurrences]
                self.assertEqual([place.field_slot for place in places], [0, 1])
                self.assertTrue(all(field.physical_place is place for field, place in zip(fields, places)))
                self.assertIs(places[0].owner, places[1].owner)
                self.assertEqual(places[0].container_slot, places[1].container_slot)
                if vertical:
                    self.assertIs(places[0].owner.node, head)
                    self.assertIs(places[0].owner.parent, owner)
                    self.assertIs(owner.lexical_fields['a'], fields[0])
                    self.assertIs(owner.lexical_fields['b'], fields[1])
                else:
                    self.assertIs(places[0].owner, owner)
                    self.assertEqual(places[0].container_slot, head.ordinal)

    def test_inline_parameters_and_unrelated_child_scope(self):
        model = program('P:\n    int: a b\n    Other:\n        int: hidden\n'
                        '    return: int\n    run:\n        return: 0\n')
        owner = package(model)
        self.assertEqual([field.name for field in method_parameters(owner.children['run'])], ['a', 'b'])

    @unittest.expectedFailure
    def test_vertical_parameters_use_the_same_written_order(self):
        owner = package(program(scope_with_fields(vertical=True)))
        self.assertEqual([field.name for field in method_parameters(owner.children['run'])], ['a', 'b'])

    @unittest.expectedFailure
    def test_inline_and_vertical_signature_requirements_agree(self):
        model = program('P:\n    Inline:\n        int: a b\n        return: int\n'
                        '        run:\n            return: 0\n'
                        '    Vertical:\n        int:\n            a\n            b\n'
                        '        return: int\n        run:\n            return: 0\n')
        children = package(model).children
        requirements = Requirements(model)
        self.assertEqual(requirements.index(Type('signature', target=children['Inline'])),
                         requirements.index(Type('signature', target=children['Vertical'])))

    @unittest.expectedFailure
    def test_inline_dynamic_type_is_also_a_parameter(self):
        model = program('P:\n    lmx: T\n    T: a\n    return: int\n    run:\n        return: 0\n', layout=True)
        owner = package(model)
        self.assertEqual([field.name for field in method_parameters(owner.children['run'])], ['T', 'a'])

    @unittest.expectedFailure
    def test_vertical_dynamic_type_is_also_a_parameter(self):
        model = program('P:\n    lmx: T\n    T:\n        a\n    return: int\n    run:\n        return: 0\n', layout=True)
        owner = package(model)
        self.assertEqual([field.name for field in method_parameters(owner.children['run'])], ['T', 'a'])

    @unittest.expectedFailure
    def test_inline_and_vertical_record_requirements_agree(self):
        model = program('P:\n    Inline:\n        int: a b\n'
                        '    Vertical:\n        int:\n            a\n            b\n')
        children = package(model).children
        requirements = Requirements(model)
        self.assertEqual(requirements.index(Type('record', target=children['Inline'])),
                         requirements.index(Type('record', target=children['Vertical'])))


if __name__ == '__main__':
    unittest.main()
