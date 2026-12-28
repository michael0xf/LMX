#!/usr/bin/env python3
# make_f2.py (mac-haiku, 27 December 2026): the programs for file 2, docs/spec/tools/operation_call_reference.py, in L2.
# The host tests that stand for it are docs/spec/reference/operation_forms/test_translator_reference.py and the callers in
# docs/spec/validation/expression_grouping_reference_test.py and docs/spec/validation/operand_depth_reference_test.py.
# Each program names its host test and the contract line of its expected value (docs/spec/OPERATION_FORMS.md lines 181, 274-282;
# docs/spec/examples/operator_depth/README.md and cases.json for the depth forms). The expected values come from the contract,
# never from a kernel's answer. Host-only cases (Python exceptions, event orders, internal scopes) have no program: they are
# listed in MANIFEST.tsv with the reason. Writes programs/, twins/, EXPECTED.tsv and MANIFEST.tsv. Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/models-to-lmx/f2-operation-call/make_f2.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/models-to-lmx/f2-operation-call')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

COUNTER = (
    '    calls :int 0\n'
    '    return: int\n'
    '    get:\n'
    '        Probe\\calls := Probe\\calls + 1\n'
    '        return: 0\n'
)


def program(body_fields, run):
    return 'Probe:\n' + body_fields + '    return: int\n    run:\n' + run + 'end: Probe\n'


UPD = 'OPERATION_FORMS.md:282 (the update forms: ++x returns the new stored value)'
CASES = [
    # id, host tests, contract, expected, program
    ('f2_01', 'test_increment_before', UPD + '; OPERATION_FORMS.md:181 (one place, two positions, two results)', '88',
     program('', '        x :int 7\n        y :int (++x)\n        return: y * 10 + x\n')),
    ('f2_02', 'test_increment_after',
     'OPERATION_FORMS.md:181 (x++ returns the old value and stores the new one)', '78',
     program('', '        x :int 7\n        y :int (x++)\n        return: y * 10 + x\n')),
    ('f2_03', 'test_decrement_before', 'OPERATION_FORMS.md:181 (--x returns the new stored value)', '66',
     program('', '        x :int 7\n        y :int (--x)\n        return: y * 10 + x\n')),
    ('f2_04', 'test_decrement_after', 'OPERATION_FORMS.md:181 (x-- returns the old value and stores the new one)', '76',
     program('', '        x :int 7\n        y :int (x--)\n        return: y * 10 + x\n')),
    ('f2_05', 'test_parameter_name_is_not_part_of_pattern_name',
     'OPERATION_FORMS.md:181 (the pattern name does not depend on the operand name)', '88',
     program('', '        counter :int 7\n        y :int (++counter)\n        return: y * 10 + counter\n')),
    ('f2_06', 'test_attached_and_receiver_use_one_resolver',
     'OPERATION_FORMS.md:282 (`++var`(x) is the receiver form of ++x)', '8',
     program('', '        x :int 7\n        y :int (`++var`(x))\n        return: y\n')),
    ('f2_07', 'test_exact_names_are_opaque',
     'OPERATION_FORMS.md:274 (an exact name goes through ordinary lookup; `++counter` does not change counter)', '57',
     program('', '        counter :int 7\n        `++counter` :int 5\n        return: `++counter` * 10 + counter\n')),
    ('f2_08', 'test_absent_named_depth_is_not_zero (scalars)',
     'OPERATION_FORMS.md; examples/operator_depth README: an omitted depth is not zero; scalar 2 + 3 is 5', '5',
     program('', '        a :int 2\n        b :int 3\n        return: a + b\n')),
    ('f2_09', 'test_named_depth_does_not_shift_receiver_positionals',
     'OPERATOR_DEPTH.ru.md:77: d<=K; the operands are scalars (K=0), so the positive depth 2 is an error (reading to confirm)', 'refusal',
     program('', '        a :int 2\n        b :int 3\n        return: a .(2)+ b\n')),
    ('f2_10', 'test_invalid_depth_does_not_read_place',
     'examples/operator_depth cases.json negative_depth: a negative depth is a diagnostic, no write', 'refusal',
     program('', '        x :int 7\n        y :int (.(-1)++x)\n        return: x\n')),
    ('f2_11', 'test_attached_depth_does_not_become_a_dot_name',
     'OPERATOR_DEPTH.ru.md:77: d<=K; x is a scalar (K=0), so the positive depth 3 is an error (reading to confirm)', 'refusal',
     program('', '        x :int 7\n        y :int (.(3)++x)\n        return: y * 10 + x\n')),
    ('f2_12', 'test_complete_compound_place_is_resolved_once',
     'OPERATION_FORMS.md:181 (one place, the old value returned): cells[1] is 11, so cells[1]++ returns 11 and stores 12', '1112',
     program('', '        cells :[2]int [3 11]\n        y :int (cells[1]++)\n        return: y * 100 + cells[1]\n')),
    ('f2_13', 'test_assignment_receiver_uses_base_name_and_named_depth (group part only)',
     'examples/operation_forms 002_assignment_levels: (a b) := (b a) assigns by position; the named depth of the host test is not in this program',
     '21', program('', '        a :int 1\n        b :int 2\n        (a b) := (b a)\n        return: a * 10 + b\n')),
    ('f2_14', 'test_place_failure_has_no_read_or_write',
     'LMX_semantics.en.md:2137 (an index out of range fails with the implicit interpreter failure, in L3, the L2 interpreter and compiled L2); cells[5]++ is outside the array and no catcher takes it', 'refusal',
     program('', '        cells :[2]int [3 11]\n        y :int (cells[5]++)\n        return: 1\n')),
    ('f2_15', 'test_resolution_failure_does_not_lower',
     'OPERATION_FORMS.md:274 (an ordinary name must be declared): z is not declared', 'refusal',
     program('', '        z :int (++nosuch)\n        return: z\n')),
    ('f2_16', 'test_decimal_keeps_its_type (double stand-in)',
     'the host test: Decimal 7.25 increments to 8.25 and keeps its type; the kernel stand-in is double 7.25 -> 8.25, read as 825', '825',
     program('', '        x :double 7.25\n        y :double (++x)\n        return: (cast: (int) (y * 100))\n')),
    ('f2_17', 'test_depth_expression_is_not_executed_during_translation',
     'examples/operator_depth 003 note: the depth expression is computed once, at run time; the calls counter is 1 after the run', '15',
     program(COUNTER, '        a :int 2\n        b :int 3\n        s :int (a .(Probe\\get())+ b)\n        return: Probe\\calls * 10 + s\n')),
]

