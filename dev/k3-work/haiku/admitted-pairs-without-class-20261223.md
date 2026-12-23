# Pairs the admission takes today with a side that has no numeric class (haiku, 23 December 2026)

Two independent readings of the same code: an inventory (`inventory`) and a check of it by another agent (`check`). Both read-only; no build or test run. Files: shared tree `lmx-dev/kernel-3/kernel` (admission.lm2, walk.lm2, conversion_table.lm2 at 06613c4ca) and my copy `dev/k3-work/haiku/kernel-3/kernel` (the rule, not in production yet). Line numbers are each file's own.

Program probes per pair are NOT done yet (WSL slot); the routes below are by code and by the table rows.

## Check: notes (corrections to the inventory)

Read-only check; nothing edited; no build or test run. Files (absolute): haiku copy C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/conversion_table.lm2, types.lm2 and layout.lm2 (its only admits callers are its tests, C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/tests/conversion_table.lm2 and conversion_rule.lm2). Shared copy C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/conversion_table.lm2, admission.lm2, walk.lm2 and types.lm2. Line numbers are each file's own. The shared table has the 76 add rows and no rule; haiku has the rule and no add rows; the rest of the table functions match. Labels "haiku" and "shared" in the source fields refer to these two copies.

CONFIRMED as stated: (a) table identity and the alias records; (b) the three address rows and the five forbidden rows (the table answers 0 for the forbidden ones); (c) the haiku rule, its 20 ranked and 8 unranked records, and the 380 pairs; (d) same; (e) integral, whose Types body is identical in haiku types.lm2:990-994 (this closes the body-not-compared item); (h); (i); (j).

CORRECTIONS
1. Route (a): production never reaches the table identity check. admission.lm2:609 (same) answers 1 for identical records first, and no table call from admission (620, 646, 649, 652) or walk (1792, 1795) passes identical records. Only tests reach it (tests/conversion_table.lm2:22). The shared identity rows 132-136 are never read, because admits returns at 119-120 first.
2. Route (b) forbidden rows: correct as table answers, but no caller consults them, because the caller never sends a void side to the table. They refuse nothing in production; the caller admits these pairs by its default (route g).
3. Route (e): production never reads the 56 shared integer rows (137-192), because admission.lm2:617-619 admits every integer pair first. They matter only for direct table calls such as the tests.
4. Route (c): the rule exists only in the haiku copy. Shared admits returns 0 when there is no row (conversion_table.lm2:122-123). Haiku has no production caller. The rank constants do not follow sizeof: long is rank 128 (haiku types.lm2:402) although it is 4 bytes on Windows; the same check (route d) uses bytes.
5. Routes (d) and (j): same descends through pointer targets (admission.lm2:672-675), so pointers whose targets share a description are admitted at line 609, before 628-634. The same-target case of (j) means same by description, not pointer identity.
6. Route (f): decimal belongs on the sides: it is numeric but not integral (haiku types.lm2:328-330; its class is itself). The shared table admits exactly the 15 listed pairs in production.
7. Route (i): the size_t-to-pointer row is shared conversion_table.lm2:209 (haiku 225). int into pointer is refused (walk 1792 and 1795 give 0).
8. List note 6 says admission.lm2:618 applies in both trees. It is in the shared tree only; haiku has no caller, so its table refusal of int to uchar (tests/conversion_table.lm2:73) overrides nothing.
9. Missed callers of the admitted function: walk.lm2:1796 (the routed check, reached from walk.lm2:1208, 4183, 4269, 4525, 8037 and 10625; the comment at 1737-1738 lists actuals, returns, assignments and initial values) and walk.lm2:2425 (comparison operands, reached from walk.lm2:2507). The list cited only the table callers.
10. Route (g) is too narrow: the caller answers 1 for every pair that none of admission.lm2 617, 621, 623 and 628 names. Its only zeros are numeric with numeric (the table), numeric from pointer (addressed), pointer from Array (627) and pointer to pointer (634).
11. The routed check before line 1796 refuses only 1776-1777 (numeric into from Array). So void and lmx values that reach it are admitted there. I did not trace whether its six callers pass such values, so list note 7 stays open.
12. The walk integral (walk.lm2:2359-2363) counts the logical class as integral; admission uses the Types integral (shared types.lm2:984-988), which does not. Operators use the walk one.
13. walk.lm2:2508 says two pointers to one TYPE, but the code (admitted, 2424-2425) also admits lmx and absent targets. Pointer comparison adds nothing beyond (j) because (j) is symmetric.

