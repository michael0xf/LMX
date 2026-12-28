#!/usr/bin/env python3
# make_f4.py (mac-haiku, 27 December 2026): the programs for file 4, docs/spec/tools/expression_grouping_reference.py, in L2.
# Host tests: docs/spec/validation/expression_grouping_reference_test.py (38 methods). Contract: docs/spec/EXPRESSION_ALGORITHM.md,
# section 4 (priorities; power at 131 and right-associative; the unary threshold 130; `linear`), line 125 (10 * (2 + 3) is 50), and
# OPERATION_FORMS.md:5 (the direct call of an exact name). Expected values come from those texts, never from a kernel's answer.
# Every host test is named in MANIFEST.tsv with its disposition: a program, a cross-reference to another file, the depth rule waiting
# for fable_pc, or host-only with the reason. Writes programs/, twins/, EXPECTED.tsv, MANIFEST.tsv. Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/models-to-lmx/f4-expression-grouping/make_f4.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/models-to-lmx/f4-expression-grouping')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)


def expr(name, source_expr):
    """One value of an expression of standard operators: `return: <expression>`."""
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            f'        return: {source_expr}\n'
            f'end: {name}\n')


PROBE_CALLS = """Probe:
    calls :int 0
    return: int
    get:
        Probe\\calls := Probe\\calls + 1
        return: 1
    return: int
    run:
        x :int (Probe\\get() + Probe\\get())
        return: x * 10 + Probe\\calls
end: Probe
"""

LONE_PLACE = """LonePlace:
    return: int
    run:
        a :int 1
        (a) := 5
        return: a
end: LonePlace
"""

LEFT_GROUP_NO_PLACE = """LeftGroupNoPlace:
    return: int
    run:
        a :int 1
        b :int 2
        (a 1) := (b a)
        return: a
end: LeftGroupNoPlace
"""

# (name, host test, contract source, expected, program text)
CASES = [
    ('f4_01', 'test_priority_and_right_associative_power', 'EXPRESSION_ALGORITHM.md section 4: * binds tighter than +; 1 + 2 * 3 is 7', '7',
     expr('F4_01', '1 + 2 * 3')),
    ('f4_02', 'contract grouping (parentheses change the grouping)', 'EXPRESSION_ALGORITHM.md:125 and section 4: (1 + 2) * 3 is 9', '9',
     expr('F4_02', '(1 + 2) * 3')),
    ('f4_03', 'test_priority_and_right_associative_power (power)', 'EXPRESSION_ALGORITHM.md:199-201: ** at 131, right-associative: 2 ** 3 ** 2 is 2 ** 9 = 512', '512',
     expr('F4_03', '2 ** 3 ** 2')),
    ('f4_04', 'test_power_and_unary_direction (unary)', 'EXPRESSION_ALGORITHM.md:201: the unary threshold 130 is below ** at 131, so -2 ** 2 is -(2 ** 2) = -4; here (-2 ** 2) + 10 = 6 (no negative exit code)', '6',
     expr('F4_04', '(-2 ** 2) + 10')),
    ('f4_05', 'test_power_and_unary_direction (negative exponent)', 'EXPRESSION_ALGORITHM.md:211: 2 ** -2 is 2 ** (-2); the negative exponent depends on the numeric method, so the value is recorded, not expected', 'record',
     expr('F4_05', '2 ** -2')),
    ('f4_06', 'contract: C-like left association (section 4)', 'EXPRESSION_ALGORITHM.md section 4: the C analogues keep their relative priority and association; 10 - 3 - 2 is 5', '5',
     expr('F4_06', '10 - 3 - 2')),
    ('f4_07', 'contract grouping example (125)', 'EXPRESSION_ALGORITHM.md:125: 10 * (2 + 3) is 50', '50',
     expr('F4_07', '10 * (2 + 3)')),
    ('f4_08', 'test_required_side_cannot_be_synthesized', 'the required right side of + is not synthesized: 1 + with nothing after is refused', 'refusal',
     expr('F4_08', '1 +')),
    ('f4_09', 'test_single_argument_normalizes_with_source_identity', 'a single argument group (1) normalizes to 1: (1) + 2 is 3', '3',
     expr('F4_09', '(1) + 2')),
    ('f4_10', 'contract priorities (section 4)', 'EXPRESSION_ALGORITHM.md section 4: 2 * 3 + 4 * 5 is 26', '26',
     expr('F4_10', '2 * 3 + 4 * 5')),
    ('f4_11', 'test_prefix_has_only_right_and_suffix_only_left (prefix)', 'EXPRESSION_ALGORITHM.md:130: the unary minus takes its right side; -3 + 5 is (-3) + 5 = 2', '2',
     expr('F4_11', '-3 + 5')),
    ('f4_12', 'test_direct_and_grouped_use_one_method_and_one_formal_order (direct call)', 'OPERATION_FORMS.md:5: `+`(a, b) selects the method with the exact name +; `+`(1, 2) is 3', '3',
     expr('F4_12', '`+`(1, 2)')),
    ('f4_13', 'test_linear_ignores_precedence_and_association', 'EXPRESSION_ALGORITHM.md:93: linear(1 + 2 * 3) is 9 (no precedence inside linear)', '9',
     expr('F4_13', 'linear(1 + 2 * 3)')),
    ('f4_14', 'test_assignment_refuses_a_left_group_without_a_place_before_any_store', 'the host test: a left group without a place is refused before any store: (a 1) := (b a) is refused', 'refusal',
     LEFT_GROUP_NO_PLACE),
    ('f4_15', 'test_lone_place_is_the_assignment_occurrence', 'the host test: a lone place in a group is the assignment occurrence: (a) := 5 gives a = 5', '5',
     LONE_PLACE),
    ('f4_16', 'test_different_occurrences_keep_separate_effects', 'the host test: each occurrence keeps its own effect: two get() calls and one counter: 2 calls, 1 + 1, 2 * 10 + 2 = 22', '22',
     PROBE_CALLS),
]

