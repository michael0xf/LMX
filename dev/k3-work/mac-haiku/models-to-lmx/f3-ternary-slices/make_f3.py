#!/usr/bin/env python3
# make_f3.py (mac-haiku, 27 December 2026): the programs for file 3, docs/spec/tools/ternary_slices_reference.py, in L2.
# Host tests: docs/spec/validation/ternary_slices_reference_test.py. Contract: docs/spec/TERNARY_AND_SLICES.ru.md and the
# examples docs/spec/examples/expression_slices/001-010 (their expected results are the table of that folder's README).
# An Array result is shown as a checksum of its digits (for example [6 5 4 ...] is 654), so a program returns an integer.
# Programs that index or step out of range, or take a huge bound, are listed in SKIP.txt: they run on the interpreter road
# only (MT_SKIP_COMPILED), because the book's native L2 adds no check (LMX_semantics.en.md:3574).
# Writes programs/, twins/, EXPECTED.tsv, MANIFEST.tsv and SKIP.txt. Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/models-to-lmx/f3-ternary-slices/make_f3.py
import pathlib
from design_cases import DESIGN_CASES

M = pathlib.Path('dev/k3-work/mac-haiku/models-to-lmx/f3-ternary-slices')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

HUGE = '1' + '0' * 150  # 10**150: the host test's `huge`

SKIP = []  # names that run on the interpreter road only (filled below)


def slice_one(name, slice_expr, index):
    """A slice of nums, then one element of it (the contract's table rows, element by element)."""
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            '        throws: copy(@(slice\\throws))\n'
            '        nums :[]int [0 1 2 3 4 5 6]\n'
            f'        s :[]int nums{slice_expr}\n'
            f'        return: s[{index}]\n'
            f'end: {name}\n')


def strict_slice(name, call, index):
    """The strict profile slice(source begin end) of the contract, section 5."""
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            '        throws: copy(@(slice\\throws))\n'
            '        nums :[]int [0 1 2 3 4 5 6]\n'
            f'        s :[]int {call}\n'
            f'        return: s[{index}]\n'
            f'end: {name}\n')


EX003 = """Unselected:
    return: int
    fail:
        throws: NotChosen
        throw: NotChosen()

LazyConditional:
    return: int
    run:
        throws: copy(@(Unselected\\fail\\throws))
        return: 1 ? 42 : Unselected\\fail()
end: LazyConditional
"""

EX004 = """Unselected:
    return: int
    fail:
        throws: NotChosen
        throw: NotChosen()

ConditionalReceiver:
    return: int
    run:
        throws: copy(@(Unselected\\fail\\throws))
        return: `?:`(0, Unselected\\fail(), 42)
end: ConditionalReceiver
"""

EX003B = """Unselected:
    return: int
    fail:
        throws: NotChosen
        throw: NotChosen()

LazyConditional:
    return: int
    run:
        throws: copy(@(Unselected\\fail\\throws))
        return: 1 ? 42 : Unselected\\fail()

Caller:
    return: int
    go:
        value :int
        value := LazyConditional\\run()
        catch:
            NotChosen:
                return: 7
        return: value
    return: int
    run:
        return: Caller\\go()
end: Caller
"""

EX004B = """Unselected:
    return: int
    fail:
        throws: NotChosen
        throw: NotChosen()

ConditionalReceiver:
    return: int
    run:
        throws: copy(@(Unselected\\fail\\throws))
        return: `?:`(0, Unselected\\fail(), 42)

Caller:
    return: int
    go:
        value :int
        value := ConditionalReceiver\\run()
        catch:
            NotChosen:
                return: 7
        return: value
    return: int
    run:
        return: Caller\\go()
end: Caller
"""

EX005 = """OverlapReverse:
    return: int
    run:
        throws: copy(@(slice\\throws)) copy(@(`:=`\\throws))
        nums :[]int [0 1 2 3 4 5 6]
        nums[::-1] := nums
        return: nums[0] * 100 + nums[1] * 10 + nums[2]
end: OverlapReverse
"""

EX006 = """GroupRotation:
    return: int
    run:
        throws: copy(@(`:=`\\throws))
        int:
            a := 1
            b := 2
            c := 3
        (a b c) := (b c a)
        return: a * 100 + b * 10 + c
end: GroupRotation
"""

EX007 = """PointerNeighbor:
    return: int
    run:
        values :[]int [10 20 30]
        L2:
            p :@int @values[1]
            return: (p - 1)@
end: PointerNeighbor
"""


def nested(name, first, second):
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            f'        first :int {first}\n'
            f'        second :int {second}\n'
            '        return: first ? 10 : second ? 20 : 30\n'
            f'end: {name}\n')


