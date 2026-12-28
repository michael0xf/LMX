# cover_cases.py (mac-haiku, M6 lines 234 and 248 (27 Dec 2026): the programs that cover the uncovered LMX-visible parts of the two tests (workflow wf_bc806ae5-ccc: design, then refutation; the refutation fixes are applied; f6_c234c dropped: sys.storage is written in no working program)).
# Expectations come from the contract sentences and the host lines named in each derivation, never from a kernel run.
COVER_CASES = [('f6_c234a',
  'test_whole_array_assignment_copies_elements_without_rebinding',
  'Host lines 238 (alias = target), 241 (the destination is the instance the alias addresses) and 242 '
  '(assertEqual(alias.values(), [5, 6, 7, 8])): docs/spec/ARRAY_STORAGE.en.md:347-349 (the assignment '
  'preserves destination identity; the source remains its own instance). After target := source the four '
  'comparisons are true: 1 + 2 + 4 + 8 = 15. Each comparison is wrapped in (cast: (int) ...) as in f5_c384a '
  'and f5_c394c.',
  '15',
  'F6_C234A:\n'
  '    return: int\n'
  '    run:\n'
  '        target :[2][2]int [[1 2] [3 4]]\n'
  '        source :[2][2]int [[5 6] [7 8]]\n'
  '        alias :@[]int @target\n'
  '        target := source\n'
  '        return: (cast: (int) (alias[0] = 5)) + (cast: (int) (alias[1] = 6)) * 2 + (cast: (int) (alias[2] '
  '= 7)) * 4 + (cast: (int) (alias[3] = 8)) * 8\n'
  'end: F6_C234A\n'),
 ('f6_c234b',
  'test_whole_array_assignment_copies_elements_without_rebinding',
  'Host line 236 (rank-two construction with shape (2, 2)) and lines 240 and 244 (target.length in the '
  'snapshot, equal before and after): docs/spec/ARRAY_STORAGE.ru.md:224 (fixed storage for the product of '
  'the lengths, 2 * 2). The length after the assignment is 4.',
  '4',
  'F6_C234B:\n'
  '    return: int\n'
  '    run:\n'
  '        target :[2][2]int [[1 2] [3 4]]\n'
  '        source :[2][2]int [[5 6] [7 8]]\n'
  '        target := source\n'
  '        return: (cast: (int) length(target))\n'
  'end: F6_C234B\n'),
 ('f6_c234d',
  'test_whole_array_assignment_copies_elements_without_rebinding',
  'Host lines 240 and 244 (target.capacity): the destination is fixed, so a capacity query on it is refused '
  'before and after the assignment (docs/spec/ARRAY_STORAGE.en.md:243; docs/spec/LMX_grammar.en.md:1616: a '
  'fixed-size array has no separate capacity). The form is that of f5_c032b.',
  'refusal',
  'F6_C234D:\n'
  '    return: int\n'
  '    run:\n'
  '        target :[2][2]int [[1 2] [3 4]]\n'
  '        source :[2][2]int [[5 6] [7 8]]\n'
  '        target := source\n'
  '        return: (cast: (int) sys.capacity(target))\n'
  'end: F6_C234D\n'),
 ('f6_c234e',
  'test_whole_array_assignment_copies_elements_without_rebinding',
  'Host lines 237 (source), 245 (the write source[0][0] := 99 after the assignment) and 246 '
  '(assertEqual(target.values(), [5, 6, 7, 8])): docs/spec/ARRAY_STORAGE.en.md:347-349 (the assignment '
  'copies the elements; the source remains its own instance). The write does not reach the destination; all '
  'four comparisons are true: 1 + 2 + 4 + 8 = 15.',
  '15',
  'F6_C234E:\n'
  '    return: int\n'
  '    run:\n'
  '        target :[2][2]int [[1 2] [3 4]]\n'
  '        source :[2][2]int [[5 6] [7 8]]\n'
  '        target := source\n'
  '        source[0][0] := 99\n'
  '        return: (cast: (int) (target[0][0] = 5)) + (cast: (int) (target[0][1] = 6)) * 2 + (cast: (int) '
  '(target[1][0] = 7)) * 4 + (cast: (int) (target[1][1] = 8)) * 8\n'
  'end: F6_C234E\n'),
 ('f6_c248a',
  'test_fixed_has_no_capacity_but_equal_length_dynamic_remains_dynamic',
  'Host line 253 (the capacity query of a fixed Array is refused) with the premise of lines 251-252 (a fixed '
  'instance): docs/spec/ARRAY_STORAGE.en.md:243 (the implicit sys.capacity arena names a fixed Array as an '
  'error); docs/spec/LMX_grammar.en.md:1616 (a fixed-size array has no separate capacity). The form is that '
  'of f5_c032b.',
  'refusal',
  'F6_C248A:\n'
  '    return: int\n'
  '    run:\n'
  '        fx :[2]int [1 2]\n'
  '        return: (cast: (int) sys.capacity(fx))\n'
  'end: F6_C248A\n'),
 ('f6_c248b',
  'test_fixed_has_no_capacity_but_equal_length_dynamic_remains_dynamic',
  'Host line 255 (the capacity query of the dynamic instance is answered) and the inequality clause of line '
  '256: docs/spec/ARRAY_STORAGE.en.md:230 (for a dynamic Array, capacity >= length). The exact value 2 of '
  'line 256 is not contract-stated (docs/spec/ARRAY_STORAGE.en.md:228; :807-808: a new dynamic instance may '
  'choose capacity equal to length) and is not programmed. The program returns 1 when the capacity is at '
  'least the length.',
  '1',
  'F6_C248B:\n'
  '    return: int\n'
  '    run:\n'
  '        d :[]int [1 2]\n'
  '        if: sys.capacity(d) >= length(d)\n'
  '            return: 1\n'
  '        return: 0\n'
  'end: F6_C248B\n')]
