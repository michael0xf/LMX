#!/usr/bin/env python3
# make_f5.py (mac-haiku, 27 December 2026): the programs for file 5, docs/spec/tools/array_storage_reference.py, in L2.
# Host tests: docs/spec/validation/array_storage_reference_test.py (48 methods). Contract: docs/spec/ARRAY_STORAGE.ru.md
# (sections 1-7; the compatibility table of 2.2 at lines 327-340). Many cases are already proved by the acceptance table
# (tools/lmx_dev/acceptance_cases.tsv, 163 array rows): they are cited by row name, not written again. Expected values come from the
# contract or from the acceptance row, never from a kernel's answer. Program f5_06 writes one element past a row on the compiled road
# if it were accepted, so it runs on the interpreter road only (SKIP.txt).
# Writes programs/, twins/, EXPECTED.tsv, MANIFEST.tsv (all 48 tests with their disposition) and SKIP.txt. Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/models-to-lmx/f5-array-storage/make_f5.py
import pathlib
from t469_cases import T469_CASES
from design_cases import DESIGN_CASES
from opus_cases import OPUS_CASES
from cover_cases import COVER_CASES, COVER_INTERP

M = pathlib.Path('dev/k3-work/mac-haiku/models-to-lmx/f5-array-storage')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)


def prog(name, body):
    """A program of the array file: one entry structure with a run method, no other structures."""
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            f'{body}'
            f'end: {name}\n')


PROBE = """Probe:
    calls :int 0
    return: int
    get:
        Probe\\calls := Probe\\calls + 1
        return: 1
    return: int
    run:
        v :[]int [Probe\\get() Probe\\get()]
        return: Probe\\calls * 10 + v[0] + v[1]
end: Probe
"""

# (name, host test, contract source, expected, program text)
CASES = [
    ('f5_01', 'test_array_declaration_without_initializer_has_an_instance_value (and fixed slots)',
     'ARRAY_STORAGE.ru.md:32 and 2 (a fixed declaration has slots; no zero fill is invented, so only a written value is read): write 5, read 5',
     '5',
     prog('F5_01', '        v :[3]int\n        v[0] := 5\n        return: v[0]\n')),
    ('f5_02', 'test_named_array_assignment_keeps_existing_instance_and_type',
     'ARRAY_STORAGE.ru.md 2.2 (the assignment copies the elements into the existing place): a := b gives a[0] = 7, a[2] = 9; 79',
     '79',
     prog('F5_02', '        a :[3]int [1 2 3]\n        b :[3]int [7 8 9]\n        a := b\n        return: a[0] * 10 + a[2]\n')),
    ('f5_03', 'test_generic_type_identity_does_not_include_initializer_length; test_fixed_shape_and_unspecified_shape_have_different_types',
     'ARRAY_STORAGE.ru.md:338: []int with length 3 into [3]int is not an error (the length matches; a warning); a[1] is 5',
     '5',
     prog('F5_03', '        c :[]int [4 5 6]\n        a :[3]int [0 0 0]\n        a := c\n        return: a[1]\n')),
    ('f5_04', 'test_written_shape_contradiction_before_value_effects',
     'ARRAY_STORAGE.ru.md:340: [3][2]int into [2][3]int is a refusal: the order and the axis limits differ',
     'refusal',
     prog('F5_04', '        p :[3][2]int [[1 2] [3 4] [5 6]]\n        q :[2][3]int [[1 2 3] [4 5 6]]\n        q := p\n        return: q[0][0]\n')),
    ('f5_05', 'test_both_unequal_row_forms_diagnose_before_leaf_effects; test_partial_subarrays_reject_incompatible_local_counts',
     'ARRAY_STORAGE.ru.md:106 and 4.3 (the rows of an initializer must agree; a short row is diagnosed before any leaf effect): refusal',
     'refusal',
     prog('F5_05', '        m :[2][3]int [[1 2 3] [4 5]]\n        return: m[0][0]\n')),
    ('f5_06', 'test_exact_author_unequal_three_three_four_typed_form_is_diagnostic',
     'ARRAY_STORAGE.ru.md 4.3: a typed 3 3 4 form of [3][3]int is a diagnostic: refusal (interpreter road only, SKIP.txt)',
     'refusal',
     prog('F5_06', '        m :[3][3]int [[1 2 3] [4 5 6] [7 8 9 10]]\n        return: m[0][0]\n')),
    ('f5_07', 'test_explicit_groups_cannot_exceed_multidimensional_rank',
     'ARRAY_STORAGE.en.md:679: at rank one the anonymous Structures of an initializer open into one stream in source order (the older Python test expected a refusal): v[0] is 1',
     '1',
     prog('F5_07', '        v :[]int [[1 2] [3 4]]\n        return: v[0]\n')),
    ('f5_07a', 'test_explicit_groups_cannot_exceed_multidimensional_rank (length)',
     'ARRAY_STORAGE.en.md:679: the stream is 1 2 3 4, so length(v) is 4',
     '4',
     prog('F5_07A', '        v :[]int [[1 2] [3 4]]\n        return: length(v)\n')),
    ('f5_07b', 'test_explicit_groups_cannot_exceed_multidimensional_rank (element)',
     'ARRAY_STORAGE.en.md:679: the stream is 1 2 3 4, so v[2] is 3',
     '3',
     prog('F5_07B', '        v :[]int [[1 2] [3 4]]\n        return: v[2]\n')),
    ('f5_08', 'test_bad_flat_and_partial_coordinate_access',
     'ARRAY_STORAGE.ru.md section 3, first row of the table: arr[k] is one linear index from 0 to length-1, also when rank>1; m[1] is the element 2',
     '2',
     prog('F5_08', '        m :[2][3]int [[1 2 3] [4 5 6]]\n        return: m[1]\n')),
    ('f5_09', 'test_one_unknown_extent_is_derived_from_type_and_length',
     'ARRAY_STORAGE.ru.md 1 and 4.3: [][3]int with two rows has the unknown extent 2 from the length; m[1][2] is 6',
     '6',
     prog('F5_09', '        m :[][3]int [[1 2 3] [4 5 6]]\n        return: m[1][2]\n')),
    ('f5_10', 'test_leaf_obtaining_is_once_in_source_context_and_order',
     'the host test: each leaf of a written list is obtained once, in order: two calls of get() (each 1) give calls 2; 2 * 10 + 1 + 1 = 22',
     '22',
     PROBE),
]
CASES.extend(T469_CASES)
CASES.extend(DESIGN_CASES)
# f5_t104 and f5_t508 are written again in opus_cases.py (27 Dec: take in its own group; the rows field_slot_replaced and interpreter_field_slot)
CASES = [c for c in CASES if c[0] not in ('f5_t104', 'f5_t508')]
CASES.extend(OPUS_CASES)
CASES.extend(COVER_CASES)
from second_look_cases import SECOND_LOOK_CASES
CASES.extend(SECOND_LOOK_CASES)