HOST_ONLY = [
    ('test_custom_profile_uses_same_algorithm', 'a Python Quantity type; no LMX type of that name'),
    ('test_invalid_arity_has_no_effects', 'Python FormError on the arity of the host call'),
    ('test_step_failure_propagates_without_write', 'a Python OverflowError from the step; the LMX overflow rule is not this test'),
    ('test_store_admission_failure_propagates', 'a Python TypeError from the admission hook'),
    ('test_store_admission_failure_propagates (events)', 'the host event order (place, read, step, admit)'),
    ('test_required_is_checked_before_obtaining_depth_or_entering_body', 'a Python FormError message for a required argument'),
    ('test_direct_call_retains_unfilled_parameter_and_explicit_nil', 'host CallFrame fields (ABSENT, None)'),
    ('test_duplicate_depth_rejected_before_value_request', 'a Python FormError with the host text'),
    ('test_every_receiver_reaches_existing_lowering', 'host translation calls (Core.resolve, Core.lower)'),
    ('test_missing_placement_is_not_guessed', 'a Python FormError for an AttachedUpdate with no placement'),
    ('test_original_actual_context_survives_forwarding', 'host scopes (source and receiver dicts)'),
    ('test_leaf_formal_named_depth_keeps_its_owner_and_value', 'host scopes of a leaf formal'),
    ('test_resolution_failure_does_not_lower', 'a Python LookupError raised by the host resolver (f2_15 is the LMX form)'),
]


# WALK-NOTES 74 (opus, 27 Dec): one result description per group; the shared rule is in one_return.py
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from one_return import one_return


def main():
    expected, manifest = ['program\texpected'], ['program\thost_test\tcontract\texpected']
    for name, test, contract, value, text in CASES:
        if name in {'f2_09', 'f2_10', 'f2_11', 'f2_17'}:
            value, contract = 'record', 'PENDING by fable_pc (expectation not fixed): ' + contract
        header = f'# {name}; operation_call_reference.py via the host test: {test}\n# contract: {contract}\n'
        body = header + one_return(text)
        (P / f'{name}.lm2').write_text(body, encoding='utf-8', newline='\n')
        twin = '\n'.join(line for line in body.split('\n') if not line.startswith('end: '))
        (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
        expected.append(f'{name}\t{value}')
        manifest.append('\t'.join([name, test, contract, value]))
    for test, reason in HOST_ONLY:
        manifest.append('\t'.join(['-', test, 'no program: ' + reason, 'host-only']))
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(CASES), '| host-only cases listed:', len(HOST_ONLY))


if __name__ == '__main__':
    main()
