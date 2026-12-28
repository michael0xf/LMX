"""New rank/initializer risks only; no production parser or runtime execution."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from array_expression_reference import Array, RankDiagnostic, ShapeDiagnostic, array_value, apply, python_profile
from array_storage_reference import InitializerGroup as G, ValueOccurrence, scalar_offset, flat_selection, typed_initializer, ordinary_structure, ArenaValue, AddressSlot, GraphStructure, LmxLink, VoidPointerArray, declare_array, declare_array_pointer, UNWRITTEN_ELEMENT, UNINITIALIZED_POINTER, ArrayPointerRecord, PointerValue, pointer_type, ProfileError, NumericAddress, ADDRESS_REJECTED
from ternary_slices_reference import SliceSpec


def rows(values, origin):
    return G(tuple(G(tuple(row), (origin, i)) for i, row in enumerate(values)), origin)


def ints(region, rank=2, obtain=lambda value, context: value, axes=None):
    return typed_initializer(region, rank, "int", obtain, lambda value: type(value) is int, axes=axes)


class StorageContracts(unittest.TestCase):
    def test_array_declaration_without_initializer_has_an_instance_value(self):
        first = declare_array('int', (None,))
        second = declare_array('int', (None,))
        self.assertIs(first.type, second.type)
        self.assertIsNot(first.value, second.value)
        self.assertIs(first.value.type_descriptor, first.type)
        self.assertEqual(first.value.length, 0)
        self.assertFalse(first.value.fixed)
        self.assertEqual(first.value.capacity_value(), 0)

    def test_fixed_declaration_allocates_slots_without_invented_zero_fill(self):
        record = declare_array('int', (2, 3))
        self.assertTrue(record.value.fixed)
        self.assertEqual((record.value.length, record.value.shape), (6, (2, 3)))
        self.assertTrue(all(value is UNWRITTEN_ELEMENT for value in record.value.storage))
        self.assertIsNone(record.value.capacity)
        self.assertIsNone(record.value.capacity_entry)
        with self.assertRaises(ShapeDiagnostic): record.value.capacity_value()
        with self.assertRaises(ShapeDiagnostic): record.value.reserve(12)
        with self.assertRaises(ShapeDiagnostic): record.value.resize(12)

    def test_fixed_zero_extent_still_has_a_descriptor_and_no_capacity(self):
        record = declare_array('int', (2, 0, 3))
        self.assertEqual(record.value.storage, [])
        self.assertTrue(record.value.fixed)
        self.assertEqual(record.value.shape, (2, 0, 3))
        with self.assertRaises(ShapeDiagnostic): record.value.capacity_value()

    def test_dynamic_reserve_uses_supplied_policy_and_keeps_unknown_axes(self):
        observed = []
        def reserve(scale, length):
            observed.append((scale, length))
            return scale * 7  # Host fixture choice, not a language coefficient.
        record = declare_array('int', (None, 2, None, 3), reserve_policy=reserve)
        self.assertEqual(observed, [(6, 0)])
        self.assertEqual(record.value.capacity_value(), 42)
        self.assertEqual(record.type.axes, (None, 2, None, 3))
        self.assertIsNone(record.value.shape)
        self.assertFalse(record.value.fixed)

    def test_pointer_only_declaration_materializes_type_without_target_instance(self):
        pointer = declare_array_pointer('int', (2, 3))
        another = declare_array_pointer('int', (2, 3))
        self.assertIs(pointer.type, another.type)
        self.assertIs(pointer.value, UNINITIALIZED_POINTER)
        instance = declare_array('int', (2, 3))
        self.assertIs(pointer.type.target, instance.type)
        self.assertIsNot(pointer.type, instance.type)

    def test_named_array_assignment_keeps_existing_instance_and_type(self):
        destination = declare_array('int', (2,), values=[1, 2]).value
        source = declare_array('int', (2,), values=[8, 13]).value
        parent = object()
        destination.parent = parent
        record = ArenaValue(destination.type_descriptor, destination)
        graph = GraphStructure.named([('values', record)])
        before = (id(destination), id(destination.storage), destination.type_descriptor,
                  destination.parent, destination.length)
        graph.assign_named('values', source)
        self.assertIs(record.value, destination)
        self.assertEqual(destination.values(), [8, 13])
        self.assertEqual(before, (id(destination), id(destination.storage), destination.type_descriptor,
                                  destination.parent, destination.length))
        source.storage[0] = 21
        self.assertEqual(destination.values(), [8, 13])

    def test_pointer_nonpointer_rhs_writes_array_but_pointer_rhs_rebinds(self):
        first = declare_array('int', (2,), values=[1, 2]).value
        second = declare_array('int', (2,), values=[8, 13]).value
        pointer = declare_array_pointer('int', (2,))
        pointer.assign_obtained(PointerValue(pointer.type, first))
        saved_type, saved_storage = pointer.type, first.storage
        pointer.assign_obtained(second)
        self.assertIs(pointer.value, first)
        self.assertIs(first.storage, saved_storage)
        self.assertEqual(first.values(), [8, 13])
        source_pointer = declare_array_pointer('int', (2,))
        source_pointer.assign_obtained(PointerValue(source_pointer.type, second))
        pointer.assign_obtained(source_pointer)
        self.assertIs(pointer.value, second)
        self.assertIs(pointer.type, saved_type)

    def test_pointer_rhs_is_obtained_once_without_evaluating_a_target(self):
        pointer = declare_array_pointer('int', (2,))
        target = declare_array('int', (2,), values=[1, 2]).value
        calls = []
        def obtain():
            calls.append('RHS')
            return PointerValue(pointer.type, target)
        pointer.assign_from(obtain)
        self.assertEqual(calls, ['RHS'])
        self.assertIs(pointer.value, target)

    def test_numeric_rhs_uses_address_admission_without_target_write_fallback(self):
        original = ArenaValue('int', 7)
        accepted = ArenaValue('int', 11)
        wrong = ArenaValue('char', 'a')
        arena = {16384: accepted, 24576: wrong}
        observed = []
        def resolve(required, candidate):
            observed.append((required, candidate))
            record = arena.get(candidate)
            return (record if record and record.declared_type == required.target
                    else ADDRESS_REJECTED)
        pointer = ArrayPointerRecord(pointer_type('int'), original, resolve)
        pointer.assign_obtained(16384)
        self.assertIs(pointer.value, accepted)
        self.assertEqual(original.value, 7)
        with self.assertRaises(ProfileError): pointer.assign_obtained(24576)
        self.assertIs(pointer.value, accepted)
        self.assertEqual(accepted.value, 11)
        self.assertEqual([candidate for _, candidate in observed], [16384, 24576])
        pointer.assign_obtained(0)
        self.assertIsNone(pointer.value)
        self.assertEqual(accepted.value, 11)
        self.assertIs(pointer.type, pointer_type('int'))

    def test_void_pointer_accepts_numeric_addresses_and_zero_by_same_admission(self):
        pointer = ArrayPointerRecord(pointer_type(None))
        pointer.assign_obtained(16384)
        self.assertEqual(pointer.value, NumericAddress(16384))
        pointer.assign_obtained(-8)
        self.assertEqual(pointer.value, NumericAddress(-8))
        pointer.assign_obtained(0)
        self.assertIsNone(pointer.value)
        pointer.assign_obtained(PointerValue(pointer_type('int'), ArenaValue('int', 5)))
        self.assertEqual(pointer.value.value, 5)

    def test_repeated_pointer_depth_preserves_rhs_type_dispatch(self):
        target = ArenaValue('int', 7)
        inner = ArrayPointerRecord(pointer_type('int'), target)
        outer = ArrayPointerRecord(pointer_type(inner.type), inner)
        address = 16384
        outer.address_resolver = lambda required, candidate: (
            inner if required.target is inner.type and candidate == address
            else ADDRESS_REJECTED)
        outer.assign_obtained(address)
        self.assertEqual(target.value, 7)
        self.assertIs(outer.value, inner)
        with self.assertRaises(ProfileError):
            outer.assign_obtained(PointerValue(inner.type, target))
        self.assertIs(outer.value, inner)
        self.assertEqual(target.value, 7)

    def test_lmx_link_address_has_same_target_value_but_a_distinct_type(self):
        record = ArenaValue('int', 3)
        structure = GraphStructure.named([('x', record)])
        link = LmxLink(structure)
        pointer_value = link.address()
        self.assertIs(pointer_value.target, link.value)
        self.assertNotEqual(pointer_value.type, link.type)
        self.assertIs(link.copy_link_value().target, structure)
        pointer = ArrayPointerRecord(pointer_value.type)
        with self.assertRaises(ProfileError): pointer.assign_obtained(link)
        pointer.assign_obtained(pointer_value)
        self.assertIs(pointer.value, structure)
        with self.assertRaises(TypeError): link.copy_link_value(0)

    def test_address_of_ordinary_pointer_addresses_its_place(self):
        target = ArenaValue('int', 7)
        pointer = ArrayPointerRecord(pointer_type('int'), target)
        address = pointer.address()
        self.assertIs(address.target, pointer)
        self.assertIs(address.type.target, pointer.type)
        self.assertIsNot(address.target, target)

    def test_pointer_obtained_from_link_writes_existing_array_slots(self):
        before, replacement = ArenaValue('int', 3), ArenaValue('int', 5)
        structure = GraphStructure.named([('x', before)])
        link = LmxLink(structure)
        address = link.address()
        pointer = ArrayPointerRecord(address.type, address.target)
        slot = structure.storage[0]
        pointer.assign_obtained(VoidPointerArray.addresses([replacement]))
        self.assertIs(pointer.value, structure)
        self.assertIs(structure.storage[0], slot)
        self.assertIs(slot.address, replacement)
        with self.assertRaises(KeyError):
            structure.named_record('x')
        other = LmxLink(GraphStructure.named([('y', before)]))
        pointer.assign_obtained(other.address())
        self.assertIs(pointer.value, other.target)
        self.assertIs(link.target, structure)
        with self.assertRaises(TypeError): link.copy_link_value(other.as_void_array())

    def test_flat_and_rank_three_coordinates_share_one_place(self):
        source = Array(list(range(1, 9)), (2, 2, 2), "int")
        before = (id(source), id(source.storage), source.shape, source.element_type)
        self.assertEqual(scalar_offset(source, (5,)), scalar_offset(source, (1, 0, 1)))
        source.storage[scalar_offset(source, (5,))] = 42
        self.assertEqual(source.storage[scalar_offset(source, (1, 0, 1))], 42)
        self.assertEqual(before, (id(source), id(source.storage), source.shape, source.element_type))

    def test_existing_final_element_policy_does_not_gain_axis_checks(self):
        source = Array(list(range(6)), (2, 3), "int")
        self.assertEqual(scalar_offset(source, (0, 3)), scalar_offset(source, (1, 0)))
        self.assertEqual(scalar_offset(source, (0, 3)), 3)
        with self.assertRaises(ShapeDiagnostic):
            scalar_offset(source, (2, 0))

    def test_bad_flat_and_partial_coordinate_access(self):
        source = Array(list(range(8)), (2, 2, 2), "int")
        for index in (-1, 8):
            with self.assertRaises(ShapeDiagnostic):
                scalar_offset(source, (index,))
        for indexes in ((), (1, 0), (0, 0, 0, 0)):
            with self.assertRaises(RankDiagnostic):
                scalar_offset(source, indexes)
        # Only models unchecked native offset arithmetic, not a memory read.
        self.assertEqual(scalar_offset(source, (-1,), checked=False), -1)

    def test_flat_selection_retains_original_rank_and_type(self):
        source = Array(list(range(1, 9)), (2, 2, 2), "int")
        result = flat_selection(source, SliceSpec(1, 7, 2))
        self.assertEqual(result.values(), [2, 4, 6])
        self.assertEqual(result.shape, (3,))
        self.assertEqual(source.shape, (2, 2, 2))
        self.assertEqual(source.values(), list(range(1, 9)))
        self.assertEqual(source.element_type, result.element_type)

    def test_zero_extent_keeps_rank_without_a_probe_element(self):
        source = Array([], (2, 0, 3), "int")
        self.assertEqual(source.rank, 3)
        self.assertEqual(flat_selection(source, SliceSpec(step=-1)).shape, (0,))
        self.assertEqual(source.shape, (2, 0, 3))
        with self.assertRaises(ShapeDiagnostic):
            scalar_offset(source, (0,))

    def test_semicolon_and_grouped_rows_use_one_constructor(self):
        data = ((1, 2), (3, 4), (5, 6))
        semi, square = rows(data, "semicolon regions"), rows(data, "nested square regions")
        a, b = ints(semi), ints(square)
        self.assertIsNone(a.shape)
        self.assertEqual(a.type_axes, (None, None))
        self.assertEqual((a.shape, a.values()), (b.shape, b.values()))
        self.assertEqual(semi.origin, "semicolon regions")
        self.assertEqual(square.origin, "nested square regions")

    def test_author_final_forms_have_equal_shape_and_values(self):
        data = ((1, 2, 3), (1, 2, 4), (1, 2, 3))
        first = ints(rows(data, "[a b c; a b d; a b c]"))
        second = ints(rows(data, "[[a b c] [a b d] [a b c]]"))
        self.assertIsNone(first.shape)
        self.assertEqual(first.type_axes, (None, None))
        self.assertEqual((first.shape, first.values()), (second.shape, second.values()))

    def test_both_unequal_row_forms_diagnose_before_leaf_effects(self):
        for origin in ("semicolon regions", "nested square regions"):
            calls = []
            def obtain(value, context):
                calls.append(value)
                return value
            with self.assertRaises(ShapeDiagnostic):
                ints(rows(((1, 2, 3), (1, 2, 3, 4), (1, 2, 3, 4, 5)), origin), obtain=obtain)
            self.assertEqual(calls, [])

    def test_leaf_obtaining_is_once_in_source_context_and_order(self):
        calls, context = [], {"offset": 10}
        graph = rows(((ValueOccurrence(1, context), ValueOccurrence(2, context)),
                      (ValueOccurrence(3, context), ValueOccurrence(4, context))), "source")
        def obtain(node, scope):
            self.assertIs(scope, context)
            calls.append(node)
            return node + scope["offset"]
        result = ints(graph, obtain=obtain)
        self.assertEqual(calls, [1, 2, 3, 4])
        self.assertEqual(result.values(), [11, 12, 13, 14])

    def test_nested_call_and_literal_semicolons_are_opaque_to_consumer(self):
        call = object()
        graph = rows(((ValueOccurrence(call, "f(a;b)"), "literal;with:semicolon"),), "outer")
        calls = []
        def obtain(node, context):
            if node is call:
                calls.append(context)
                return "call result"
            return node
        result = typed_initializer(graph, 2, "@", obtain, lambda value: True, axes=(1, 2))
        self.assertEqual(result.shape, (1, 2))
        self.assertEqual(result.values(), ["call result", "literal;with:semicolon"])
        self.assertEqual(calls, ["f(a;b)"])

    def test_rank_three_initializer_and_axis_depth_share_flat_store(self):
        graph = G((rows(((1, 2), (3, 4)), "layer0"), rows(((5, 6), (7, 8)), "layer1")), "cube")
        source = ints(graph, rank=3, axes=(2, 2, 2))
        self.assertEqual(source.shape, (2, 2, 2))
        self.assertEqual(source.storage, list(range(1, 9)))
        shifted = apply("+", source, 10, depth=3, profile=python_profile("int"))
        self.assertEqual(shifted.shape, source.shape)
        self.assertEqual(shifted.values(), list(range(11, 19)))
        self.assertEqual(source.values(), list(range(1, 9)))

    def test_inline_singleton_and_typed_reference_leaf_do_not_flatten(self):
        child = Array([10, 20], (2,), "int")
        outer = array_value([child])
        typed = typed_initializer(G((child,), "reference initializer"), 1, "@",
                                  lambda node, context: node, lambda value: True)
        self.assertEqual(outer.shape, (1,))
        self.assertEqual(outer.element_type, "host-value")
        self.assertIs(outer.storage[0], child)
        self.assertIs(typed.storage[0], child)
        child.storage[1] = 21
        self.assertEqual(outer.storage[0].storage[1], 21)
        empty = array_value([])
        self.assertEqual((empty.shape, empty.element_type), ((0,), "host-value"))

    def test_ordinary_data_fields_have_independent_sizes_for_both_source_forms(self):
        data = ((1, 2, 3), (1, 2, 4), (1, 2, 3, 4))
        results = []
        for origin in ("Struct: [a b c] [a b d] [a b c d]",
                       "Struct: (a b c) (a b d) (a b c d)"):
            calls = []
            def obtain(value, context):
                calls.append(value)
                return value
            result = ordinary_structure(rows(data, origin), obtain)
            self.assertEqual(result.shape, (3,))
            self.assertEqual([child.shape for child in result.values()], [(3,), (3,), (4,)])
            self.assertEqual(calls, [1, 2, 3, 1, 2, 4, 1, 2, 3, 4])
            results.append([child.values() for child in result.values()])
        self.assertEqual(results[0], results[1])

    def test_exact_author_unequal_three_three_four_typed_form_is_diagnostic(self):
        graph = rows(((1, 2, 3), (1, 2, 4), (1, 2, 3, 4)),
                     "[][]int: [[a b c] [a b d] [a b c d]]")
        calls = []
        def obtain(value, context):
            calls.append(value)
            return value
        with self.assertRaises(ShapeDiagnostic):
            ints(graph, obtain=obtain)
        self.assertEqual(calls, [])


    def test_generic_type_identity_does_not_include_initializer_length(self):
        a = ints(G((1, 2)), rank=1)
        b = ints(G((1, 2, 3)), rank=1)
        self.assertIs(a.type_descriptor, b.type_descriptor)
        self.assertEqual((a.shape, b.shape), ((2,), (3,)))
        self.assertEqual(a.type_axes, (None,))

    def test_rows_do_not_persist_unknown_dimensions(self):
        a = ints(rows(((1, 2, 3), (4, 5, 6)), 'validated rows'))
        self.assertIsNone(a.shape)
        self.assertEqual(a.values(), [1, 2, 3, 4, 5, 6])
        self.assertEqual(scalar_offset(a, (4,)), 4)
        with self.assertRaises(ShapeDiagnostic): scalar_offset(a, (1, 1))
        with self.assertRaises(ShapeDiagnostic): apply('+', a, 1, depth=1, profile=python_profile('int'))

    def test_one_unknown_extent_is_derived_from_type_and_length(self):
        a = ints(G((1, 2, 3, 4, 5, 6)), axes=(None, 3))
        self.assertEqual(a.shape, (2, 3))
        self.assertEqual(a.type_axes, (None, 3))
        b = ints(rows(((1, 2, 3), (4, 5, 6)), 'rows'), axes=(None, 3))
        self.assertIs(a.type_descriptor, b.type_descriptor)

    def test_fixed_shape_and_unspecified_shape_have_different_types(self):
        a = ints(G((1, 2, 3, 4, 5, 6)), axes=(2, 3))
        b = ints(G((1, 2, 3, 4, 5, 6)))
        self.assertIsNot(a.type_descriptor, b.type_descriptor)
        self.assertEqual(a.shape, (2, 3))
        self.assertIsNone(b.shape)

    def test_reserve_entry_is_independent_of_canonical_type(self):
        a = Array([1, 2], (2,), 'int', type_axes=(None,))
        b = Array([1, 2], (2,), 'int', type_axes=(None,), capacity=8)
        self.assertIs(a.type_descriptor, b.type_descriptor)
        self.assertIsNone(a.capacity_entry)
        self.assertEqual(b.capacity_entry, 8)
        self.assertFalse(a.fixed)
        self.assertFalse(b.fixed)
        self.assertEqual(a.capacity_value(), 2)

    def test_dynamic_resize_is_separate_from_element_assignment(self):
        array = declare_array('int', (None, 2), values=[1, 2]).value
        descriptor, storage = array.type_descriptor, array.storage
        array.reserve(6)
        array.resize(4, [3, 4])
        self.assertIs(array.type_descriptor, descriptor)
        self.assertIs(array.storage, storage)
        self.assertEqual((array.length, array.shape, array.capacity_value()), (4, (2, 2), 6))
        with self.assertRaises(ShapeDiagnostic): array.resize(5, [5])
        self.assertEqual(array.values(), [1, 2, 3, 4])

    def test_zero_constraints_do_not_invent_unknown_extent(self):
        a = ints(G(()), axes=(0, None))
        self.assertIsNone(a.shape)
        self.assertEqual(a.type_axes, (0, None))
        b = ints(G(()), axes=(2, 0))
        self.assertEqual(b.shape, (2, 0))
        c = ints(G(()), axes=(None, 3))
        self.assertEqual(c.shape, (0, 3))

    def test_written_shape_contradiction_before_value_effects(self):
        calls = []
        with self.assertRaises(ShapeDiagnostic):
            ints(rows(((1, 2), (3, 4), (5, 6)), 'wrong rows'),
                 obtain=lambda v, c: calls.append(v) or v, axes=(2, 3))
        self.assertEqual(calls, [])

    def test_same_anonymous_structures_at_rank_one_and_two(self):
        graph = rows(((1, 2, 3), (4, 5), (6,), (7, 8)), "semicolon")
        calls = []
        def obtain(value, context):
            calls.append(value)
            return value
        with self.assertRaises(ShapeDiagnostic):
            ints(graph, obtain=obtain)
        self.assertEqual(calls, [])
        result = ints(graph, rank=1, obtain=obtain)
        self.assertEqual(result.values(), list(range(1, 9)))
        self.assertEqual(calls, list(range(1, 9)))
        self.assertEqual(result.type_axes, (None,))

    def test_explicit_structure_width_is_checked_before_total_count(self):
        for graph, width in ((rows(((1, 2, 3),) * 4, "semicolon"), 5),
                             (rows(((1, 2, 3, 4),) * 2, "semicolon"), 2)):
            with self.subTest(width=width), self.assertRaises(ShapeDiagnostic):
                ints(graph, axes=(None, width))

    def test_flat_multiline_data_has_no_structure_boundaries(self):
        graph = G((1, 2, 3) * 4, "ordinary physical line breaks")
        result = ints(graph, axes=(None, 3))
        self.assertEqual(result.shape, (4, 3))
        self.assertEqual(result.values(), [1, 2, 3] * 4)
        with self.assertRaises(ShapeDiagnostic):
            ints(graph, axes=(None, 5))

    def test_rank_three_complete_and_partial_structure_nesting(self):
        axes = (None, 2, 2)
        block = rows(((1, 2), (3, 4)), "nested")
        flat = G((1, 2, 3, 4))
        for graph in (G((block,) * 4), G((flat,) * 4), G((flat, block) * 2)):
            result = ints(graph, rank=3, axes=axes)
            self.assertEqual(result.shape, (4, 2, 2))
            self.assertEqual(result.values(), [1, 2, 3, 4] * 4)

    def test_partial_subarrays_reject_incompatible_local_counts(self):
        for graph in (rows(((1, 2), (3, 4, 5, 6, 7, 8)), "flat child counts"),
                      G((rows(((1, 2), (3, 4)), "nested"), G((5, 6)))),
                      G((1, G((2, 3, 4))))):
            with self.subTest(graph=graph), self.assertRaises(ShapeDiagnostic):
                ints(graph, rank=3, axes=(None, 2, 2))
        two_by_two = rows(((1, 2), (3, 4)), "first")
        four_by_one = rows(((5,), (6,), (7,), (8,)), "second")
        with self.assertRaises(ShapeDiagnostic):
            ints(G((two_by_two, four_by_one)), rank=3)

    def test_explicit_groups_cannot_exceed_multidimensional_rank(self):
        nested = G((G((G((1, 2)),)), G((G((3, 4)),))))
        with self.assertRaises(ShapeDiagnostic):
            ints(nested, axes=(None, 2))


    def test_explicit_link_value_copy_shares_existing_descriptor_and_parent(self):
        parent = object()
        record = ArenaValue('int', 7, parent)
        structure = GraphStructure.named([('x', record)], parent)
        first = LmxLink(structure)
        second = first.copy_link_value()
        self.assertIs(second.target, structure)
        self.assertIs(second.target.storage, first.target.storage)
        self.assertIs(second.target.parent, parent)
        structure.assign_named('x', 9)
        self.assertEqual(second.target.named_record('x').value, 9)
        self.assertEqual(record.declared_type, 'int')

    def test_lmx_widens_to_raw_pointer_storage_without_replacing_slots(self):
        record = ArenaValue('int', 5)
        structure = GraphStructure.named([('x', record)])
        raw = LmxLink(structure).as_void_array()
        self.assertIs(raw.storage, structure.storage)
        self.assertIs(raw[0], record)
        with self.assertRaises(TypeError):
            raw.implicit_lmx()

    def test_raw_pointer_array_does_not_assert_arena_provenance(self):
        arbitrary_pointer = object()
        raw = VoidPointerArray.addresses([arbitrary_pointer])
        self.assertIs(raw[0], arbitrary_pointer)
        with self.assertRaises(TypeError):
            raw.implicit_lmx()
        with self.assertRaises(TypeError):
            LmxLink(GraphStructure(None, raw.storage))
        with self.assertRaises(TypeError):
            LmxLink(arbitrary_pointer)

    def test_slot_replacement_takes_name_and_parent_of_new_record(self):
        old_parent, new_parent = object(), object()
        before = ArenaValue('int', 20, old_parent)
        replacement = ArenaValue('int', 21, new_parent, 'other')
        target = GraphStructure.named([('second', before)], old_parent)
        slot = target.storage[0]
        raw = LmxLink(target).as_void_array()
        raw[0] = replacement
        self.assertIs(target.storage[0], slot)
        with self.assertRaises(KeyError):
            target.named_record('second')
        self.assertIs(target.named_record('other'), replacement)
        self.assertEqual(target.named_record('other').value, 21)
        self.assertEqual(before.name, 'second')
        self.assertIs(replacement.parent, new_parent)
        self.assertIs(before.parent, old_parent)

    def test_copy_moves_stored_addresses_not_slot_addresses_or_records(self):
        parent = object()
        first = ArenaValue('int', 5, parent)
        second = ArenaValue('int', 8, parent)
        source = VoidPointerArray.addresses([first, second])
        copied = source.copy_slots()
        self.assertIsNot(copied.storage, source.storage)
        self.assertIsNot(copied.storage[0], source.storage[0])
        self.assertIs(copied[0], first)
        self.assertIs(copied[1], second)
        self.assertIs(first.parent, parent)
        first.value = 13
        self.assertEqual(copied[0].value, 13)
        copied[0] = second
        self.assertIs(source[0], first)

    def test_dense_int_and_lmx_array_store_declared_elements_directly(self):
        dense = ints(G((3, 5, 8)), rank=1)
        self.assertEqual(dense.storage, [3, 5, 8])
        self.assertTrue(all(type(item) is int for item in dense.storage))
        pointer = LmxLink(GraphStructure.named([('x', ArenaValue('int', 7))]))
        links = typed_initializer(G((pointer, pointer)), 1, 'lmx',
                                  lambda value, context: value,
                                  lambda value: isinstance(value, LmxLink))
        self.assertIs(links.storage[0], pointer)
        self.assertIs(links.storage[1].target, pointer.target)
        self.assertEqual(links.rank, 1)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(StorageContracts)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    report = {
        "revision": "2026-12-02", "status": "PASS" if result.wasSuccessful() else "FAIL",
        "tests": result.testsRun, "failures": len(result.failures), "errors": len(result.errors),
        "scope": "Array declaration and TYPE materialization, fixed/dynamic capacity, element assignment preserving descriptors, flat/nD access, typed initializers, distinct lmx-links and explicit target addresses, stored-address copy; host only",
        "production_p0": "NOT_RUN", "production_translator": "NOT_RUN", "lmx_runtime": "NOT_RUN",
        "bounds": "Existing final scalar element check; no per-axis upper-bound restriction added",
        "metadata": "Canonical declared type is separate from validated access shape; unknown initializer extents are not retained",
        "initializer_parser": "NOT_RUN; initializer Structures are already delimited in this model",
        "allocation_limits": "Prepared host lists model element positions, not arena bytes. Unknown-axis reserve factor is supplied by the fixture, not specified by the language model; unwritten elements are not zero-filled.",
    }
    Path(__file__).with_name("array_storage_reference_report.json").write_text(json.dumps(report, indent=2) + "\n")
    raise SystemExit(not result.wasSuccessful())