Documentation nit: haiku types.lm2:1472 says the numeric class is signed, unsigned, logical, floating or 0, but decimal's class is itself (types.lm2:330), and admission counts decimal as numeric (admission.lm2:615-616).

Not verified: test expectations (the tests were not run); the runtime signedness of char and wchar_t (types.lm2:425-431 decides at run time); whether the six routed-check callers refuse void or lmx values earlier; and the numeric class of the structure root (lmx), taken as zero without tracing its construction.

## Routes by the check (each with the verdict and the side without a numeric class)

- **(a) identity by pointer, from = to (same name, or the alias pairs byte/uchar, sbyte/schar, ssize_t/ptrdiff_t, which share one record). ADMITTED by the table at conversion_table 117-120 in both copies, but production never reaches that check: admission 609 (same) answers 1 first for identical records, and no table call from admission (620, 646, 649, 652) or walk (1792, 1795) passes identical records. Only tests reach it (tests/conversion_table.lm2:22). The shared identity rows 132-136 are never read.**
  - from_side: any TYPE record, e.g. int, uchar, void, pointer, lmx
  - to_side: the same record
  - side_without_numeric_class: none for numeric TYPEs; both sides for void, pointer or lmx
  - source: haiku conversion_table.lm2:117-120; shared conversion_table.lm2:117-120 and 132-136; aliases haiku types.lm2:377-379 (alias body 542-545); void types.lm2:348; lmx types.lm2:380; production same: shared admission.lm2:609-610
- **(b) table row, address, forbidden 0: pointer to size_t. ADMITTED (row built at haiku 224 / shared 208; answered by the row lookup at haiku 122-125). In production reached through admission 646 (into size_t) and 651-652 (a description the same as size_t).**
  - from_side: pointer (bare pointer record, roots pointer; no numeric class)
  - to_side: size_t (unsigned class, rank 127)
  - side_without_numeric_class: pointer
  - source: haiku conversion_table.lm2:224, 80-84, 122-125; shared conversion_table.lm2:208; shared types.lm2:1384-1386 (roots pointer); size_t mark haiku types.lm2:415
- **(b) table row, address: size_t to pointer. ADMITTED (haiku 225 / shared 209). In production reached only through walk 1792 (size_t) and 1795 (same as size_t); see route (i).**
  - from_side: size_t (unsigned class, rank 127)
  - to_side: pointer (bare)
  - side_without_numeric_class: pointer
  - source: haiku conversion_table.lm2:225, 85-89, 122-125; shared conversion_table.lm2:209
- **(b) table row, address: pointer to int (there is no int to pointer row). ADMITTED (haiku 226 / shared 210). In production reached through admission 646 (into int) and 649-650 (a description the same as int, e.g. long where long is 4 bytes).**
  - from_side: pointer (bare)
  - to_side: int (signed class, rank 64)
  - side_without_numeric_class: pointer
  - source: haiku conversion_table.lm2:226, 80-84; shared conversion_table.lm2:210; int mark haiku types.lm2:401; shared admission.lm2:646, 649-650
- **(b) forbidden rows: void to int, void to long, void to uint32_t, void to bool, int to void. REFUSED by the table (the forbidden check answers 0), but no caller consults them: the caller never sends a void side to the table, so in production these pairs get the default 1 at admission 635 (route g). They refuse nothing today.**
  - from_side: void (no numeric class); int for the last row
  - to_side: int, long, uint32_t or bool; void for the last row
  - side_without_numeric_class: void (in all five rows)
  - source: haiku conversion_table.lm2:227-231; shared conversion_table.lm2:211-215; default shared admission.lm2:635
- **(c) arithmetic rule, HAIKU TABLE ONLY: with no row, admitted when both sides have a numeric class (logical, signed, unsigned or floating) and a non-zero rank; every kind 0 to 6 counts. Admits the 380 ordered pairs of distinct ranked records. The shared tree has no such rule (admits returns 0 at shared conversion_table.lm2:122-123). Haiku has no production caller; only its tests call it.**
  - from_side: any of the 20 ranked records: bool, char, short, int, long, ptrdiff_t (ssize_t), int8_t to int64_t, uint, ulong, size_t, uint8_t to uint64_t, float, double, ldouble
  - to_side: the same 20 records, a distinct record from the from side
  - side_without_numeric_class: none
  - source: haiku conversion_table.lm2:126, 132-147, 162-173, 175-190, 193-217; marks haiku types.lm2:399-432; rank written only when non-zero haiku types.lm2:520-522; width_rank haiku layout.lm2:30; long rank 128 regardless of sizeof haiku types.lm2:402
