# t469_cases.py (mac-haiku, 27 December 2026): programs for M5 test 469 (test_explicit_groups_cannot_exceed_multidimensional_rank),
# superseded by ARRAY_STORAGE.en.md:679-683 (opus, 27 Dec): the nested groups of the test are admitted, with the stream 1 2 3 4,
# and a real refusal stands beside them. Expectations come from the quoted contract sentences, never from a kernel run.
T469_CASES = [
    ('f5_t469a', 'test_explicit_groups_cannot_exceed_multidimensional_rank (superseded: the element count)',
     'ARRAY_STORAGE.en.md:679-680: at rank one the anonymous Structures of an initializer open into one stream in source order, and at a higher rank a list of child Structures supplies one axis; ARRAY_STORAGE.en.md:83: the same content "produce[s] the same length 6": length(v) is 4',
     '4',
     'F5_T469A:\n    return: int\n    run:\n        v :[][2]int [[[1 2]] [[3 4]]]\n        return: length(v)\nend: F5_T469A\n'),
    ('f5_t469b', 'test_explicit_groups_cannot_exceed_multidimensional_rank (superseded: the value at [1][0])',
     'ARRAY_STORAGE.en.md:679-681: the stream is 1 2 3 4 in source order; the shape is 2 by 2 and the last coordinate varies fastest (ARRAY_STORAGE.en.md:20), so v[1][0] is the third value, 3',
     '3',
     'F5_T469B:\n    return: int\n    run:\n        v :[][2]int [[[1 2]] [[3 4]]]\n        return: v[1][0]\nend: F5_T469B\n'),
    ('f5_t469c', 'test_explicit_groups_cannot_exceed_multidimensional_rank (the real refusal beside it)',
     'ARRAY_STORAGE.en.md:681-683: apply the remaining axis constraints within each child, and exact equality if all the extents are known: the child [1 2 3] has three values where the extent is two, so it is refused',
     'refusal',
     'F5_T469C:\n    return: int\n    run:\n        w :[][2]int [[1 2 3]]\n        return: w[0][0]\nend: F5_T469C\n'),
]
