# second_look_cases.py (mac-haiku, 27 December 2026): the programs of the second look at the owed-by-form rows of M3 (the rows named in the tuples)
# (workflow wf_d6ab3f10-91f: a reviewer per group, an adversarial refutation of each proposal; the refutation fixes are applied).
# Every expectation comes from the contract sentences quoted in its derivation, never from a kernel run.
SECOND_LOOK_CASES = [('f3_r022a',
  'test_author_examples',
  '/Users/mtk0xf/nyahska_planet/git/LMX/docs/spec/examples/expression_slices/README.md:12 (001: nums[::2] is '
  '[0 2 4 6]; element 1 is 2). TERNARY_AND_SLICES.ru.md:65 (a slice in VALUE position is a new outer '
  'container), so values[1] is 1. 2*10 + 1 = 21.',
  '21',
  'Sl022a:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[::2]\n'
  '        return: part[1] * 10 + values[1]\n'
  'end: Sl022a\n'),
 ('f3_r022b',
  'test_author_examples',
  'examples README.md:12 and :45 (001: nums[::-1] is [6 5 4 3 2 1 0]; element 1 is 5).',
  '5',
  'Sl022b:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[::-1]\n'
  '        return: part[1]\n'
  'end: Sl022b\n'),
 ('f3_r022c',
  'test_author_examples',
  'examples README.md:12 (001: nums[-3:] is [4 5 6]; element 1 is 5); TERNARY_AND_SLICES.ru.md:51 (an '
  'explicit negative bound counts from the end).',
  '5',
  'Sl022c:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[-3:]\n'
  '        return: part[1]\n'
  'end: Sl022c\n'),
 ('f3_r022d',
  'test_author_examples',
  'examples README.md:12 (001: nums[:-2] is [0 1 2 3 4]; element 1 is 1).',
  '1',
  'Sl022d:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[:-2]\n'
  '        return: part[1]\n'
  'end: Sl022d\n'),
 ('f3_r022e',
  'test_author_examples',
  'examples README.md:12 (001: nums[5:1:-1] is [5 4 3 2]; element 1 is 4).',
  '4',
  'Sl022e:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[5:1:-1]\n'
  '        return: part[1]\n'
  'end: Sl022e\n'),
 ('f3_r022f',
  'test_author_examples',
  'TERNARY_AND_SLICES.ru.md:51 (a positive step selects indices less than stop; the end bound is not '
  'included): start 1, step 2 gives 1, 3, 5; element 1 is 3.',
  '3',
  'Sl022f:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[1:6:2]\n'
  '        return: part[1]\n'
  'end: Sl022f\n'),
 ('f3_r022g',
  'test_author_examples',
  'TERNARY_AND_SLICES.ru.md:51 (an explicit negative bound counts from the end): -4 gives 3 and -1 gives 6, '
  'so indices 3, 4, 5; element 1 is 4. Consistent with examples README.md:12 (nums[-3:] is [4 5 6]; '
  'nums[:-2] is [0..4]).',
  '4',
  'Sl022g:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[-4:-1]\n'
  '        return: part[1]\n'
  'end: Sl022g\n'),
 ('f3_r053a',
  'test_omitted_stop_is_not_minus_one',
  'examples README.md:13 (002: nums[::-1] is [6 5 4 3 2 1 0]; element 0 is 6).',
  '6',
  'Sl053a:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[::-1]\n'
  '        return: part[0]\n'
  'end: Sl053a\n'),
 ('f3_r053b',
  'test_omitted_stop_is_not_minus_one',
  'examples README.md:13 (002: nums[:-1:-1] is []); TERNARY_AND_SLICES.ru.md:58 (an omitted stop with a '
  'negative step differs from an explicit -1).',
  '5',
  'Sl053b:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        part :[]int values[:-1:-1]\n'
  '        return: 5 + (cast: (int) length(part))\n'
  'end: Sl053b\n'),
 ('f3_r053c',
  'test_omitted_stop_is_not_minus_one',
  'TERNARY_AND_SLICES.ru.md:56 (default start length-1 = -1, default stop -1 excluded) and :221-222 '
  '(clipping interval [-1, N-1] = [-1, -1] for N = 0): no index is selected, so the length is 0.',
  '5',
  'Sl053c:\n'
  '    return: int\n'
  '    run:\n'
  '        values :[0]int []\n'
  '        part :[]int values[::-1]\n'
  '        return: 5 + (cast: (int) length(part))\n'
  'end: Sl053c\n'),
 ('f3_r085a',
  'test_only_selected_arm_runs_once',
  'examples README.md:6-7 (the condition is evaluated once, then only the selected branch); '
  "TERNARY_AND_SLICES.ru.md:189 (the selected value's identity is kept), so the result is 23; calls are the "
  'condition and the else arm, 2; 23*10 + 2 = 232.',
  '232',
  'Cond085:\n'
  '    calls :int 0\n'
  '    return: int\n'
  '    cond:\n'
  '        Cond085\\calls := Cond085\\calls + 1\n'
  '        return: 0\n'
  '    yes:\n'
  '        Cond085\\calls := Cond085\\calls + 1\n'
  '        return: 17\n'
  '    no:\n'
  '        Cond085\\calls := Cond085\\calls + 1\n'
  '        return: 23\n'
  '    run:\n'
  '        chosen :int (Cond085\\cond() ? Cond085\\yes() : Cond085\\no())\n'
  '        return: chosen * 10 + Cond085\\calls\n'
  'end: Cond085\n'),
 ('f3_r111a',
  'test_bounds_evaluate_in_order_and_reacquire_length',
  'TERNARY_AND_SLICES.ru.md:60 and :196: each present start, stop and step is obtained once, so three calls.',
  '3',
  'Bnd111:\n'
  '    calls :int 0\n'
  '    return: int\n'
  '    start:\n'
  '        Bnd111\\calls := Bnd111\\calls + 1\n'
  '        return: 0\n'
  '    stop:\n'
  '        Bnd111\\calls := Bnd111\\calls + 1\n'
  '        return: 3\n'
  '    step:\n'
  '        Bnd111\\calls := Bnd111\\calls + 1\n'
  '        return: 1\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        s :[]int values[Bnd111\\start():Bnd111\\stop():Bnd111\\step()]\n'
  '        return: Bnd111\\calls\n'
  'end: Bnd111\n'),
 ('f3_r149a',
  'test_admission_stops_later_bound_effects',
  'TERNARY_AND_SLICES.ru.md:201-202: the error of one bound stops the effects of the bounds not yet '
  'evaluated, so later() does not run and calls is 0; the handler value is 7 + 0*100 = 7 (the catch shape of '
  'f3_t100.lm2).',
  '107',
  'Bnd149:\n'
  '    calls :int 0\n'
  '    return: int\n'
  '    fail:\n'
  '        throws: NotNow\n'
  '        Bnd149\\calls := Bnd149\\calls + 1\n'
  '        throw: NotNow()\n'
  '    later:\n'
  '        return: 1\n'
  '    run:\n'
  '        values :[7]int [0 1 2 3 4 5 6]\n'
  '        s :[]int values[Bnd149\\fail():Bnd149\\later()]\n'
  '        catch:\n'
  '            NotNow:\n'
  '                return: 7 + Bnd149\\calls * 100\n'
  '        return: 0\n'
  'end: Bnd149\n'),
 ('f3_r169a',
  'test_structural_colon_context',
  'examples README.md:20 (009: flag 1 gives [1 3 5]); checksum 1*100 + 3*10 + 5 = 135.',
  '135',
  'Bound169a:\n'
  '    return: int\n'
  '    run:\n'
  '        flag :int 1\n'
  '        nums :[7]int [0 1 2 3 4 5 6]\n'
  '        s :[]int nums[flag ? 1 : 2:6:2]\n'
  '        return: s[0] * 100 + s[1] * 10 + s[2]\n'
  'end: Bound169a\n'),
 ('f3_r169b',
  'test_structural_colon_context',
  'examples README.md:20 (009: flag 0 gives [2 4]); 2*10 + 4 = 24.',
  '24',
  'Bound169b:\n'
  '    return: int\n'
  '    run:\n'
  '        flag :int 0\n'
  '        nums :[7]int [0 1 2 3 4 5 6]\n'
  '        s :[]int nums[flag ? 1 : 2:6:2]\n'
  '        return: s[0] * 10 + s[1]\n'
  'end: Bound169b\n')]