- **(d) identity by description, numeric: two distinct numeric records with the same class, byte size and char/wchar status. ADMITTED in production at admission 609-610, before the table.**
  - from_side: numeric C TYPE
  - to_side: numeric C TYPE of the same class and bytes (uint and uint32_t, int and int32_t, uchar and uint8_t, size_t and uint64_t on 64-bit, int and long where long is 4 bytes)
  - side_without_numeric_class: none
  - source: shared admission.lm2:609-610 and 654-684 (class 676, bytes 678, char and wchar 680-683)
- **(e) integer to integer by the built-in conversion, no table: both sides integral (signed or unsigned class; char, wchar_t and the rank-0 spellings included; bool and floating excluded). ADMITTED in production (admission 617-619), so none of the 56 shared integer rows (137-192) is ever read in production.**
  - from_side: integral C TYPE
  - to_side: integral C TYPE
  - side_without_numeric_class: none
  - source: shared admission.lm2:617-619; shared types.lm2:984-988 (inside arena_type_to_int at 966); haiku types.lm2:990-994 identical body
- **(f) bool, floating or decimal with a numeric TYPE: the table decides (admission 617-620). The shared table admits exactly these 15 pairs in production (rows 193-207): int to float, int to double, long to double, uint32_t to double, uint64_t to double, float to double, double to float, double to int, float to int, double to long, double to uint32_t, bool to int, bool to int8_t, int to bool, int8_t to bool. Decimal is numeric but not integral and is refused by both tables.**
  - from_side: bool, floating (float, double, ldouble) or decimal
  - to_side: numeric C TYPE
  - side_without_numeric_class: none
  - source: shared admission.lm2:617-620; shared conversion_table.lm2:193-207; decimal haiku types.lm2:328-330
- **(g) caller default: ADMITTED. A pair that no branch names returns 1 at admission 635. Branches 617, 621, 623 and 628 are the only ones that can return 0, so this default covers every other pair that reaches the caller: void from int, int from void, lmx from pointer, pointer from void, Array from int or pointer, and any void, lmx or other family on either side. Numeric from Array is refused by the walk (1776-1777) but admitted here by the caller. The list's scope (void or lmx with a non-pointer side) is too narrow. The forbidden void rows are never consulted for these pairs.**
  - from_side: any pair no branch names: void, lmx (Structure), Array or other families on either side; numeric from void, lmx or Array; pointer from void, lmx or other
  - to_side: the same families; numeric C TYPE; pointer; Array
  - side_without_numeric_class: the non-numeric side (void, lmx, Array or pointer); both sides when neither is numeric
  - source: shared admission.lm2:609-635 (default 635; branches 617, 621, 623, 628); walk path walk.lm2:1796
- **(m) NEW: Array into Array. Admitted when the element descriptions are equal (walk 1779-1781). Unequal element descriptions fall through the walk and reach the caller default at admission 635, which also admits them. Not refused by the routed check; the callers of the routed check were not traced past that point.**
  - from_side: Array (characters family) with element E
  - to_side: Array with element F
  - side_without_numeric_class: both
  - source: shared walk.lm2:1779-1781 and 1796; shared admission.lm2:609-635
- **(h) pointer into an integer, in the caller: ADMITTED through admission 621-622 and addressed (641-652). The bare pointer is admitted into int or size_t by the table row (646), or into a description the same as int (649-650) or size_t (651-652). The test is the pointer family only, so any pointer target.**
  - from_side: pointer (bare, any target)
  - to_side: int or size_t, or a description the same as one of them (e.g. long where long is 4 bytes)
  - side_without_numeric_class: pointer
  - source: shared admission.lm2:621-622, 641-652
- **(i) number into pointer, in the walk: ADMITTED for size_t (table row, walk 1792) or a number the same as size_t by description (1794-1795), e.g. uint64_t, uintptr_t and ulonglong on 64-bit. int, bool, float and ptrdiff_t are refused (1792 and 1795 give 0).**
  - from_side: size_t, or a description the same as size_t
  - to_side: pointer (bare)
  - side_without_numeric_class: pointer
  - source: shared walk.lm2:1790-1795; shared conversion_table.lm2:209; haiku conversion_table.lm2:225
