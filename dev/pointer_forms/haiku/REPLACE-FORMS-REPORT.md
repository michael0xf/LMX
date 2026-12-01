# REPLACE-FORMS-REPORT: phase B dry run, rerun with heads, casts, groups (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus decisions 0-4). Rules and decisions: REPLACE-FORMS-README.md.
Run on a dry copy only (build2/haiku-pf-dry/, ignored by git). The tracked tree is not changed.
Source: main (commit e68966cc30b8b65d104657c3a9d2d702c5148b4a). Script: replace_forms.py.

## 1. Scope

In scope: 3653 tracked .lm2 and .lm3 files. Excluded (count):

- dev/ (out: Opus decision 4): 5045
- tests/*examples (derived from docs/, through their registrars): 934
- docs/ (documents; spec examples go through their registrars): 821
- history-named paths: 67
- steps/handoff (frozen hand-over snapshots): 18

## 2. Rules: changed lines and applications

| rule | meaning | lines changed | applications |
|---|---|---:|---:|
| R1 | postfix declaration: T@: name v -> @T: name v (T@@ -> @@T) | 20536 | 27986 |
| R2 | postfix cast: (T@) -> (@T), also (const: T@) inside a cast | 16227 | 17971 |
| R2b | 2-argument cast: (cast: (@: T) x) -> (cast: (@T) x); (@: void) -> (@); (@@: T) -> (@@T) | 937 | 1178 |
| R3 | sizeof(T@) -> sizeof(@T) | 263 | 264 |
| R4 | postfix result T@ -> @T, at paren depth 0 of a fn:/sub: head | 695 | 695 |
| R5 | @: name T v -> @T: name v (T concrete, a value follows) | 1908 | 1908 |
| R6 | @: name T -> @T: name (T concrete, statement end) | 101 | 101 |
| R7 | formal (@: p T) -> (@T: p) (T concrete, the group closes) | 648 | 1168 |
| R8 | result @: T -> @T, at paren depth 0 of a fn:/sub: head (@: void -> @) | 401 | 401 |
| R9 | @: name void v -> @: name v | 1614 | 1684 |
| R10 | no grouped base: (T)@@: n -> @@T: n; (T)[]: n -> []T: n; @(T) -> @T; [](T) -> []T; @(void) -> @ | 27 | 27 |
| R11 | a group after a prefix holding a type and a name: @(T n) -> @T: n; [](T n) -> []T: n | 70 | 77 |

Lines changed (any rule): 34739 in 746 files. Lines flagged: 2394. Head lines (fn:/sub:) changed: 6448 of 6642 with a form.

## 3. Flags: not changed, for a person (grouped by reason)

| reason | occurrences | distinct words | most frequent words (count) |
|---|---:|---:|---|
| postfix with three @ (not in the table) | 2141 | 17 | c.LmP0Node@@@ (1094), c.LmP0Text@@@ (601), char@@@ (165), int@@@ (48), c.LmP0Document@@@ (44), c.L2GraphPlace@@@ (36), c.LmP0Structure@@@ (24), c.L2Declaration@@@ (22) |
| double prefix @@: with a type (not in the table) | 538 | 29 | void (295), char (158), Point (20), int (15), c.PNode (6), lm_stg_convert_int_size_t (6), Inner (5), c.Lmx (5) |
| type before the name (@: T name) | 341 | 129 | char kind (29), char receiver (28), char impl (28), int p (26), size_t p (15), R merge (9), c.LmP0Document document (7), size_t out_column (7) |
| capitalised word after the name, not on the list: type or role? | 244 | 69 | ZeroX (39), Any (20), RefHolder (17), RefBox (13), FullRead (11), Empty (10), AltRead (8), Code (7) |
| capitalised name first (@: Name word): type or role? | 132 | 25 | Hw (65), Hc (12), Hv (9), Hb (7), Hp (5), Hf (4), Hq (3), Banana (2) |
| group after or before a prefix: word not on the list and not a size word | 63 | 19 | c.L2TestAllocVTable (14), c.L2TestAllocVTable av (14), withZero (5), p (5), p int (5), value (4), grid (2), rn_shadow (2) |
| postfix type not on the concrete list | 51 | 3 | c.void (48), c._Bool (2), void (1) |
| c.X word not on the concrete list | 50 | 12 | c.void (17), c.LmxScalarType9 (12), c.Member139Steps (4), c.L2Tm (2), c.LmxScalarType8 (2), c.LmxScalarType10 (2), c.LmxScalarType31 (2), c.LmxScalarType26 (2) |
| triple prefix @@@: (not in the table) | 40 | 13 | p (8), m_fn_cell (7), m_dn_cell (6), refs_out (6), ppp (3), bnd_mem_cell (2), double (2), out (1) |
| 2-argument cast @: W, W not on the list (not changed) | 16 | 5 | c.LmxScalarType9 (11), c.LmxScalarType31 (2), c.LmxScalarType26 (1), c.LmxScalarType10 (1), c.LmxScalarType8 (1) |
| result @: W in a head, W not on the list (not changed) | 12 | 5 | FullRead (6), GArgs (2), c.void (2), c.L2ForeignPair (1), OnlyQ (1) |
| postfix in another context (not in the table) | 1 | 1 | c.LmxScalarABI@ (1) |

Full grouped list: REPLACE-FORMS-FLAGGED.tsv. Every flagged line: the --lines file (build2, not versioned).

## 4. Kept by rule (not changed, not flagged)

| kept as | occurrences | most frequent words (count) |
|---|---:|---|
| untyped reference @: name or @@: name | 3225 | @: cell (249), @: value (213), @: p (186), @: char (139), @: raw (117), @@: out (89), @: source (60), @: owner (57) |
| value expression after the name (call, path or index) | 972 | node (494), runtimeView (99), c.lmx_graph_get_in (40), data (33), c.lmx_graph_int (24), main (18), c.lmx_graph_value_in (17), fd_cell (13) |
| lowercase word after the name: value (inventory-B rule) | 180 | first (22), p (17), held (11), raw (9), r (6), rn_shadow (6), second (6), bad (4) |
| role word after the name (value, Model, Resource) | 108 | Model (107), value (1) |
| rank or depth digits in a group: [](2)T, @(3)T | 6 | 2 (3), 3 (3) |
| size word in a group: [](N)T, [](sizes)T | 4 | sizes (4) |

## 5. Held by scope (not changed)

- c.array lines: 21 lines (decided after the inventory, per Fable 3).

## 6. Per folder (run 1)

| folder | files | files changed | changed lines | flagged lines | held lines |
|---|---:|---:|---:|---:|---:|
| l2src/tests | 1213 | 55 | 81 | 207 | 0 |
| steps/witnesses | 1123 | 352 | 1361 | 372 | 0 |
| selfbuild/tests | 1084 | 193 | 2381 | 337 | 0 |
| selfbuild/src | 75 | 71 | 27742 | 1216 | 20 |
| tests/l2 | 59 | 0 | 0 | 0 | 0 |
| selfbuild/tools | 37 | 37 | 1557 | 47 | 0 |
| l2src | 22 | 17 | 58 | 25 | 0 |
| tests/parser | 16 | 1 | 1 | 15 | 1 |
| tools/lmx_dev | 16 | 12 | 866 | 10 | 0 |
| tools/l2 | 8 | 8 | 692 | 165 | 0 |

## 7. Sample diff per rule (first three changed lines per rule)

- R1 `selfbuild/src/l2src/l1_backend_emit.lm2:10`
  - before: `fn: l1_emit_call_frame (c.FILE@: out; const: (c.LmP0Frame@: frame); const: (char@: path); const: (c.LmP0Node@: source_node)) int`
  - after:  `fn: l1_emit_call_frame (@c.FILE: out; const: (@c.LmP0Frame: frame); const: (@char: path); const: (@c.LmP0Node: source_node)) int`
- R1 `selfbuild/src/l2src/l1_backend_emit.lm2:11`
  - before: `int@: throw_ok_cell (cast: (int@) (@ c.l1_throw_ok))`
  - after:  `@int: throw_ok_cell (cast: (@int) (@ c.l1_throw_ok))`
- R1 `selfbuild/src/l2src/l1_backend_emit.lm2:15`
  - before: `const: (c.LmP0Text@: head)`
  - after:  `const: (@c.LmP0Text: head)`
- R2 `selfbuild/src/l2src/l1_backend_emit.lm2:11`
  - before: `int@: throw_ok_cell (cast: (int@) (@ c.l1_throw_ok))`
  - after:  `@int: throw_ok_cell (cast: (@int) (@ c.l1_throw_ok))`
- R2 `selfbuild/src/l2src/l1_backend_emit.lm2:49`
  - before: `if: l1_emit_arg_list(out, (cast: (const: c.LmP0Structure@) (frame\body)), path) != 0`
  - after:  `if: l1_emit_arg_list(out, (cast: (const: @c.LmP0Structure) (frame\body)), path) != 0`
- R2 `selfbuild/src/l2src/l1_backend_emit.lm2:65`
  - before: `status := c.lm_p0_parse_bytes((cast: (const: char@) (data)), (cast: (size_t) (n)), (cast: (c.LmP0Document@@) (@ document)))`
  - after:  `status := c.lm_p0_parse_bytes((cast: (const: @char) (data)), (cast: (size_t) (n)), (cast: (@@c.LmP0Document) (@ document)))`
- R2b `l2src/parser_alloc_port.lm2:40`
  - before: `structure: (cast: (@: c.LmP0Structure) lm_own_arena_new_zero(document\tree_arena, c.sizeof(structure[0])))`
  - after:  `structure: (cast: (@c.LmP0Structure) lm_own_arena_new_zero(document\tree_arena, c.sizeof(structure[0])))`
- R2b `l2src/parser_alloc_port.lm2:49`
  - before: `frame: (cast: (@: c.LmP0Frame) lm_own_arena_new_zero(document\tree_arena, c.sizeof(frame[0])))`
  - after:  `frame: (cast: (@c.LmP0Frame) lm_own_arena_new_zero(document\tree_arena, c.sizeof(frame[0])))`
- R2b `l2src/parser_alloc_port.lm2:64`
  - before: `nd: (cast: (@: c.LmP0Node) lm_own_arena_new_zero(document\tree_arena, c.sizeof(nd[0])))`
  - after:  `nd: (cast: (@c.LmP0Node) lm_own_arena_new_zero(document\tree_arena, c.sizeof(nd[0])))`
- R3 `selfbuild/src/l2src/l2_copy_uses.lm2:64`
  - before: `if: (cast: (size_t) grown) > c.SIZE_MAX / sizeof(char@) || (cast: (size_t) grown) > c.SIZE_MAX / c.sizeof(c.size_t)`
  - after:  `if: (cast: (size_t) grown) > c.SIZE_MAX / sizeof(@char) || (cast: (size_t) grown) > c.SIZE_MAX / c.sizeof(c.size_t)`
- R3 `selfbuild/src/l2src/l2_copy_uses.lm2:68`
  - before: `char@@: resized_texts (cast: (char@@) c.realloc((cast: (@) texts[0]), (cast: (size_t) grown) * sizeof(char@)))`
  - after:  `@@char: resized_texts (cast: (@@char) c.realloc((cast: (@) texts[0]), (cast: (size_t) grown) * sizeof(@char)))`
- R3 `selfbuild/src/l2src/l2_driver.lm2:651`
  - before: `if: gargc_cell[0] <= 0 || capacity > c.SIZE_MAX / sizeof(c.Lmx@) || capacity > c.SIZE_MAX / c.sizeof(c.size_t) || capacity > c.SIZE_MAX / sizeof(@)`
  - after:  `if: gargc_cell[0] <= 0 || capacity > c.SIZE_MAX / sizeof(@c.Lmx) || capacity > c.SIZE_MAX / c.sizeof(c.size_t) || capacity > c.SIZE_MAX / sizeof(@)`
- R4 `selfbuild/src/l2src/l1_backend_emit.lm2:2814`
  - before: `fn: l1_getcwd_owned () char@`
  - after:  `fn: l1_getcwd_owned () @char`
- R4 `selfbuild/src/l2src/l1_backend_platform_posix.lm2:10`
  - before: `fn: l1_getcwd (char@: buffer; size_t: size) char@`
  - after:  `fn: l1_getcwd (@char: buffer; size_t: size) @char`
- R4 `selfbuild/src/l2src/l1_backend_platform_win.lm2:10`
  - before: `fn: l1_getcwd (char@: buffer; size_t: size) char@`
  - after:  `fn: l1_getcwd (@char: buffer; size_t: size) @char`
- R5 `selfbuild/src/l2src/l2_graph_build.lm2:698`
  - before: `const: @: bytes char lm_graph_p0_data(text)`
  - after:  `const: @char: bytes lm_graph_p0_data(text)`
- R5 `selfbuild/tests/cdoor/c_call_one_actual.lm2:10`
  - before: `@: p char 0`
  - after:  `@char: p 0`
- R5 `selfbuild/tests/cdoor/c_call_one_actual.lm2:11`
  - before: `@: q char 0`
  - after:  `@char: q 0`
- R6 `selfbuild/src/l2src/lmx_process_deadline.lm2:54`
  - before: `@: d c.LmxProcessDeadline`
  - after:  `@c.LmxProcessDeadline: d`
- R6 `selfbuild/tests/cdoor/c_call_one_actual.lm2:9`
  - before: `@: s char "abc"`
  - after:  `@char: s "abc"`
- R6 `selfbuild/tests/cdoor/c_call_one_actual_root.lm2:6`
  - before: `@: s char "abc"`
  - after:  `@char: s "abc"`
- R7 `selfbuild/src/l2src/lmx_process_deadline.lm2:8`
  - before: `fn: lmx_process_deadline_arm (@: d c.LmxProcessDeadline; size_t: deadline) int`
  - after:  `fn: lmx_process_deadline_arm (@c.LmxProcessDeadline: d; size_t: deadline) int`
- R7 `selfbuild/src/l2src/lmx_process_deadline.lm2:39`
  - before: `fn: lmx_process_deadline_disarm (@: d c.LmxProcessDeadline) int`
  - after:  `fn: lmx_process_deadline_disarm (@c.LmxProcessDeadline: d) int`
- R7 `selfbuild/src/l2src/lmx_schedule.lm2:4`
  - before: `fn: lmx_schedule_init (@: slot c.LmxSchedule; @: arena c.LmxArena; @: owner void; ulong: limit) int`
  - after:  `fn: lmx_schedule_init (@c.LmxSchedule: slot; @c.LmxArena: arena; @: owner; ulong: limit) int`
- R8 `l2src/parser_alloc_port.lm2:17`
  - before: `fn: p0_node_kind_class_name (c.LmP0NodeKind: kind) const: @: char`
  - after:  `fn: p0_node_kind_class_name (c.LmP0NodeKind: kind) const: @char`
- R8 `l2src/parser_alloc_port.lm2:38`
  - before: `fn: p0_new_structure (@: c.LmP0Document document; size_t: line; size_t: column) @: c.LmP0Structure`
  - after:  `fn: p0_new_structure (@: c.LmP0Document document; size_t: line; size_t: column) @c.LmP0Structure`
- R8 `l2src/parser_alloc_port.lm2:47`
  - before: `fn: p0_new_frame (@: c.LmP0Document document; size_t: line; size_t: column) @: c.LmP0Frame`
  - after:  `fn: p0_new_frame (@: c.LmP0Document document; size_t: line; size_t: column) @c.LmP0Frame`
- R9 `selfbuild/src/l2src/l2_driver.lm2:232`
  - before: `@: head void item`
  - after:  `@: head item`
- R9 `selfbuild/src/l2src/l2_driver.lm2:248`
  - before: `@: head void c.lmx_arena_ref_value(item, 0U)`
  - after:  `@: head c.lmx_arena_ref_value(item, 0U)`
- R9 `selfbuild/src/l2src/l2_driver.lm2:281`
  - before: `@: value void 0`
  - after:  `@: value 0`
- R10 `l2src/tests/unit_const_char_return.lm2:4`
  - before: `fn: text () const: @(char)`
  - after:  `fn: text () const: @char`
- R10 `l2src/tests/unit_const_foreign_return.lm2:7`
  - before: `fn: same_text (const: @(c.LmP0Text t)) const: @(c.LmP0Text)`
  - after:  `fn: same_text (const: @c.LmP0Text: t) const: @c.LmP0Text`
- R10 `selfbuild/src/l2src/l2_driver.lm2:678`
  - before: `const: @@(phase_cell char (cast: (const: @@(char)) (@ c.phase)))`
  - after:  `const: @@(phase_cell char (cast: (const: @@char) (@ c.phase)))`
- R11 `l2src/parser_c_quoted.lm2:4`
  - before: `fn: lm_p0_line_break_width_at (const: @(char source); size_t: length; size_t: index) size_t`
  - after:  `fn: lm_p0_line_break_width_at (const: @char: source; size_t: length; size_t: index) size_t`
- R11 `l2src/parser_c_quoted.lm2:15`
  - before: `fn: lm_p0_scan_c_quoted_token (const: @(char text); size_t: end_index; size_t: quote_index) size_t`
  - after:  `fn: lm_p0_scan_c_quoted_token (const: @char: text; size_t: end_index; size_t: quote_index) size_t`
- R11 `l2src/parser_c_quoted.lm2:44`
  - before: `fn: lm_p0_starts_c_prefixed_quote (const: @(char text); size_t: end_index; size_t: start) int`
  - after:  `fn: lm_p0_starts_c_prefixed_quote (const: @char: text; size_t: end_index; size_t: start) int`

## 8. Idempotence

- Run 1 (apply to the snapshot of main): 34739 lines changed in 746 files.
- Run 2 (apply again to the run-1 output): 0 lines changed in 0 files. PASS: a second run changes nothing.

## 9. Lists

- Concrete type words: 451 (REPLACE-FORMS-TYPES.tsv, with the source of each word).
- Role words kept: Model, Resource, value.
- Size words kept in groups: N, sizes.

## 10. Remaining capitalised words and c.X words (the real questions)

Each word is flagged, not changed. A type is added to the list only from the kernel declarations (section 9).

| word | flagged occurrences | reasons |
|---|---:|---|
| c.void | 69 | c.X word not on the concrete list; double prefix @@: with a type (not in the table); postfix type not on the concrete list; result @: W in a head, W not on the list (not changed) |
| Hw | 65 | capitalised name first (@: Name word): type or role? |
| ZeroX | 39 | capitalised word after the name, not on the list: type or role? |
| c.LmxScalarType9 | 23 | 2-argument cast @: W, W not on the list (not changed); c.X word not on the concrete list |
| Any | 20 | capitalised word after the name, not on the list: type or role? |
| Point | 20 | double prefix @@: with a type (not in the table) |
| RefHolder | 17 | capitalised word after the name, not on the list: type or role? |
| FullRead | 17 | capitalised word after the name, not on the list: type or role?; result @: W in a head, W not on the list (not changed) |
| c.L2TestAllocVTable | 14 | group after or before a prefix: word not on the list and not a size word |
| c.L2TestAllocVTable av | 14 | group after or before a prefix: word not on the list and not a size word |
| c.LmP0Text | 14 | type before the name (@: T name) |
| RefBox | 13 | capitalised word after the name, not on the list: type or role? |
| Hc | 12 | capitalised name first (@: Name word): type or role? |
| c.LmP0Document | 11 | type before the name (@: T name) |
| Empty | 10 | capitalised word after the name, not on the list: type or role? |
| R | 10 | type before the name (@: T name) |
| Hv | 9 | capitalised name first (@: Name word): type or role? |
| Inner | 9 | double prefix @@: with a type (not in the table); type before the name (@: T name) |
| AltRead | 8 | capitalised word after the name, not on the list: type or role? |
| Hb | 7 | capitalised name first (@: Name word): type or role? |
| Code | 7 | capitalised word after the name, not on the list: type or role? |
| c.PNode | 6 | double prefix @@: with a type (not in the table) |
| Hp | 5 | capitalised name first (@: Name word): type or role? |
| Data | 5 | capitalised word after the name, not on the list: type or role? |
| Inner2 | 5 | capitalised word after the name, not on the list: type or role? |
| Two | 5 | capitalised word after the name, not on the list: type or role? |
| c.Lmx | 5 | double prefix @@: with a type (not in the table) |
| c.LmxScalarType31 | 4 | 2-argument cast @: W, W not on the list (not changed); c.X word not on the concrete list |
| c.Member139Steps | 4 | c.X word not on the concrete list |
| Hf | 4 | capitalised name first (@: Name word): type or role? |
| Node | 4 | capitalised word after the name, not on the list: type or role? |
| Far | 4 | capitalised word after the name, not on the list: type or role? |
| Second | 4 | capitalised word after the name, not on the list: type or role? |
| Formed | 4 | capitalised word after the name, not on the list: type or role? |
| Missing | 4 | capitalised word after the name, not on the list: type or role? |
| LibM | 4 | capitalised word after the name, not on the list: type or role? |
| Other | 4 | double prefix @@: with a type (not in the table); type before the name (@: T name) |
| c.LmOwnPtrStack | 4 | type before the name (@: T name) |
| c.LmxScalarType26 | 3 | 2-argument cast @: W, W not on the list (not changed); c.X word not on the concrete list |
| c.LmxScalarType10 | 3 | 2-argument cast @: W, W not on the list (not changed); c.X word not on the concrete list |
| c.LmxScalarType8 | 3 | 2-argument cast @: W, W not on the list (not changed); c.X word not on the concrete list |
| Hq | 3 | capitalised name first (@: Name word): type or role? |
| NullBox | 3 | capitalised word after the name, not on the list: type or role? |
| Has | 3 | capitalised word after the name, not on the list: type or role? |
| LibA | 3 | capitalised word after the name, not on the list: type or role? |
| Alt | 3 | capitalised word after the name, not on the list: type or role? |
| Takes | 3 | capitalised word after the name, not on the list: type or role? |
| OnlyY | 3 | capitalised word after the name, not on the list: type or role? |
| OnlyQ | 3 | capitalised word after the name, not on the list: type or role?; result @: W in a head, W not on the list (not changed) |
| Alias | 3 | type before the name (@: T name) |
| c.L2Tm | 2 | c.X word not on the concrete list |
| c.int8_t | 2 | c.X word not on the concrete list |
| c.div_t | 2 | c.X word not on the concrete list |
| c.L2Lconv | 2 | c.X word not on the concrete list |
| Banana | 2 | capitalised name first (@: Name word): type or role? |
| Hd | 2 | capitalised name first (@: Name word): type or role? |
| Hs | 2 | capitalised name first (@: Name word): type or role? |
| Hu | 2 | capitalised name first (@: Name word): type or role? |
| Hn | 2 | capitalised name first (@: Name word): type or role? |
| Hi | 2 | capitalised name first (@: Name word): type or role? |
| Hx | 2 | capitalised name first (@: Name word): type or role? |
| Number | 2 | capitalised name first (@: Name word): type or role? |
| Literal | 2 | capitalised name first (@: Name word): type or role? |
| Callables | 2 | capitalised word after the name, not on the list: type or role? |
| I | 2 | capitalised word after the name, not on the list: type or role? |
| N | 2 | capitalised word after the name, not on the list: type or role? |
| Branch | 2 | capitalised word after the name, not on the list: type or role? |
| TwoRead | 2 | capitalised word after the name, not on the list: type or role? |
| NoData | 2 | capitalised word after the name, not on the list: type or role? |
| OccNothing | 2 | capitalised word after the name, not on the list: type or role? |
| OccModel | 2 | capitalised word after the name, not on the list: type or role? |
| OccRead | 2 | capitalised word after the name, not on the list: type or role? |
| FactModel | 2 | capitalised word after the name, not on the list: type or role? |
| C | 2 | capitalised word after the name, not on the list: type or role? |
| M1 | 2 | capitalised word after the name, not on the list: type or role? |
| Target | 2 | capitalised word after the name, not on the list: type or role? |
| LibD | 2 | capitalised word after the name, not on the list: type or role? |
| OnlyX | 2 | capitalised word after the name, not on the list: type or role? |
| c.WCHAR | 2 | double prefix @@: with a type (not in the table) |
| c.L2ForeignPair | 2 | group after or before a prefix: word not on the list and not a size word; result @: W in a head, W not on the list (not changed) |

