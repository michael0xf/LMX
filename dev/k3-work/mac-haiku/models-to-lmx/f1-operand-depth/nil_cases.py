# nil_cases.py (mac-haiku, 27 December 2026): three programs for the omitted declared side (M1 test 53, M2 test 267).
# Expectations come from the contract, never from a kernel run: OPERATOR_DEPTH.en.md:30 (a declared but omitted side
# receives nil and remains unsupplied for required), ARRAY_STORAGE.en.md:21 (an unfilled required place is an error),
# LMX_semantics.en.md:1230 (zero and explicit nil count as supplied values). The value of nil for int is not stated in
# the contract, so program a records its answer.
NIL_CASES = [
    ('f1_nil_a', 'test_left_absence_and_right_identity_are_preserved (nil reading: no required on the omitted side)',
     'OPERATOR_DEPTH.en.md:30: "A declared but omitted side receives nil afresh and remains unsupplied for required." Left is not required, so the call is admitted; the value of nil for int is not stated in the contract, so the answer is recorded',
     'record',
     'Nil:\n    left :int\n    right :int\n    required: right\n    return: int\n    apply:\n        return: left\n    return: int\n    run:\n        return: Nil\\apply(right := 5)\nend: Nil\n'),
    ('f1_nil_b', 'test_left_absence_and_right_identity_are_preserved (required omitted side)',
     'OPERATOR_DEPTH.en.md:30 (remains unsupplied for required) with ARRAY_STORAGE.en.md:21 ("an unfilled required place is an error"): left is required and omitted, so the call is refused',
     'refusal',
     'Nil:\n    left :int\n    right :int\n    required: left\n    return: int\n    apply:\n        return: left\n    return: int\n    run:\n        return: Nil\\apply(right := 5)\nend: Nil\n'),
    ('f1_nil_c', 'test_left_absence_and_right_identity_are_preserved (explicit zero supplies the required side)',
     'LMX_semantics.en.md:1230: "Zero and explicit nil count as supplied values": left := 0 supplies left, so required passes, and the value is 0',
     '0',
     'Nil:\n    left :int\n    right :int\n    required: left\n    return: int\n    apply:\n        return: left\n    return: int\n    run:\n        return: Nil\\apply(left := 0, right := 5)\nend: Nil\n'),
]
