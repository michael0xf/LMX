# cover_cases.py (mac-haiku, 27 December 2026): the programs that cover the uncovered LMX-visible assertions of the M5 rows
# (opus: one small program for each assertion, or one program that answers a number made of several). Designed by workflow
# wer2192eh (design, then refutation); the refutation fixes are applied (text and expectation); the dropped ones are listed below.
# Expectations come from the contract sentences and the host lines named in each derivation, never from a kernel run.
# dropped by the refutation: f5_c249a, f5_c249b, f5_c522b, f5_c538a
COVER_CASES = [('f5_c022a',
  'test_array_declaration_without_initializer_has_an_instance_value',
  'ARRAY_STORAGE.ru.md:227 (dynamic Array: capacity >= length) and html/LMX_semantics.en.md:2169 (capacity '
  'is at least length; sys.capacity returns its current value); ARRAY_STORAGE.ru.md:233-234 (sys.capacity '
  'applies to a dynamic Array; without a separate reserve record it reads the length). Host line 30 '
  'self.assertEqual(first.value.capacity_value(), 0) is not programmed: the contract gives only >=, and the '
  'exact 0 is the host default. Length 0 comes from host line 28 and f5_t022. Expected 1: 0 >= 0 holds, so '
  'the cast gives 1.',
  '1',
  'F5_C022A:\n'
  '    return: int\n'
  '    run:\n'
  '        v :[]int\n'
  '        return: sys.capacity(v) >= length(v)\n'
  'end: F5_C022A\n'),
 ('f5_c032a',
  'test_fixed_declaration_allocates_slots_without_invented_zero_fill',
  'Host line 35 self.assertEqual((record.value.length, record.value.shape), (6, (2, 3))). Length: '
  'ARRAY_STORAGE.ru.md:224 (fixed storage for the product of the lengths, 2 x 3 = 6). Shape: '
  'html/LMX_semantics.en.md:2187 (in shape [2,3], coordinate [0,3] has index 3 and selects the same element '
  'as [1,0]); html/LMX_semantics.en.md:2056 (row-major, last index varies fastest). The value written at '
  '[1][0] is read back at [0][3]. Expected: 6 x 10 + 7 = 67. The write-before-read follows the convention of '
  'src/tests/array_two_axes_index.lm2 (each check writes its cells first), so no unwritten slot is read.',
  '67',
  'F5_C032A:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[2][3]int\n'
  '        m[1][0] := 7\n'
  '        return: (cast: (int) length(m)) * 10 + m[0][3]\n'
  'end: F5_C032A\n'),
 ('f5_c032b',
  'test_fixed_declaration_allocates_slots_without_invented_zero_fill',
  'Host line 39 with self.assertRaises(ShapeDiagnostic): record.value.capacity_value(). '
  'ARRAY_STORAGE.ru.md:233-235 (no capacity query on a fixed Array); ARRAY_STORAGE.ru.md:237 (sys.capacity '
  'on a fixed Array is an error); ARRAY_STORAGE.ru.md:224 (fixed: capacity and capacity record absent, host '
  'lines 37-38); html/LMX_semantics.en.md:2368 (fixed Arrays have no capacity).',
  'refusal',
  'F5_C032B:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[2][3]int\n'
  '        return: (cast: (int) sys.capacity(m))\n'
  'end: F5_C032B\n'),
 ('f5_c032c',
  'test_fixed_declaration_allocates_slots_without_invented_zero_fill',
  'Host line 40 with self.assertRaises(ShapeDiagnostic): record.value.reserve(12). ARRAY_STORAGE.ru.md:237 '
  '(a fixed Array in sys.reserve is an error); ARRAY_STORAGE.ru.md:233 (sys.capacity and sys.reserve apply '
  'to dynamic Arrays); html/LMX_semantics.en.md:2168 (sys.capacity and sys.reserve do not apply to a fixed '
  'instance).',
  'refusal',
  'F5_C032C:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[2][3]int\n'
  '        sys.reserve(m, 12)\n'
  '        return: 1\n'
  'end: F5_C032C\n'),
 ('f5_c032d',
  'test_fixed_declaration_allocates_slots_without_invented_zero_fill',
  'Host line 41 with self.assertRaises(ShapeDiagnostic): record.value.resize(12); host line 34 '
  'self.assertTrue(record.value.fixed) is shown only by this refusal. ARRAY_STORAGE.ru.md:236-237 (the '
  'length of a fixed Array cannot be changed by resize); ARRAY_STORAGE.ru.md:230-231 (fixedness is decided '
  'by the full TYPE); html/LMX_semantics.en.md:2171 (resize does not turn fixed storage into dynamic '
  'storage).',
  'refusal',
  'F5_C032D:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[2][3]int\n'
  '        sys.resize(m, 12)\n'
  '        return: 1\n'
  'end: F5_C032D\n'),
 ('f5_c043a',
  'test_fixed_zero_extent_still_has_a_descriptor_and_no_capacity',
  'Host line 46 self.assertTrue(record.value.fixed) for the declaration of host line 44. '
  'ARRAY_STORAGE.ru.md:224 (all axes explicit: fixed, and a zero-volume value still has a descriptor); '
  'ARRAY_STORAGE.ru.md:230-231 (fixedness is decided by the full TYPE; [2][0][3]int is fully specified, see '
  'ARRAY_STORAGE.ru.md:646-648); ARRAY_STORAGE.ru.md:236-237 (the length of a fixed Array cannot change by '
  'resize); html/LMX_semantics.en.md:2168 (zero extents included; the length is immutable).',
  'refusal',
  'F5_C043A:\n'
  '    return: int\n'
  '    run:\n'
  '        z :[2][0][3]int\n'
  '        sys.resize(z, 1)\n'
  '        return: 1\n'
  'end: F5_C043A\n'),
 ('f5_c043b',
  'test_fixed_zero_extent_still_has_a_descriptor_and_no_capacity',
  'Host line 48 with self.assertRaises(ShapeDiagnostic): record.value.capacity_value(). '
  'ARRAY_STORAGE.ru.md:224 (fixed zero-volume value: capacity and capacity record absent); '
  'ARRAY_STORAGE.ru.md:237 (sys.capacity on a fixed Array is an error); html/LMX_semantics.en.md:2168 (zero '
  'extents included; no capacity).',
  'refusal',
  'F5_C043B:\n'
  '    return: int\n'
  '    run:\n'
  '        z :[2][0][3]int\n'
  '        return: (cast: (int) sys.capacity(z))\n'
  'end: F5_C043B\n'),
 ('f5_c043c',
  'test_fixed_zero_extent_still_has_a_descriptor_and_no_capacity',
  'Host line 47 self.assertEqual(record.value.shape, (2, 0, 3)). ARRAY_STORAGE.ru.md:342 (assignment to an '
  'existing Array checks the ordinary exact match of shape before it copies); ARRAY_STORAGE.ru.md:646-648 '
  '(an explicit left type such as [2][0][3]int keeps the form of the empty value). Equal shapes are '
  'admitted, so the program reaches return: 1.',
  '1',
  'F5_C043C:\n'
  '    return: int\n'
  '    run:\n'
  '        z :[2][0][3]int\n'
  '        w :[2][0][3]int\n'
  '        z := w\n'
  '        return: 1\n'
  'end: F5_C043C\n'),
 ('f5_c043d',
  'test_fixed_zero_extent_still_has_a_descriptor_and_no_capacity',
  'Host line 47 (the shape claim). ARRAY_STORAGE.ru.md:342 (assignment to an existing Array checks the exact '
  'match of shape); ARRAY_STORAGE.ru.md:340 (table row: [3][2]int into [2][3]int is a refusal, the order and '
  'the axis limits differ). Precedent: f5_04, the same refusal class, refused in words on both roads '
  '(rows-227-27dec.tsv). Applied to zero extents by the same exact-match rule.',
  'refusal',
  'F5_C043D:\n'
  '    return: int\n'
  '    run:\n'
  '        z :[2][0][3]int\n'
  '        v :[3][0][2]int\n'
  '        z := v\n'
  '        return: 1\n'
  'end: F5_C043D\n'),
 ('f5_c115a',
  'test_numeric_rhs_uses_address_admission_without_target_write_fallback',
  'Host L130: with assertRaises(ProfileError) around pointer.assign_obtained(24576). Contract: '
  'html/LMX_semantics_guide.en.md:1093 (for a typed pointer, satisfies checks the address and the type of '
  'the value at it); :1095 (if satisfies rejects the address, the assignment fails and nothing is written '
  'through it); docs/spec/ARRAY_STORAGE.ru.md:478 (refusal of address admission does not switch the '
  'operation to writing the number into the pointee); html/LMX_semantics.en.md:227 (converting 1.5 to i32 '
  'needs an explicit rule, so a double is not admitted as int). Kind interpreter: html/LMX_semantics.en.m',
  'refusal',
  'F5_C115A:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        y :int 11\n'
  '        d :double 1.5\n'
  '        dp :@double @d\n'
  '        p :@int @y\n'
  '        a :size_t (cast: (size_t) dp)\n'
  '        p := a\n'
  '        return: p@\n'
  'end: F5_C115A\n'),
 ('f5_c115b',
  'test_numeric_rhs_uses_address_admission_without_target_write_fallback',
  'Host L134-L136: pointer.assign_obtained(0); assertIsNone(pointer.value); assertEqual(accepted.value, 11). '
  'Contract: html/LMX_semantics.en.md:1994 (zero is admitted as null through the same mechanism, so p := 0 '
  'needs no special rule; a number does not store into the pointed-to cell); '
  'docs/spec/ARRAY_STORAGE.ru.md:478 (zero is admitted by the same address contract and resets the pointer); '
  'html/LMX_semantics.en.md:2031 (p := 0 sets null); html/LMX_semantics_guide.en.md:1087-1091 (the same '
  'form: p :@int, then p := 0). Null is the admitted address zero (1994), so its integer readback is 0. y '
  'keeps ',
  '11',
  'F5_C115B:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        y :int 11\n'
  '        p :@int @y\n'
  '        p := 0\n'
  '        z :int (cast: (int) (cast: (size_t) p))\n'
  '        return: y + z\n'
  'end: F5_C115B\n'),
 ('f5_c139a',
  'test_void_pointer_accepts_numeric_addresses_and_zero_by_same_admission',
  'Host L141-L142: pointer.assign_obtained(16384); assertEqual(pointer.value, NumericAddress(16384)). '
  'Contract: html/LMX_semantics_guide.en.md:1093 (the number denotes an address, not an int value to store); '
  'docs/spec/ARRAY_STORAGE.ru.md:476 (a numeric RHS is an address candidate, and bare @ accepts numeric '
  'addresses); html/LMX_semantics.en.md:1987 (the admitted address is stored in the pointer place). So the '
  "readback is exactly 16384. The expected 2 is this program's own pass code (it returns 1 when a differs), "
  'not a contract value.',
  '2',
  'F5_C139A:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        p :@ 0\n'
  '        p := 16384\n'
  '        a :int (cast: (int) (cast: (uintptr_t) p))\n'
  '        if: a != 16384\n'
  '            return: 1\n'
  '        return: 2\n'
  'end: F5_C139A\n'),
 ('f5_c139b',
  'test_void_pointer_accepts_numeric_addresses_and_zero_by_same_admission',
  'Host L143: pointer.assign_obtained(-8) with no refusal. Contract: docs/spec/ARRAY_STORAGE.ru.md:476 (bare '
  '@ accepts all numeric addresses); html/LMX_semantics_guide.en.md:1093 (bare @ also accepts numeric '
  'addresses); html/LMX_semantics.en.md:1178 (bare @ is the universal pointer type). The earlier disposition '
  'and journal said the contract is silent on -8; these lines state admission for bare @. The value 7 is '
  "this program's own pass code, reached only if the admission completes.",
  '7',
  'F5_C139B:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        p :@ 0\n'
  '        p := -8\n'
  '        return: 7\n'
  'end: F5_C139B\n'),
 ('f5_c139c',
  'test_void_pointer_accepts_numeric_addresses_and_zero_by_same_admission',
  "Host L147-L148: pointer.assign_obtained(PointerValue(pointer_type('int'), ArenaValue('int', 5))); "
  'assertEqual(pointer.value.value, 5). Contract: html/LMX_semantics_guide.en.md:1085 (an ordinary pointer '
  'on the right supplies its stored address); html/LMX_semantics.en.md:1178 (bare @ is the universal pointer '
  'type, distinct from a pointer to nothing); :1987 (the admitted address is stored in the pointer place); '
  ':1962 (a pointer value is the address stored; @ptr@ returns the stored pointer). The address stored in p '
  "equals q's address, and the target value is q@ = 5 (v :int 5 by declaration). The p",
  '5',
  'F5_C139C:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        v :int 5\n'
  '        q :@int @v\n'
  '        p :@ 0\n'
  '        p := q\n'
  '        a :int (cast: (int) (cast: (uintptr_t) p))\n'
  '        b :int (cast: (int) (cast: (size_t) q))\n'
  '        if: a != b\n'
  '            return: 1\n'
  '        return: q@\n'
  'end: F5_C139C\n'),
 ('f5_c150a',
  'test_repeated_pointer_depth_preserves_rhs_type_dispatch',
  'Host L158 (outer.assign_obtained(address), which resolves to the place of inner) and L160 '
  '(assertIs(outer.value, inner)). Contract: html/LMX_semantics.en.md:1970 (a pointer to a pointer has depth '
  "two); :1948 (@ptr is the address of that pointer's own place); :1962 (@ptr passes the place address, "
  '@ptr@ returns the value stored there); :1987 (the admitted address is stored in the pointer place); :2279 '
  "(postfix @ dereferences). outer@ is inner's current value, so outer@@ reads the current target of inner: "
  'y = 9 after inner := @y (y :int 9 by declaration).',
  '9',
  'F5_C150A:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        x :int 7\n'
  '        y :int 9\n'
  '        inner :@int @x\n'
  '        outer :@@int 0\n'
  '        place :@@int @inner\n'
  '        n :size_t (cast: (size_t) place)\n'
  '        outer := n\n'
  '        inner := @y\n'
  '        return: outer@@\n'
  'end: F5_C150A\n'),
 ('f5_c150b',
  'test_repeated_pointer_depth_preserves_rhs_type_dispatch',
  'Host L161-L162: with assertRaises(ProfileError): outer.assign_obtained(PointerValue(inner.type, target)). '
  'Contract: html/LMX_semantics_guide.en.md:1085 (an ordinary pointer on the right supplies its stored '
  'address); :1093 (for a typed pointer, satisfies checks the address and the type of the value at it: here '
  'an int, not a pointer to int); :1095 (if satisfies rejects the address, the assignment fails); '
  'docs/spec/ARRAY_STORAGE.ru.md:482 (repeated depth keeps the full requirement of the receiving pointer); '
  'html/LMX_semantics.en.md:2437 (a failed assignment creates no field and changes no pointer',
  'refusal',
  'F5_C150B:\n'
  '    import: @layout\n'
  '    return: int\n'
  '    run:\n'
  '        x :int 7\n'
  '        inner :@int @x\n'
  '        outer :@@int 0\n'
  '        outer := inner\n'
  '        return: 1\n'
  'end: F5_C150B\n'),
 ('f5_c214a',
  'test_existing_final_element_policy_does_not_gain_axis_checks',
  'Host lines 219-220: with self.assertRaises(ShapeDiagnostic): and scalar_offset(source, (2, 0)). '
  'ARRAY_STORAGE.ru.md:493 (arr[k] is one linear index from 0 to length-1); ARRAY_STORAGE.ru.md:537-539 (one '
  'row-major index is computed and only the final element is checked); html/LMX_semantics.en.md:2187 (index '
  '6 of shape [2,3] fails with the implicit interpreter failure); html/LMX_semantics.en.md:3579 (the '
  'interpreter checks access; native L2 adds no check). Flat index 2 x 3 + 0 = 6, outside 0..5.',
  'refusal',
  'F5_C214A:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[2][3]int [[0 1 2] [3 4 5]]\n'
  '        return: m[2][0]\n'
  'end: F5_C214A\n'),
 ('f5_c259a',
  'test_author_final_forms_have_equal_shape_and_values',
  'Refusal (diagnosed missing geometry), not a value. docs/spec/ARRAY_STORAGE.en.md:723-725: for an [][]int '
  "value 'even a former rectangular initializer does not prove which pair of extents it had. Missing "
  'necessary information is diagnosed at that consuming operation, while flat reads/writes/traversals remain '
  "available.' docs/spec/ARRAY_STORAGE.ru.md:524-527: a multidimensional access takes its sizes from TYPE "
  'and length; rank alone does not give unknown strides; initializer rows are not runtime evidence; flat '
  'arr[k] stays available. ARRAY_STORAGE.ru.md:715: TYPE stays [][]int with unspecified d',
  'refusal',
  'F5_C259A:\n'
  '    return: int\n'
  '    run:\n'
  '        x :[][]int [1 2 3; 1 2 4; 1 2 3]\n'
  '        return: x[1][2]\n'
  'end: F5_C259A\n'),
 ('f5_c259b',
  'test_author_final_forms_have_equal_shape_and_values',
  "Same diagnosis for the rectangular form. docs/spec/ARRAY_STORAGE.en.md:723-724: 'even a former "
  "rectangular initializer does not prove which pair of extents it had'. "
  'docs/spec/ARRAY_STORAGE.ru.md:726-728 says the same in Russian (the [][]int sentence). '
  'ARRAY_STORAGE.ru.md:715: TYPE stays [][]int with unspecified dimensions for rectangular rows. Host line '
  '266: assertEqual((first.shape, first.values()), (second.shape, second.values())).',
  'refusal',
  'F5_C259B:\n'
  '    return: int\n'
  '    run:\n'
  '        y :[][]int [[1 2 3] [1 2 4] [1 2 3]]\n'
  '        return: y[1][2]\n'
  'end: F5_C259B\n'),
 ('f5_c370a',
  'test_one_unknown_extent_is_derived_from_type_and_length',
  "Implicit index failure of the interpreter. docs/spec/ARRAY_STORAGE.ru.md:712: '[][3]int: [1 2 3 4 5 6]' "
  'gives shape [2,3] from TYPE and length 6. ARRAY_STORAGE.ru.md:537-538: a full scalar chain computes one '
  'row-major index and checks only the final element; here k = 2*3 + 0 = 6. html/LMX_semantics.en.md:2187: '
  "the final index is checked once against 0 <= k < length(array), and 'index 6 fails with the implicit "
  "interpreter failure' for a [2,3] shape. ARRAY_STORAGE.ru.md:494: arr[k] runs from 0 to length-1 (the "
  'dispositions line 493 is the table separator). Host line 373: self.assertEqual(a.shape',
  'refusal',
  'F5_C370A:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2 3 4 5 6]\n'
  '        return: m[2][0]\n'
  'end: F5_C370A\n'),
 ('f5_c370b',
  'test_one_unknown_extent_is_derived_from_type_and_length',
  "docs/spec/ARRAY_STORAGE.ru.md:743-746: 'destination := source' copies the elements of the source storage "
  'into the destination storage; the destination descriptor, parent and TypeRef are kept. '
  'ARRAY_STORAGE.ru.md:342-343: assignment checks the ordinary exact shape and element admission; both sides '
  'are [][3]int with shape (2,3). ARRAY_STORAGE.ru.md:754: elements always go in memory order. '
  'ARRAY_STORAGE.ru.md:712: shape [2,3] from TYPE and length 6. Element [1][2] is the sixth element of the '
  'copied storage: 6. Host line 376: self.assertIs(a.type_descriptor, b.type_descriptor). The identity '
  'itself',
  '6',
  'F5_C370B:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2 3 4 5 6]\n'
  '        n :[][3]int [[7 7 7] [7 7 7]]\n'
  '        n := m\n'
  '        return: n[1][2]\n'
  'end: F5_C370B\n'),
 ('f5_c384a',
  'test_reserve_entry_is_independent_of_canonical_type',
  "docs/spec/ARRAY_STORAGE.en.md:232-233: 'When reserve exceeds length, the existing compact arena "
  "association stores it.' ARRAY_STORAGE.en.md:237-239: 'The capacity query reads the reserve association "
  "or, only for a dynamic instance with no entry, returns length.' docs/spec/LMX_semantics.en.md:2973: 'When "
  "capacity is greater, the association stores only that capacity entry.' "
  'docs/spec/LMX_semantics.en.md:2975: sys.reserve changes dynamic reserve without changing logical length '
  'or TYPE. ARRAY_STORAGE.ru.md:233-234: same rule in Russian. Values: capacity(b) = 8 gives 80; capacity(a) '
  '= its length 2',
  '11',
  'F5_C384A:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[]int [1 2]\n'
  '        b :[]int [3 4]\n'
  '        sys.reserve(b, 8)\n'
  '        return: (cast: (int) (sys.capacity(b) >= 8)) * 10 + (cast: (int) (sys.capacity(a) >= 2))\n'
  'end: F5_C384A\n'),
 ('f5_c394a',
  'test_dynamic_resize_is_separate_from_element_assignment',
  "docs/spec/L2_spec_en.md:145: 'For dynamic Arrays, sys.resize(S, n) changes length'. "
  'ARRAY_STORAGE.en.md:240 and ARRAY_STORAGE.ru.md:236: dynamic resize respects all specified axis '
  'constraints. ARRAY_STORAGE.ru.md:785-787: a multidimensional operation takes its dimensions from TYPE and '
  'length, so [][2]int with length 4 is 2 by 2. ARRAY_STORAGE.ru.md:237-238: element writes are allowed for '
  'both kinds. docs/spec/FABLE_CLARIFICATIONS.md:114 and docs/spec/TYPE_DECLARATION_FORMS.md:118: resize '
  'invents no numeric zero, so new elements are written before they are read. Values: length 4 gives 40; '
  'a[1][',
  '44',
  'F5_C394A:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2]int [1 2]\n'
  '        sys.resize(a, 4)\n'
  '        a[1][0] := 3\n'
  '        a[1][1] := 4\n'
  '        if: a[1][0] != 3\n'
  '            return: 1\n'
  '        return: (cast: (int) length(a)) * 10 + a[1][1]\n'
  'end: F5_C394A\n'),
 ('f5_c394b',
  'test_dynamic_resize_is_separate_from_element_assignment',
  'ARRAY_STORAGE.ru.md:236 and ARRAY_STORAGE.en.md:240: dynamic resize respects all specified axis '
  "constraints. ARRAY_STORAGE.ru.md:789-791 and ARRAY_STORAGE.en.md:786-788: 'For [][3]int, the new length "
  "must respect width 3'; the same rule for width 2 makes length 5 invalid. ARRAY_STORAGE.ru.md:735-736 and "
  'ARRAY_STORAGE.en.md:731-732: known contradictions are translator diagnostics, dynamic ones interpreter '
  'diagnostics. The contract states the constraint, not refusal words. Host line 403.',
  'refusal',
  'F5_C394B:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2]int [1 2]\n'
  '        sys.resize(a, 4)\n'
  '        sys.resize(a, 5)\n'
  '        return: (cast: (int) length(a))\n'
  'end: F5_C394B\n'),
 ('f5_c394c',
  'test_dynamic_resize_is_separate_from_element_assignment',
  "docs/spec/LMX_semantics.en.md:2973: 'When capacity is greater, the association stores only that capacity "
  "entry.' docs/spec/LMX_semantics.en.md:2975: sys.reserve(S,n) changes dynamic reserve without changing "
  'logical length. ARRAY_STORAGE.en.md:232-233 and :237-238: the capacity query reads the stored reserve. '
  'Host line 402.',
  '1',
  'F5_C394C:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2]int [1 2]\n'
  '        sys.reserve(a, 6)\n'
  '        return: (cast: (int) (sys.capacity(a) >= 6))\n'
  'end: F5_C394C\n'),
 ('f5_c394d',
  'test_dynamic_resize_is_separate_from_element_assignment',
  'ARRAY_STORAGE.ru.md:227 and ARRAY_STORAGE.en.md:230: for a dynamic Array capacity >= length. '
  'ARRAY_STORAGE.ru.md:236: resize respects the axis constraints. The invariant holds after reserve 6 and '
  'resize 4, so the comparison is true: 1. Host line 402 (only the invariant part).',
  '1',
  'F5_C394D:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2]int [1 2]\n'
  '        sys.reserve(a, 6)\n'
  '        sys.resize(a, 4)\n'
  '        return: (cast: (int) (sys.capacity(a) >= length(a)))\n'
  'end: F5_C394D\n'),
 ('f5_c405a',
  'test_zero_constraints_do_not_invent_unknown_extent',
  "ARRAY_STORAGE.ru.md:225: an unspecified axis gives a dynamic Array. ARRAY_STORAGE.ru.md:721: '[0][]int: "
  "[]' is a valid empty value and its second axis stays unspecified. ARRAY_STORAGE.ru.md:700-701: a written "
  'zero size needs zero elements, other unknown axes stay unknown. ARRAY_STORAGE.ru.md:233-234: for a '
  'dynamic instance without a reserve entry sys.capacity returns length, here 0. '
  'html/LMX_semantics.en.md:2168: a fixed zero-extent instance has no capacity query (so a [0][0]int would '
  'be refused). Value 0 + 7 = 7. Host line 408.',
  '7',
  'F5_C405A:\n'
  '    return: int\n'
  '    run:\n'
  '        z :[0][]int []\n'
  '        return: (cast: (int) sys.capacity(z)) + 7\n'
  'end: F5_C405A\n'),
 ('f5_c405b',
  'test_zero_constraints_do_not_invent_unknown_extent',
  "ARRAY_STORAGE.ru.md:720: '[2][0]int: []' keeps the full shape of the empty value. "
  'ARRAY_STORAGE.ru.md:224: all extents explicit gives a fixed value with storage for the product, zero '
  'volume included. ARRAY_STORAGE.ru.md:779: a zero size gives no elements, so length 0. '
  'ARRAY_STORAGE.ru.md:342-343: assignment checks the exact shape; equal shapes are admitted. Value 0 + 7 = '
  '7. Host line 411.',
  '7',
  'F5_C405B:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[2][0]int []\n'
  '        c :[2][0]int []\n'
  '        b := c\n'
  '        return: (cast: (int) length(b)) + 7\n'
  'end: F5_C405B\n'),
 ('f5_c405c',
  'test_zero_constraints_do_not_invent_unknown_extent',
  'ARRAY_STORAGE.ru.md:342-343: assignment checks the ordinary exact shape match. ARRAY_STORAGE.ru.md:770 '
  'and ARRAY_STORAGE.en.md:343: a [2][3]int receiver with a [3][2]int source is refused because the written '
  'extents differ; the same class as [2][0]int from [3][0]int. ARRAY_STORAGE.ru.md:735-736 and '
  'ARRAY_STORAGE.en.md:731-732: known contradictions are translator diagnostics. Host line 411.',
  'refusal',
  'F5_C405C:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[2][0]int []\n'
  '        c :[3][0]int []\n'
  '        b := c\n'
  '        return: (cast: (int) length(b))\n'
  'end: F5_C405C\n'),
 ('f5_c405d',
  'test_zero_constraints_do_not_invent_unknown_extent',
  "ARRAY_STORAGE.ru.md:342-343: exact shape match at assignment. ARRAY_STORAGE.ru.md:757-758: a group's "
  "element count equals the product of the receiver's remaining written extents; here that product is 0 "
  'while the source groups hold 3. ARRAY_STORAGE.ru.md:700-701: a written zero size needs zero elements. '
  'ARRAY_STORAGE.ru.md:770: written sizes differ is a refusal. Host line 411.',
  'refusal',
  'F5_C405D:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[2][0]int []\n'
  '        d :[2][3]int [1 2 3 4 5 6]\n'
  '        b := d\n'
  '        return: (cast: (int) length(b))\n'
  'end: F5_C405D\n'),
 ('f5_c405e',
  'test_zero_constraints_do_not_invent_unknown_extent',
  "ARRAY_STORAGE.ru.md:789-791 and ARRAY_STORAGE.en.md:786-788: 'For [][3]int, the new length must respect "
  "width 3.' ARRAY_STORAGE.ru.md:236: dynamic resize respects every written axis constraint. "
  'ARRAY_STORAGE.ru.md:719: the empty [][3]int has the derivable shape [0,3]. ARRAY_STORAGE.ru.md:767: five '
  'elements are refused for [][3]int in the admission table, the same width rule applied to a count. Host '
  'line 413.',
  'refusal',
  'F5_C405E:\n'
  '    return: int\n'
  '    run:\n'
  '        c :[][3]int []\n'
  '        sys.resize(c, 4)\n'
  '        return: (cast: (int) length(c))\n'
  'end: F5_C405E\n'),
 ('f5_c441a',
  'test_flat_multiline_data_has_no_structure_boundaries',
  "Host 446 gives [1, 2, 3] * 4, so flat positions 0-3 are 1, 2, 3, 1. ARRAY_STORAGE.ru.md:105-106: 'Перенос "
  'строки только разделяет элементы внутри уже ограниченного инициализатора: отступ не задаёт размер оси или '
  "границу строки массива' (physical breaks set no boundary). ARRAY_STORAGE.ru.md:712: '[][3]int ... форма "
  "[2,3] выводится из этого TYPE и length=6' (flat stream, rank 2). ARRAY_STORAGE.en.md:20: 'the last "
  "coordinate varying fastest' gives m[r][c] = flat 3r+c; html/LMX_semantics.en.md:2187 (shape [2,3]: "
  'coordinate [1,0] has index 3). Base-4 digits (each value <= 3): 1 + 2*4 + 3*16 + 1*64 ',
  '121',
  'F5_C441A:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2\n'
  '            3 1 2 3 1 2\n'
  '            3 1 2 3]\n'
  '        return: m[0][0] + m[0][1] * 4 + m[0][2] * 16 + m[1][0] * 64\n'
  'end: F5_C441A\n'),
 ('f5_c441b',
  'test_flat_multiline_data_has_no_structure_boundaries',
  'Host 446 positions 4-7 are 2, 3, 1, 2. Same contract as f5_c441a: ARRAY_STORAGE.ru.md:105-106, :712; '
  'ARRAY_STORAGE.en.md:20 (flat index 3r+c). Digits: 2 + 3*4 + 1*16 + 2*64 = 158.',
  '158',
  'F5_C441B:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2\n'
  '            3 1 2 3 1 2\n'
  '            3 1 2 3]\n'
  '        return: m[1][1] + m[1][2] * 4 + m[2][0] * 16 + m[2][1] * 64\n'
  'end: F5_C441B\n'),
 ('f5_c441c',
  'test_flat_multiline_data_has_no_structure_boundaries',
  'Host 446 positions 8-11 are 3, 1, 2, 3. Same contract as f5_c441a. Digits: 3 + 1*4 + 2*16 + 3*64 = 231 '
  '(below 256, exact on both roads).',
  '231',
  'F5_C441C:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2\n'
  '            3 1 2 3 1 2\n'
  '            3 1 2 3]\n'
  '        return: m[2][2] + m[3][0] * 4 + m[3][1] * 16 + m[3][2] * 64\n'
  'end: F5_C441C\n'),
 ('f5_c441d',
  'test_flat_multiline_data_has_no_structure_boundaries',
  "ARRAY_STORAGE.ru.md:494: 'Один линейный индекс от 0 до length−1, в том числе при rank>1' (length is the "
  'flat count at any rank); ARRAY_STORAGE.ru.md:712: length=6 gives shape [2,3] (here length 12 gives '
  '[4,3]). Host 446 holds 12 values, so expected 12.',
  '12',
  'F5_C441D:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2\n'
  '            3 1 2 3 1 2\n'
  '            3 1 2 3]\n'
  '        return: (cast: (int) length(m))\n'
  'end: F5_C441D\n'),
 ('f5_c441e',
  'test_flat_multiline_data_has_no_structure_boundaries',
  'm[4][0] has final index 4*3+0 = 12 = length. html/LMX_semantics.en.md:2187: the final index is checked '
  "'once against 0 <= k < length(array)' and 'index 6 fails with the implicit `interpreter` failure' (shape "
  '[2,3]). ARRAY_STORAGE.ru.md:494 (one linear index 0..length-1). Index failure is an implicit interpreter '
  'failure, so kind interpreter.',
  'refusal',
  'F5_C441E:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][3]int [1 2\n'
  '            3 1 2 3 1 2\n'
  '            3 1 2 3]\n'
  '        return: m[4][0]\n'
  'end: F5_C441E\n'),
 ('f5_c441f',
  'test_flat_multiline_data_has_no_structure_boundaries',
  "ARRAY_STORAGE.ru.md:717: '[][3]int: [1 2 3 4 5]' is 'Неверное число элементов: пять не делится на "
  "записанную ширину 3' (the same wrong count: 12 is not divisible by 5). ARRAY_STORAGE.ru.md:686-687: "
  "'точная делимость при наличии неизвестных' (the leading [] axis is unknown, so 12 must divide by 5). "
  'ARRAY_STORAGE.ru.md:735-736: known contradictions are diagnosed by the translator. Host 447-448 expects '
  'the refusal.',
  'refusal',
  'F5_C441F:\n'
  '    return: int\n'
  '    run:\n'
  '        m :[][5]int [1 2 3 1 2 3 1 2 3 1 2 3]\n'
  '        return: m[0][0]\n'
  'end: F5_C441F\n'),
 ('f5_c449a',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 for graph a = (block) * 4 (the f5_t449 line 6 form): each row holds 1, 2, 3, 4. '
  "ARRAY_STORAGE.ru.md:682-684: 'При rank=1 раскрыть безымянные Structure инициализатора в один поток в "
  "исходном порядке. При большем rank список вложенных Structure занимает одну ось'; "
  'ARRAY_STORAGE.ru.md:624-626 (the rule for rank above two applies to the next axes); '
  'ARRAY_STORAGE.en.md:20 (last coordinate varies fastest); ARRAY_STORAGE.ru.md:495 (full coordinate '
  'access). Digits (value - 1): 0 + 1*4 + 2*16 + 3*64 = 228.',
  '112',
  'F5_C449A:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2][2]int [[[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]]]\n'
  '        return: a[0][0][0] * 64 + a[0][0][1] * 16 + a[0][1][0] * 4 + a[0][1][1]\n'
  'end: F5_C449A\n'),
 ('f5_c449b',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph a, row 1 holds 1, 2, 3, 4. Same contract as f5_c449a (ARRAY_STORAGE.ru.md:682-684; '
  ':624-626; ARRAY_STORAGE.en.md:20). Digits: 228.',
  '112',
  'F5_C449B:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2][2]int [[[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]]]\n'
  '        return: a[1][0][0] * 64 + a[1][0][1] * 16 + a[1][1][0] * 4 + a[1][1][1]\n'
  'end: F5_C449B\n'),
 ('f5_c449c',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph a, row 2 holds 1, 2, 3, 4. Same contract as f5_c449a. Digits: 228.',
  '112',
  'F5_C449C:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2][2]int [[[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]]]\n'
  '        return: a[2][0][0] * 64 + a[2][0][1] * 16 + a[2][1][0] * 4 + a[2][1][1]\n'
  'end: F5_C449C\n'),
 ('f5_c449d',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph a, row 3 holds 1, 2, 3, 4. Same contract as f5_c449a. Digits: 228.',
  '112',
  'F5_C449D:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2][2]int [[[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]]]\n'
  '        return: a[3][0][0] * 64 + a[3][0][1] * 16 + a[3][1][0] * 4 + a[3][1][1]\n'
  'end: F5_C449D\n'),
 ('f5_c449e',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 for graph b = flat * 4 (the f5_t449 line 7 form). Row 0 holds 1, 2, 3, 4 in coordinates [0][0], '
  '[0][1], [1][0], [1][1]. Same contract as f5_c449a (ARRAY_STORAGE.ru.md:682-684; ARRAY_STORAGE.en.md:20). '
  'Digits: 228.',
  '112',
  'F5_C449E:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[][2][2]int [[1 2 3 4] [1 2 3 4] [1 2 3 4] [1 2 3 4]]\n'
  '        return: b[0][0][0] * 64 + b[0][0][1] * 16 + b[0][1][0] * 4 + b[0][1][1]\n'
  'end: F5_C449E\n'),
 ('f5_c449f',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph b, row 1 holds 1, 2, 3, 4. Same contract as f5_c449e. Digits: 228.',
  '112',
  'F5_C449F:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[][2][2]int [[1 2 3 4] [1 2 3 4] [1 2 3 4] [1 2 3 4]]\n'
  '        return: b[1][0][0] * 64 + b[1][0][1] * 16 + b[1][1][0] * 4 + b[1][1][1]\n'
  'end: F5_C449F\n'),
 ('f5_c449g',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph b, row 2 holds 1, 2, 3, 4. Same contract as f5_c449e. Digits: 228.',
  '112',
  'F5_C449G:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[][2][2]int [[1 2 3 4] [1 2 3 4] [1 2 3 4] [1 2 3 4]]\n'
  '        return: b[2][0][0] * 64 + b[2][0][1] * 16 + b[2][1][0] * 4 + b[2][1][1]\n'
  'end: F5_C449G\n'),
 ('f5_c449h',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph b, row 3 holds 1, 2, 3, 4. Same contract as f5_c449e. Digits: 228.',
  '112',
  'F5_C449H:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[][2][2]int [[1 2 3 4] [1 2 3 4] [1 2 3 4] [1 2 3 4]]\n'
  '        return: b[3][0][0] * 64 + b[3][0][1] * 16 + b[3][1][0] * 4 + b[3][1][1]\n'
  'end: F5_C449H\n'),
 ('f5_c449i',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 for graph c = (flat, block) * 2 (the f5_t449 line 8 form). Row 0 is the flat row: 1, 2, 3, 4. '
  'Same contract as f5_c449a (ARRAY_STORAGE.ru.md:682-684 source-order stream; ARRAY_STORAGE.en.md:20). '
  'Digits: 228.',
  '112',
  'F5_C449I:\n'
  '    return: int\n'
  '    run:\n'
  '        c :[][2][2]int [[1 2 3 4] [[1 2] [3 4]] [1 2 3 4] [[1 2] [3 4]]]\n'
  '        return: c[0][0][0] * 64 + c[0][0][1] * 16 + c[0][1][0] * 4 + c[0][1][1]\n'
  'end: F5_C449I\n'),
 ('f5_c449j',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph c, row 1 is the nested block [[1 2] [3 4]]: 1, 2, 3, 4. Same contract as f5_c449i. Digits: '
  '228.',
  '112',
  'F5_C449J:\n'
  '    return: int\n'
  '    run:\n'
  '        c :[][2][2]int [[1 2 3 4] [[1 2] [3 4]] [1 2 3 4] [[1 2] [3 4]]]\n'
  '        return: c[1][0][0] * 64 + c[1][0][1] * 16 + c[1][1][0] * 4 + c[1][1][1]\n'
  'end: F5_C449J\n'),
 ('f5_c449k',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph c, row 2 is flat: 1, 2, 3, 4. Same contract as f5_c449i. Digits: 228.',
  '112',
  'F5_C449K:\n'
  '    return: int\n'
  '    run:\n'
  '        c :[][2][2]int [[1 2 3 4] [[1 2] [3 4]] [1 2 3 4] [[1 2] [3 4]]]\n'
  '        return: c[2][0][0] * 64 + c[2][0][1] * 16 + c[2][1][0] * 4 + c[2][1][1]\n'
  'end: F5_C449K\n'),
 ('f5_c449l',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 457 graph c, row 3 is the nested block: 1, 2, 3, 4. Same contract as f5_c449i. Digits: 228.',
  '112',
  'F5_C449L:\n'
  '    return: int\n'
  '    run:\n'
  '        c :[][2][2]int [[1 2 3 4] [[1 2] [3 4]] [1 2 3 4] [[1 2] [3 4]]]\n'
  '        return: c[3][0][0] * 64 + c[3][0][1] * 16 + c[3][1][0] * 4 + c[3][1][1]\n'
  'end: F5_C449L\n'),
 ('f5_c449m',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 456: 4*2*2 = 16 places. ARRAY_STORAGE.ru.md:494 (one linear index 0..length-1 at any rank); '
  'ARRAY_STORAGE.ru.md:712 (length fixes the shape from the TYPE). Expected 16.',
  '16',
  'F5_C449M:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2][2]int [[[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]]]\n'
  '        return: (cast: (int) length(a))\n'
  'end: F5_C449M\n'),
 ('f5_c449n',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 456 for graph b: 16 places. Same contract as f5_c449m (ARRAY_STORAGE.ru.md:494, :712).',
  '16',
  'F5_C449N:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[][2][2]int [[1 2 3 4] [1 2 3 4] [1 2 3 4] [1 2 3 4]]\n'
  '        return: (cast: (int) length(b))\n'
  'end: F5_C449N\n'),
 ('f5_c449o',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Host 456 for graph c: 16 places. Same contract as f5_c449m (ARRAY_STORAGE.ru.md:494, :712).',
  '16',
  'F5_C449O:\n'
  '    return: int\n'
  '    run:\n'
  '        c :[][2][2]int [[1 2 3 4] [[1 2] [3 4]] [1 2 3 4] [[1 2] [3 4]]]\n'
  '        return: (cast: (int) length(c))\n'
  'end: F5_C449O\n'),
 ('f5_c449p',
  'test_rank_three_complete_and_partial_structure_nesting',
  'a[4][0][0] has final index 4*4+0+0 = 16 = length. html/LMX_semantics.en.md:2187 (final index checked '
  "'once against 0 <= k < length(array)'; out of range is the implicit interpreter failure); "
  'ARRAY_STORAGE.ru.md:494-495 (one linear index; full coordinate access to the same storage). Kind '
  'interpreter.',
  'refusal',
  'F5_C449P:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[][2][2]int [[[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]] [[1 2] [3 4]]]\n'
  '        return: a[4][0][0]\n'
  'end: F5_C449P\n'),
 ('f5_c449q',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Same as f5_c449p: final index 16 = length 16 for graph b; html/LMX_semantics.en.md:2187; '
  'ARRAY_STORAGE.ru.md:494-495.',
  'refusal',
  'F5_C449Q:\n'
  '    return: int\n'
  '    run:\n'
  '        b :[][2][2]int [[1 2 3 4] [1 2 3 4] [1 2 3 4] [1 2 3 4]]\n'
  '        return: b[4][0][0]\n'
  'end: F5_C449Q\n'),
 ('f5_c449r',
  'test_rank_three_complete_and_partial_structure_nesting',
  'Same as f5_c449p: final index 16 = length 16 for graph c; html/LMX_semantics.en.md:2187; '
  'ARRAY_STORAGE.ru.md:494-495.',
  'refusal',
  'F5_C449R:\n'
  '    return: int\n'
  '    run:\n'
  '        c :[][2][2]int [[1 2 3 4] [[1 2] [3 4]] [1 2 3 4] [[1 2] [3 4]]]\n'
  '        return: c[4][0][0]\n'
  'end: F5_C449R\n'),
 ('f5_c522a',
  'test_copy_moves_stored_addresses_not_slot_addresses_or_records',
  'Host 535 (copied[1] is second, record with value 8 at 529): the copy shares the record, so a write '
  "through dst[1] is read through src[1]. ARRAY_STORAGE.ru.md:807-808: 'Копирование полей Structure "
  "переносит хранимые адреса записей в слоты назначения, не размножая записи и не меняя их parent'; "
  'ARRAY_STORAGE.ru.md:455-458 (the copy moves the addresses held in the source slots, not the records). '
  'Expected: the value written, 9.',
  '9',
  'F5_C522A:\n'
  '    import: @layout\n'
  '    x :int 5\n'
  '    y :int 8\n'
  '    return: int\n'
  '    run:\n'
  '        src :[]@ [@x @y]\n'
  '        dst :[]@ src\n'
  '        q :@int dst[1]\n'
  '        q@ := 9\n'
  '        r :@int src[1]\n'
  '        return: r@\n'
  'end: F5_C522A\n'),
 ('f5_c538b',
  'test_dense_int_and_lmx_array_store_declared_elements_directly',
  "Host 544: dense.storage == [3, 5, 8] has exactly three elements. ARRAY_STORAGE.ru.md:338: '[]int с "
  "length=3' gives [3]int ('Не ошибка: длина совпала'); ARRAY_STORAGE.ru.md:494 (flat indices 0..length-1); "
  "ARRAY_STORAGE.ru.md:429-430 ('[]int storage содержит последовательность int'). Expected 3.",
  '3',
  'F5_C538B:\n'
  '    return: int\n'
  '    run:\n'
  '        a :[]int [3 5 8]\n'
  '        return: (cast: (int) length(a))\n'
  'end: F5_C538B\n')]
COVER_INTERP = {'f5_c115a',
 'f5_c150b',
 'f5_c214a',
 'f5_c259a',
 'f5_c259b',
 'f5_c370a',
 'f5_c441e',
 'f5_c449p',
 'f5_c449q',
 'f5_c449r'}
