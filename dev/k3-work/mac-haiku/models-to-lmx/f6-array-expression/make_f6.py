#!/usr/bin/env python3
# make_f6.py (mac-haiku, 27 December 2026): the programs for file 6, docs/spec/tools/array_expression_reference.py, in L2.
# Host tests: docs/spec/tools/test_array_expression_reference.py (45 methods). Contract: docs/spec/ARRAY_EXPRESSIONS.ru.md
# (section 2: componentwise `A * B` gives [5 12; 21 32] for A = [1 2; 3 4], B = [5 6; 7 8]; section 4.1: the automatic matrix
# product `[*]` gives [19 22; 43 50]; section 4: trace 5), and docs/spec/FUSION.ru.md (fuse, not written on 226).
# Depth programs wait for fable_pc (PENDING, recorded). Writes programs/, twins/, EXPECTED.tsv, MANIFEST.tsv (all 45 tests
# with their disposition). Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/models-to-lmx/f6-array-expression/make_f6.py
import pathlib
from design_cases import DESIGN_CASES
from cover_cases import COVER_CASES

M = pathlib.Path('dev/k3-work/mac-haiku/models-to-lmx/f6-array-expression')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

HEAD = ("        a :[2][2]int [[1 2] [3 4]]\n"
        "        b :[2][2]int [[5 6] [7 8]]\n")


def prog(name, operation, result):
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            + HEAD
            + f'        c :[2][2]int ({operation})\n'
            + f'        return: {result}\n'
            f'end: {name}\n')


# (name, host test or contract, contract source, expected, program text)
CASES = [
    ('f6_01', 'test_plain_multiply_is_componentwise',
     'ARRAY_EXPRESSIONS.ru.md:46: A * B is componentwise: [5 12; 21 32]; c[0][1] is 12', '12',
     prog('F6_01', 'a * b', 'c[0][1]')),
    ('f6_02', 'test_matrix_multiply_is_explicit',
     'ARRAY_EXPRESSIONS.ru.md:48 and 4.1: the automatic matrix product `[*]` gives [19 22; 43 50]; c[0][0] is 19', '19',
     prog('F6_02', 'a [*] b', 'c[0][0]')),
    ('f6_03', 'test_depth_zero_is_maximum_and_positive_two_matches (depth 0)',
     'ARRAY_EXPRESSIONS.ru.md section 3: depth 0 selects all axes (the componentwise result); pending by fable_pc for the depth form', 'record',
     prog('F6_03', 'a .(0)* b', 'c[0][1]')),
    ('f6_04', 'test_depth_one_rows_reach_base_dot (depth 1)',
     'ARRAY_EXPRESSIONS.ru.md section 3 (lines 98-104): depth 1 gives rows to the base operation; pending by fable_pc', 'record',
     prog('F6_04', 'a .(1)* b', 'c[0][1]')),
    ('f6_05', 'test_depth_exceeding_rank_is_diagnostic_not_clipped',
     'ARRAY_EXPRESSIONS.ru.md section 3 and OPERATOR_DEPTH: a depth above the rank is a diagnostic, not a clip; pending by fable_pc', 'record',
     prog('F6_05', 'a .(3)* b', 'c[0][1]')),
]

INTERPRETER_ONLY = set()

