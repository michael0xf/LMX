#!/usr/bin/env python3
# make_f1.py (mac-haiku, 27 December 2026): the programs for file 1, docs/spec/tools/operand_depth_reference.py, in L2.
# Each program states the host test it stands for (validation/operand_depth_reference_test.py), the contract source of its
# expected value, and the expected value. The expected values come from the contract (docs/spec/examples/operator_depth/
# cases.json, README.md of that folder, examples 003 and 005 of the same folder), never from a kernel's answer.
# Writes programs/, twins/ (the program without its end: line), EXPECTED.tsv and MANIFEST.tsv. Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/models-to-lmx/f1-operand-depth/make_f1.py
import pathlib
from nil_cases import NIL_CASES

M = pathlib.Path('dev/k3-work/mac-haiku/models-to-lmx/f1-operand-depth')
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


def program(head, body_fields, run):
    return (head + 'Probe:\n' + body_fields + '    return: int\n    run:\n' + run + 'end: Probe\n')


CASES = [
    # id, host test, contract source, expected, program text (the header comment is added by write())
    ('f1_01', 'test_custom_integer_is_not_given_standard_map_semantics_by_transport',
     'cases.json negative_depth: return: 1 .(-1)+ 2 is refused (standard Map profile of +)', 'refusal',
     program('', '', '        return: 1 .(-1)+ 2\n')),
    ('f1_02', 'test_absent_depth_never_reads_same_named_dynamic_variable',
     'README.md: "Одноимённая переменная вызывающего на выбор не влияет."; scalars: 1 + 2', '3',
     program('', '', '        depth :int 7\n        a :int 1\n        b :int 2\n        return: a + b\n')),
    ('f1_03', 'test_ready_zero_one_and_large_values_are_numbers (depth 0)',
     'OPERATOR_DEPTH.ru.md:77: an explicit 0 selects all K axes; the operands are scalars, K=0, so 1 .(0)+ 2 is the scalar sum 3', '3',
     program('', '', '        return: 1 .(0)+ 2\n')),
    ('f1_04', 'test_ready_zero_one_and_large_values_are_numbers (depth 2)',
     'OPERATOR_DEPTH.ru.md:77: a positive d requires d<=K, and d>K is an error, not clipping; the operands are scalars (K=0), so 1 .(2)+ 2 is an error (reading to confirm)', 'refusal',
     program('', '', '        return: 1 .(2)+ 2\n')),
    ('f1_05', 'test_expression_uses_original_node_and_context_once',
     '003_custom_dynamic_depth note: the depth expression is computed once; cases.json dynamic_negative_depth: obtain once',
     '111', program('', COUNTER, '        value :int 5 .(Probe\\get())+ 6\n        return: Probe\\calls * 100 + value\n')),
    ('f1_06', 'test_no_cache_across_invocations',
     'a depth expression is obtained once per demand: two demands, two obtains (003 note, cases.json obtain once)', '222',
     program('', COUNTER, '        v1 :int 5 .(Probe\\get())+ 6\n        v2 :int 5 .(Probe\\get())+ 6\n'
                          '        return: Probe\\calls * 100 + v1 + v2\n')),
    ('f1_07', 'test_left_absence_and_right_identity_are_preserved',
     'README.md: a prefix operation has only its right operand; 10 - 3 is 7', '7',
     program('', '', '        b :int 3\n        return: 10 + (.(0)-b)\n')),
    ('f1_08a', 'test_invalid_value_has_no_implicit_conversion (negative)',
     'cases.json negative_depth: 1 .(-1)+ 2 is a translator diagnostic', 'refusal',
     program('', '', '        return: 1 .(-1)+ 2\n')),
    ('f1_08b', 'test_invalid_value_has_no_implicit_conversion (non-int)',
     'cases.json noninteger_depth: 1 .(1.5)+ 2 is a translator diagnostic', 'refusal',
     program('', '', '        return: 1 .(1.5)+ 2\n')),
    ('f1_08c', 'test_invalid_value_has_no_implicit_conversion (empty)',
     'cases.json empty_depth: 1 .()+ 2; a missing expression is not the default depth', 'refusal',
     program('', '', '        return: 1 .()+ 2\n')),
    ('f1_08d', 'test_invalid_value_has_no_implicit_conversion (group)',
     'cases.json multiple_depth_values: 1 .((1 2))+ 3; a group of two values is not one int', 'refusal',
     program('', '', '        return: 1 .((1 2))+ 3\n')),
    ('f1_09', 'test_depth_failure_is_not_converted_or_retried',
     'cases.json dynamic_negative_depth: depth from nextDepth() is -1 when demanded: an interpreter diagnostic, obtained once',
     'refusal',
     program('', '    first :int 1\n    second :int 2\n    nextDepth:\n        return: int\n        return: -1\n',
             '        return: first .(Probe\\nextDepth())+ second\n')),
    ('f1_10', 'test_unselected_conditional_arm_has_no_depth_effect',
     '005_lazy_depth: chosen := 1 ? 42 : (5 .(get())+ 6) gives 42 and no get() call', '42',
     program('', COUNTER, '        chosen :int (1 ? 42 : (5 .(Probe\\get())+ 6))\n        return: Probe\\calls * 100 + chosen\n')),
    ('f1_11', 'test_selected_conditional_arm_gets_depth_once',
     'the selected arm is not fixed by the examples: 005_lazy_depth line 16 has its depth in the unselected arm only; the depth values differ (header 1, get() returns 0, the test obtains 2, test line 99); 5 .(1)+ 6 would be 11', '111',
     program('', COUNTER, '        chosen :int (1 ? (5 .(Probe\\get())+ 6) : 42)\n        return: Probe\\calls * 100 + chosen\n')),
    ('f1_12', 'test_skipped_logical_rhs_has_no_depth_effect',
     '005_lazy_depth: 0 && (...) is 0 and 1 || (...) is 1, with no get() call', '1',
     program('', COUNTER, '        c :int (0 && (5 .(Probe\\get())+ 6))\n        d :int (1 || (5 .(Probe\\get())+ 6))\n'
                          '        return: Probe\\calls * 100 + c * 10 + d\n')),
]
CASES.extend(NIL_CASES)


