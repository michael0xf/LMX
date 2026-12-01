# REPLACE-FORMS-REPORT: phase B dry run, rerun with heads, casts, groups (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus decisions 0-4). Rules and decisions: REPLACE-FORMS-README.md.
Run on a dry copy only (build2/haiku-pf-dry/, ignored by git). The tracked tree is not changed.
Source: main (commit fa95c868b6a2b66dcf81b8de6eef38ed0b7f872f). Script: replace_forms.py.

## 1. Scope

In scope: 2530 tracked .lm2 and .lm3 files. Excluded (count):

- dev/ (out: Opus decision 4): 5067
- steps/handoff (frozen hand-over snapshots) and steps/witnesses (HISTORY, Opus 1 Dec): 1141
- tests/*examples (derived from docs/, through their registrars): 934
- docs/ (documents; spec examples go through their registrars): 821
- history-named paths: 67

## 2. Rules: changed lines and applications

| rule | meaning | lines changed | applications |
|---|---|---:|---:|
| R1 | postfix mark on the type of a declaration moves to the front of the type: `@T: name v`, `@@T: name v` (a double mark gives `@@T`) | 21637 | 29110 |
| R2 | postfix mark on a type inside a cast moves to the front: `(cast: (@T) x)`; also inside a constant-qualified cast | 17292 | 19036 |
| R2b | two-argument cast: the type moves to the norm form, void is dropped: `(cast: (@T) x)`, `(cast: (@) x)`, `(cast: (@@T) x)` | 874 | 1103 |
| R3 | postfix mark on a type inside sizeof moves to the front: `sizeof(@T)` | 263 | 264 |
| R4 | postfix mark on a function result type (paren depth 0 of a fn: or sub: head) moves to the front: `@T` | 698 | 698 |
| R5 | a type after the name, followed by a value, moves in front of the name: `@T: name v` (T on the list) | 1541 | 1541 |
| R6 | a type after the name at statement end moves in front of the name: `@T: name` (T on the list) | 98 | 98 |
| R7 | a formal with a type after the name, inside a group: `(@T: p)` (T on the list) | 473 | 967 |
| R8 | a result type at paren depth 0 of a head moves to the norm form: `@T`; void gives `@` | 139 | 139 |
| R9 | void after the name is dropped, the value stays: `@: name v` | 1163 | 1201 |
| R10 | no grouped base: a type in parentheses before a mark, or in a group after a prefix, moves to the norm form: `@@T: n`, `[]T: n`, `@T`, `[]T`, `@` | 3 | 3 |
| R11 | a group after a prefix holding a type and a name moves to the norm form: `@T: n`, `[]T: n` | 85 | 94 |
| R12 | type before the name, single prefix: `@T: name v` (T on the list) | 202 | 309 |
| R12v | void before the name, single prefix: `@: name v`; the value after the name is held from the type rules | 18 | 18 |
| R5d | R5 for the double prefix: `@@T: name v` (T on the list); the same mechanism as R5 | 153 | 153 |
| R6d | R6 for the double prefix: `@@T: name` (T on the list) | 0 | 0 |
| R7d | R7 for the double prefix: `(@@T: p)` (T on the list) | 33 | 38 |
| R9d | R9 for the double prefix: void after the name dropped: `@@: name v` | 214 | 234 |
| R12d | type before the name, double prefix: `@@T: name v` (T on the list) | 15 | 15 |
| R12dv | void before the name, double prefix: `@@: name v` | 2 | 2 |
| R13 | depth count after a single mark: `@(N)T` with N a digit becomes N marks: `@@T` for N = 2 (Opus, 1 Dec) | 0 | 0 |

Lines changed (any rule): 35172 in 519 files. Lines flagged: 83. Head lines (fn:/sub:) changed: 5963 of 5968 with a form.

## 3. Flags: not changed, for a person (grouped by reason)

| reason | occurrences | distinct words | most frequent words (count) |
|---|---:|---:|---|
| capitalised word first (a name or a type?): type or role? | 51 | 26 | Hw (15), Hv (6), Hb (3), Banana (2), Hq (2), Hf (2), Hi (2), Hd (1) |
| group after or before a prefix: word not on the list and not a size word | 31 | 15 | phase_cell (5), withZero (5), value (4), Foo (2), room_tag_cell (2), grid (2), [](value) (2), rn_shadow (2) |
| line left unchanged: a group after a prefix that is not a count would remain | 7 | 1 | line (7) |
| type before the name, no name follows it (not changed) | 7 | 3 | R merge (5), S merge (1), Alias S (1) |
| capitalised word after the name, not on the list: type or role? | 4 | 1 | Missing (4) |
| postfix mark in another context (not in the table) | 1 | 1 | c.LmxScalarABI (postfix, 1 marks) (1) |
| result type in a head, word not on the list (not changed) | 1 | 1 | GArgs (1) |

Full grouped list: REPLACE-FORMS-FLAGGED.tsv. Every flagged line: the --lines file (build2, not versioned).

## 4. Kept by rule (not changed, not flagged)

| kept as | occurrences | most frequent words (count) |
|---|---:|---|
| untyped reference @: name or @@: name | 2923 | @: cell (192), @: value (188), @: char (134), @: raw (117), @@: out (111), @: p (80), @@: refs (70), @: source (60) |
| value expression after the name (call, path or index) | 862 | node (494), c.lmx_graph_get_in (40), c.calloc (38), c.lmx_graph_int (24), c.lmx_graph_value_in (17), main (16), fd_cell (13), data (10) |
| lowercase word after the name: value (inventory-B rule) | 127 | raw (9), r (6), rn_shadow (6), bad (4), replacement (4), a (4), handle (3), p (3) |
| role word after the name (value, Model, Resource) | 34 | Model (33), value (1) |
| rank or depth digits in a group: [](2)T, @(3)T | 6 | 2 (3), 3 (3) |
| size word in a group: [](N)T, [](sizes)T | 4 | sizes (4) |

## 5. Held by scope (not changed)

- c.array lines: 21 lines (decided after the inventory, per Fable 3).

## 6. Per folder (run 1)

| folder | files | files changed | changed lines | flagged lines | held lines |
|---|---:|---:|---:|---:|---:|
| l2src/tests | 1213 | 145 | 267 | 4 | 0 |
| selfbuild/tests | 1084 | 224 | 2599 | 71 | 0 |
| selfbuild/src | 75 | 71 | 28929 | 8 | 20 |
| tests/l2 | 59 | 0 | 0 | 0 | 0 |
| selfbuild/tools | 37 | 37 | 1590 | 0 | 0 |
| l2src | 22 | 18 | 67 | 0 | 0 |
| tests/parser | 16 | 4 | 16 | 0 | 1 |
| tools/lmx_dev | 16 | 12 | 870 | 0 | 0 |
| tools/l2 | 8 | 8 | 834 | 0 | 0 |

## 7. Sample diff per rule (first three changed lines per rule)

- R1 `selfbuild/src/l2src/l1_backend_emit.lm2:10`
  - after:  `fn: l1_emit_call_frame (@c.FILE: out; const: (@c.LmP0Frame: frame); const: (@char: path); const: (@c.LmP0Node: source_node)) int`
- R1 `selfbuild/src/l2src/l1_backend_emit.lm2:11`
  - after:  `@int: throw_ok_cell (cast: (@int) (@ c.l1_throw_ok))`
- R1 `selfbuild/src/l2src/l1_backend_emit.lm2:15`
  - after:  `const: (@c.LmP0Text: head)`
- R2 `selfbuild/src/l2src/l1_backend_emit.lm2:11`
  - after:  `@int: throw_ok_cell (cast: (@int) (@ c.l1_throw_ok))`
- R2 `selfbuild/src/l2src/l1_backend_emit.lm2:49`
  - after:  `if: l1_emit_arg_list(out, (cast: (const: @c.LmP0Structure) (frame\body)), path) != 0`
- R2 `selfbuild/src/l2src/l1_backend_emit.lm2:65`
  - after:  `status := c.lm_p0_parse_bytes((cast: (const: @char) (data)), (cast: (size_t) (n)), (cast: (@@c.LmP0Document) (@ document)))`
- R2b `l2src/parser_alloc_port.lm2:40`
  - after:  `structure: (cast: (@c.LmP0Structure) lm_own_arena_new_zero(document\tree_arena, c.sizeof(structure[0])))`
- R2b `l2src/parser_alloc_port.lm2:49`
  - after:  `frame: (cast: (@c.LmP0Frame) lm_own_arena_new_zero(document\tree_arena, c.sizeof(frame[0])))`
- R2b `l2src/parser_alloc_port.lm2:64`
  - after:  `nd: (cast: (@c.LmP0Node) lm_own_arena_new_zero(document\tree_arena, c.sizeof(nd[0])))`
- R3 `selfbuild/src/l2src/l2_copy_uses.lm2:64`
  - after:  `if: (cast: (size_t) grown) > c.SIZE_MAX / sizeof(@char) || (cast: (size_t) grown) > c.SIZE_MAX / c.sizeof(c.size_t)`
- R3 `selfbuild/src/l2src/l2_copy_uses.lm2:68`
  - after:  `@@char: resized_texts (cast: (@@char) c.realloc((cast: (@) texts[0]), (cast: (size_t) grown) * sizeof(@char)))`
- R3 `selfbuild/src/l2src/l2_driver.lm2:651`
  - after:  `if: gargc_cell[0] <= 0 || capacity > c.SIZE_MAX / sizeof(@c.Lmx) || capacity > c.SIZE_MAX / c.sizeof(c.size_t) || capacity > c.SIZE_MAX / sizeof(@)`
- R4 `selfbuild/src/l2src/l1_backend_emit.lm2:2814`
  - after:  `fn: l1_getcwd_owned () @char`
- R4 `selfbuild/src/l2src/l1_backend_platform_posix.lm2:10`
  - after:  `fn: l1_getcwd (@char: buffer; size_t: size) @char`
- R4 `selfbuild/src/l2src/l1_backend_platform_win.lm2:10`
  - after:  `fn: l1_getcwd (@char: buffer; size_t: size) @char`
- R5 `selfbuild/src/l2src/l2_graph_build.lm2:698`
  - after:  `const: @char: bytes lm_graph_p0_data(text)`
- R5 `selfbuild/tests/cdoor/c_call_one_actual.lm2:10`
  - after:  `@char: p 0`
- R5 `selfbuild/tests/cdoor/c_call_one_actual.lm2:11`
  - after:  `@char: q 0`
- R6 `selfbuild/src/l2src/lmx_process_deadline.lm2:54`
  - after:  `@c.LmxProcessDeadline: d`
- R6 `selfbuild/tests/cdoor/c_call_one_actual.lm2:9`
  - after:  `@char: s "abc"`
- R6 `selfbuild/tests/cdoor/c_call_one_actual_root.lm2:6`
  - after:  `@char: s "abc"`
- R7 `selfbuild/src/l2src/lmx_process_deadline.lm2:8`
  - after:  `fn: lmx_process_deadline_arm (@c.LmxProcessDeadline: d; size_t: deadline) int`
- R7 `selfbuild/src/l2src/lmx_process_deadline.lm2:39`
  - after:  `fn: lmx_process_deadline_disarm (@c.LmxProcessDeadline: d) int`
- R7 `selfbuild/src/l2src/lmx_schedule.lm2:4`
  - after:  `fn: lmx_schedule_init (@c.LmxSchedule: slot; @c.LmxArena: arena; @: owner; ulong: limit) int`
- R8 `l2src/parser_alloc_port.lm2:17`
  - after:  `fn: p0_node_kind_class_name (c.LmP0NodeKind: kind) const: @char`
- R8 `l2src/parser_alloc_port.lm2:38`
  - after:  `fn: p0_new_structure (@c.LmP0Document: document; size_t: line; size_t: column) @c.LmP0Structure`
- R8 `l2src/parser_alloc_port.lm2:47`
  - after:  `fn: p0_new_frame (@c.LmP0Document: document; size_t: line; size_t: column) @c.LmP0Frame`
- R9 `selfbuild/src/l2src/l2_driver.lm2:232`
  - after:  `@: head item`
- R9 `selfbuild/src/l2src/l2_driver.lm2:248`
  - after:  `@: head c.lmx_arena_ref_value(item, 0U)`
- R9 `selfbuild/src/l2src/l2_driver.lm2:281`
  - after:  `@: value 0`
- R10 `l2src/tests/unit_const_char_return.lm2:4`
  - after:  `fn: text () const: @char`
- R10 `l2src/tests/unit_const_foreign_return.lm2:7`
  - after:  `fn: same_text (const: @c.LmP0Text: t) const: @c.LmP0Text`
- R10 `selfbuild/tests/dyn/place_write_form.lm2:200`
  - after:  `[]: @Inner refs 2`
- R11 `l2src/parser_c_quoted.lm2:4`
  - after:  `fn: lm_p0_line_break_width_at (const: @char: source; size_t: length; size_t: index) size_t`
- R11 `l2src/parser_c_quoted.lm2:15`
  - after:  `fn: lm_p0_scan_c_quoted_token (const: @char: text; size_t: end_index; size_t: quote_index) size_t`
- R11 `l2src/parser_c_quoted.lm2:44`
  - after:  `fn: lm_p0_starts_c_prefixed_quote (const: @char: text; size_t: end_index; size_t: start) int`
- R12 `l2src/convert.lm2:4`
  - after:  `columns: (class: from) (class: to) (categoryFlag: forbidden) (@char: kind) (@char: receiver) (@char: impl)`
- R12 `l2src/parser_alloc_port.lm2:34`
  - after:  `sub: p0_free_node (@c.LmP0Node: nd)`
- R12 `l2src/parser_alloc_port.lm2:38`
  - after:  `fn: p0_new_structure (@c.LmP0Document: document; size_t: line; size_t: column) @c.LmP0Structure`
- R12v `l2src/tests/entry_index.lm2:15`
  - after:  `@: buf`
- R12v `l2src/tests/entry_strcmp.lm2:17`
  - after:  `@: buf`
- R12v `l2src/tests/repro_fnptr_value.lm2:24`
  - after:  `sub: p0_probe_delete_item (@: object)`
- R5d `selfbuild/tests/dyn/address_of_local.lm2:12`
  - after:  `@@int: quote 0`
- R5d `selfbuild/tests/dyn/address_of_local.lm2:20`
  - after:  `@@char: quote 0`
- R5d `selfbuild/tests/dyn/comma_boundary.lm2:13`
  - after:  `@@Inner: q @ r`
- R7d `selfbuild/tests/dyn/entry_admission_order.lm2:46`
  - after:  `fn: ptr_take (@@Point: pp; int: q) int`
- R7d `selfbuild/tests/dyn/entry_admission_order.lm2:50`
  - after:  `fn: gp (@@Point: pp; int: q) int`
- R7d `selfbuild/tests/dyn/entry_admission_order.lm2:65`
  - after:  `fn: f (@@Point: pp; int: q) int`
- R9d `selfbuild/src/l2src/l2_driver.lm2:280`
  - after:  `@@: slot 0`
- R9d `selfbuild/src/l2src/l2_driver.lm2:649`
  - after:  `@@: seen_node 0`
- R9d `selfbuild/src/l2src/l2_driver.lm2:1590`
  - after:  `@@: original 0`
- R12d `l2src/tests/entry_argc_bad.lm2:2`
  - after:  `fn: main (@@float: argv) int`
- R12d `l2src/tests/known_gap_prefix_load_live_chain.lm2:21`
  - after:  `fn: call_through (@@unsigned: slot) int`
- R12d `l2src/tests/known_gap_prefix_load_live_chain.lm2:30`
  - after:  `@@unsigned: slot`
- R12dv `l2src/tests/library_sizeof_ptr_forms.lm2:19`
  - after:  `@@: keys`
- R12dv `l2src/tests/unit_sizeof_type_frame.lm2:25`
  - after:  `@@: owned`

## 8. Idempotence

- Run 1 (apply to the snapshot of main): 35172 lines changed in 519 files.
- Run 2 (apply again to the run-1 output): 0 lines changed in 0 files. PASS: a second run changes nothing.

## 9. Lists

- Concrete type words: 548 (REPLACE-FORMS-TYPES.tsv, with the source of each word).
- Role words kept: Model, Resource, value.
- Size words kept in groups: N, sizes.

## 10. Remaining capitalised words and c.X words (the real questions)

Each word is flagged, not changed. A type is added to the list only from the kernel declarations (section 9).

| word | flagged occurrences | reasons |
|---|---:|---|
| Hw | 15 | capitalised word first (a name or a type?): type or role? |
| Hv | 6 | capitalised word first (a name or a type?): type or role? |
| R | 5 | type before the name, no name follows it (not changed) |
| Missing | 4 | capitalised word after the name, not on the list: type or role? |
| Hb | 3 | capitalised word first (a name or a type?): type or role? |
| Banana | 2 | capitalised word first (a name or a type?): type or role? |
| Hq | 2 | capitalised word first (a name or a type?): type or role? |
| Hf | 2 | capitalised word first (a name or a type?): type or role? |
| Hi | 2 | capitalised word first (a name or a type?): type or role? |
| Foo | 2 | group after or before a prefix: word not on the list and not a size word |
| Hd | 1 | capitalised word first (a name or a type?): type or role? |
| Ww | 1 | capitalised word first (a name or a type?): type or role? |
| Hc | 1 | capitalised word first (a name or a type?): type or role? |
| Ho | 1 | capitalised word first (a name or a type?): type or role? |
| Hs | 1 | capitalised word first (a name or a type?): type or role? |
| Hh | 1 | capitalised word first (a name or a type?): type or role? |
| Hu | 1 | capitalised word first (a name or a type?): type or role? |
| Hb2 | 1 | capitalised word first (a name or a type?): type or role? |
| Hn | 1 | capitalised word first (a name or a type?): type or role? |
| Hp | 1 | capitalised word first (a name or a type?): type or role? |
| Hx | 1 | capitalised word first (a name or a type?): type or role? |
| R1 | 1 | capitalised word first (a name or a type?): type or role? |
| R2 | 1 | capitalised word first (a name or a type?): type or role? |
| R3 | 1 | capitalised word first (a name or a type?): type or role? |
| Number | 1 | capitalised word first (a name or a type?): type or role? |
| Literal | 1 | capitalised word first (a name or a type?): type or role? |
| Ref | 1 | capitalised word first (a name or a type?): type or role? |
| Src | 1 | capitalised word first (a name or a type?): type or role? |
| Mixed | 1 | capitalised word first (a name or a type?): type or role? |
| GArgs | 1 | result type in a head, word not on the list (not changed) |
| S | 1 | type before the name, no name follows it (not changed) |
| Alias | 1 | type before the name, no name follows it (not changed) |

