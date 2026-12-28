# design_cases.py (mac-haiku, 27 December 2026): design pass (workflow wmtqsjeb8), verified by its verifier: rows
# (name, host test, contract, expected, program); the header comes from the generator of this folder.
DESIGN_CASES = [('f3_t100',
  'test_nested_conditional_and_failure_propagation, failure part (lines 107-109)',
  'LMX_semantics.en.md:1795 (propagates to the caller); LMX_semantics.en.md:1813 (a caller provides a '
  "catch); the handler's return is 7 (LMX_semantics.en.md:1867)",
  '7',
  '# one structure: fail is a method inside NestedFailure; forms as in f3_03b and '
  'lmx-dev/kernel-3/tests/throws_in_sum.lm2\n'
  'NestedFailure:\n'
  '    return: int\n'
  '    fail:\n'
  '        throws: ChosenFailure\n'
  '        throw: ChosenFailure()\n'
  '    run:\n'
  '        first :int 1\n'
  '        value :int\n'
  '        value := first ? NestedFailure\\fail() : 0\n'
  '        catch:\n'
  '            ChosenFailure:\n'
  '                return: 7\n'
  '        return: value\n'
  'end: NestedFailure\n')]