def bound(name, flag, checksum):
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            '        throws: copy(@(slice\\throws))\n'
            f'        flag :int {flag}\n'
            '        nums :[]int [0 1 2 3 4 5 6]\n'
            '        s :[]int nums[flag ? 1 : 2:6:2]\n'
            f'        return: {checksum}\n'
            f'end: {name}\n')


EX010 = """ZeroSliceStep:
    return: int
    run:
        throws: copy(@(slice\\throws))
        nums :[]int [0 1 2]
        s :[]int nums[::0]
        catch:
            SequenceStep:
                return: 7
        return: 0
end: ZeroSliceStep
"""

EMPTY_SLICE = """EmptySlice:
    return: int
    run:
        throws: copy(@(slice\\throws))
        nums :[]int [0 1 2 3 4 5 6]
        s :[]int nums[:-1:-1]
        return: 42
end: EmptySlice
"""

SCALAR_NEGATIVE = """ScalarNegative:
    return: int
    run:
        nums :[]int [0 1 2 3 4 5 6]
        return: nums[-1]
end: ScalarNegative
"""

SELECTED_ONCE = """Probe:
    calls :int 0
    return: int
    cond:
        Probe\\calls := Probe\\calls + 1
        return: 2
    return: int
    yes:
        Probe\\calls := Probe\\calls + 1
        return: 17
    return: int
    no:
        Probe\\calls := Probe\\calls + 1
        return: 99
    return: int
    run:
        chosen :int (Probe\\cond() ? Probe\\yes() : Probe\\no())
        return: chosen * 10 + Probe\\calls
end: Probe
"""


def huge_slice(name, bounds, index):
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            '        throws: copy(@(slice\\throws))\n'
            '        nums :[]int [1 2 3]\n'
            f'        s :[]int nums[{bounds}]\n'
            f'        return: s[{index}]\n'
            f'end: {name}\n')


BOUNDS_ONCE = """Probe:
    calls :int 0
    return: int
    start:
        Probe\\calls := Probe\\calls + 1
        return: 0
    return: int
    stop:
        Probe\\calls := Probe\\calls + 1
        return: 3
    return: int
    step:
        Probe\\calls := Probe\\calls + 1
        return: 1
    return: int
    run:
        throws: copy(@(slice\\throws))
        nums :[]int [0 1 2 3 4 5 6]
        s :[]int nums[Probe\\start():Probe\\stop():Probe\\step()]
        return: Probe\\calls
end: Probe
"""


def overlap(name, lines, result):
    return (f'{name}:\n'
            '    return: int\n'
            '    run:\n'
            '        throws: copy(@(slice\\throws)) copy(@(`:=`\\throws))\n'
            '        nums :[]int [0 1 2 3 4 5 6]\n'
            + ''.join(f'        {line}\n' for line in lines)
            + f'        return: {result}\n'
            f'end: {name}\n')


