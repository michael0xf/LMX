# cover_cases.py (mac-haiku, M3 line 100 (27 Dec 2026): the programs that cover the uncovered LMX-visible parts of test_nested_conditional_and_failure_propagation (workflow wf_bc806ae5-ccc: design, then refutation; the refutation fixes are applied)).
# Expectations come from the contract sentences and the host lines named in each derivation, never from a kernel run.
COVER_CASES = [('f3_c100a',
  'test_nested_conditional_and_failure_propagation',
  "Host line 106: called == ['inner'] (the innermost arm runs once; docs/spec/TERNARY_AND_SLICES.en.md:10: "
  'the selected branch once, the other branch no calls). Host line 105: the nested value on the (0 0) '
  'selection is 30 (docs/spec/examples/expression_slices/README.md:19). Return = calls * 100 + chosen = 1 * '
  '100 + 30 = 130.',
  '130',
  'NestedCountA:\n'
  '    calls :int 0\n'
  '    return: int\n'
  '    yes:\n'
  '        NestedCountA\\calls := NestedCountA\\calls + 1\n'
  '        return: 10\n'
  '    middle:\n'
  '        NestedCountA\\calls := NestedCountA\\calls + 1\n'
  '        return: 20\n'
  '    no:\n'
  '        NestedCountA\\calls := NestedCountA\\calls + 1\n'
  '        return: 30\n'
  '    inner:\n'
  '        return: 0 ? NestedCountA\\middle() : NestedCountA\\no()\n'
  '    run:\n'
  '        first :int 0\n'
  '        chosen :int (first ? NestedCountA\\yes() : NestedCountA\\inner())\n'
  '        return: NestedCountA\\calls * 100 + chosen\n'
  'end: NestedCountA\n'),
 ('f3_c100b',
  'test_nested_conditional_and_failure_propagation',
  'Host line 109 selects the yes arm (condition r(1) = 1); its failure part is f3_t100. Here the claim is '
  'that the other arms make no calls when the yes arm is selected (docs/spec/TERNARY_AND_SLICES.en.md:10). '
  'Selection (1 0) gives 10 (docs/spec/examples/expression_slices/README.md:19). Return = 1 * 100 + 10 = '
  '110.',
  '110',
  'NestedCountB:\n'
  '    calls :int 0\n'
  '    return: int\n'
  '    yes:\n'
  '        NestedCountB\\calls := NestedCountB\\calls + 1\n'
  '        return: 10\n'
  '    middle:\n'
  '        NestedCountB\\calls := NestedCountB\\calls + 1\n'
  '        return: 20\n'
  '    no:\n'
  '        NestedCountB\\calls := NestedCountB\\calls + 1\n'
  '        return: 30\n'
  '    inner:\n'
  '        return: 0 ? NestedCountB\\middle() : NestedCountB\\no()\n'
  '    run:\n'
  '        first :int 1\n'
  '        chosen :int (first ? NestedCountB\\yes() : NestedCountB\\inner())\n'
  '        return: NestedCountB\\calls * 100 + chosen\n'
  'end: NestedCountB\n')]