INTERPRETER_ONLY = {'f5_06', 'f5_t221a', 'f5_t221b', 'f5_t221c', 'f5_t435'} | COVER_INTERP

# every host test with its disposition: ('program' | 'acceptance' | 'host-only', text)
DISPOSITION = [
    ('test_array_declaration_without_initializer_has_an_instance_value', 'program f5_01'),
    ('test_fixed_declaration_allocates_slots_without_invented_zero_fill', 'program f5_01 (written value only) + host-only slot allocation'),
    ('test_fixed_zero_extent_still_has_a_descriptor_and_no_capacity', 'acceptance array_computed (extent 0); sys_array_fixed (no capacity, refused)'),
    ('test_dynamic_reserve_uses_supplied_policy_and_keeps_unknown_axes', 'acceptance sys_array_grow (sys.reserve, sys.capacity)'),
    ('test_pointer_only_declaration_materializes_type_without_target_instance', 'acceptance array_pointer (a pointer place is rebound; no target)'),
    ('test_named_array_assignment_keeps_existing_instance_and_type', 'program f5_02'),
    ('test_pointer_nonpointer_rhs_writes_array_but_pointer_rhs_rebinds', 'acceptance array_pointer'),
    ('test_pointer_rhs_is_obtained_once_without_evaluating_a_target', 'host-only: the obtain count of a pointer right side (model object)'),
    ('test_numeric_rhs_uses_address_admission_without_target_write_fallback', 'host-only: the admission of a numeric address (model object)'),
    ('test_void_pointer_accepts_numeric_addresses_and_zero_by_same_admission', 'host-only: void pointer admission (model object)'),
    ('test_repeated_pointer_depth_preserves_rhs_type_dispatch', 'host-only: repeated pointer depth dispatch (model object)'),
    ('test_lmx_link_address_has_same_target_value_but_a_distinct_type', 'host-only: link type identity (model object); acceptance array_links_copy for the link copy'),
    ('test_address_of_ordinary_pointer_addresses_its_place', 'acceptance array_pointer (@ of a place)'),
    ('test_pointer_obtained_from_link_writes_existing_array_slots', 'host-only: a pointer from a link (model slots)'),
    ('test_flat_and_rank_three_coordinates_share_one_place', 'acceptance array_three_axes (flat row-major index, :2038)'),
    ('test_existing_final_element_policy_does_not_gain_axis_checks', 'host-only: the final-element policy of the model'),
    ('test_bad_flat_and_partial_coordinate_access', 'program f5_08'),
    ('test_flat_selection_retains_original_rank_and_type', 'host-only: a slice selection (the slice forms are not written on 226, file 3)'),
    ('test_zero_extent_keeps_rank_without_a_probe_element', 'acceptance array_computed (extent 0)'),
    ('test_semicolon_and_grouped_rows_use_one_constructor', 'acceptance array_literal (a written literal); the semicolon form itself is host-only'),
    ('test_author_final_forms_have_equal_shape_and_values', 'acceptance array_flat_six (a written [2][3] takes a flat six)'),
    ('test_both_unequal_row_forms_diagnose_before_leaf_effects', 'program f5_05'),
    ('test_leaf_obtaining_is_once_in_source_context_and_order', 'program f5_10'),
    ('test_nested_call_and_literal_semicolons_are_opaque_to_consumer', 'acceptance array_literal_call_and (refused on 226: a call among the elements of an Array input)'),
    ('test_rank_three_initializer_and_axis_depth_share_flat_store', 'acceptance array_three_axes'),
    ('test_inline_singleton_and_typed_reference_leaf_do_not_flatten', 'host-only: inline singleton shapes (model objects)'),
    ('test_ordinary_data_fields_have_independent_sizes_for_both_source_forms', 'host-only: ordinary data fields of a Structure (model objects)'),
    ('test_exact_author_unequal_three_three_four_typed_form_is_diagnostic', 'program f5_06 (interpreter only)'),
    ('test_generic_type_identity_does_not_include_initializer_length', 'program f5_03'),
    ('test_rows_do_not_persist_unknown_dimensions', 'host-only: unknown dimensions of the model'),
    ('test_one_unknown_extent_is_derived_from_type_and_length', 'program f5_09'),
    ('test_fixed_shape_and_unspecified_shape_have_different_types', 'program f5_03 (the warning case) + host-only type identities'),
    ('test_reserve_entry_is_independent_of_canonical_type', 'acceptance sys_array_grow'),
    ('test_dynamic_resize_is_separate_from_element_assignment', 'acceptance arrays_growth_int_m07 (sys.resize of a dynamic []int)'),
    ('test_zero_constraints_do_not_invent_unknown_extent', 'host-only: zero constraints of the model'),
    ('test_written_shape_contradiction_before_value_effects', 'program f5_04'),
    ('test_same_anonymous_structures_at_rank_one_and_two', 'host-only: anonymous Structures (model objects); acceptance array_of_structures for the instances'),
    ('test_explicit_structure_width_is_checked_before_total_count', 'host-only: Structure width (model); acceptance array_listed_structures for the listed items'),
    ('test_flat_multiline_data_has_no_structure_boundaries', 'host-only: multiline data (model)'),
    ('test_rank_three_complete_and_partial_structure_nesting', 'host-only: nested Structures of rank three (model)'),
    ('test_partial_subarrays_reject_incompatible_local_counts', 'program f5_05 (the same refusal)'),
    ('test_explicit_groups_cannot_exceed_multidimensional_rank', 'superseded by ARRAY_STORAGE.en.md:679-683: programs f5_t469a (length 4) and f5_t469b (v[1][0] is 3); the refusal beside them is f5_t469c; f5_07, f5_07a and f5_07b are the rank-one clause'),
    ('test_explicit_link_value_copy_shares_existing_descriptor_and_parent', 'acceptance array_links_copy'),
    ('test_lmx_widens_to_raw_pointer_storage_without_replacing_slots', 'host-only: raw pointer storage (model slots)'),
    ('test_raw_pointer_array_does_not_assert_arena_provenance', 'host-only: arena provenance (model)'),
    ('test_slot_replacement_preserves_name_and_new_record_parent', 'host-only: slot replacement (model)'),
    ('test_copy_moves_stored_addresses_not_slot_addresses_or_records', 'acceptance array_links_copy'),
    ('test_dense_int_and_lmx_array_store_declared_elements_directly', 'acceptance array_fill and array_block_copy'),
]