- **(j) pointer to pointer by target, in the caller: ADMITTED when the aimed or the given target is absent, when the two targets are the same by description (not pointer identity), or when either target is lmx. The same-description case is reached first at line 609, because same descends through pointer targets (672-675). Otherwise REFUSED (634).**
  - from_side: pointer to X
  - to_side: pointer to Y
  - side_without_numeric_class: both (pointers have no numeric class)
  - source: shared admission.lm2:609-610, 628-634, 672-675
- **(k) NEW: Array into pointer. ADMITTED when the pointer target is a Structure (walk 1783-1788), or is absent or lmx, or is the same by description as the Array element (admission 623-627). Otherwise REFUSED (627).**
  - from_side: Array (characters family) with element E
  - to_side: pointer to T, with T absent, a Structure, or the same as E
  - side_without_numeric_class: both (Array and pointer have no numeric class)
  - source: shared admission.lm2:623-627; shared walk.lm2:1783-1788
- **(l) NEW: pointer to a data Structure into a pointer to a bare data Structure (a Model). ADMITTED unless the two Structures certainly differ in fields (walk 1764-1770 returns the layout comparison; state_layout_to_int differs is 1 only when certainly different, walk 608-625). Also ADMITTED: a pointer to a Model into the @KernelLmx head pointer (walk 1773-1775).**
  - from_side: pointer to a Structure (pointee family structure); or pointer to a Model
  - to_side: pointer to a Model (of_type non-zero); or the @KernelLmx head pointer
  - side_without_numeric_class: both (pointers)
  - source: shared walk.lm2:1764-1770 and 1773-1775; state_layout_to_int differs walk.lm2:608-625; state_model_to_ref_lmx of_type walk.lm2:861-871
- **(n) NEW: a number as written with no TYPE of its own (open, bare or integer flag) is ADMITTED into any numeric place and any pointer place, without the table. The value range is judged elsewhere (admission 605-607; literal.lm2:395).**
  - from_side: written number with no TYPE (open, bare or integer)
  - to_side: any numeric C TYPE, or any pointer
  - side_without_numeric_class: none for a numeric place; pointer for a pointer place
  - source: shared walk.lm2:1755-1759 (flags read at 1756); shared admission.lm2:605-607; lmx-dev kernel literal.lm2:395
- **(o) NEW: a side whose TYPE is not known here admits (returns 1): admission 609-610 when either TYPE is 0; walk 1741-1745 when into or shown is 0; walk 1753-1754 when from is 0 or the form is not written yet (state_slot_out_to_int returns 1 for a form the walk does not write yet).**
  - from_side: TYPE unknown (0), or an unwritten form
  - to_side: any
  - side_without_numeric_class: not applicable: no TYPE is known
  - source: shared admission.lm2:609-610; shared walk.lm2:1741-1745, 1753-1754; state_slot_out_to_int walk.lm2:6391-6396
- **(p) NEW: comparison operands (arena_left_right_to_int comparable, used by the comparison operator kinds at walk 2506-2511). (p1) two numbers of any numeric TYPE: ADMITTED with no table (2420-2421), so uchar compared with float is admitted although the table refuses uchar to float. (p2) two links (lmx): ADMITTED (2422-2423). (p3) two pointers: ADMITTED when admitted in either direction (2424-2425); this adds nothing beyond (j), because (j) is symmetric.**
  - from_side: p1 any numeric TYPE; p2 lmx; p3 pointer
  - to_side: p1 any numeric TYPE; p2 lmx; p3 pointer
  - side_without_numeric_class: p1 none; p2 and p3 both
  - source: shared walk.lm2:2412-2426 (numbers 2420-2421; links 2422-2423; pointers 2424-2425); number test walk.lm2:2356-2357; link test walk.lm2:2366-2367; comparison use walk.lm2:2506-2511

## Inventory (first reading, for comparison)

Read-only: nothing was edited, and no test or build was run. Files: haiku working copy C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/ (conversion_table.lm2, types.lm2, layout.lm2; uncommitted, git status M); shared tree C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/ (conversion_table.lm2, admission.lm2, walk.lm2, types.lm2; committed, conversion_table.lm2 last touched by commit 1523b2963 on 2026-12-22); haiku tests C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/tests/ (conversion_rule.lm2, conversion_table.lm2).