HOST_ONLY_OR_XREF = [
    ('test_binary_has_one_right_and_leaves_neighbor', 'host-only: the planner shape (("+", 1, 2), 3) is the model\'s own object form'),
    ('test_prefix_has_only_right_and_suffix_only_left', 'host-only shapes; the prefix form is f4_11; the suffix form 5++ is not a place here'),
    ('test_binary_cannot_silently_become_prefix', 'host-only: a Python ValueError text for a binary used as a prefix'),
    ('test_one_binding_supports_three_uses_and_resets_missing_sides', 'host-only: Binding objects with left_name and right_name'),
    ('test_required_limits_uses_with_arbitrary_parameter_names', 'host-only: Binding parameter names of the model'),
    ('test_code_required_distinguishes_unfilled_side_from_zero', 'host-only: the code-required side of a Binding'),
    ('test_data_required_depth_checks_both_spellings_and_accepts_zero', 'PENDING by fable_pc: depth (.(n)) checks of both spellings and zero'),
    ('test_binding_does_not_rank_candidates_by_side_count', 'host-only: the "resolved" ValueError for ambiguous Binding candidates'),
    ('test_groups_are_one_argument_on_each_side', 'host-only group objects; LMX group arguments on the assignment side are f2_13 (cross-reference)'),
    ('test_custom_infix_and_comma_use_their_own_level', 'host-only: custom operators registered in sys.operators are not written in 226'),
    ('test_fuse_consumes_the_same_grouped_scalar_expression', 'host-only: the fuse helper of the model'),
    ('test_sole_group_has_no_special_argument_opening', 'host-only: argument opening of a sole group'),
    ('test_array_like_value_does_not_trigger_lmx_expansion', 'host-only: expansion of an array-like value in the model'),
    ('test_static_link_retains_one_group_at_any_position', 'host-only: link planner (static links)'),
    ('test_link_address_preserves_target_value_but_not_link_type', 'host-only: link addresses; pointers are covered by f3_07'),
    ('test_link_address_lowering_does_not_replay_producer', 'host-only: lowering of link addresses in the model'),
    ('test_nested_links_preserve_each_group', 'host-only: nested links'),
    ('test_link_expression_keeps_its_operator_scope', 'host-only: link expressions and operator scope'),
    ('test_lmx_operator_is_not_opened_as_data', 'host-only: the lmx operator as data (model objects)'),
    ('test_parent_and_source_graph_unchanged', 'host-only: graph identity of the model'),
    ('test_deferred_result_is_not_executed_by_grouping', 'host-only: deferred result objects'),
    ('test_computed_lmx_uses_same_loop_without_replaying_effect', 'host-only: the expansion loop of computed lmx'),
    ('test_computed_operator_is_classified_before_expansion', 'host-only: classification of a computed operator'),
    ('test_skipped_branch_does_not_obtain_computed_lmx', 'host-only: computed lmx in a skipped branch (the skip rule itself is file 3)'),
    ('test_depth_is_not_obtained_by_planning', 'PENDING by fable_pc: depth is not obtained by planning'),
    ('test_demanded_transport_preserves_one_group_and_gets_depth_once', 'PENDING by fable_pc: demanded transport and the depth obtained once'),
    ('test_grouping_passes_the_whole_left_and_right_groups_to_assignment', 'cross-reference: f2_13 ((a b) := (b a) by position)'),
    ('test_assignment_captures_all_rhs_before_stores', 'cross-reference: f2_13 and f3_06 (the right side is read before the stores)'),
    ('test_assignment_admission_failure_precedes_every_store', 'host-only: a Python admission failure before the stores'),
    ('test_single_argument_normalizes_with_source_identity', 'f4_09 for the value; the source identity is host-only'),
]

