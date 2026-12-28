# design_cases.py (mac-haiku, 27 December 2026): design pass (workflow wmtqsjeb8), verified by its verifier: rows
# (name, host test, contract, expected, program); the header comes from the generator of this folder.
DESIGN_CASES = [('f6_t234',
  'test_whole_array_assignment_copies_elements_without_rebinding',
  'ARRAY_STORAGE.en.md:346-349: the assignment copies elements into the destination and keeps its identity; '
  'the source stays its own instance; alias[0] is 5',
  '5',
  'F6_T234:\n'
  '    return: int\n'
  '    run:\n'
  '        target :[3]int [1 2 3]\n'
  '        source :[3]int [5 6 7]\n'
  '        alias :@[]int @target\n'
  '        target := source\n'
  '        source[0] := 99\n'
  '        return: alias[0]\n'
  'end: F6_T234\n')]