1. The two copies differ. The shared conversion_table.lm2 has no rule: admits returns 0 when there is no row (lines 122-123). It authors 76 add-row rows in build (lines 132-207: 5 identity, 28 widen, 18 narrow, 12 sign, 5 float, 4 trunc, 4 flag), 3 address rows (208-210) and 5 forbidden rows (211-215). The shared layout.lm2 has no width_rank field; the haiku layout.lm2 has it at line 30. So route (c) exists only in the haiku copy.

2. There are no program rows. Only build adds rows (haiku 224-231; shared 132-215), and build is called only from types (haiku line 434; shared 433). The receiver is always 0 (haiku conversion_table.lm2:54), so no converter is registered.

3. Callers. The haiku kernel has no caller of admits (only the definition at line 112 and a comment at line 19); its tests do call it (tests/conversion_table.lm2, tests/conversion_rule.lm2). In the shared kernel the callers are admission.lm2:620, 646, 649, 652 and walk.lm2:1792, 1795. The other admits hits are different functions: Arrays (arrays.lm2:60, 91, 131, 238; admission.lm2:75; array_commit.lm2:26; array_snapshot.lm2:61), the walk state admission (walk.lm2:1944 and its calls at 4181, 4283, 4291, 4509, 10622), and a comment (post.lm2:12).

4. The 28 marks (haiku types.lm2:399-432): 11 signed, 11 unsigned, 3 floating (float 64, double 128, ldouble 160), bool (logical, rank 1), char (class signed where (char)-1 < 0, lines 425-427; rank 16), and wchar_t (class by its signedness, 429-431; rank 0). Rank 0 is never written (line 520). So 20 records have a rank and 8 do not: schar (sbyte alias), uchar (byte alias), ushort, longlong, ulonglong, intptr_t, uintptr_t, wchar_t. The rule refuses those 8 (lines 170-171, 188-189). They are integral, so the caller admits them with any integral TYPE (route e).

5. Reach of the rule. It admits all 380 ordered pairs of distinct ranked records, and the shared table's 71 arithmetic rows are a subset. Of the other 309, 125 have a bool, float, double or ldouble side. Those are the pairs the caller sends to the table, so they change the value-level answer (fewer where route d already admits the pair). The other 184 are integer-only and are already admitted at value level by route e. Examples admitted in haiku and refused in the shared tree: bool to double, char to bool, uint8_t to bool, float to long, double to uint64_t.

6. Integers at value level. admission.lm2:618 admits every pair of integral TYPEs before the table is consulted, in both trees. So the table's refusal of int to uchar (tests/conversion_table.lm2:73) never shows at value level.

7. Forbidden rows. The caller never asks the table about a void side. Its default (admission.lm2:635) returns 1 for any pair no branch names, so void to int, int to void and lmx to int would be admitted if they reach that function, although the table forbids the void pairs (conversion_table.lm2:227-231). Not settled: whether such values can reach admission at all. I read walk.lm2 from line 1750 to 1796 only, and did not trace earlier refusals or other callers of Admission arena_into_from_to_int admitted.

8. A written number with no TYPE (walk.lm2:1755-1759) takes any numeric or pointer place. That is not a route between two TYPEs.

9. Other records. roots decimal is its own numeric class (haiku types.lm2:328-330), so it is refused by the rule and by the shared table; no spelling reaches it (spelling_at, types.lm2:438-508, lists 33 names, none of them decimal). The opaque class is created (types.lm2:394-395) and read (1468-1470), but no TYPE is ever assigned to it.

10. Not settled from the code: the actual signedness and widths of char, wchar_t and long on this build (runtime checks at lines 425-431; I assumed long is 32 bits on Windows). Whether the postfix @ in (fields width_rank)@ is read as the value of its operand fits types.lm2:519 and 1478, but it was not checked against LMX_semantics. Whether the kinds list in tests/conversion_rule.lm2 matches the rule for all 76 pairs was not checked, since the test was not executed.

