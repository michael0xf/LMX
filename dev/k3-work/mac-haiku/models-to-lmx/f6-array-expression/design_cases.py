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
  'end: F6_T234\n'),
 ('f6_t248',
  'test_fixed_has_no_capacity_but_equal_length_dynamic_remains_dynamic',
  'ARRAY_STORAGE.en.md:237-239: the capacity query returns length for a dynamic instance with no entry',
  '2',
  '# premise: no reserve entry; the program makes no sys.reserve call, and ARRAY_STORAGE.en.md:228 does not '
  'prescribe construction-time reserve for an unspecified axis, so 2 assumes none\n'
  '# the fixed refusals are acceptance sys_fixed_capacity (tools/lmx_dev/acceptance_cases.tsv:1895); '
  'ARRAY_STORAGE.en.md:280 is the View rule and is not used\n'
  'F6_T248:\n'
  '    return: int\n'
  '    run:\n'
  '        d :[]int [1 2]\n'
  '        return: (cast: (int) sys.capacity(d))\n'
  'end: F6_T248\n')]