DISPOSITION = [
    ('test_plain_multiply_is_componentwise', 'program f6_01 (componentwise `A * B`)'),
    ('test_matrix_multiply_is_explicit', 'program f6_02 (`[*]`)'),
    ('test_depth_zero_is_maximum_and_positive_two_matches', 'PENDING by fable_pc: program f6_03 (depth 0)'),
    ('test_depth_one_rows_reach_base_dot', 'PENDING by fable_pc: program f6_04 (depth 1)'),
    ('test_absent_product_and_explicit_zero_are_distinct', 'PENDING by fable_pc: absent depth against an explicit zero (depth form)'),
    ('test_selected_array_cells_do_not_restart_automatic_map', 'host-only: the cells of a selected Array (model objects)'),
    ('test_depth_exceeding_rank_is_diagnostic_not_clipped', 'PENDING by fable_pc: program f6_05 (depth above the rank)'),
    ('test_cube_depth_counts_outer_axes', 'PENDING by fable_pc: depth on a cube (depth form)'),
    ('test_original_scalar_needs_no_synthetic_axes', 'host-only: scalar operands without synthetic axes (model objects)'),
    ('test_depth_expression_once_with_original_context', 'PENDING by fable_pc: the depth expression obtained once (depth form)'),
    ('test_invalid_depths_are_not_numeric_coercions', 'PENDING by fable_pc: invalid depths (depth form)'),
    ('test_frame_match_and_explicit_held_value', 'host-only: frame match and the held value `$x` (model objects)'),
    ('test_empty_frame_does_not_probe_a_cell', 'host-only: an empty frame (model objects)'),
    ('test_reference_array_is_not_excluded', 'host-only: reference arrays in the model'),
    ('test_unsupported_actual_reference_operation_is_local_failure', 'host-only: a local failure of an unsupported reference operation (model)'),
    ('test_outer_and_axis_free_addition_differ_from_plain_map', 'host-only: outer and axis-free addition on whole Arrays (not written on 226)'),
    ('test_min_plus_and_max_plus_require_distinct_reducers', 'host-only: reducers of the min-plus and max-plus products (not written)'),
    ('test_no_reduction_ignores_default_identity_and_finish', 'host-only: reductions (not written on 226)'),
    ('test_boolean_and_gf2_are_different', 'host-only: boolean and GF(2) products (not written)'),
    ('test_shared_axes_and_output_permutation', 'host-only: indexed binary `i:j` with shared axes (not written)'),
    ('test_composite_axis_right_index_changes_fastest', 'host-only: composite axes (not written)'),
    ('test_axis_duplicates_scalar_axis_and_bad_permutation_rejected', 'host-only: axis checks of the indexed form (not written)'),
    ('test_sum_product_and_trace_are_distinct', 'host-only: sum, product and trace as indexed reductions (not written; contract section 4 gives trace 5)'),
    ('test_reduction_axes_sorted_preserve_fold_order', 'host-only: reduction axes and fold order (not written)'),
    ('test_first_min_retains_first_typed_record', 'host-only: first-min reduction (not written)'),
    ('test_seed_is_not_identity_and_empty_runs_finish', 'host-only: seeds of reductions (not written)'),
    ('test_mutable_seed_is_independent_for_each_result', 'host-only: mutable seeds (not written)'),
    ('test_empty_contraction_typed_zero_and_empty_free_axis', 'host-only: empty contractions (not written)'),
    ('test_default_batch_product_has_exact_batch_axes', 'host-only: batch products (not written)'),
    ('test_assignment_exact_vs_broadcast', 'cross-reference: file 3 f3_15b/f3_15c (`.:` broadcast and fill, refused on 226 and 227); acceptance array_fill (a single value fills)'),
    ('test_depth_slice_broadcast_keeps_the_prepared_full_map', 'host-only: depth with slices (file 3: slices not written)'),
    ('test_broadcast_one_to_zero_but_not_zero_to_positive', 'cross-reference: file 3 f3_15b (a length-1 right side repeats)'),
    ('test_assignment_and_depth_frames_snapshot_before_any_write', 'acceptance group_arrays (every source is held first, then each place takes its elements)'),
    ('test_whole_array_assignment_copies_elements_without_rebinding', 'owed (interpreter, mac-numbers): f6_c234a (the alias of a rank-two array: the translator gives 15; the interpreter answers in kernel words, its debt with the arrays and strides of 229); programs f6_c234b (length 4), f6_c234d (capacity refused on the fixed destination), f6_c234e (the source stays its own instance); to examine again after the five queries of 229: sys.storage of host 239 and 243 (no working program writes it; f6_c234c dropped) and sys.descriptor of host 239-244 (its result type is not stated); the parent equality of host 235-236 (no LMX equality form for references is stated)'),
    ('test_fixed_has_no_capacity_but_equal_length_dynamic_remains_dynamic', 'program: f6_c248a (refusal of the capacity query on a fixed Array, host 253), f6_c248b (the capacity query answered on the dynamic instance and capacity >= length, host 255-256); host-only: line 254 (a constructor capacity argument), line 257 (capacity_entry, a host attribute); the exact value 2 of line 256 is not stated by the contract (ARRAY_STORAGE.en.md:228, :807-808), so no program asserts it; f6_t248 (expectation 2) is removed (opus, 27 Dec)'),
    ('test_admission_failure_does_not_write_prefix', 'cross-reference: file 5 f5_04 (a written shape contradiction is refused before any store)'),
    ('test_duplicate_write_map_is_rejected', 'host-only: duplicate write maps (model objects)'),
    ('test_readonly_transpose_cannot_amplify_write_rights', 'host-only: transposed views and write rights (model objects; transposition is not written)'),
    ('test_fuse_fresh_map_has_one_result', 'host-only: fuse (FUSION.ru.md section 6, the minimum; not written on 226)'),
    ('test_fuse_requires_failure_order_certificate', 'host-only: fuse certificates (not written)'),
    ('test_fuse_rejects_contraction_and_remaining_array_cells', 'host-only: fuse refusals (not written)'),
    ('test_fuse_lazy_branch_does_not_obtain_unused_depth', 'host-only: fuse with depth (not written; the depth form is pending)'),
    ('test_fuse_intermediate_numeric_boundary_is_preserved', 'host-only: fuse numeric boundaries (not written)'),
    ('test_failed_fuse_rhs_leaves_outside_destination_unchanged', 'host-only: fuse failures (not written)'),
    ('test_no_dotted_callable_alias', 'host-only: no dotted callable alias in the model'),
]


CASES.extend(DESIGN_CASES)
CASES.extend(COVER_CASES)


# WALK-NOTES 74 (opus, 27 Dec): one result description per group; the shared rule is in one_return.py
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from one_return import one_return

def main():
    expected = ['program\texpected']
    manifest = ['program\thost_test\tcontract\texpected\troad']
    for name, test, source, value, text in CASES:
        header = f'# {name}; array_expression tests: {test}\n# contract: {source}\n'
        body = header + one_return(text)
        (P / f'{name}.lm2').write_text(body, encoding='utf-8', newline='\n')
        twin = '\n'.join(line for line in body.split('\n') if not line.startswith('end: '))
        (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
        expected.append(f'{name}\t{value}')
        manifest.append('\t'.join([name, test, source, value, 'both roads']))
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    manifest.append('')
    manifest.append('# all 45 host tests and their disposition')
    assert len(DISPOSITION) == 45, len(DISPOSITION)
    for test, disposition in DISPOSITION:
        manifest.append('\t'.join(['-', test, disposition, '', 'disposition']))
    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(CASES), '| host tests listed:', len(DISPOSITION))


if __name__ == '__main__':
    main()
