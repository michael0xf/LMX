# opus_cases.py (mac-haiku, 27 December 2026), written again after opus's letters of 27 Dec.
# f5_t104: take in a group of its own with one return per group (WALK-NOTES 74); expected 17 by html/LMX_semantics.en.md:1983.
#   The variant f5_t104b of this text gave 17 on both roads (227, 27 Dec): the right side is obtained once.
# f5_t508: rewritten after the two rows of kernel 227 (lmx-dev/kernel-3/programs/field_slot_replaced.lm2: 4 before the edit, nothing
#   promised after it on the compiled road; tests/interpreter_field_slot.lm2: the field is found no more and the interpreter says so by
#   words). Expectation: 'record' (judged by hand: compiled 20 before the edit; interpreter words).
# f5_t508b: the same without `import: @layout`, to see whether the interpreter's signal falls with it (opus, 27 Dec).
OPUS_CASES = [
    ('f5_t104', 'test_pointer_rhs_is_obtained_once_without_evaluating_a_target (take in a group of its own; one return per group)',
     'LMX_semantics :1983 obtains the right-hand side once, so take() runs once: calls is 1 and p holds the address of target (7): 1 * 10 + 7 = 17',
     '17',
     r'''Take104:
    calls :int 0
    target :int 7
    return: @int
    take:
        Take104\calls := Take104\calls + 1
        hold :@int @(Take104\target)
        return: hold
F5_T104:
    import: @layout
    return: int
    run:
        p :@int 0
        p := Take104\take()
        return: Take104\calls * 10 + p@
end: F5_T104
'''),
    ('f5_t508', 'test_slot_replacement_preserves_name_and_new_record_parent (rewritten by the rows field_slot_replaced and interpreter_field_slot)',
     'ARRAY_STORAGE.ru.md:445 and :451; kernel rows field_slot_replaced (4 before the edit; nothing promised after it on the compiled road) and interpreter_field_slot (words: the field is found no more)',
     'record',
     r'''F5_T508:
    import: @layout
    second :int 20
    return: int
    run:
        before :int F5_T508\second
        slots :@[]@ @F5_T508
        replacement :int 21
        slots[0] := @replacement
        after :int F5_T508\second
        if: after != 20 && after != 21
            return: 1
        return: before
end: F5_T508
'''),
    ('f5_t508b', 'the same as f5_t508 without import: @layout (does the interpreter signal fall without it?)',
     'ARRAY_STORAGE.ru.md:445 and :451; kernel rows field_slot_replaced and interpreter_field_slot; the same program without the import line (opus, 27 Dec)',
     'record',
     r'''F5_T508B:
    second :int 20
    return: int
    run:
        before :int F5_T508B\second
        slots :@[]@ @F5_T508B
        replacement :int 21
        slots[0] := @replacement
        after :int F5_T508B\second
        if: after != 20 && after != 21
            return: 1
        return: before
end: F5_T508B
'''),
]
