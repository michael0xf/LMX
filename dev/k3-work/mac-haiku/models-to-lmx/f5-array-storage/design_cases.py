# design_cases.py (mac-haiku, 27 December 2026): the M5 programs of the design pass (workflow wmtqsjeb8),
# verified by the verifier of the same pass: f5_t327 dropped (DATA form only), f5_t214 fixed as the verifier advised
# (m[0][3] instead of m[2][0]; expected 3). Expectations are the design's, not kernel output. Rows: (name, host test,
# contract, expected, program). The comment lines INTERPRETER-ONLY and FORM-RISK are kept in design_flags.tsv.
DESIGN_CASES = [('f5_t022',
  'test_array_declaration_without_initializer_has_an_instance_value',
  'ARRAY_STORAGE.ru.md:5 (the declaration invents no empty array); ARRAY_STORAGE.ru.md:225 (dynamic when an '
  'axis is unspecified)',
  '30',
  'F5_T022:\n'
  '    return: int\n'
  '    run:\n'
  '        v :[]int\n'
  '        w :[]int\n'
  '        if: length(v) != 0\n'
  '            return: 1\n'
  '        sys.resize(v, 3)\n'
  '        if: length(v) != 3\n'
  '            return: 2\n'
  '        return: (cast: (int) length(v)) * 10 + (cast: (int) length(w))\n'
  'end: F5_T022\n'),
 ('f5_t032',
  'test_fixed_declaration_allocates_slots_without_invented_zero_fill',
  'ARRAY_STORAGE.ru.md:138 (storage of ten elements, fixed, no capacity); the name is arr, not var, because '
  'no working program declares var',
  '1010',
  'F5_T032:\n'
  '    return: int\n'
  '    run:\n'
  '        arr :[2][5]int [[1 2 3 4 5] [6 7 8 9 10]]\n'
  '        return: (cast: (int) length(arr)) * 100 + arr[1][4]\n'
  'end: F5_T032\n'),
 ('f5_t043',
  'test_fixed_zero_extent_still_has_a_descriptor_and_no_capacity',
  'ARRAY_STORAGE.ru.md:224 (a zero-volume value has an instance descriptor); ARRAY_STORAGE.ru.md:647 (an '
  'explicit [2][0][3]int keeps its empty shape)',
  '0',
  'F5_T043:\n'
  '    return: int\n'
  '    run:\n'
  '        z :[2][0][3]int\n'
  '        return: (cast: (int) length(z))\n'
  'end: F5_T043\n'),
 ('f5_t104',
  'test_pointer_rhs_is_obtained_once_without_evaluating_a_target',
  'LMX_semantics :1983 obtains the right-hand side once, so take() runs once: calls is 1 and p holds the '
  'address of target (7): 1 * 10 + 7 = 17',
  '17',
  '# ARRAY_STORAGE.ru.md:690 is about initializer elements; the pointer right side is LMX_semantics :1983\n'
  '# forms: number_to_pointer.lm2:7 (return: @int before a member), f5_10 (member counter), '
  'ownership.lm2:535 (pointer := call), pointer_field_address.lm2:13 (@(path)), routed_places.lm2:12 (p '
  ':@int 0)\n'
  'F5_T104:\n'
  '    import: @layout\n'
  '    calls :int 0\n'
  '    target :int 7\n'
  '    return: @int\n'
  '    take:\n'
  '        F5_T104\\calls := F5_T104\\calls + 1\n'
  '        hold :@int @(F5_T104\\target)\n'
  '        return: hold\n'
  '    return: int\n'
  '    run:\n'
  '        p :@int 0\n'
  '        p := F5_T104\\take()\n'
  '        return: F5_T104\\calls * 10 + p@\n'
  'end: F5_T104\n'),
 ('f5_t115',
  'test_numeric_rhs_uses_address_admission_without_target_write_fallback',
  'LMX_semantics :1988 checks the number as an address candidate; :1994 p := address does not store the '
  'integer into the pointed-to cell',
  '81',
  '# x (7) is the pointed-to cell before p := a and must stay 7; p then holds the admitted address of y '
  '(11): 7 * 10 + 11 = 81\n'
  '# not tested: the refused candidate (ProfileError in the test); the contract says a failed check does not '
  'change the interpretation and states no refusal\n'
  '# forms: routed_places.lm2:15-16 (a :size_t (cast: (size_t) p); p := a), deep_pointer.lm2:14 (p1 :@int '
  '@x)\n'
  'F5_T115:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        x :int 7\n'
  '        y :int 11\n'
  '        p :@int @x\n'
  '        q :@int @y\n'
  '        a :size_t (cast: (size_t) q)\n'
  '        p := a\n'
  '        return: x * 10 + p@\n'
  'end: F5_T115\n'),
 ('f5_t139',
  'test_void_pointer_accepts_numeric_addresses_and_zero_by_same_admission',
  'LMX_semantics :1950 a single @ is a void pointer; :2058 void-pointer addresses are raw; :1988 the number '
  'is checked as an address candidate; :1994 address zero is admitted as null',
  '64',
  '# the test asserts NumericAddress(16384) at line 142: 16384 >> 8 = 64; the null read back is 0: answer 64 '
  '+ 0 = 64\n'
  '# not tested: -8 (line 143): the contract does not say whether a negative address is admitted\n'
  '# forms: adm_assign_at_lit.lm2:4-5 (p :@ 0; p := 4; acceptance_cases.tsv:1182), lit_address.lm2:10 (z :@ '
  '0; acceptance_cases.tsv:1433), lit_address_default.lm2:8 (cast read), terra_arena_page_index.lm2:37 (>> '
  '12U)\n'
  'F5_T139:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        p :@ 0\n'
  '        p := 16384\n'
  '        a :int (cast: (int) ((cast: (uintptr_t) p) >> 8U))\n'
  '        p := 0\n'
  '        b :int (cast: (int) (cast: (uintptr_t) p))\n'
  '        return: a + b\n'
  'end: F5_T139\n'),
 ('f5_t150',
  'test_repeated_pointer_depth_preserves_rhs_type_dispatch',
  'LMX_semantics :1970 a pointer to a pointer has depth two, written :@@int here (deep_pointer.lm2:15); '
  ':1987 the admitted address is stored; :2279 postfix @ dereferences',
  '7',
  '# n is the number of the place of inner; it is admitted for outer, so outer@@ reads x through inner: 7 '
  '(test lines 159-160: target stays 7)\n'
  '# not tested: a depth-one pointer value into the depth-two place (ProfileError in the test); the contract '
  'says admitted, not refused\n'
  'F5_T150:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        x :int 7\n'
  '        inner :@int @x\n'
  '        outer :@@int 0\n'
  '        place :@@int @inner\n'
  '        n :size_t (cast: (size_t) place)\n'
  '        outer := n\n'
  '        return: outer@@\n'
  'end: F5_T150\n'),
 ('f5_t166',
  'test_lmx_link_address_has_same_target_value_but_a_distinct_type',
  'ARRAY_STORAGE.ru.md:437-439 (an lmx value points to this structure, not a newly allocated pointer array '
  'or a copy of its header): write 5 through the structure, read 5 through the link; expected 5',
  '5',
  '# not tested: the refusal of a link value in a pointer place (dispositions.tsv note) is not stated in '
  'ARRAY_STORAGE.ru.md\n'
  'f5_t166:\n'
  '    n :int 3\n'
  '    return: int\n'
  '    run:\n'
  '        link :lmx @f5_t166\n'
  '        f5_t166\\n := 5\n'
  '        return: link\\n\n'
  'end: f5_t166\n'),
 ('f5_t180',
  'test_address_of_ordinary_pointer_addresses_its_place',
  "LMX_semantics :1948 @p is the address of the pointer's own place; :2279 prefix @ takes the address of a "
  "variable's place; :1970 depth two",
  '9',
  '# q is @p with depth two; after p := @y, q@@ reads y (9): q addresses the place of p, not of x\n'
  '# forms: deep_pointer.lm2:14-15 (p1 :@int @x; p2 :@@int @p1), routed_places.lm2:14 (p := @x), '
  'deep_pointer.lm2:18 (p4@@@@)\n'
  '# citation note: the array_pointer disposition cites LMX_semantics :1920, which is blank\n'
  'F5_T180:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        x :int 7\n'
  '        y :int 9\n'
  '        p :@int @x\n'
  '        q :@@int @p\n'
  '        p := @y\n'
  '        return: q@@\n'
  'end: F5_T180\n'),
 ('f5_t188',
  'test_pointer_obtained_from_link_writes_existing_array_slots',
  'ARRAY_STORAGE.ru.md:440-441 (writing an existing []@ copies the elements of the source storage into the '
  'destination storage, keeping its descriptor) and :445 (the name is bound to the slot address): the name x '
  'still reaches the slot, which now holds five; expected 5',
  '5',
  'f5_t188:\n'
  '    import: @layout\n'
  '    x :int 3\n'
  '    return: int\n'
  '    run:\n'
  '        link :lmx @f5_t188\n'
  '        slots :@[]@ @f5_t188\n'
  '        five :int 5\n'
  '        src :[]@ [@five]\n'
  '        slots := src\n'
  '        return: link\\x\n'
  'end: f5_t188\n'),
 ('f5_t214',
  'test_existing_final_element_policy_does_not_gain_axis_checks',
  'ARRAY_STORAGE.ru.md:536-537 (a full scalar chain computes one row-major index and checks only the final '
  'element); ARRAY_STORAGE.ru.md:493 (0 to length-1)',
  '3',
  '# m[0][3] is row-major index 0*3+3 = 3, inside 0..5: the final element of the chain is the one checked\n'
  'F5_T214:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[2][3]int [[0 1 2] [3 4 5]]\n'
  '        return: m[0][3]\n'
  'end: F5_T214\n'),
 ('f5_t221a',
  'test_bad_flat_and_partial_coordinate_access, flat index -1',
  'ARRAY_STORAGE.ru.md:493 (arr[k] is one linear index from 0 to length-1); ARRAY_STORAGE.ru.md:531 (an '
  'invalid negative Array index does not become a count from the end)',
  'refusal',
  'F5_T221A:\n    return: int\n    run:\n        m :[2][2][2]int\n        return: m[-1]\nend: F5_T221A\n'),
 ('f5_t221b',
  'test_bad_flat_and_partial_coordinate_access, flat index 8 on eight elements',
  'ARRAY_STORAGE.ru.md:493 (arr[k] is one linear index from 0 to length-1); ARRAY_STORAGE.ru.md:517 (extents '
  '[2,2,2]: flat indexes select one place)',
  'refusal',
  'F5_T221B:\n    return: int\n    run:\n        m :[2][2][2]int\n        return: m[8]\nend: F5_T221B\n'),
 ('f5_t221c',
  'test_bad_flat_and_partial_coordinate_access, partial coordinate list (1, 0) on a rank-3 Array',
  'ARRAY_STORAGE.ru.md:519-520 (a partial scalar coordinate chain gets no hidden view; one linear index or '
  'the full coordinate set is needed)',
  'refusal',
  'F5_T221C:\n    return: int\n    run:\n        m :[2][2][2]int\n        return: m[1][0]\nend: F5_T221C\n'),
 ('f5_t249',
  'test_semicolon_and_grouped_rows_use_one_constructor',
  "ARRAY_STORAGE.ru.md:589-596 (';' ends an anonymous Structure; the nested form gives the same boundary; "
  'the two forms are equal)',
  '66',
  'F5_T249:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][]int [1 2; 3 4; 5 6]\n'
  '        b :[][]int [[1 2] [3 4] [5 6]]\n'
  '        if: length(a) != length(b)\n'
  '            return: 1\n'
  '        if: a[0] != b[0] || a[1] != b[1] || a[2] != b[2] || a[3] != b[3] || a[4] != b[4] || a[5] != b[5]\n'
  '            return: 2\n'
  '        return: (cast: (int) length(a)) * 10 + a[5]\n'
  'end: F5_T249\n'),
 ('f5_t259',
  'test_author_final_forms_have_equal_shape_and_values',
  "ARRAY_STORAGE.ru.md:592-600 (the ';' form and the nested form are equal; flat storage "
  '[1,2,3,1,2,4,1,2,3])',
  '943',
  'F5_T259:\n'
  '    return: int\n'
  '    run:\n'
  '        x :[][]int [1 2 3; 1 2 4; 1 2 3]\n'
  '        y :[][]int [[1 2 3] [1 2 4] [1 2 3]]\n'
  '        if: length(x) != length(y)\n'
  '            return: 1\n'
  '        if: x[0] != y[0] || x[1] != y[1] || x[2] != y[2] || x[3] != y[3] || x[4] != y[4] || x[5] != y[5] '
  '|| x[6] != y[6] || x[7] != y[7] || x[8] != y[8]\n'
  '            return: 2\n'
  '        return: (cast: (int) length(x)) * 100 + x[5] * 10 + x[8]\n'
  'end: F5_T259\n'),
 ('f5_t313',
  'test_inline_singleton_and_typed_reference_leaf_do_not_flatten',
  'ARRAY_STORAGE.ru.md:674-675 (a ready Array initializer keeps ordinary reference identity); '
  'ARRAY_STORAGE.ru.md:691-692 (a ready Array element does not become a stream)',
  '21',
  'F5_T313:\n'
  '    return: int\n'
  '    run:\n'
  '        child :[2]int [10 20]\n'
  '        outer :[]@[]int [@child]\n'
  '        child[1] := 21\n'
  '        if: length(outer) != 1\n'
  '            return: 1\n'
  '        return: outer[0][1]\n'
  'end: F5_T313\n'),
 ('f5_t370',
  'test_one_unknown_extent_is_derived_from_type_and_length',
  'ARRAY_STORAGE.ru.md:696-698 (one remaining size is derived by exact division); ARRAY_STORAGE.ru.md:790 '
  '([][3]int keeps width 3)',
  '66',
  'F5_T370:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2 3 4 5 6]\n'
  '        return: (cast: (int) length(m)) * 10 + m[1][2]\n'
  'end: F5_T370\n'),
 ('f5_t384',
  'test_reserve_entry_is_independent_of_canonical_type',
  'ARRAY_STORAGE.ru.md:231 (the reserve value does not create a new TypeRef); the assignment copies 3 and 4 '
  'into a, so a[0] * 10 + a[1] is 34',
  '34',
  'F5_T384:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[]int [1 2]\n'
  '        b :[]int [3 4]\n'
  '        sys.reserve(b, 8)\n'
  '        a := b\n'
  '        return: a[0] * 10 + a[1]\n'
  'end: F5_T384\n'),
 ('f5_t394',
  'test_dynamic_resize_is_separate_from_element_assignment',
  'ARRAY_STORAGE.ru.md:789 (resize changes length/storage, keeping the instance and TypeRef): sys.resize(a, '
  '4) gives length 4',
  '4',
  'F5_T394:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[]int [1 2]\n'
  '        sys.resize(a, 4)\n'
  '        return: length(a)\n'
  'end: F5_T394\n'),
 ('f5_t405',
  'test_zero_constraints_do_not_invent_unknown_extent',
  'ARRAY_STORAGE.ru.md:718 ([][3]int: [] has length=0 and derivable shape [0,3]): length 0',
  '0',
  'F5_T405:\n    return: int\n    run:\n        z :[][3]int []\n        return: length(z)\nend: F5_T405\n'),
 ('f5_t435',
  'test_explicit_structure_width_is_checked_before_total_count',
  'ARRAY_STORAGE.ru.md:689 and :717: explicit rows that contradict the written width are refused although '
  'the total count 8 fits',
  'refusal',
  'F5_T435:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][2]int [[1 2 3 4] [5 6 7 8]]\n'
  '        return: m[0][0]\n'
  'end: F5_T435\n'),
 ('f5_t441',
  'test_flat_multiline_data_has_no_structure_boundaries',
  'ARRAY_STORAGE.ru.md:104-106: a line break does not set an axis or row boundary; 12 values give shape (4, '
  '3), so m[3][2] is 12',
  '12',
  'F5_T441:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2\n'
  '            3 4 5 6\n'
  '            7 8 9 10 11 12]\n'
  '        return: m[3][2]\n'
  'end: F5_T441\n'),
 ('f5_t449',
  'test_rank_three_complete_and_partial_structure_nesting',
  'ARRAY_STORAGE.ru.md:625 and :681-689: complete nested, flat and mixed groups give the same source-order '
  'stream; a[3][1][1] = 4, b[2][0][1] = 2, c[1][1][0] = 3, so 423',
  '423',
  'F5_T449:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2][2]int [[[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]]]\n'
  '        b :[][2][2]int [[1 2 3 4] [1 2 3 4] [1 2 3 4] [1 2 3 4]]\n'
  '        c :[][2][2]int [[1 2 3 4] [[1 2] [3 4]] [1 2 3 4] [[1 2] [3 4]]]\n'
  '        return: a[3][1][1] * 100 + b[2][0][1] * 10 + c[1][1][0]\n'
  'end: F5_T449\n'),
 ('f5_t475',
  'test_explicit_link_value_copy_shares_existing_descriptor_and_parent',
  'ARRAY_STORAGE.ru.md:805 (an explicitly copied lmx value keeps pointing at the same descriptor) and '
  ':468-469: write 9 through the Structure, read 9 through the copy; expected 9',
  '9',
  'f5_t475:\n'
  '    n :int 7\n'
  '    return: int\n'
  '    run:\n'
  '        first :lmx @f5_t475\n'
  '        second :lmx first\n'
  '        f5_t475\\n := 9\n'
  '        return: second\\n\n'
  'end: f5_t475\n'),
 ('f5_t488',
  'test_lmx_widens_to_raw_pointer_storage_without_replacing_slots',
  'ARRAY_STORAGE.ru.md:436-437 (the storage of the Structure holds the address of each typed value record: '
  'one here) and :439-440 (lmx is admitted into []@ under the ordinary receiving contract): the widened []@ '
  'keeps that one slot; expected 1',
  '1',
  '# not tested: the reverse refusal (an implicit lmx from []@) named in dispositions.tsv is not stated in '
  'ARRAY_STORAGE.ru.md\n'
  'f5_t488:\n'
  '    import: @layout\n'
  '    n :int 5\n'
  '    return: int\n'
  '    run:\n'
  '        link :lmx @f5_t488\n'
  '        raw :[]@ link\n'
  '        return: length(raw)\n'
  'end: f5_t488\n'),
 ('f5_t508',
  'test_slot_replacement_preserves_name_and_new_record_parent',
  'ARRAY_STORAGE.ru.md:451 (in the raw storage of a Structure, replacing a pointer selects another record '
  'and its name) and :445 (the name is bound to the slot address): second reads the new record; expected 21',
  '21',
  'f5_t508:\n'
  '    import: @layout\n'
  '    second :int 20\n'
  '    return: int\n'
  '    run:\n'
  '        slots :@[]@ @f5_t508\n'
  '        replacement :int 21\n'
  '        slots[0] := @replacement\n'
  '        return: f5_t508\\second\n'
  'end: f5_t508\n'),
 ('f5_t522',
  'test_copy_moves_stored_addresses_not_slot_addresses_or_records',
  'ARRAY_STORAGE.ru.md:806-807 (a field copy moves the stored record addresses into the destination slots, '
  'without copying records or changing their parent): a write through the copy is read through the original; '
  'expected 13',
  '13',
  'f5_t522:\n'
  '    import: @layout\n'
  '    x :int 5\n'
  '    y :int 8\n'
  '    return: int\n'
  '    run:\n'
  '        src :[]@ [@x @y]\n'
  '        dst :[]@ src\n'
  '        p :@int dst[0]\n'
  '        p@ := 13\n'
  '        original :@int src[0]\n'
  '        return: original@\n'
  'end: f5_t522\n'),
 ('f5_t538',
  'test_dense_int_and_lmx_array_store_declared_elements_directly',
  'ARRAY_STORAGE.ru.md:429-430: the []int storage is the sequence of declared int values; stored 3, 5, 8 '
  'give 358',
  '358',
  'F5_T538:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[]int [3 5 8]\n'
  '        return: a[0] * 100 + a[1] * 10 + a[2]\n'
  'end: F5_T538\n')]
