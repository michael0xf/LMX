# second_look_cases.py (mac-haiku, 27 December 2026): the programs of the second look at the owed-by-form rows of M5 (the rows named in the tuples)
# (workflow wf_d6ab3f10-91f: a reviewer per group, an adversarial refutation of each proposal; the refutation fixes are applied).
# Every expectation comes from the contract sentences quoted in its derivation, never from a kernel run.
SECOND_LOOK_CASES = [('f5_r166a',
  'test_lmx_link_address_has_same_target_value_but_a_distinct_type',
  "ARRAY_STORAGE.ru.md:436-439: 'Значение lmx указывает на эту структуру' (an lmx value points to this "
  'structure, not a copy of its header); host test lines 170-171 (pointer_value.target is link.value).',
  '5',
  'F5_R166A:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    Box:\n'
  '        n :int 3\n'
  '    Reader:\n'
  '        p :lmx\n'
  '        return: int\n'
  '        read:\n'
  '            return: p\\n\n'
  '    ---\n'
  '    run:\n'
  '        link :lmx @Box\n'
  '        Box\\n := 5\n'
  '        seen :int F5_R166A\\Reader\\read(link)\n'
  '        return: seen\n'
  'end: F5_R166A\n'),
 ('f5_r267a',
  'test_both_unequal_row_forms_diagnose_before_leaf_effects',
  'ARRAY_STORAGE.ru.md:635-637: the declared rank checks the rectangularity of the current regions '
  "('прямоугольность текущих областей'), and a known mismatch is diagnosed before elements are obtained; "
  'host lines 268-276.',
  'refusal',
  'F5_R267A:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][]int [1 2 3; 4 5]\n'
  '        return: a[0]\n'
  'end: F5_R267A\n'),
 ('f5_r267b',
  'test_both_unequal_row_forms_diagnose_before_leaf_effects',
  'ARRAY_STORAGE.ru.md:635-637 (rectangularity of the current regions at the declared rank; known mismatch '
  'diagnosed before elements are obtained); host lines 268-276.',
  'refusal',
  'F5_R267B:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][]int [[1 2 3] [4 5]]\n'
  '        return: a[0]\n'
  'end: F5_R267B\n'),
 ('f5_r289a',
  'test_nested_call_and_literal_semicolons_are_opaque_to_consumer',
  'ARRAY_STORAGE.ru.md:633: characters inside a literal stay its content; host lines 300-301 (the literal '
  "'literal;with:semicolon' is one value).",
  '3',
  'F5_R289A:\n'
  '    return: int\n'
  '    run:\n'
  '        t :[]char "a;b"\n'
  '        return: (cast: (int) length(t))\n'
  'end: F5_R289A\n'),
 ('f5_r289b',
  'test_nested_call_and_literal_semicolons_are_opaque_to_consumer',
  'ARRAY_STORAGE.ru.md:639: each admitted element is obtained once, in source order; host lines 300-302 '
  "(calls == ['f(a;b)']); one get() call gives calls 1, so 1*10 + 1 + 2 = 13.",
  '13',
  'F5_R289B:\n'
  '    calls :int 0\n'
  '    return: int\n'
  '    get:\n'
  '        F5_R289B\\calls := F5_R289B\\calls + 1\n'
  '        return: 1\n'
  '    run:\n'
  '        v :[]int [F5_R289B\\get() 2]\n'
  '        return: F5_R289B\\calls * 10 + v[0] + v[1]\n'
  'end: F5_R289B\n'),
 ('f5_r421a',
  'test_same_anonymous_structures_at_rank_one_and_two',
  "ARRAY_STORAGE.en.md:681-682: at rank one the initializer's anonymous Structures open into one stream in "
  'source order; host lines 431-433 (values 1..8). Length 8 and last element 8 give 8*10 + 8 = 88.',
  '88',
  'F5_R421A:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[]int [[1 2 3] [4 5] [6] [7 8]]\n'
  '        return: (cast: (int) length(a)) * 10 + a[7]\n'
  'end: F5_R421A\n'),
 ('f5_r421b',
  'test_same_anonymous_structures_at_rank_one_and_two',
  'ARRAY_STORAGE.en.md:683: siblings must describe compatible shapes; ARRAY_STORAGE.ru.md:635-637 '
  '(rectangularity at the declared rank); host lines 428-430.',
  'refusal',
  'F5_R421B:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][]int [[1 2 3] [4 5] [6] [7 8]]\n'
  '        return: a[0]\n'
  'end: F5_R421B\n'),
 ('f5_r475a',
  'test_explicit_link_value_copy_shares_existing_descriptor_and_parent',
  'ARRAY_STORAGE.ru.md:805-806: an explicitly copied lmx value keeps referring to the same descriptor; host '
  'lines 482-486 (second.target is structure; named record value 9).',
  '9',
  'F5_R475A:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    Box:\n'
  '        n :int 7\n'
  '    Reader:\n'
  '        p :lmx\n'
  '        return: int\n'
  '        read:\n'
  '            return: p\\n\n'
  '    ---\n'
  '    run:\n'
  '        first :lmx @Box\n'
  '        second :lmx first\n'
  '        Box\\n := 9\n'
  '        seen :int F5_R475A\\Reader\\read(second)\n'
  '        return: seen\n'
  'end: F5_R475A\n'),
 ('f5_r522a',
  'test_copy_moves_stored_addresses_not_slot_addresses_or_records',
  'ARRAY_STORAGE.ru.md:455-457: copy moves the addresses held in the source slots into the destination '
  'slots, not the records; ARRAY_STORAGE.ru.md:806-807 (stored record addresses move into the destination '
  'slots, parent unchanged); host lines 539-540. Expected r@*10 + s@ = 5*10 + 8 = 58.',
  '58',
  'F5_R522A:\n'
  '    import: @layout\n'
  '    x :int 5\n'
  '    y :int 8\n'
  '    return: int\n'
  '    run:\n'
  '        src :[]@ [@x @y]\n'
  '        dst :[]@ src\n'
  '        dst[0] := @y\n'
  '        r :@int src[0]\n'
  '        s :@int dst[0]\n'
  '        return: r@ * 10 + s@\n'
  'end: F5_R522A\n'),
 ('f5_r538a',
  'test_dense_int_and_lmx_array_store_declared_elements_directly',
  'ARRAY_STORAGE.ru.md:429-432: []int stores the elements directly and []lmx stores checked pointers to '
  'existing Structures; host line 544 (dense storage [3, 5, 8]) and line 550 (links.storage[0] is pointer). '
  'd[2] = 8.',
  '8',
  'F5_R538A:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    RecA:\n'
  '        x :int 7\n'
  '    RecB:\n'
  '        x :int 8\n'
  '    run:\n'
  '        d :[]int [3 5 8]\n'
  '        l :[2]lmx [@RecA @RecB]\n'
  '        if: l[0] != @RecA || l[1] != @RecB\n'
  '            return: 1\n'
  '        return: d[2]\n'
  'end: F5_R538A\n')]
