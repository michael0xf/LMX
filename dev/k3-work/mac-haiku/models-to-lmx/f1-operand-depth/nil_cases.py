# nil_cases.py (mac-haiku, 27 December 2026; redone after opus and mac-opus, 27 Dec): three programs for an ordinary call
# with an omitted input. The operation is in its own group NmG; its inputs are group fields, which the entry Nm2 does not
# have, so Nm2's run supplies nothing and the call is the one written in run. Expectations come from the contract:
# LMX_semantics.en.md:1603 (required demands explicit input supply on every call; without a permitted source a primitive
# input remains uninitialized), ARRAY_STORAGE.en.md:21 (an unfilled required place is an error), LMX_semantics.en.md:648
# and :1230 (a written numeric 0 is a supplied value). The nil of tests 53 and 267 is given only by a registered operator
# form (LMX_semantics.en.md:648); these programs do not use a registered form.
NIL_CASES = [
    ('f1_nil_a', 'test_left_absence_and_right_identity_are_preserved (ordinary call, required omitted side)',
     'LMX_semantics.en.md:1603: "required demands explicit input supply on every call"; ARRAY_STORAGE.en.md:21: "an unfilled required place is an error": left is required and omitted, so the call is refused',
     'refusal',
     'NmG:\n    left :int\n    right :int\n    required: left\n    return: int\n    apply:\n        return: left\nNm2:\n    return: int\n    run:\n        return: NmG\\apply(right := 5)\nend: Nm2\n'),
    ('f1_nil_b', 'test_left_absence_and_right_identity_are_preserved (ordinary call, omitted side without required)',
     'LMX_semantics.en.md:1603: "If no permitted source supplies a value, a primitive input remains uninitialized": left is omitted and not required; the contract does not say what reading it gives, so the answer is recorded',
     'record',
     'NmG:\n    left :int\n    right :int\n    return: int\n    apply:\n        return: left\nNm2:\n    return: int\n    run:\n        return: NmG\\apply(right := 5)\nend: Nm2\n'),
    ('f1_nil_c', 'test_left_absence_and_right_identity_are_preserved (ordinary call, explicit zero supplies the required side)',
     'LMX_semantics.en.md:648: "A written numeric 0 is a supplied value"; LMX_semantics.en.md:1230: "Zero and explicit nil count as supplied values": left := 0 supplies left, so required passes and the answer is 0',
     '0',
     'NmG:\n    left :int\n    right :int\n    required: left\n    return: int\n    apply:\n        return: left\nNm2:\n    return: int\n    run:\n        return: NmG\\apply(left := 0, right := 5)\nend: Nm2\n'),
]