# (name, host test or contract-only, contract source, expected, program text)
CASES = [
    ('f3_01a', 'test_author_examples', '001: nums[::2] is [0 2 4 6]; element 1 is 2', '2', slice_one('Sl01a', '[::2]', 1)),
    ('f3_01b', 'test_author_examples', '001: nums[::-1] is [6 5 4 3 2 1 0]; element 1 is 5', '5', slice_one('Sl01b', '[::-1]', 1)),
    ('f3_01c', 'test_author_examples', '001: nums[-3:] is [4 5 6]; element 1 is 5', '5', slice_one('Sl01c', '[-3:]', 1)),
    ('f3_01d', 'test_author_examples', '001: nums[:-2] is [0 1 2 3 4]; element 1 is 1', '1', slice_one('Sl01d', '[:-2]', 1)),
    ('f3_01e', 'test_author_examples', '001: nums[5:1:-1] is [5 4 3 2]; element 1 is 4', '4', slice_one('Sl01e', '[5:1:-1]', 1)),
    ('f3_02a', 'test_omitted_stop_is_not_minus_one', '002: nums[::-1] is [6 5 4 3 2 1 0]; element 0 is 6', '6', slice_one('Sl02a', '[::-1]', 0)),
    ('f3_02b', 'test_omitted_stop_is_not_minus_one', '002: nums[:-1:-1] is empty; the declaration is accepted, and 42 marks that', '42', EMPTY_SLICE),
    ('f3_02c', 'test_omitted_stop_is_not_minus_one', '002: nums[100:-100:-2] is [6 4 2 0]; element 1 is 4', '4', slice_one('Sl02c', '[100:-100:-2]', 1)),
    ('f3_03', 'test_only_selected_arm_runs_once', '003_lazy_conditional in a root that catches nothing: refused by LMX_semantics.en:1813 (the interpreter answers 42: owed by the interpreter, 229)', 'refusal', EX003),
    ('f3_03b', 'test_only_selected_arm_runs_once', '003 with a method between the root and run, the caller catches after its call (LMX_semantics.en:1813): 42 on both roads', '42', EX003B),
    ('f3_04', 'test_only_selected_arm_runs_once', '004_conditional_receiver in a root that catches nothing: refused by LMX_semantics.en:1813 (the translator words are the same as f3_03)', 'refusal', EX004),
    ('f3_04b', 'test_only_selected_arm_runs_once', '004 with a caller that catches after its call (LMX_semantics.en:1813): 42 on both roads', '42', EX004B),
    ('f3_05', 'test_overlap_assignment_no_resize_and_preflight', '005_overlap_reverse: [6 5 4 3 2 1 0]; checksum 654', '654', EX005),
    ('f3_06', 'contract example only', '006_group_rotation: (a b c) := (b c a) gives (2 3 1); checksum 231', '231', EX006),
    ('f3_07', 'contract example only', '007_pointer_neighbor: (p - 1)@ on values[1] is 10', '10', EX007),
    ('f3_08a', 'test_nested_conditional_and_failure_propagation', '008: (1 0) gives 10', '10', nested('NestedA', 1, 0)),
    ('f3_08b', 'test_nested_conditional_and_failure_propagation', '008: (0 1) gives 20', '20', nested('NestedB', 0, 1)),
    ('f3_08c', 'test_nested_conditional_and_failure_propagation', '008: (0 0) gives 30', '30', nested('NestedC', 0, 0)),
    ('f3_09a', 'test_structural_colon_context', '009: flag 1 gives [1 3 5]; checksum 135', '135',
     bound('Bound9a', 1, 's[0] * 100 + s[1] * 10 + s[2]')),
    ('f3_09b', 'test_structural_colon_context', '009: flag 0 gives [2 4]; checksum 24', '24',
     bound('Bound9b', 0, 's[0] * 10 + s[1]')),
    ('f3_10', 'test_failures_and_exact_extreme_arithmetic (SequenceStep)', '010_slice_zero_step: nums[::0] raises SequenceStep; 7 marks the catch', '7', EX010),
    ('f3_11', 'test_scalar_negative_never_means_from_end', 'README 010/table: nums[-1] is an invalid scalar index, not the last element; refused', 'refusal', SCALAR_NEGATIVE),
    ('f3_12', 'test_only_selected_arm_runs_once', '003 rule: the condition and the selected arm run once, the other arm never; 17 with 2 calls is 172', '172', SELECTED_ONCE),
    ('f3_13a', 'test_failures_and_exact_extreme_arithmetic (huge)', 'the host test: slice(-huge, huge, huge) of [1 2 3] is [1]; exact intermediate arithmetic (TERNARY_AND_SLICES.ru.md:216)', '1',
     huge_slice('HugeA', f'-{HUGE}:{HUGE}:{HUGE}', 0)),
    ('f3_13b', 'test_failures_and_exact_extreme_arithmetic (huge)', 'the host test: slice(huge, -huge, -huge) of [1 2 3] is [3]', '3',
     huge_slice('HugeB', f'{HUGE}:-{HUGE}:-{HUGE}', 0)),
    ('f3_14', 'test_bounds_evaluate_in_order_and_reacquire_length (each bound once)', 'TERNARY_AND_SLICES.ru.md:60: start, stop and step are each obtained once; the order is open', '3', BOUNDS_ONCE),
    ('f3_15a', 'test_overlap_assignment_no_resize_and_preflight (FxShape)', 'TERNARY_AND_SLICES.ru.md:80: the target keeps its shape; 3 values into 2 places is refused', 'refusal',
     overlap('OverlapRefused', ['src :[]int [9 10 11]', 'nums[1:3] := src'], 'nums[1]')),
    ('f3_15b', 'test_overlap_assignment_no_resize_and_preflight (one-element RHS)', 'TERNARY_AND_SLICES.ru.md:82: a RHS of length 1 repeats along the target: nums[1:3] becomes 9 9; 99', '99',
     overlap('OverlapOne', ['one :[]int [9]', 'nums[1:3] .: one'], 'nums[1] * 10 + nums[2]')),
    ('f3_15c', 'test_overlap_assignment_no_resize_and_preflight (scalar fill)', 'TERNARY_AND_SLICES.ru.md:82: a scalar fills the slice: nums[1:3] becomes 8 8; 88', '88',
     overlap('OverlapFill', ['nums[1:3] .: 8'], 'nums[1] * 10 + nums[2]')),
    ('f3_16a', 'test_failures_and_exact_extreme_arithmetic (ReceiverIndex, begin -1)', 'TERNARY_AND_SLICES.ru.md:131: the strict slice has 0 <= begin <= end <= length; -1 is refused', 'refusal',
     strict_slice('StrictA', 'slice(nums -1 2)', 0)),
    ('f3_16b', 'test_failures_and_exact_extreme_arithmetic (ReceiverIndex, end past length)', 'TERNARY_AND_SLICES.ru.md:131: end 9 is past length 7; refused', 'refusal',
     strict_slice('StrictB', 'slice(nums 1 9)', 0)),
    ('f3_16c', 'test_failures_and_exact_extreme_arithmetic (strict, valid)', 'TERNARY_AND_SLICES.ru.md:131: slice(nums 1 3) is [1 2]; element 1 is 2', '2',
     strict_slice('StrictC', 'slice(nums 1 3)', 1)),
]

