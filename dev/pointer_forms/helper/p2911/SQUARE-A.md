# SQUARE-A — every P0 site that reads `[` or `]`

Request ID: CODER-HELPER-S3-SQUARE-20261204-S3. Helper, 4 December 2026. Section A of the square-forms inventory;
sections B–G are other workers' files; SQUARE-INVENTORY.md is assembled later.

Norm: [next_core_tasks_v3.md#square-bracket-receiver-20261128](../../../next_core_tasks_v3.md) (:527-536) and
:447-448, :453-454; [docs/spec/BRACKET_SUBPARSER.ru.md](../../../docs/spec/BRACKET_SUBPARSER.ru.md)
(#square-receiver §9, #square-acceptance §10, #square-rejections); plan §29.9
(next_core_tasks_v3.md :1699-1724, the six forms); docs/spec/TENSOR_EXPRESSIONS.md.
Where the norm is silent this file says «норма молчит».

## 0. Active copies

Verified with `python -I -B dev/pointer_forms/coder/p2911/shadow_check.py` against BOTH overlay trees
(`build2/opus-lw/strings-check/tree-win` and `tree-linux`): all three files report SAME, shadowed: 0.

| File | Copy | shadow_check |
| --- | --- | --- |
| p0_parser.lm2 | `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` (8812 lines) | SAME tree-win, SAME tree-linux |
| p0_scan.lm2 | `dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2` (306 lines) | SAME tree-win, SAME tree-linux |
| p0_text.lm2 | `dev/leaf_writer/opus/l1/tree1c/src/l2src/p0_text.lm2` (110 lines) | SAME tree-win, SAME tree-linux |

No sibling copies exist that could shadow them: p0_parser.lm2 has no s5 copy, p0_scan.lm2 has no src copy,
p0_text.lm2 has no second copy in tree1c.

Probe tool (read-only runs): `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`,
p0 mode `T 0 entry 0 -- p0 FILE`. Cases: `dev/pointer_forms/helper/p2911/probes/square/cases/sa_*.lmx`;
trees saved to `dev/pointer_forms/helper/p2911/square-cases/sa-p0-*.txt`.

## 1. p0_parser.lm2 — byte sites (char literals `'['`/`']'`; no numeric 91/93 in this file)

31 byte-comparison lines in 16 reading functions, plus one printer that reports the Square node flag.
Order: head helpers, layout scanner, compact pieces, field loop, validators, lowering, dump.

| Site (function) | file:line | Bytes | What it reads / form class | How verified |
| --- | --- | --- | --- | --- |
| `lm_p0_byte_ends_operand` | p0_parser.lm2:430 | `]` | VALUE/INDEX: a `]` completes an operand; the next `@` series becomes a POSTFIX (Р156, `t[2]@`) | code read; probe `sa_value_index` (`x[2]` atoms) |
| `lm_p0_skip_bounded` | p0_parser.lm2:464, 468 | `[` `]` | one bounded group written whole: both bracket kinds with depth; strings/exact names skipped; returns after = close+1 | code read; used by `split_base` (head bases) |
| `lm_p0_empty_square_at` | p0_parser.lm2:484, 496 | `[` `]` | TYPE `[]T` written empty square: `[`, trivia (spaces, breaks, `#` comment), `]`; returns after = `]`+1 | probes `sa_type_empty`, `sa_head_empty` |
| `lm_p0_split_base` | p0_parser.lm2:527, 556, 557 | `[` | head base: `[` at start → bounded base kind 5 (skip_bounded); `[` after a word: empty square ENDS the base (557 break), any other square → skip_bounded, kind 2 (path with index) | probes `sa_dense_field` (head `[1 2 3]`), `sa_exact_bracket_name` |
| `lm_p0_head_split` / `lm_p0_scan_suffix_run` | p0_parser.lm2:502-517, 573-582 | (via `empty_square_at`) | TYPE suffix run: each `@` and each written `[]` is one suffix; `[5]@int` head splits base + suffixes | probes `sa_ptr_axes_five` (head `[5]@int`), `sa_type_size` |
| `lm_p0_layout_scan_run` | p0_parser.lm2:1671, 1684, 1692 | `[` `]` | layout line scanner: `[` pushes the current indent/dot level on the delimiter stack (1684), `]` pops (1692); a next line whose first byte matches the top delimiter continues the form (1671) — multi-line bracket forms | probe `sa_multiline_index` (multi-line index parses via `parse_group`) |
| `lm_p0_type_base_follows` | p0_parser.lm2:3082 | `[` | after a prefix square or counted group a base or further prefix follows: word, `@`, `[`, `(`, backquote — the `[](N)T`, `@(P)[pick(n)]int` chains | probes `sa_type_counter`, `sa_ptr_counter_depth` |
| `lm_p0_append_compact_atom_pieces` — the square branch | p0_parser.lm2:3126, 3131, 3136, 3150, 3153, 3155 | `[` `]` | THE compact square branch: `find_matching_bracket` once (3131); if glued to a prefix chain with a base after → bounded Square Structure (`append_prefix_group` + `LM_P0_NODE_SQUARE`, 3136-3146, `square_after := close+1`); otherwise the attached index/constructor: atom `[` (3150) + `lm_p0_index_content` (3153) + atom `]` (3155), `i := close+1`, prefix chain closed | probes `sa_value_index`, `sa_slice_two`, `sa_occurrence`, `sa_compact_op_star`, `sa_dense_value` |
| `lm_p0_skip_field_space` | p0_parser.lm2:3420 | `]` | bounded-form continuation: after a line break inside a bounded form the first content byte may be `)` or `]` (diagnostic 13 otherwise) | code read |
| `lm_p0_find_matching_bracket` | p0_parser.lm2:3615, 3618 | `[` `]` | the ONE pair finder: nested `[` counted (bracket_depth), `]` at depth 0 closes; parens tracked separately; brace marks, strings, comments, C quotes/chars skipped; returns close_index = position OF `]`; failure = diagnostic 5 "unclosed index bracket form" | probes `sa_unclosed` (error 5), `sa_brace_in_index` (`{n}` one MIX node inside) |
| `lm_p0_find_colon` | p0_parser.lm2:3695, 3698 | `[` `]` | colon search over a text: both bracket kinds (with parens) raise/lower depth, so a structural colon inside any bounded form is skipped (trailer items, :5645) | code read |
| `lm_p0_counter_after` | p0_parser.lm2:3941 | `[` | after a counted group's `)`: the head continues when `@`, `[`, a backquote or a word byte follows (`[](N)int:`, `@(N)@T:`) | probes `sa_type_counter`, `sa_type_ptr_depth` |
| `lm_p0_scan_head` | p0_parser.lm2:4008, 4018, 4027, 4036, 4038, 4040, 4045, 4052, 4073 | `[` `]` | head span reader: exact name followed by `\`/`[`/`@` continues the head (4008); `prefix_open` starts at `@`/`[` (4018); counted-group case (4027); `[` → empty-square marker (4038) + `find_matching_bracket`, `i := close+1` (4036-4043); `]` ENDS the head (4045); quoted-name boundary (4052); `implicit_address_base` for `[]@…` with no following `(` (4073) | probes `sa_type_empty`, `sa_type_mixed_ptrs`, `sa_unmatched_close` (head ends at `]`) |
| `lm_p0_field_start_looks_explicit_frame` | p0_parser.lm2:4082-4105 (via `scan_head`) | (indirect `[`) | lookahead at a field start: calls `scan_head`, so every `[` in the candidate head is pair-found once here | code read |
| `lm_p0_parse_fields_until_with_layout` — field-start square group | p0_parser.lm2:4623, 4624, 4630, 5087-5101 | `[` `]` | field start: `[` that is NOT an explicit-frame head and whose previous byte is not `)` → the explicit group of elements (Р156): finder (4624) + `LM_P0_NODE_SQUARE` Structure (4630); single-line → the same loop restarts on the bytes BETWEEN the brackets; multi-line → `lm_p0_parse_group`; the loop resumes at `close_index+1` (BOUNDED_STRUCTURE resume) — `]` is inside the group span, never an atom | probes `sa_dense_field` (Square as frame head via split), `sa_dense_value`, `sa_braced_expr`, `sa_whitespace_group` |
| `lm_p0_parse_fields_until_with_layout` — receiver boundary | p0_parser.lm2:4781, 4782 | `[` | when a head is followed by `(`, `[...]` pairs are skipped by the finder while the operator scan computes where the receiver head ends | code read |
| `lm_p0_parse_fields_until_with_layout` — stray `]` | p0_parser.lm2:4958 | `]` | `]` at a field start with an empty head: diagnostic 33 "unmatched closing bracket" — every `[` takes its `]` with it | probe `sa_unmatched_close` (error 33) |
| `lm_p0_validate_disabled_item_text` | p0_parser.lm2:6058, 6060, 6075 | `[` `]` | disabled (inactive) items: balance of both bounded forms; `[` → finder + depth, `]` at depth 0 → diagnostic 33 | code read |
| `lm_p0_lower_types_head` | p0_parser.lm2:8115 | `[` | lowering classification: a base of kind 2 that contains `[` (an index inside the base) is left as written (return 0) | code read |
| `lm_p0_dump_run` | p0_parser.lm2:8665 | — (no byte) | prints the `LM_P0_NODE_SQUARE` flag as `Square ` — the dump evidence for every Square node below | all probes with `Square` nodes |

Related non-byte markers read by the same machinery: `LM_P0_NODE_SQUARE` set at 3143 (compact square) and 4630
(field-start group), read back at 3220 (`lm_p0_type_square_empty`) and 3261; `LM_P0_FIELD_PARSE_INDEX_SUFFIX` governs slice handling inside an index at 4500, 4538, 4737,
4896, 4971; `lm_p0_index_content` (2954-3052) marks `:` nodes `LM_P0_NODE_SLICE_SEPARATOR`, refuses a third with
diagnostic 6, and flat-splices an index with no separator/question/semicolon between the `[`/`]` atoms.

## 2. p0_scan.lm2 — byte sites (numeric 91/93 at :28; char literals elsewhere)

| Site (function) | file:line | Bytes | What it reads / form class | How verified |
| --- | --- | --- | --- | --- |
| `lm_p0_scan_registry_compact_atom_piece` | p0_scan.lm2:28 (bytes 91, 93) | `[]` | the written EMPTY square is ONE 2-byte compact atom piece (`start+2`); a non-empty `[…]` is not a scanner piece | code read; probes `sa_type_empty` (head `[]int`), `sa_head_empty` |
| `lm_p0_surface_tail_is_empty` | p0_scan.lm2:212 | `[` | a `c.`/`py.` head whose tail is an index bracket right after the prefix: tail empty → refused by the head reader (`lm_p0_surface_tail_refused`) | code read |
| `lm_p0_scan_c_surface_atom` | p0_scan.lm2:234, 237 | `[` `]` | C surface extent: balanced `[...]` counted by depth, so `c.buf[i]` is one atom; a break or a top boundary outside brackets ends it | probe `sa_c_surface_index` (`c.FILE[0]` one atom) |
| `lm_p0_scan_c_surface_piece` | p0_scan.lm2:255, 258 | `[` `]` | the compact piece of a surface atom ends at an `@` OUTSIDE brackets (`c.FILE@`), never inside `[...]` | code read |

## 3. p0_text.lm2 — no sites

No byte 91/93, no `'['`/`']'` comparison in the file (it reads quotes 34/39, boundaries 40/41/35/44/59, breaks).
Nothing to catalog.

## 4. Who owns `]`, and what is returned after it

`lm_p0_find_matching_bracket` returns the position OF `]` (`close_index`); every owner computes `close+1`.
Three different owners of the produced-graph `]` exist today:

| Owner path | Consumes `]` as | Position after `]` returned by |
| --- | --- | --- |
| compact branch, `lm_p0_append_compact_atom_pieces` :3155 | an ATOM node (with the `[` atom :3150 around `lm_p0_index_content`'s region) | `i := close+1` in the same function |
| field-start bounded group, parse_fields :4624 → BOUNDED_STRUCTURE resume :5087-5101 | inside the group node's SPAN (`length := close-start+1`), never an atom | `i := close_index + 1U` on resume |
| span-only paths (`scan_head` :4036-4045, `split_base`/`skip_bounded`, receiver boundary :4782, `validate_disabled_item_text` :6060) | nothing (located and jumped) | `scan_head` sets `index := close+1`; `skip_bounded`/`empty_square_at` return `after` directly |

The layout scanner (:1684/:1692) only counts depth; it never returns a position after `]`.
So the norm's single wrapper (BRACKET_SUBPARSER §7: "Обёртка … потребляет скобку один раз … и возвращает позицию
после скобки") has no one-function counterpart in P0 today: the entry points and the `]` ownership differ per
production (atom / span / none).

## 5. How many times one bracket pair is scanned

`find_matching_bracket` call sites: :3131 (compact pieces), :4040 (`scan_head`), :4624 (field-start group),
:4782 (receiver boundary), :6060 (disabled items).

| Shape | Finder passes over the pair | Body parse |
| --- | --- | --- |
| single-line field with an index in the head, `int: a[5]` | 2 — `scan_head` (:4040, head span) + `append_compact_atom_pieces` (:3131, atoms) | once — `lm_p0_index_content` → `parse_fields_until` with INDEX_SUFFIX |
| single-line field-start group, `[1 2 3]` | 2 — lookahead `field_start_looks_explicit_frame` → `scan_head` (:4040) + parse_fields (:4624) | once — same loop restart (single-line) or `lm_p0_parse_group` (multi-line) |
| disabled item text | 1 per `[` (:6060, balance only) | none |
| any line, streaming | the layout scanner walks every arrived byte once per line (:1684/:1692, depth only) | — |
| trailer texts (`lm_p0_parse_trailer_item` :5645) | `find_colon` re-walks the text with bracket depth counting | — |

Both passes of the common shapes walk the body bytes to find `]`; the body is then parsed separately. This is the
repeated search the norm orders removed («Устранить повторный поиск и повторный парсинг селектора в построителе»,
next_core_tasks_v3 :529-530; «удаление повторного сканирования» :528) — recorded as present, i.e. the general
square subparser slice is still open.

## 6. Form classification with probe evidence

| Form | Where P0 reads it | Observed tree (probe) |
| --- | --- | --- |
| TYPE `[]T` | head kept as written (comment :419); span by `scan_head`; `[]` piece by p0_scan :28 | `frame head="[]int"` (sa_type_empty) |
| TYPE `[N]T`, `[N]@T` | head as written; base/suffix split (`split_base` kind 5 / `scan_suffix_run`) | `frame head="[5]int"`, `frame head="[5]@int"` (sa_type_size, sa_ptr_axes_five) |
| TYPE `[](N)T`, `@(N)T`, `[](2)@(3)int` | counted-group branch of `append_compact_atom_pieces` (parens) + `counter_after` :3941 + `type_base_follows` :3082 | `frame head="[](n)int"`, `frame head="@(2)int"`, `frame head="[](2)@(3)int"` (sa_type_counter, sa_type_ptr_depth, sa_ptr_counter_depth) |
| pointers over axes `[]@`, `[][]@@@@`, `@[]int` | `scan_head` :4008/:4018/:4073 (`implicit_address_base`), `split_base` | `frame head="[][]@@@int"`, `frame head="@[]int"` (sa_type_mixed_ptrs, sa_ptr_to_array) |
| mixed axes `[2][2]int` = `[](2)int` | `scan_head` finder per pair | both heads kept; nested Square initializer (sa_axes_flat, sa_counter_two) |
| VALUE `T[5]`, `T[5]: args` | head as written (`int[5]`) | `frame head="int[5]"` (sa_index_suffix) |
| occurrence `obj\[5]name` | compact atoms + index_content | atoms `o` `\` `[` `0` `]` `f` (sa_occurrence, sa_occurrence_named, sa_occurrence_computed) |
| attached index `base[index]` | atoms `[`/`]` :3150/:3155 + index_content :3153 | atoms `[`, `i`, `]` (sa_value_index) |
| slices `[a:b]`, `[::2]`, `[lo:hi:st]` | index_content :2954-3052, `:` marked SLICE_SEPARATOR, `::` = two, third refused | structure with `lo : hi` (3 fields) / `: : 2` (3 fields) / 5 fields (sa_slice_two, sa_slice_step, sa_slice_names) |
| conditional inside index `v[flag ? 1 : 2]` | INDEX_SUFFIX + pending conditionals: the `?` colon stays an operand | structure `flag ? 1 : 2` (5 fields, no slice mark) (sa_conditional_index) |
| compact production `[op`: `[**]`, `[*]`, `[+ 1:]`, `[* 1:0]` | the Square branch :3136-3146 (prefix chain + base follows) | ONE `Square` node holding the designator atom (and the axis rule kept as a written colon frame `1: 0` inside it), operands as sibling fields (sa_compact_op_starstar, sa_compact_op_star, sa_compact_reduce, sa_compact_op_rules) |
| whitespace group `[ 1 2 3 ]` | same Square branch/content path | `Square structure fields=3` — same node kind as the compact production (sa_whitespace_group) |
| dense literal `[1 2 3]`, nested `[[1 2] [3 4]]` | field-start group :4623-4630 / Square branch; as frame head via `split_base` kind 5 | `Square structure fields=3`; head `[1 2 3]`; nested Squares (sa_dense_field, sa_dense_value, sa_axes_flat, sa_nested_squares) |
| `[]` in VALUE, head `[]: pending` | `empty_square_at` + p0_scan `[]` piece | `Square structure fields=0` (present empty); `frame head="[]"` (sa_empty_value, sa_head_empty) |
| `{…}` inside brackets | delegated once: `find_matching_bracket` skips the brace mark; the mark's MIX structure is one node inside the index | `MIX structure fields=1` between `[` and `]` (sa_brace_in_index) |
| protected bytes: strings, exact names, comments, C surfaces | finder/skip helpers skip them; p0_scan C-surface depth | `c.FILE[0]` one atom; `` `[* 1:0]` `` one atom; `]` in a string ignored (sa_c_surface_index, sa_exact_in_brackets, sa_bracket_in_string, sa_bracket_in_comment) |
| negative: unclosed `[` | diagnostic 5 from the finder | error 5 "unclosed index bracket form" (sa_unclosed) |
| negative: stray `]` | diagnostic 33 at parse_fields :4958 / validate :6075 | error 33 "unmatched closing bracket" (sa_unmatched_close) |
| negative: `[ [0] f` (second `[` opens, outer `]` missing) | the finder's nested counting: inner `]` closes the inner pair, EOF before the outer | error 5 (sa_braces_in_index) |

## 7. Final summary

- Site count: **31 byte-comparison lines in 16 functions of p0_parser.lm2** (+1 printer of the Square flag,
  +5 related flag sites: NODE_SQUARE :3142/:4630, INDEX_SUFFIX :4500/:4538/:4737/:4896/:4971, and the
  `lm_p0_index_content` slice-separator block :2954-3052); **4 sites in 4 functions of p0_scan.lm2**;
  **0 sites in p0_text.lm2**.
- Owners of `]`: three — the compact path (atom node, `append_compact_atom_pieces` :3155), the field-start
  bounded group (span, BOUNDED_STRUCTURE resume :5087-5101), and span-only paths (`scan_head` and the helpers).
  The pair is located by one shared finder (`lm_p0_find_matching_bracket`, returns the position OF `]`); the
  position after `]` is computed by each caller (`close+1`, or returned directly by `empty_square_at` and
  `skip_bounded`).
- Re-scan count: one bracket pair in the common paths is pair-found TWICE (`scan_head` :4040, then
  `append_compact_atom_pieces` :3131, or the field-start lookahead :4623→:4624 pair), each pass walking the body
  bytes; the body is parsed once. Plus one depth-only pass per line by the layout scanner, and a
  bracket-aware colon pass over trailer texts (:5645).
- Not verifiable here / «норма молчит»:
  1. The one-entry subparser contract (§3 table, nextPosition after `]` for every production) is not the code
     shape — three owners, two finder passes per pair. The removal the norm orders is still open; nothing in the
     code contradicts the norm's target, the general slice simply is not done.
  2. The §6 axisRules Structure (`contract: 1 0`) is not built at P0: `A [* 1:0] B` keeps the rule as a written
     colon frame inside the Square node. The norm defines the axisRules contract after method resolution and is
     silent about the P0-level node shape; the observed tree is the only evidence.
  3. The explicit receiver key `` `[]` `` (60 5B 5D 60, §9) has no P0 special-casing — it parses as an exact-name
     atom (protected bytes); the §9 mapping is a post-parse contract.
  4. The scalar rank control of :453 ("скалярным контролем ранга") has no P0 site; the norm assigns size/rank
     checks to the builder and is silent about a P0 refusal point.
  5. `A [\] B` (§10 recognition row) was not probed; the Square branch is designator-agnostic (`*`, `**`, `+` are
     atoms), so the form is expected to parse the same way — recorded, not verified.
- All 29 positive probes and 4 negative probes ran on the pinned Windows binary; rc=0 for positives, error 5 or
  error 33 as expected for negatives. `sa_conditional_slice.lmx` (`v[flag ? 1 : 2:3]`) was dropped: the file
  failed to persist during the batch write and the mixed slice+conditional form is covered by
  `sa_conditional_index` + `sa_slice_names` separately.