# WALK-NOTES 74 (opus, 27 Dec): one result description per group; the shared rule is in one_return.py
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from one_return import one_return


def main():
    expected = ['program\texpected']
    manifest = ['program\thost_test\tcontract\texpected\troad']
    for name, test, source, value, text in CASES:
        header = f'# {name}; array_storage_reference_test.py: {test}\n# contract: {source}\n'
        body = header + one_return(text)
        (P / f'{name}.lm2').write_text(body, encoding='utf-8', newline='\n')
        twin = '\n'.join(line for line in body.split('\n') if not line.startswith('end: '))
        (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
        expected.append(f'{name}\t{value}')
        road = 'interpreter only' if name in INTERPRETER_ONLY else 'both roads'
        manifest.append('\t'.join([name, test, source, value, road]))
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    manifest.append('')
    manifest.append('# all 48 host tests and their disposition')
    assert len(DISPOSITION) == 48, len(DISPOSITION)
    for test, disposition in DISPOSITION:
        manifest.append('\t'.join(['-', test, disposition, '', 'disposition']))
    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    (M / 'SKIP.txt').write_text(','.join(sorted(INTERPRETER_ONLY)) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(CASES), '| interpreter only:', len(INTERPRETER_ONLY), '| host tests listed:', len(DISPOSITION))


if __name__ == '__main__':
    main()