PROGRAM_TESTS = {
    'test_priority_and_right_associative_power': 'f4_01, f4_03',
    'test_power_and_unary_direction': 'f4_04, f4_05',
    'test_prefix_has_only_right_and_suffix_only_left': 'f4_11 (prefix); host-only shapes',
    'test_required_side_cannot_be_synthesized': 'f4_08',
    'test_direct_and_grouped_use_one_method_and_one_formal_order': 'f4_12 (direct call); the grouped form is f4_01 (value 3 for 1 + 2)',
    'test_linear_ignores_precedence_and_association': 'f4_13',
    'test_different_occurrences_keep_separate_effects': 'f4_16',
    'test_assignment_refuses_a_left_group_without_a_place_before_any_store': 'f4_14',
    'test_lone_place_is_the_assignment_occurrence': 'f4_15',
}

INTERPRETER_ONLY = set()  # no out-of-range program in file 4


# WALK-NOTES 74 (opus, 27 Dec): one result description per group; the shared rule is in one_return.py
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from one_return import one_return


def main():
    expected = ['program\texpected']
    manifest = ['program\thost_test\tcontract\texpected']
    for name, test, source, value, text in CASES:
        header = f'# {name}; expression_grouping_reference_test.py: {test}\n# contract: {source}\n'
        body = header + one_return(text)
        (P / f'{name}.lm2').write_text(body, encoding='utf-8', newline='\n')
        twin = '\n'.join(line for line in body.split('\n') if not line.startswith('end: '))
        (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
        expected.append(f'{name}\t{value}')
        manifest.append('\t'.join([name, test, source, value]))
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    manifest.append('')
    manifest.append('# all 38 host tests and their disposition')
    listed = {t for t, _ in HOST_ONLY_OR_XREF}
    rows = list(HOST_ONLY_OR_XREF) + [(t, 'program ' + p) for t, p in PROGRAM_TESTS.items() if t not in listed]
    assert len(rows) == 38, len(rows)
    for test, disposition in rows:
        prog = PROGRAM_TESTS.get(test, '')
        manifest.append('\t'.join(['-', test, disposition + (f' | programs: {prog}' if prog else ''), '', 'disposition']))
    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(CASES), '| host tests listed:', len(HOST_ONLY_OR_XREF))


if __name__ == '__main__':
    main()