- (a) identity by pointer in the table: from and to are one TYPE record; same spelling, or an alias pair (byte/uchar, sbyte/schar, ssize_t/ptrdiff_t) | from: any TYPE record, e.g. int, uchar, void, pointer, lmx | to: the same record | without class: none for numeric TYPEs; both sides for void, pointer or lmx | source: C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/conversion_table.lm2:117-120; aliases C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/types.lm2:377-379; void types.lm2:348; lmx types.lm2:380
- (b) table row, address, stored with forbidden 0: pointer to size_t | from: pointer (bare pointer record, roots pointer, no numeric class) | to: size_t (unsigned class, rank 127) | without class: pointer | source: C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/conversion_table.lm2:224 (build call), 80-84 (stored), 122-125 (row lookup); size_t mark types.lm2:415
- (b) table row, address: size_t to pointer | from: size_t (unsigned class, rank 127) | to: pointer (bare) | without class: pointer | source: C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/conversion_table.lm2:225, 85-89
- (b) table row, address: pointer to int (there is no int to pointer row) | from: pointer (bare) | to: int (signed class, rank 64) | without class: pointer | source: C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/conversion_table.lm2:226, 80-84; int mark types.lm2:401
- (b) forbidden rows, which are refusals and not admissions: void to int, void to long, void to uint32_t, void to bool, and int to void | from: void (no numeric class); int for the last row | to: int, long, uint32_t or bool; void for the last row | without class: void (in all five rows) | source: C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/conversion_table.lm2:227-231 (add forbidden), 123-125 (forbidden 1 gives 0); void has no mark, types.lm2:399-432
- (c) arithmetic rule, only when there is no row: both sides have a numeric class (bool logical, floating, signed, unsigned) and a non-zero rank; any kind 0-6 is admitted | from: any of the 20 ranked records: bool, char, short, int, long, ptrdiff_t (ssize_t), int8_t to int64_t, uint, ulong, size_t, uint8_t to uint64_t, float, double, ldouble | to: the same 20 records, a distinct record from the from side | without class: none | source: C:/Nyasha_Planet/LMX/dev/k3-work/haiku/kernel-3/kernel/conversion_table.lm2:126 (>= 0), 175-190 (arithmetic_kind), 132-147 (class), 162-173 (rank), 193-217 (kind_of); marks types.lm2:399-432; rank written only when non-zero types.lm2:520-522
- (d) identity by description, in the caller, before the table: two distinct numeric records with the same class, byte size and char/wchar status (uint and uint32_t, int and int32_t, uchar and uint8_t, size_t and uint64_t on 64-bit; int and long where long is 32 bits) | from: numeric C TYPE | to: numeric C TYPE of the same class and bytes | without class: none | source: C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/admission.lm2:609-610 (call), 654-684 (same: class 676, bytes 678, char and wchar 680-683)
- (e) integer to integer by the built-in conversion, no table consulted: both sides have the signed or unsigned class; char, wchar_t and the rank-0 spellings included | from: integral C TYPE | to: integral C TYPE | without class: none | source: C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/admission.lm2:615-619 (618 integral test, 619 return 1); integral defined in C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/types.lm2:984 (haiku copy types.lm2:990-994, body not compared); table header conversion_table.lm2:7-9 (no row needed for integers)
- (f) bool, float, double or ldouble with another numeric TYPE: the caller asks the table only for numeric pairs where one side is not integral, so the rule (haiku) or the authored rows (shared tree) decide | from: bool or floating C TYPE | to: numeric C TYPE | without class: none | source: C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/admission.lm2:617-620 (620 calls admits)
- (g) caller default: a pair that no branch names returns 1, so a void or lmx side with a non-pointer side is admitted here; the table's forbidden void rows are never consulted for these pairs | from: void or lmx (Structure) value | to: numeric C TYPE, void or lmx | without class: void and lmx (the side that has no class) | source: C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/admission.lm2:635 (return 1, after 617-634)
- (h) pointer into an integer, in the caller: the table row pointer to int or pointer to size_t, or an integer the same as int or size_t by description | from: pointer (bare, any target) | to: int or size_t, or a description the same as one of them | without class: pointer | source: C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/admission.lm2:621-622, 641-652 (646 row; 648-650 same as int; 651-652 same as size_t)
- (i) integer into pointer, in the walk: the row size_t to pointer, or a number the same as size_t; int to pointer is refused | from: size_t or a description the same as size_t | to: pointer (bare) | without class: pointer | source: C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/walk.lm2:1790-1795 (1792 row, 1795 same as size_t); row conversion_table.lm2:225
- (j) pointer to pointer by target, in the caller and not the table: admitted when a target is absent, the targets are the same, or one target is lmx | from: pointer to X | to: pointer to Y | without class: both (pointers have no numeric class) | source: C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/admission.lm2:628-634