# WALK-NOTES 74 (opus, 27 Dec): one result description per group; the shared rule is in one_return.py
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from one_return import one_return



DISPOSITION = [
    ('test_custom_integer_is_not_given_standard_map_semantics_by_transport', 'owed (form): the depth form is not written; expectation pending by fable_pc (f1_01)'),
    ('test_absent_depth_never_reads_same_named_dynamic_variable', 'program: f1_02 (3 on both roads)'),
    ('test_ready_zero_one_and_large_values_are_numbers', 'owed (form): depth forms not written (f1_03, f1_04); depth 1, 10 and 1000 have no program'),
    ('test_expression_uses_original_node_and_context_once', 'owed (form): the depth expression is refused in words on both roads (f1_05)'),
    ('test_no_cache_across_invocations', 'owed (form): pending depth expression (f1_06)'),
    ('test_left_absence_and_right_identity_are_preserved', 'owed (form) for the depth side; the ordinary-call side is f1_nil_a, f1_nil_b, f1_nil_c (refusal, record, 0)'),
    ('test_nested_values_are_never_flattened_by_transport', 'owed (form): the admission diagnostic needs a depth form; no program; classed owed to match test 6'),
    ('test_invalid_value_has_no_implicit_conversion', 'owed (form): four programs (f1_08a-d) refused in words: the depth forms are not written'),
    ('test_depth_failure_is_not_converted_or_retried', 'owed (form): f1_09 is refused in words and does not test the throw path (no throw, no counter)'),
    ('test_unselected_conditional_arm_has_no_depth_effect', 'owed (form): f1_10 (42) is refused: the depth form in the unselected arm is not written; the probe f1p_10_written_branch is not a cover'),
    ('test_selected_conditional_arm_gets_depth_once', 'owed (form): f1_11 expectation pending by fable_pc (the depth values of the sources differ)'),
    ('test_skipped_logical_rhs_has_no_depth_effect', 'owed (form): f1_12 refused on the translator (the depth form of the right operand); the interpreter answers 1, so not both roads'),
]

def main():
    expected, manifest = ['program\texpected'], ['program\thost_test\tcontract_source\texpected']
    for name, test, source, value, text in CASES:
        if name in {'f1_01', 'f1_03', 'f1_04', 'f1_05', 'f1_06', 'f1_07', 'f1_08a', 'f1_08b', 'f1_08c', 'f1_08d', 'f1_09', 'f1_11'}:
            value, source = 'record', 'PENDING by fable_pc (expectation not fixed): ' + source
        header = (f'# {name}; operand_depth_reference_test.py: {test}\n'
                  f'# contract: {source}\n')
        body = header + one_return(text)
        (P / f'{name}.lm2').write_text(body, encoding='utf-8', newline='\n')
        twin = '\n'.join(line for line in body.split('\n') if not line.startswith('end: '))
        (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
        expected.append(f'{name}\t{value}')
        manifest.append('\t'.join([name, test, source, value]))
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    manifest.append('')
    manifest.append('# all 12 host tests and their disposition')
    for test, disposition in DISPOSITION:
        manifest.append('\t'.join(['-', test, disposition, '', 'disposition']))
    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(CASES))


if __name__ == '__main__':
    main()