INTERPRETER_ONLY = {'f3_10', 'f3_11', 'f3_13a', 'f3_13b', 'f3_16a', 'f3_16b'}

HOST_ONLY = [
    ('test_python_oracle_over_bounds_and_steps', 'a Python oracle sweep over bounds and steps; its rows are the examples 001 and 002 (f3_01, f3_02)'),
    ('test_reference_identity_and_shared_body_profile', 'Python object identity (out[0] is item); not a value the LMX programs can show'),
    ('test_bounds_evaluate_in_order_and_reacquire_length (order)', 'the order of start, stop and step is open by TERNARY_AND_SLICES.ru.md:60 ("как в C"); the host test asserts one order, the contract does not: not checked'),
    ('test_bounds_evaluate_in_order_and_reacquire_length (length after effects)', 'needs a bound effect that changes the Array length; LMX Arrays keep their length here'),
    ('test_admission_stops_later_bound_effects', 'a Python string as a bound raises SequenceElement from a host hook; no LMX form written'),
    ('test_rhs_effects_cannot_change_selected_shape', 'a Python generator that appends to the list during the right-hand side; no LMX equivalent'),
    ('test_structural_colon_context', 'Python split and pair helpers; the LMX form is f3_09 and the colon rules of TERNARY_AND_SLICES.ru.md section 2'),
    ('test_overlap_assignment_no_resize_and_preflight (UnreadSingleton, append)', 'an empty target that must not read the RHS (a Python __iter__), and a Python list that grows'),
    ('test_failures_and_exact_extreme_arithmetic (SequenceElement, SequenceSize)', 'a Python float step (1.5) and a Python max_length; not LMX forms in this file'),
    ('test_scalar_negative_never_means_from_end (scalar_index_offset)', 'the Python helper scalar_index_offset; the LMX form is f3_11'),
    ('test_nested_conditional_and_failure_propagation (failure propagation)', 'a Python exception from the unselected branch; the value parts are f3_08a–c'),
    ('test_omitted_stop_is_not_minus_one (empty list)', 'an empty Array literal with step -1 is not written in this file; the non-empty rows are f3_02a and f3_02b'),
]


CASES.extend(DESIGN_CASES)


# WALK-NOTES 74 (opus, 27 Dec): one result description per group; the shared rule is in one_return.py
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from one_return import one_return


def main():
    expected = ['program\texpected']
    manifest = ['program\thost_test\tcontract\texpected\troad']
    for name, test, source, value, text in CASES:
        header = f'# {name}; ternary_slices_reference_test.py: {test}\n# contract: {source}\n'
        body = header + one_return(text)
        (P / f'{name}.lm2').write_text(body, encoding='utf-8', newline='\n')
        twin = '\n'.join(line for line in body.split('\n') if not line.startswith('end: '))
        (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
        expected.append(f'{name}\t{value}')
        road = 'interpreter only' if name in INTERPRETER_ONLY else 'both roads'
        manifest.append('\t'.join([name, test, source, value, road]))
    for test, reason in HOST_ONLY:
        manifest.append('\t'.join(['-', test, 'host-only: ' + reason, 'no program', 'host-only']))
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    (M / 'SKIP.txt').write_text(','.join(sorted(INTERPRETER_ONLY)) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(CASES), '| interpreter only:', len(INTERPRETER_ONLY), '| host-only cases listed:', len(HOST_ONLY))


if __name__ == '__main__':
    main()
