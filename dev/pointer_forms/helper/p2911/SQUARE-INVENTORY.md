# Опись общего квадратного подпарсера (разделы A-G)

Request ID: CODER-HELPER-S3-SQUARE-20261204-S3. 4 December 2026.

Each section was produced by a separate worker; the section files are the source of record — SQUARE-A.md through SQUARE-G.md remain next to this file, and their text below is included verbatim (byte-exact).

## TOP-LEVEL SUMMARY

### (a) Defects from SQUARE-F: pairs the norm holds as ONE production that come out different

1. **D1 — the compact production `[op` glued to a base is not recognized.** `A[*]B` parses as a flat five-atom structure `A [ * ] B` (no Square node, the production is not invoked), while `A [*] B` gives `Square{ atom "*" }`. A space between the base and `[` — outside the production, though Б:9 pins «форму «[op» (без пробелов)» as the trigger form for invoking the subparser, and plan :454 holds the compact and whitespace groups at one entry (Б:144) — changes recognition. Probes `sf_op01_a/b`, trees `sf-p0-sf_op01_a.txt`, `sf-p0-sf_op01_b.txt`.
2. **D2 — compact axis rules `[op <expr>:<expr>]` do not read full expressions.** `A [*1:0] B` → `Square{ frame head="*1" body=(0) }`: the designator became `*1` and the rule lost its first axis. `A [* 1:0] B` and `A [ * 1:0 ] B` parse correctly (`Square{ atom "*", frame head="1" body=(0) }`). The norm's own example `A [*f():f2(args)] B` (Б:103; the same glued spelling at Б:32, :114) → «P0 parse error 6: unexpected character in field list» in both spacings. Grouped expressions read identically in both spacings: `A [* (axis * 2):(other + 1)] B` ≡ `A [*(axis * 2):(other + 1)] B` (Б:75). Probes `sf_op04_a/b` through `sf_op07_a/b`.
3. **D3 — the lazy `?:`: the slice-field boundary does not reach the record.** `a[flag ? 1 : 2:6]` gives a flat seven-token body byte-identical to the fully spaced `a[flag ? 1 : 2 : 6]` (`sf_tn02_b`) — the conditional colon and the slice separator are indistinguishable in the tree; the grouped spelling `a[(flag ? 1 : 2):6]` keeps the boundary (three fields, group first). The norm fixes the boundary for the subparser (Б:69 «незакрытый `?` сначала потребляет свой `:`»; Б:77: start = `flag ? 1 : 2`, stop = `6`), and recovering it from the flat record requires re-reading tokens — the repeated parsing plan :532 orders removed. Probes `sf_tn01_a/b`, `sf_tn02_a/b`.
4. **D4 — a square production body does not cross a line break, so the «comment line» variant of plan :454 is unreachable.** `x[a` / `# the separator colon` / `:b]` → «P0 parse error 5 at 2:2: unclosed index bracket form»; the same without the comment (`sf_cm02_a`) — the same refusal at the same position. The body of `[…]` never spans lines. (The refusal at an open `[` on a blank line DOES match the norm: grammar :613, observation 9; probe `sf_bl02`.)

Not defects (checked; the differences are required by the norm): empty vs absent axis list (Б:111/:113/:145), `[:]` vs `[::]` (Б:87), `::` at INDEX level vs `::` in a group (Б:65), group vs slice fields (:458), `[]` VALUE vs `[]int` TYPE (Б:41), the third-separator refusal (Б:77), the EOF refusal with the original position (Б:52).

### (b) `]` ownership and re-scan from SQUARE-A: the single-entry contract is not the code shape

Three different owners of the produced-graph `]` exist today; the position after `]` is computed by each caller, not returned by one wrapper:

1. **compact branch** — `]` is an ATOM node: `lm_p0_append_compact_atom_pieces` (:3150 the `[` atom, :3155 the `]` atom) around `lm_p0_index_content`'s region; `i := close+1` in the same function;
2. **field-start bounded group** — `]` is inside the group node's SPAN, never an atom: parse_fields :4624 → BOUNDED_STRUCTURE resume :5087-5101 (`length := close-start+1`; `i := close_index + 1U` on resume);
3. **span-only paths** — `]` is located and jumped, nothing consumed: `scan_head` :4036-4045 (`index := close+1`), `split_base`/`skip_bounded` and `empty_square_at` (return `after` directly), receiver boundary :4782, `validate_disabled_item_text` :6060.

The pair is located by ONE shared finder, `lm_p0_find_matching_bracket` (:3615/:3618 — returns the position OF `]`; failure = diagnostic 5 «unclosed index bracket form»); the layout scanner (:1684/:1692) only counts depth and returns no position. Re-scan count: in the common shapes one bracket pair is pair-found TWICE (`scan_head` :4040 then `append_compact_atom_pieces` :3131, or the field-start lookahead :4623→:4624), each pass walking the body bytes, and the body is then parsed once more separately — plus one depth-only pass per arrived line and a bracket-aware colon pass over trailer texts (:5645). So the norm's single wrapper (BRACKET_SUBPARSER §7: the wrapper consumes the bracket once and returns the position after it) has no one-function counterpart in P0; the removal the norm orders (next_core_tasks_v3 :528-530) is recorded as present, i.e. the general square subparser slice is still open. Site count: **31 byte-comparison lines in 16 functions of p0_parser.lm2** (+ the Square-flag printer and 5 related flag sites), **4 sites in 4 functions of p0_scan.lm2**, **0 sites in p0_text.lm2**.

### (c) Rejection-matrix coverage from SQUARE-D (#square-rejections)

D0 first: there is no separate square subparser in code. Every structural `[` is read by one of the EXISTING general P0 readings (element group at a field, index after a head, empty-square suffix form, prefix TYPE); the matrix productions `[op …]`, slice-with-fields, operation settings and the explicit receiver `` `[]` `` are not recognized as separate productions — their bytes fall into those existing readings as atoms and frames. «Answered by P0» below means an existing general reading answers, not the norm's production.

| class | answered by | verdict |
| --- | --- | --- |
| 1. A recognized production is invalid in the position | nothing: `[*1:0]int: a` passes P0, build and run (`sd_d1_op_in_type`, `sd_r1_op_in_type`); the size-argument and expression positions also accept it | **ABSENT = DIVERGENCE** |
| 2. The body does not match the production | P0, partially — the ONLY answered subitem is the third slice separator (code 6, p0_parser.lm2:3027-3031) | the rest **ABSENT**: an empty index `a[]`, an empty occurrence number `s\[ ]f`, axis-rule syntax `A [*1:] B`, settings `A [* 1:0; reduce := @min] B` — all silently accepted; `[ op]` reads IDENTICALLY to `[op` (no §8 production distinction) |
| 3. An error in the delegated expression or bounded region | P0, the whole checked row: code 5 at the ORIGINAL `[` position (EOF before close, wrong nesting), code 33 for a stray `]` and a foreign `}`, `]` inside strings and protected tokens not structural, Mix delegation once with string marks preserved | matches the norm |
| 4. Several grammatically admissible readings | nothing at production level (structural choice silently takes one reading); adjacent kernel answer for NAME ambiguity: answer 3 «an unknown name» before effects (`lmx_graph_step_index`) | **ABSENT** at production level |
| 5. The value does not satisfy the chosen contract | the kernel partly: occurrence number → 3, index out of bounds/negative → 7, write refused → 4, element read by the TYPE normal form → ok; the build **diverges in phase for slices**: it refuses the WHOLE slice form («slice requires its expression projection», l2_graph_build.lm2:1941-1944), so a zero slice step is unreachable | partial; the slice row diverges from the norm in phase |

Also recorded in D5: a declaration outside the TYPE normal form (`v: [3]int 7 8 9`) builds, but `v[1]` answers 11 and `v[0] := 7` answers 4 while the declaration and `length(v)` are ok; the source of answer 11 was not found in the effective sources — recorded as observed run behaviour.

### (d) The `[]` receiver divergence from SQUARE-E: P0 keeps 4 bytes, the builder collapses to the 2-byte key — the K8 inheritance

- **P0** stores ALL FOUR bytes: one atom, frame head `` `[]` `` (`lm_p0_scan_quoted` :3459-3508); the key distinguishes `` `[]` `` from `[]` at the token level — but no P0 route ties the atom to a receiver (for `head_is_call` it is a declarative exact name).
- **The builder** strips the outer quote pair (`lm_graph_name_bytes`, l2_graph_build.lm2:1085-1116 — pair condition :1093-1095, folding :1103-1114): `` `[]` `` and `[]` collapse to ONE key `[]` (2 bytes, 5B 5D); the 4-byte key never reaches the clean graph. `lm_graph_index_text` (:890-911) treats a head starting with 96 or 91 as a receiver head, not a selector with an invented base.
- **The kernel** has NO receiver with the key `` `[]` `` — neither in `lmx_language_receiver_words` nor in `lmx_graph_declaration_receiver` (whose input is already the STRIPPED name). The existing `[]` word (2 bytes, `state\w_index := intern("[]", 2U)`, lmx_graph.lm2:269-272) is the operator word of the index expression `[base, [], index]`. The §9 contract (source/index/occurrence/slice/items/base/extent/op/axisRules) is not implemented in any row: the explicit call `` `[]`(items := ()) `` builds a record named `[]` and the run answers 2; `[]: v` and `` `[]`: v `` print identically `[]: v` — one preparation, but neither has a receiver method.
- **Status: РАСХОЖДЕНИЕ** against §9/§10 (exact key 60 5B 5D 60, four bytes in the graph). It is the inheritance of the current names step: decision K8 strips the outer pair — «of the ten acceptance checks the first passes» (next_core_tasks_v3.md:509-513). What matches: `` `[* 1:0]` `` stays one exact name and is not re-parsed (§6/§10), and the explicit call `` `[]`(…) `` parses as a call of an exact name with a named actual (§1).

### (e) Coverage gaps from SQUARE-C: the standalone-TYPE roles have no dated receipts

What IS covered: the declared roles (forms 2, 4, 6) and the `[][]@@@` control side have dated control receipts on three builds — `candidate-seed-e1-coder-20261204/RESULTS.md`, `candidate-s5i03-coder-20261204/RESULTS.md`, and the gate copy `steps/witnesses/pointer-regression-gate-20261204/declaration-controls-coder-ptrfix01.md` (C13, D08, D09, D06 — all ok); plus today's P0 and Graph probes on `coder-ptrfix01` for all six forms.

The gaps:

1. **The standalone-TYPE roles** of all three spellings (`[]@`, `[5]@`, `[](2)@(3)`) are absent from `EXPECTED.tsv` — covered only by the plan-cited fixture `selfbuild/tests/graph/address_array_type_refs.lm3` (and `pointer_type_expression.lm3`), which have `.expected` files and plan references but **no dated run receipt** in `steps/witnesses/`.
2. **The three-route equality** of `[](2)@(3)` and `[][]@@@` (:1727-1728 — interpreter, native, forced) has no receipt on disk; confirmed today only on the interpreter (`run`) of one build.
3. **`type[n]: args`** (indexed call, :1707, :1736) — neither fixture nor receipt: an open gap.
4. **parse → print → parse** (:1717) — `toLmx` is not implemented, the round-trip does not exist.
5. **The old L2 path and `sizeof`** for these forms — a separate task per plan :1729-1730, not part of the acceptance.
6. The gold `address_array_type_refs.expected` prints `[][]@(3)` against today's `[][]@@@` — a print of another generation; the migration rule holds the row (STEP2-SET-ROWS, row 1).

The acceptance record of `93c219aba` has no witness directory of its own; it consists of the plan quote (:1726-1735), the commit itself (fixture `prefix_type_reference_arrays.lmx/.tree`, +7 lines in `expectations.json`), the fixture re-run by every green parser-suite run (last recorded green: 715/0 on `coder-p0a402`), the plan-cited Graph checks without dates, and the step table `design/pointer-forms/DESIGN-POINTER-FORMS.md:45`.

## A. Every P0 site that reads the '[' or ']' byte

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

## B. The re-parse of selector text in the builder

# SQUARE-B: the re-parse of selector text in the builder

Request ID: CODER-HELPER-S3-SQUARE-20261204-S3. Helper, 4 Dec 2026. Read-only + probe runs; no code edited.

**Effective copy.** Builder = `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2` (sonnet/s5 is the active
carrier). Verified with `python -I -B dev/pointer_forms/coder/p2911/shadow_check.py` against
`build2/opus-lw/strings-check/tree-win` and `tree-linux`: **SAME, shadowed: 0** on both.
`l2_graph_tool.lm2` — SAME on both. The P0 parser is not in the s5 overlay; its carrier is
`dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` — SAME on both trees (line numbers below coincide in all three
copies). `l2_frontend_values.lm2` likewise — carrier `dev/pointer_forms/sonnet/src/l2src/l2_frontend_values.lm2`,
SAME. HEAD at measurement: 2a1123345.

**Norm.** [next_core_tasks_v3.md :530](../../next_core_tasks_v3.md) — the square slice carries "удаление повторного
сканирования"; [:532](../../next_core_tasks_v3.md) — "Устранить повторный поиск и повторный парсинг селектора в
построителе"; [:534](../../next_core_tasks_v3.md) — the builder keeps the occurrence number as an expression and the
name as part of the same path step. [BRACKET_SUBPARSER.ru.md §1](../../../docs/spec/BRACKET_SUBPARSER.ru.md) —
"Отдельные парсеры выражений, повторные сканеры делегированных областей и дублирующие группировщики удаляются";
§3 — the helper passes the start position directly and "предварительно искать конец выражения или парную скобку
перед вызовом основного парсера он не должен". The builder header states the intent:
`l2_graph_build.lm2:6-7` — "The builder reads the P0 tree once and leaves nothing of it in the graph".

## 1. Sites that re-parse already-scanned text through P0

| # | Fact | File:line of the effective copy | Verified by |
| --- | --- | --- | --- |
| 1 | The one P0 re-parse of a selector: `c.lm_p0_parse_bytes(bytes, text_size, @ doc)` — the written bytes of the selector token (frame head text, `lm_graph_p0_data/length` of an `LmP0Text`) are **copied** into a new temporary P0 document, parsed, the value built by `lm_graph_build_expression`, the document destroyed | `l2_graph_build.lm2:920` (fn `lm_graph_build_indexed` :913-935; destroy :930-931) | Read; `grep lm_p0_parse_bytes` over `sonnet/s5/src` — 2 sites total |
| 2 | What triggers it: compound selector — leading `\`, written path, attached index, or a backquote byte | `l2_graph_build.lm2:943-944` (fn `lm_graph_build_selector` :940-952) | Read |
| 3 | A TYPE-role head is re-lexed by `c.lm_p0_type_head(bytes, width, @ parsed)`: the head bytes (`@Model:`, `[]int: v`, `@(N)T:`, head starts `@` or `[`, COLON frame, no trailer, width ≥ 2, bare `[]` excluded :1767-1771) are copied into a second temporary document and the compact-atom lexer runs over them again | `l2_graph_build.lm2:1775` (fn `lm_graph_build_typed_composition` :1763-1910; destroy :1779-1783 and :1803) | Read |
| 4 | `lm_p0_type_head` itself: `lm_own_arena_copy_bytes` of the head text + `lm_p0_append_compact_atom_pieces` — a second scan+lex of already-scanned bytes | `sonnet/src/l2src/p0_parser.lm2:7786-7826` (base-stage carrier; tree-win/tree-linux copies identical) | shadow_check SAME; Read |
| 5 | The same type-head re-parse in the old frontend path (not the builder): `lm_compiler_type_head_read` over a frame head text | `sonnet/src/l2src/l2_frontend_values.lm2:1217` (fn :1196-1230) | shadow_check SAME; Read |
| 6 | Whole-file double parse of the `check … parts` command: the same path parsed twice into two documents (observed whole + built whole) | `l2_graph_tool.lm2:1830` and `:1840` (fn `lm_graph_check_parts_file`) | Read |
| 7 | NOT a re-parse — primary parse entries (one document per source): joined sources `l2_graph_tool.lm2:128` → `lm_graph_build_root` :142; `p0` file :304, :519 (observed probe); parts :1579 (whole, by design of the parts command); `lm_graph_build_file` `l2_graph_build.lm2:2358`; snapshot `lm_compiler_snap_parse` `l2_frontend_emit.lm2:17901` (calls :1867, :2094) | — | grep `lm_p0_parse` over `sonnet/s5/src` |

## 2. The call chain and the per-selector count

Call chains (both end in the single `lm_p0_parse_bytes` at `l2_graph_build.lm2:920`):

```
statement head `a[i]`:
  lm_graph_build_node (:1926)
    :1987 lm_graph_build_typed_composition   – byte[0] gates :1767/:1771, returns 0 for a non-@/[ head
    :2003-2004  classification trio #1       – written[0] + lm_graph_path_text + lm_graph_index_text + memchr(96)
    :2005 lm_graph_build_selector
      :943        classification trio #2     – the same three predicates again
      :944 lm_graph_build_indexed
        :920 c.lm_p0_parse_bytes             – ONE full re-parse of the head token bytes (copied)
        :924 lm_graph_build_expression       – the value, §3.3 one construction, scope 0
        :930-931 destroy

assignment head `a[i] := v`:
  lm_graph_build_node :1983-1984
  lm_graph_build_assignment (:981)
    :983-985  head text = lm_graph_p0_head(frame)
    :993 lm_graph_build_selector
      :943        classification trio (once – no :2004 gate on this branch)
      :944 lm_graph_build_indexed → :920 parse → :924 expression → :931 destroy
```

| # | Fact | File:line of the effective copy | Verified by |
| --- | --- | --- | --- |
| 1 | `lm_graph_build_selector` has exactly two callers: the assignment branch and the node-head branch; each selector occurrence goes through it once | `l2_graph_build.lm2:993` (assignment), `:2005` (node head) | grep over `sonnet/s5/src` — no other callers |
| 2 | Per ONE compound selector occurrence the full P0 re-parse runs **exactly once** (one temp document, destroyed after the value is built) | `l2_graph_build.lm2:920`, `:930-931` | Read |
| 3 | The classification trio (`lm_graph_path_text` :956-970 full byte scan for `\`; `lm_graph_index_text` :890-906 byte scan for `[` skipping `\[`; `c.memchr(…,96,…)` for a backquote) runs **twice** per statement head (gate :2004, then inside the selector :943) and **once** per assignment head; each trio is short-circuited `||`, so `a[b]` costs path_text (whole token, negative) + index_text (stops at the first `[`), and `memchr` runs only when both are negative | `l2_graph_build.lm2:2003-2004` and `:943` | Read |
| 4 | Per ONE TYPE-role head the `lm_p0_type_head` re-lex runs exactly once (and then the selector branch at :2004 is not reached — `typed_composition` consumed the frame; a type-head failure is a build error 2, not a fallback) | `l2_graph_build.lm2:1775`, return :1779-1783 | Read |
| 5 | A selector **inside an expression** (`base[index]` not in head position) is built from the existing tree atoms — no re-parse: the `[` atom is interned and the index is one recursive `lm_graph_build_expression` | `l2_graph_build.lm2:556-567` | Read |
| 6 | A plain word selector costs no P0 re-parse; only the byte passes above plus re-interning of the token bytes (`lm_graph_name_bytes` :1085-1116 backquote-escape scan + `lmx_graph_intern` hash, via `lm_graph_p0_name_word` :1119-1123 — also called again at :2011 when a resolved head word falls through) | `l2_graph_build.lm2:1085-1123`, `:2011` | Read |

**Per-selector count (one written selector occurrence):**

| Head form | Classification byte scans | P0 re-parse |
| --- | --- | --- |
| Compound (`path`, `a[i]`, `` `x` ``), statement head | trio ×2 (up to 6 passes) | 1 (`lm_p0_parse_bytes`, temp doc) |
| Compound, assignment head | trio ×1 | 1 |
| TYPE-role head (`@…`/`[…` + `:`) | byte[0] gates | 1 (`lm_p0_type_head` re-lex, temp doc) |
| Plain word | trio ×2 (all negative) or ×1 (assignment) | 0 |
| In-expression `base[index]` | 0 | 0 (tree) |

## 3. Secondary byte re-scans of already-scanned token text (same construction, no P0 entry)

| # | Fact | File:line of the effective copy | Verified by |
| --- | --- | --- | --- |
| 1 | Name-token re-scan for `` ` `` escapes and decode | `l2_graph_build.lm2:1085-1116` | Read |
| 2 | Int-literal digit re-scan of a token | `l2_graph_build.lm2:111-136` (callers: `lm_graph_declaring` :1911→:1922, `lm_graph_build_pointer` :1028) | Read |
| 3 | Per-atom single-byte/decimal re-checks (`[` 91, `]` 93, signs, digits) | `l2_graph_build.lm2:212-238` (used e.g. in `lm_graph_build_occurrence` :322-342, `lm_graph_literal_sign` :240-246) | Read |
| 4 | memcmp/byte re-checks of head or token text: `"nil"` :1244-1247, `"sys\\descriptor"` :1992, `"int"`/`"char"` :1661-1664, `++`/`--` :2084 | `l2_graph_build.lm2` | grep |
| 5 | Re-interning of atom bytes on every expression step; number spelling re-parsed by the C-side `lmx_graph_number` | `l2_graph_build.lm2:499`, `:555`, `:1964`, `:1970` | Read |

## 4. Reading against the norm

- The norm at plan :532 names two things to remove: **повторный поиск** (the repeated search) and **повторный
  парсинг селектора** (the repeated parse) — both still stand: §2 rows 3 (search, doubled) and §1 row 1 (parse).
- The re-parse re-lexes bytes the main lexer already scanned once, into a copied temp document whose spans refer to
  the copy, not to the source document; the built value then re-enters the same expression builder the original
  tree would have used (`lm_graph_build_expression`, §3.3). This is the "second parser" the book's §1 excludes as a
  separate component — it is one parser entered a second time over a copy, which the acceptance items §8 of
  BRACKET_SUBPARSER ("один вход для каждой структурной пары") measure by entry counts, not by document counts; the
  norm does not fix whether a second document over copied bytes counts as a second вход — **норма молчит**; the
  observation above is recorded so the slice can decide.
- The in-expression index path (:556-567) already does what the norm asks: one entry, tree only. The head path is
  the remainder.

## C. Шесть форм §29.9 в P0 и в Graph: контроли, свидетели, пробы

# SQUARE-C — шесть форм §29.9 в P0 и в Graph: контроли, свидетели, пробы

Request ID: **CODER-HELPER-S3-SQUARE-20261204-S3**. Helper, 4 декабря 2026. Только чтение плюс пробные прогоны; кода нет, сборок нет, WSL не тронут.

Норма: [§29.9](../../../next_core_tasks_v3.md#prefix-types-20261126) (`next_core_tasks_v3.md:1699–1758`), запись приёмки :1726–1735; [BRACKET_SUBPARSER.ru.md](../../../docs/spec/BRACKET_SUBPARSER.ru.md); [TENSOR_EXPRESSIONS.md](../../../docs/spec/TENSOR_EXPRESSIONS.md); уточнение автора от 1 декабря — [журнал](../../../LMX_blog/2026-12-01-type-prefix-forms.md).

## Какие шесть форм

План :1723–1727: «Проверить `[]@`, `[5]@` и `[](2)@(3)` в роли самостоятельного TYPE и с `: NAME». … P0 принят в `93c219aba`: **все шесть форм**, контроль `[][]@@@` и 477 проверок парсера прошли. **Graph принимает все шесть форм.**»

Шесть форм — три написания в двух ролях:

| № | написание | роль |
| --- | --- | --- |
| 1 | `[]@` | самостоятельный TYPE без имени и двоеточия |
| 2 | `[]@: NAME` | объявление массива void-адресов с открытым размером |
| 3 | `[5]@` | самостоятельный TYPE |
| 4 | `[5]@: NAME` | объявление массива из 5 адресов |
| 5 | `[](2)@(3)` | самостоятельный TYPE |
| 6 | `[](2)@(3): NAME` | объявление: две оси адресов глубины 3 |

Седьмое написание, `[][]@@@`, план называет **контролем** отдельно от шести форм: `[](2)@(3)` и `[][]@@@` дают один TypeRef (:1724–1725, :1727–1728).

Коммит приёмки `93c219aba` («[codex] Preserve a terminal address count in Array prefix syntax», 27 ноября 2026) добавил ровно это: фиксстура `tests/parser/current/prefix_type_reference_arrays.lmx` содержит `u([]@)`, `s([5]@)`, `n([](2)@(3))`, `r([][]@@@)` (самостоятельный TYPE) и головы `[]@: voidarray`, `[5]@: voidarray`, `[](2)@(3): arr`, `[][]@@@: alias`; запись в `tests/parser/current/expectations.json:1789–1793` (authority: «Grammar §§29, 32, 33 and v3 §29.9: terminal address types retain square axes and bounded counts independently of the declaration colon»).

Рядом (тот же пункт плана :1702–1708, :1721–1722, не входят в шесть): `[5]int` задаёт тип, `int[5]` читает физический индекс, `struct\[5]field` выбирает вхождение поля, `@type` в TYPE/VALUE, `type[n]: args` — индексированный вызов, `type[n] := value` — запись; их покрытие сведено в таблице внизу.

## По формам

Формат: форма — контроль (есть/нет, путь) — свидетель (путь/строка плана) — P0-дерево (сжато) — форма в графе — чем проверено.

P0-прогоны и прогоны Graph сделаны сегодня на `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` (кандидат `coder-ptrfix01`, Graph `a10b9214…` по [свидетельству гейта](../../witnesses/pointer-regression-gate-20261204/README.md)). Файлы проб: `dev/pointer_forms/helper/p2911/probes/square/cases/sc_*.lm3`; P0-деревья: `dev/pointer_forms/helper/p2911/square-cases/sc-p0-*.txt`; логи Graph: `dev/pointer_forms/helper/p2911/square-cases/run-coder-ptrfix01/*-run.log`.

### Форма 1 — `[]@`, самостоятельный TYPE

- **Контроль: нет** в наборе декларационных контролей — в `dev/pointer_forms/sonnet/controls/EXPECTED.tsv` нет ни одной строки с `sys\descriptor` или самостоятельным TYPE (проверено: второй столбец без `:` — только соседние формы `a[1] = 2.5`, `Owner\[i]x` и т. п.).
- **Свидетель:** план :1723 («в роли самостоятельного TYPE») и :1726 (`93c219aba`); фиксстура коммита — строка `u([]@)` с деревом в `prefix_type_reference_arrays.tree` (`Square structure fields=0` + `Postfix atom "@"`); план-цитированная проверка Graph `selfbuild/tests/graph/address_array_type_refs.lm3:1` — `sys\descriptor([]@)` с золотым `.expected`; копия в мигрированном корпусе `dev/test_migration/helper/batches/20/selfbuild/tests/graph/address_array_type_refs.lm3`. **Датированной расписки прогона** этого файла в `steps/witnesses/` нет (это отмечает и [GRAMMAR-STAGE-STATUS](GRAMMAR-STAGE-STATUS.md), строка «Квадратные формы, п. 1»).
- **P0-дерево** (`sc-p0-open_type.txt`, exit 0, «42 checks, 0 roots»): `frame head="sys\descriptor"` с полями `Square structure fields=0` и `Postfix atom "@"`; правая сторона — та же пара. Пустой Square + постфиксный атом `@` — ровно как в дереве фиксстуры `93c219aba`.
- **В графе** (GRAPH-BEFORE `sc_open_type-run.log`): `:=: (Observed \ seen) (sys\descriptor([]@) = sys\descriptor([]@))` — написание сохранено в выражении. Прогон `run`: `ok`, после исполнения `seen 1`.
- **Чем проверено:** моя проба `sc_open_type.lm3` (P0 + Graph на `coder-ptrfix01`); план-цитированный файл без датированной расписки.

### Форма 2 — `[]@: NAME`

- **Контроль: есть** — `C13_accept`, `C13_instance` (`[]@: refs`), программы `dev/pointer_forms/sonnet/controls/programs/`, строки в `EXPECTED.tsv`. Рядом с базой `int`: `C03_accept`/`C03_instance` (`[]@int: pointers`).
- **Свидетель:** план :1723, :1726; коммит `93c219aba` (голова `[]@: voidarray`); расписки прогонов контролей: `dev/pointer_forms/sonnet/controls/candidate-seed-e1-coder-20261204/RESULTS.md` (C13_accept/instance, C03_accept/instance — **ok**), `candidate-s5i03-coder-20261204/RESULTS.md`, копия в свидетельстве гейта `steps/witnesses/pointer-regression-gate-20261204/declaration-controls-coder-ptrfix01.md` (все четыре строки **ok** на том же кандидате, где сняты мои пробы).
- **P0-дерево** (`sc-p0-open_decl.txt`, exit 0): `frame head="[]@" body=structure fields=1` → `atom "refs"` — голова объявления держится одним текстом, имя внутри; совпадает с деревом фиксстуры `93c219aba`.
- **В графе** (`sc_open_decl-run.log`): GRAPH-BEFORE `([]@: refs [])` — голова дословно, значение пустое (объявление без инициализатора не выделяет элементы, план :1725). Прогон: `ok`, `seen 42` (длина 0; `length(refs) + 42`).
- **Чем проверено:** контроли C13/C03 с расписками на трёх сборках (seed-e1, s5i03, coder-ptrfix01); моя проба `sc_open_decl.lm3`.

### Форма 3 — `[5]@`, самостоятельный TYPE

- **Контроль: нет** в EXPECTED.tsv (см. форму 1).
- **Свидетель:** план :1723 («Первые два описывают массив адресов с открытым размером и размером 5»), :1726; фиксстура коммита — `s([5]@)`; `address_array_type_refs.lm3:2` — `sys\descriptor([5]@)`, золотой `.expected` есть, датированной расписки нет.
- **P0-дерево** (`sc-p0-five_type.txt`, exit 0): `Square structure fields=1` → `atom "5"`, затем `Postfix atom "@"` — точный размер в Square, адрес в постфиксе; совпадает с деревом фиксстуры.
- **В графе** (`sc_five_type-run.log`): `sys\descriptor([5]@)` — сохранено как написано; прогон `ok`, `seen 1`.
- **Чем проверено:** моя проба `sc_five_type.lm3`; план-цитированный файл без расписки.

### Форма 4 — `[5]@: NAME`

- **Контроль: есть** — `D08_accept`, `D08_instance` (`[5]@: voidarray`; instance проверяет `length = 5`).
- **Свидетель:** план :1723–1724 («`[5]@` … с `: NAME`… размером 5»), :1725 («Объявление без инициализатора сохраняет тип места и не выделяет элементы» — для открытого размера; фиксированный создаёт готовый экземпляр по 29.12 шагу 2); коммит `93c219aba` (голова `[5]@: voidarray`); расписки: `candidate-seed-e1-coder-20261204/RESULTS.md` (D08_accept, D08_instance — **ok**), `candidate-s5i03-coder-20261204`, копия гейта `declaration-controls-coder-ptrfix01.md` (**ok**).
- **P0-дерево** (`sc-p0-five_decl.txt`, exit 0): `frame head="[5]@" body=structure fields=1` → `atom "fiveAddresses"`; как в фиксстуре.
- **В графе** (`sc_five_decl-run.log`): GRAPH-BEFORE `([5]@: fiveAddresses [0 0 0 0 0])` — объявление создаёт экземпляр из пяти элементов (нулевой адрес = нулевая ссылка), печатается как значение. Прогон: `ok`, `seen 42` (`length + 37`).
- **Чем проверено:** контроли D08 с расписками на трёх сборках; моя проба `sc_five_decl.lm3`.

### Форма 5 — `[](2)@(3)`, самостоятельный TYPE

- **Контроль: нет** в EXPECTED.tsv (самостоятельной роли нет; есть только объявления D06/D09, форма 6).
- **Свидетель:** план :1723–1725 («`[](2)@(3)` и `[][]@@@` дают один TypeRef»), :1726–1728 («Сравнение адресов для `[](2)@(3)` и `[][]@@@` даёт `1` в интерпретаторе, нативном и принудительном маршрутах»); фиксстура коммита — `n([](2)@(3))` против `r([][]@@@)`; `address_array_type_refs.lm3:3–4` — оба написания в `sys\descriptor` и сравнение `equal`. Счётчик как выражение отдельно прикрыт план-цитированными `array_axis_sizes.lm3` / `array_axis_expression.lm3` (для `[](N)T`) и `pointer_type_expression.lm3` (для `@(N)T`) — тоже без датированных расписок.
- **P0-дерево** (`sc-p0-count_type.txt`, exit 0): левая сторона `frame head="sys\descriptor"` с полями `Square fields=0`, `structure fields=1 → atom "2"`, `atom "@"`, `structure fields=1 → atom "3"` — счётчики осей и глубины — обычные группы-структуры; правая сторона (`[][]@@@`) — `Square`, `Square`, `Postfix atom "@@@"`. Формы совпадают с деревом фиксстуры `93c219aba` (`n`/`r`).
- **В графе** (`sc_count_type-run.log`): оба упоминания печатаются одной нормализованной формой `sys\descriptor([][]@@@)` — счётчик скомпонован в оси; прогон `ok`, `seen 1` (один TypeRef). Замечание: записанное золото `address_array_type_refs.expected` печатает `[][]@(3)` — печать другой генерации; правило миграции уже держит эту строку ([STEP2-SET-ROWS](../../sonnet/p2912/STEP2-SET-ROWS.md), строка 1: печать меняется на печать экземпляра).
- **Чем проверено:** моя проба `sc_count_type.lm3` (равенство с контролем `[][]@@@`); план-цитированные файлы без датированных расписок; трёхмаршрутное сравнение (:1727–1728) расписки на диске не имеет.

### Форма 6 — `[](2)@(3): NAME`

- **Контроль: есть** — `D09_accept`, `D09_same_type` (`[](2)@(3): arr` против `[][]@@@: other` через `typeof`); с базой `int`: `D06_accept`, `D06_same_type` (`[](2)@(3)int` против `[][]@@@int`).
- **Свидетель:** план :1723, :1726–1727; коммит `93c219aba` (голова `[](2)@(3): arr`); расписки: `candidate-seed-e1-coder-20261204/RESULTS.md` (D09_accept, D09_same_type, D06_accept, D06_same_type — **ok**), `candidate-s5i03-coder-20261204`, копия гейта `declaration-controls-coder-ptrfix01.md` (**ok**).
- **P0-дерево** (`sc-p0-count_decl.txt`, exit 0): `frame head="[](2)@(3)" → atom "arr"`, `frame head="[][]@@@" → atom "other"` — каждая голова одним текстом, как написано; как в фиксстуре.
- **В графе** (`sc_count_decl-run.log`): обе головы нормализованы к `([][]@@@: arr [])` и `([][]@@@: other [])` — в построенном графе счётчик скомпонован в оси (в отличие от P0, где головы хранятся как написано). Прогон: `ok`, `seen 1` (`typeof` равны).
- **Чем проверено:** контроли D09/D06 с расписками на трёх сборках; моя проба `sc_count_decl.lm3`.

### Контроль `[][]@@@` (седьмое написание)

- **Контроль: есть** в роли объявления — сторона `other` в `D09_same_type` и `D06_same_type`; в роли самостоятельного TYPE — `address_array_type_refs.lm3:4` и фиксстура `r([][]@@@)` / голова `[][]@@@: alias` коммита `93c219aba`.
- **Свидетель:** план :1724 («`[](2)@(3)` и `[][]@@@` дают один TypeRef»), :1726 («контроль `[][]@@@`»), :1727–1728 (равенство `1`).
- **Проба:** входит в формы 5 и 6 (правые стороны и `other`); отдельно отдельный файл не заводился.

## Сводная таблица покрытия

| форма | контроль (фикстура EXPECTED.tsv) | расписка контролей | свидетель `93c219aba` | P0-проба (сегодня) | Graph-проба (сегодня) |
| --- | --- | --- | --- | --- | --- |
| 1. `[]@` TYPE | нет | — | фиксстура `u([]@)`; `address_array_type_refs.lm3:1`; план :1723, :1726 | sc_open_type — exit 0 | sc_open_type — ok, seen 1 |
| 2. `[]@: N` | C13_accept/instance (+C03) | seed-e1, s5i03, ptrfix01 — ok | голова `[]@: voidarray` | sc_open_decl — exit 0 | ok, seen 42 |
| 3. `[5]@` TYPE | нет | — | фиксстура `s([5]@)`; `address_array_type_refs.lm3:2` | sc_five_type — exit 0 | ok, seen 1 |
| 4. `[5]@: N` | D08_accept/instance | seed-e1, s5i03, ptrfix01 — ok | голова `[5]@: voidarray` | sc_five_decl — exit 0 | ok, seen 42 |
| 5. `[](2)@(3)` TYPE | нет | — | фиксстура `n([](2)@(3))`; `address_array_type_refs.lm3:3` | sc_count_type — exit 0 | ok, seen 1 |
| 6. `[](2)@(3): N` | D09_accept/same_type (+D06) | seed-e1, s5i03, ptrfix01 — ok | голова `[](2)@(3): arr` | sc_count_decl — exit 0 | ok, seen 1 |
| контроль `[][]@@@` | D09_same_type/D06_same_type (сторона `other`) | те же | фиксстура `r([][]@@@)`, `[][]@@@: alias` | в формах 5–6 | в формах 5–6 |

Соседние написания §29.9 (вне шести, для полноты):

| написание | контроль | расписка | примечание |
| --- | --- | --- | --- |
| `[5]int` / `[2][5]int` (объявление) | C08_accept/instance, C07, C09, Z01–Z04 (нулевой размер), A2/A3 | есть (те же кандидаты) | план :1702 |
| `[](N)T`, `[](sizes)T` | D01, D03, D05, E2, A6 | есть | план :1713; `array_axis_sizes.lm3` — без даты прогона |
| `@(N)T` | D02, D04, E1, D07 | есть | план :1714; `pointer_type_expression.lm3` — без даты прогона |
| `int[5]` чтение / `a[n] := v` запись | V8c/V8d/V8e/V8f/V8g/V8h; S4_addr_element | есть, но **V8c/V8d/V8e — DIFFERS** на seed-e1 (run 1, seen 0; строка элемента double) | план :1702, :1708 |
| `struct\[i]field` | R9_indexed_occurrence (`Owner\[i]x`, size_t) | есть, ok | план :1703 |
| `@type` TYPE/VALUE | T02, S4_addr_* , L10, S4C_read_* | есть | план :1703–1704 |
| `type[n]: args` (индексированный вызов) | **нет** строки в EXPECTED.tsv | — | план :1707–1708, :1736 («Проверить индексированный вызов с наблюдаемыми эффектами, ошибочный индекс…») — открытый пробел |
| `[]@` в старом L2-пути, `sizeof` | — | — | план :1729–1730: «остаётся отдельной задачей» |

## О средстве контролей и расписках

- `dev/pointer_forms/coder/p2911/bracket_controls.py` (coder, 4 декабря) — не набор фикстур шести форм, а читающий инструмент: для каждой сборки `build2/opus-lw/stage-*` с Graph не старше `--since` он прогоняет заданные программы из `dev/pointer_forms/sonnet/controls/programs` через `check_scope.observe` (слот `lmx-dev sandbox-build`) и печатает строку «label — время инструмента — фаза каждой программы». Фикстуры живут в `programs/` + `EXPECTED.tsv` (ожидания записаны до прогонов; исполнитель — `run_controls.py`, расписки — `candidate-МЕТКА/RESULTS.md` + `logs/*.log`).
- Расписки `bracket_controls.py`: `build2/controls-runs/coder-20261204-bracket2/` — 61 сборка × 6 программ-часовых (`C15_accept`, `R1_root_two`, `S4C_read_int_stays`, `S4_addr_array`, `S4_zero_typed`, `S5_merge_literal_pointer_int`), в каждой папке по логу; первый каталог `coder-20261204-bracket/` пуст. Ни одна из шести форм §29.9 среди часовых не идёт — они держат соседнее поведение указателей/объявлений; напечатанная таблица фаз на диске не сохранена (только логи). Пример скобки: у `S5_merge_literal_pointer_int` на `s5i03` лог кончается `42 checks, 0 roots`, на новейшей `s5-held-nested-call-20261204-044131` — `1 failed of 42` / `graph: run answered 5`.
- Полные прогоны декларационных контролей: `build2/controls-runs/coder-20261204-ptrfix01/` и копии в `steps/witnesses/pointer-regression-gate-20261204/declaration-controls-*.md` (три сборки: coder-ptrfix01, s5i03, seed-e1).

## Свидетели приёмки `93c219aba`

Отдельного каталога в `steps/witnesses/` под `93c219aba` нет. Запись приёмки состоит из:

1. План :1726–1735 — цитата в задании: «P0 принят в `93c219aba`: все шесть форм, контроль `[][]@@@` и 477 проверок парсера прошли. Graph принимает все шесть формы. Сравнение адресов для `[](2)@(3)` и `[][]@@@` даёт `1` в интерпретаторе, нативном и принудительном маршрутах.» (:1726–1728); «Graph форма `@(N)int` использует тот же разбор и вычисление Expression… `@(getDepth())int` при результате `2` и `@@int` получают одну TypeRef» (:1732–1734).
2. Коммит `93c219aba` (27 ноября 2026): правка `selfbuild/src/l2src/p0_parser.lm2`, фиксстура `prefix_type_reference_arrays.lmx/.tree`, +7 строк в `expectations.json` (5 файлов, 75 вставок, 16 удалений).
3. Повтор расписки фиксстуры каждым зелёным прогоном parser-suite; последняя записанная зелёная — 715/0 на `coder-p0a402` (`steps/current.md:289`; в HEAD набор 532 случая, фиксстура в составе).
4. План-цитированные проверки Graph: `selfbuild/tests/graph/address_array_type_refs.{lm3,expected}`, `pointer_type_expression.{lm3,expected}` (копия в `dev/test_migration/helper/batches/20/`, карта `cards.tsv:587`, свойство `graph-full`). **Дат прогона в записях нет** — это открытый остаток (отмечен в GRAMMAR-STAGE-STATUS).
5. Таблица приёмки шага: `design/pointer-forms/DESIGN-POINTER-FORMS.md:45` — «P0 accepted in 93c219aba: six forms, `[][]@@@`, 477 parser checks».

## Что не подтверждается сегодня

- **Датированной расписки прогона** `address_array_type_refs.lm3` и `pointer_type_expression.lm3` нет (только `.expected` и ссылка плана); трёхмаршрутное равенство `[](2)@(3)`/`[][]@@@` (:1727–1728) расписки на диске не имеет — подтверждено моей пробой только на интерпретаторе (`run`) одной сборки.
- **Самостоятельная роль TYPE** всех трёх написаний не входит в EXPECTED.tsv — прикрыта только план-цитированным файлом и сегодняшними пробами.
- **`type[n]: args`** (индексированный вызов, :1707, :1736) — ни фикстуры, ни расписки.
- **parse → print → parse** (:1717): `toLmx` не реализован, цикла нет (GRAMMAR-STAGE-STATUS, строка «Обязательная проверка после общего парсера»).
- Старый L2-путь и `sizeof` для этих форм — отдельная задача по плану :1729–1730, не приёмка.
- Печать счётных голов менялась после записи золотого `address_array_type_refs.expected` (`[][]@(3)` против сегодняшнего `[][]@@@`) — правило миграции печатей держит строку (STEP2-SET-ROWS, строка 1).

## D. Матрица отказов #square-rejections против действующего кода

# SQUARE-D — матрица отказов #square-rejections против действующего кода (CODER-HELPER-S3-SQUARE-20261204-S3)

helper, 4 декабря 2026. Только чтение и пробы-прогоны (прогоны не сборки). Пробный инструмент — WINDOWS-бинарный
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`: P0-режим `0 entry 0 -- p0 ФАЙЛ`,
полная программа — `run_programs.py … --op run --entry none ФАЙЛ` (журналы песочницы в `square-cases/out/…`).
Норма: `docs/spec/BRACKET_SUBPARSER.ru.md` #square-rejections (прочитан целиком, классы перечислены все: пять строк
таблицы «Проверка отказов по продукции и позиции») и next_core_tasks_v3.md:495-503.

Действующие копии проверены `shadow_check.py` по ОБОИМ деревьям `strings-check/tree-win` и `tree-linux` — SAME:
`dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2`, `dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2`,
`dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2`, `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2`,
`dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2`, `dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2`,
`dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2`.

## D0. Что сегодня стоит за «квадратным подпарсером»

Отдельного квадратного подпарсера в коде нет. Каждая структурная `[` читается одним из СУЩЕСТВУЮЩИХ чтений общего P0:
элементная группа на поле (Р156), индекс после головы, пустая квадратная суффикс-форма, префикс TYPE. Матричная
продукция `[op …]`, срез с полями, настройки операции и явный ресивер `` `[]` `` как ОТДЕЛЬНЫЕ продукции не
распознаются — их байты попадают в эти существующие чтения как атомы и фреймы. Поэтому в матрице ниже «отвечает P0»
означает: отвечает существующее чтение общего P0, а не продукция нормы.

| механизм | файл:строка действующей копии | чем проверено |
| --- | --- | --- |
| Поиск парной `]`: `lm_p0_find_matching_bracket` (незакрытая — код 5) | p0_parser.lm2:3576-3638 (диагностика 3634) | код; пробы sd_d3_eof |
| Индекс после головы: `[` поглощается головой целиком (`lm_p0_scan_head`) | p0_parser.lm2:3970-4066 (ветка `[` 4036-4043) | код |
| Содержимое индекса — свой уровень с INDEX_SUFFIX: `lm_p0_index_content`; `:` без открытого `?` — срез; `::` — два; третий — отказ | p0_parser.lm2:2954-3052 (счёт 2996-3026, отказ 3027-3031) | код; пробы sd_d2_* |
| Плоская вставка индекса без сепараторов/`?`/`;` в объемлющий уровень | p0_parser.lm2:3033-3036 (`lm_p0_append_field_chain`) | код; sd_d2_index_empty |
| `[` на начале поля — явная группа элементов, Structure с флагом `LM_P0_NODE_SQUARE` (Р156) | p0_parser.lm2:4623-4687 (условие 4623, флаг 4630) | код; sd_d1_op_in_expr |
| Пустая квадратная форма `[ ]` с trivia внутри: `lm_p0_empty_square_at`; серия суффиксов `@`/`[ ]`: `lm_p0_scan_suffix_run` | p0_parser.lm2:482-499; 502-517 | код |
| Квадрат в цепочке TYPE: `lm_p0_append_compact_atom_pieces`, ветка bounded Square | p0_parser.lm2:3088-3194 (ветка 3126-3160) | код |
| Сборка `base[index]` в выражение `[base, [], index]` | l2_graph_build.lm2:556-594 (оператор :580) | код; se_recv_run_index |
| Отказ сборки на сепараторе среза: «slice requires its expression projection» | l2_graph_build.lm2:1941-1944 | код; sd_r5_slice_read |
| `lmx_graph_index_parts` — плотный элемент: вне границ или отрицательный → 7; недоступная ячейка → 4 | lmx_graph.lm2:6314-6345 (7 на :6325 и :6335) | код; sd_r5_negative_typed |
| Выбор вхождения: `lmx_graph_step_index` (голое имя с двумя записями — отказ; пара — запись N) | lmx_graph_run.lm2:5192-5228 | код; sd_r5_occurrence_* |
| Ошибка номера вхождения: `lmx_graph_step_slot` → 3 (мимо) / 4 (тип) | lmx_graph_run.lm2:5230-5269 | код; sd_r5_occurrence_absent |
| Таблица ответов исполнителя 0-8 | lmx_graph_run.lm2:5478-5483 | код |

## D1. Класс 1 — «Распознанная продукция недопустима в позиции»

Норма: компактная операция в позиции размерной оси (TYPE) — синтаксический отказ прямо в P0 на исходной позиции;
та же операция в выражении и внутри аргумента размера допустима. **Класса в коде нет — РАСХОЖДЕНИЕ.**

| проба | исходник | ответ сегодня | чем проверено |
| --- | --- | --- | --- |
| sd_d1_op_in_type.lmx | `[*1:0]int: a` | ПРИНЯТО: `frame head="[*1:0]int"`; на сборке и прогоне тоже ОК (`sd_r1_op_in_type.lm3`: run ok, место `a` типа `[(*1 0)]int`) | square-cases/sd-p0-sd_d1_op_in_type.txt; out/sd-run-05/ |
| sd_d1_op_in_size_arg.lmx | `[(1 [*1:0] 2)]int: a` | ПРИНЯТО (операция внутри аргумента размера) | square-cases/sd-p0-sd_d1_op_in_size_arg.txt |
| sd_d1_op_in_expr.lmx | `int: a (1 [*1:0] 2)` | ПРИНЯТО: Square-структура между `1` и `2` | square-cases/sd-p0-sd_d1_op_in_expr.txt |
| sd_d1_unary_prefix_op.lmx | `[+ 1:] A` | ПРИНЯТО: Square-структура (`+`, фрейм `1:`) | square-cases/sd-p0-sd_d1_unary_prefix_op.txt |

Проверки «разные полные designator» из нормы (`A .(d())[op …] B`, `A [**] n`) не дают отказа по той же причине:
никакая позиция не проверяется на недопустимую продукцию — выбор продукции в P0 отсутствует.

## D2. Класс 2 — «Тело не соответствует продукции»

| подпункт нормы | кто отвечает сегодня | факт — файл:строка | чем проверено |
| --- | --- | --- | --- |
| Превышение числа разделителей среза (третье `:`) — отказ | **P0 — ДА, единственный отвеченный подпункт** | p0_parser.lm2:3027-3031, код 6 «a third slice separator in an index» на позиции третьего `:` | sd_d2_third_separator.lmx: `a[1:2:3:4]` → `P0 parse error 6 at 1:8` |
| Пропущенные поля среза допустимы | P0 — да | p0_parser.lm2:2996-3026 (сепараторы без требования присутствия полей) | sd_d2_slice_fields_ok.lmx: `a[::2]` → три поля, два отсутствуют |
| `:` условного выражения не сепаратор среза | P0 — да | p0_parser.lm2:3006-3012 (`?` открывает, `:` при pending>0 закрывает вопрос) | sd_d2_question_colon.lmx: `a[flag ? 1 : 2:6]` — первый `:` не сепаратор |
| Отсутствует обязательная область простого индекса (`a[]`) — отказ | **НЕТ — ОТСУТСТВИЕ**: пустой индекс вставляется плоско, ни атома | p0_parser.lm2:3033-3036 | sd_d2_index_empty.lmx: `a[]` → поля `a`,`[`,`]`, exit 0 |
| Отсутствует обязательный номер вхождения (`s\[ ]f`) — отказ | **НЕТ — ОТСУТСТВИЕ** | тот же плоский путь | sd_d2_occurrence_empty.lmx: поля `s`,`\`,`[`,`]`,`f` |
| Нарушение синтаксиса осевых правил (`A [*1:] B`) — отказ | **НЕТ — ОТСУТСТВИЕ**: читается как элементная группа (фрейм `*1` с пустым телом) | p0_parser.lm2:4623-4687 | sd_d2_axis_rule.lmx |
| Нарушение синтаксиса настроек (`A [* 1:0; reduce := @min] B`) — отказ | **НЕТ — ОТСУТСТВИЕ**: атомы и фреймы элементной группы | тот же путь | sd_d2_settings.lmx; пустой список `A [* ()] B` — пустая Structure (sd_d2_axis_empty_list.lmx) |

Дополнительно (не отказ нормы, но та же продукция): `A [*] B`, `A [/] B`, `A [* -> 1 0] B` — все приняты как атомы
элементной группы (sd_d2_star_bare, sd_d2_slash_bare, sd_d2_arrow_perm); `[ op]` с пробелом читается ИДЕНТИЧНО
`[op` (sd_d2_space_op vs sd_d2_axis_rule: одно и то же дерево) — различение продукций `[op` / `[ op]` из §8 не
существует. На сборке компактная операция в выражении строится как `(1 ((*1 0)) 2)` и на прогоне отвечает 11
(out/sd-run-07, sd_r2_compact_op_expr / sd_r2_settings_expr) — тело не соответствует никакому исполнимому договору,
но отказа РАЗБОРА нет.

## D3. Класс 3 — «Ошибка в делегированном выражении или ограниченной области»

Норма: сохранить исходную ошибку общего P0; непарный/чужой разделитель; EOF до закрытия; неверное вложение; `]` и `:`
в защищённом токене не структурны; отдельно — отказ внутри Mix и восстановление строковой метки с сохранением
соседних меток. **Класс отвечен P0 по всем проверенным подпунктам.**

| подпункт нормы | факт — файл:строка | чем проверено |
| --- | --- | --- |
| EOF до закрытия — ошибка с ИСХОДНОЙ позицией открывающей `[` | p0_parser.lm2:3634 (`lm_p0_find_matching_bracket`), код 5 «unclosed index bracket form» на позиции `[` | sd_d3_eof.lmx: `a[1` → `P0 parse error 5 at 1:2`; sd_d3_eof_colon.lmx: `a[:` → 5 at 1:2 |
| Непарный (чужой) `]` — отказ | p0_parser.lm2:4958-4960, код 33 «unmatched closing bracket» на позиции `]` | sd_d3_extra_close.lmx: `a[1]]` → 33 at 1:5; sd_d3_mix_then_close.lmx: `]` на новой строке → 33 at 2:1 |
| Чужой `}` внутри индекса — отказ | p0_parser.lm2:4964-4966, код 33 «unmatched closing brace» | sd_d3_foreign_brace.lmx: `a[1}]` → 33 at 1:4 |
| Неверное вложение — исходная ошибка сохранена | p0_parser.lm2:3634 (код 5) | sd_d3_wrong_nesting.lmx: `a[(1]` → 5 at 1:2 |
| Отказ внутри делегированной Mix-области — исходная ошибка общего P0 | Mix читается `lm_p0_skip_brace_mark`/`lm_p0_consume_brace_mark` (p0_parser.lm2:1797-1856); ошибка внутри — обычная диагностика | sd_d3_mix_unclosed_inside.lmx: `a[{ (1 }]` → `P0 parse error 5 at 1:5` «unclosed parenthesized form» |
| `]` в защищённом токене не структурна | p0_parser.lm2:3459-3508 (`lm_p0_scan_quoted`) | sd_d3_protected_close.lmx: `` `a]b` `` — один атом; sd_d3_protected_index.lmx: `a[`x]y`]` — индекс держит точный атом |
| `]` в строке не структурна | p0_parser.lm2:3593-3611 (строки и кавычки пропускаются до подсчёта скобок) | sd_d3_string_close.lmx: `a["x]y"]` — атом `"x]y"` |
| Восстановление строковой метки с сохранением соседних меток | p0_parser.lm2:2645-2722 (`lm_p0_scan_string_marks`), запись 2575-2604 (`lm_p0_record_string_mark`) | sd_d3_mix_marks.lmx: `a[{1} "{2}" {3}]` — `{1}` и `{3}` остаются MIX-структурами, внутри строки атом держит пометку «MIX at 1» |
| Делегированная Mix-область целиком, вложенное объявление сохраняется | p0_parser.lm2:1797-1856 | sd_d3_mix_ok.lmx: `a[{1}]` — MIX structure; sd_d3_mix_decl_inside.lmx: `a[{int: x 1}]` — фрейм внутри MIX |

## D4. Класс 4 — «Несколько грамматически допустимых трактовок»

Норма: если общий структурный выбор не определил единственную трактовку — отказ неоднозначности до эффектов.
**Класса в коде нет — ОТСУТСТВИЕ.** Механизма отказа неоднозначности у P0 нет: структурный выбор всегда молча берёт
одно чтение (это и есть состояние «подпарсера нет»: `v[i][j]` — плоские атомы, `[]: [1 2]` — фрейм с головой `[]`,
sd_d4_chain, sd_d4_decl_vs_value).

Смежный ответ ядра на неоднозначность ИМЕНИ (не продукции): голое имя с двумя записями — отказ до эффектов, ответ 3
«an unknown name» (no first record is chosen): lmx_graph_run.lm2:5192-5228 (`lmx_graph_step_index`, `found > 1 → count`).
Проба sd_r5_occurrence_ambiguous.lm3 (`S\x` при двух `x`) → `graph: run answered 3`.

## D5. Класс 5 — «Значение не удовлетворяет выбранному договору»

Норма: нулевой шаг среза, недопустимый номер или размер — отказ при потреблении; для синтаксически допустимой записи —
успешный исходный разбор и ОТДЕЛЬНЫЙ отказ потребителя.

| проверка | разбор | ответ потребителя сегодня | чем проверено |
| --- | --- | --- | --- |
| Недопустимый номер вхождения (`S\[3]x` при двух записях) | ok | run 3 «an unknown name» | sd_r5_occurrence_absent.lm3 → out/sd-run-01; код: lmx_graph_run.lm2:5257 (`index >= found → 3`) |
| Нулевой шаг среза (`v[0:3:0]`) | ok (P0) | **РАСХОЖДЕНИЕ фазы**: потребителя с нулевым шагом нет — САМУ форму среза отказывает сборка: «graph: 10:21: slice requires its expression projection», build answered 2 | sd_r5_slice_zero_step.lm3, sd_r5_slice_read_typed.lm3 → out/sd-run-01, sd-run-09; код: l2_graph_build.lm2:1941-1944 |
| Отрицательный индекс (`v[-1]`) на объявленном Array | ok | run 7 «an index outside the fields of a Structure» | sd_r5_negative_typed.lm3 → out/sd-run-10; код: lmx_graph.lm2:6325 (`lmx_graph_index_parts`) |
| Индекс за концом (`v[3]` при длине 3) | ok | run 7 | sd_r5_index_past_end.lm3 → out/sd-run-10 |
| Нулевой размер `[0]int` + запись элемента | ok | run 4 «a write refused» | sd_r5_zero_size.lm3 → out/sd-run-06; путь записи: lmx_graph_run.lm2:4163-4210 |
| Контроль допустимого чтения: `[3]int: v [7 8 9]`, `v[1]` | ok | **ok, читает 8** — элементное чтение по нормальной форме TYPE работает | sd_r5_type_decl_array.lm3 → out/sd-run-08 |

Примечание к контролю: объявление НЕ в нормальной форме TYPE — `v: [3]int 7 8 9` (голова-имя, квадрат в значении) —
сборку проходит, но чтение `v[1]` отвечает 11, запись `v[0] := 7` отвечает 4 (se_recv_run_index → out/se-run-01;
sd_r5_index_write_first → out/sd-run-02; объявление и `length(v)` при этом ok — out/sd-run-04). Источник ответа 11 в
исходниках действующих копий не найден (grep «11» по kernel .lm2 — только escape-коды строк); наблюдение записано как
наблюдаемое поведение прогона.

## D6. Итог по покрытию матрицы

| класс | P0 | сборка | прогон | вердикт |
| --- | --- | --- | --- | --- |
| 1. Продукция недопустима в позиции | нет | нет | нет | **ОТСУТСТВИЕ = РАСХОЖДЕНИЕ**: `[*1:0]int: a` проходит P0, сборку и прогон (sd_d1_op_in_type, sd_r1_op_in_type) |
| 2. Тело не соответствует продукции | частично: только третье `:` среза (код 6) | — | — | остальное **ОТСУТСТВИЕ**: пустой индекс, пустой номер вхождения, осевые правила, настройки — молча принимаются |
| 3. Ошибка в делегированной области | **ДА, весь ряд**: коды 5 (незакрытая форма, исходная позиция), 33 (чужие `]`/`}`), 6; защищённые токены и строки; Mix-делегирование и метки | — | — | соответствует норме |
| 4. Неоднозначность трактовок | нет | нет | имя: 3 | **ОТСУТСТВИЕ** на уровне продукции; смежный ответ ядра на неоднозначность имени — 3 до эффектов |
| 5. Значение против договора | ok | **РАСХОЖДЕНИЕ для среза**: вся форма среза отказана сборкой (l2_graph_build.lm2:1941-1944), нулевой шаг недостижим | номер вхождения 3; индекс вне границ 7; запись 4; чтение по нормальной форме ok | частично отвечает ядро; срез — расходится фазой с нормой |

Пробы: `dev/pointer_forms/helper/p2911/probes/square/cases/sd_*.lmx` (P0) и `sd_r*.lm3` (прогон);
журналы: `dev/pointer_forms/helper/p2911/square-cases/sd-p0-*.txt`, `square-cases/out/sd-run-01…10/`, `out/se-run-01…02/`.
Пробы sf_* / sa_* / sc_* в том же каталоге — чужие (другие разрезы этого же запроса), не touched.

Запрос: CODER-HELPER-S3-SQUARE-20261204-S3. Норма молчит там, где стоит «норма не задаёт…»; все остальные
несовпадения помечены РАСХОЖДЕНИЕ/ОТСУТСТВИЕ.

## E. Явный ресивер — точный ключ 60 5B 5D 60 — на трёх слоях

# SQUARE-E — явный ресивер `` `[]` `` (ключ 60 5B 5D 60) на трёх слоях (CODER-HELPER-S3-SQUARE-20261204-S3)

helper, 4 декабря 2026. Только чтение и пробы-прогоны. Норма: `docs/spec/BRACKET_SUBPARSER.ru.md` #square-receiver
(§9: «Прямой вызов использует точный ключ `60 5B 5D 60` (`` `[]` ``)»; §10: «Явный ресивер имеет ключ длиной
четыре байта»), next_core_tasks_v3.md:495-503. Инструмент и деревья — как в SQUARE-D.md; все перечисленные копии
проверены `shadow_check.py` по tree-win и tree-linux — SAME.

## E0. Вердикт трёх слоёв (коротко)

| слой | что с ключом `` `[]` `` сегодня |
| --- | --- |
| P0 | Хранит ВСЕ ЧЕТЫРЕ байта: один атом, фрейм-голова `` `[]` ``; никакого квадратного ресивера не делает |
| построитель | Снимает внешнюю пару: `` `[]` `` и `[]` — ОДИН ключ `[]` (2 байта, 5B 5D); 4-байтовый ключ в чистый граф не попадает |
| ядро | Ресивера с ключом `` `[]` `` НЕТ (ни в списке слов ресиверов, ни в `lmx_graph_declaration_receiver`); есть слово `[]` (2 байта) — операторное слово выражения индекса `[base, [], index]` |

## E1. Слой P0 — что дерево делает из атома `` `[]` ``

| факт | файл:строка действующей копии | чем проверено |
| --- | --- | --- |
| Единственный лексер кавыченного токена читает `` `[]` `` целиком: закрытие — вторая кавычка, скобки внутри защищены | p0_parser.lm2:3459-3508 (`lm_p0_scan_quoted`) | код; se_recv_atom.lmx |
| Атом после точного имени: голова кончается, если дальше не `\`/`[`/`@` | p0_parser.lm2:4005-4011 (проверка 4008-4011) | код |
| Целый точный head — не простой word (kind 3), значит ДЕКЛАРАЦИЯ, а не вызов: `lm_p0_head_is_simple_word` → `lm_p0_split_base` (kind 3 для целого точного), `lm_p0_head_is_call` | p0_parser.lm2:519-572 (kind 3 :568-570); 583-593; 595-603 | код; se_recv_decl.lmx |
| Голый `[]` на начале поля — kind 5 (ограниченная форма), для head_is_call это ВЫЗОВ | p0_parser.lm2:527-532 (kind 5) | код; se_recv_bare_decl.lmx |

Пробы P0 (square-cases/sd-p0-se_*.txt):

| проба | исходник | дерево P0 |
| --- | --- | --- |
| se_recv_atom.lmx | `` `[]` `` | один атом `` `[]` `` — 4 байта, кавычки в дереве |
| se_recv_decl.lmx | `` `[]`: v `` | `frame head="`[]`" body(v)` — голова хранит 4 сырых байта |
| se_recv_call.lmx | `` `[]`(items := ()) `` | `frame head="`[]`" body(frame items ())` — форма явного вызова разбирается |
| se_recv_bare_decl.lmx | `[]: v` | `frame head="[]" body(v)` — голая пара 2 байта; ГОЛОВА ОТЛИЧАЕТСЯ от точной |
| se_recv_bare_call.lmx | `[](items := ())` | `frame head="[]" body(frame items ())` |
| se_exact_star.lmx | `` `[* 1:0]` `` | один атом со всеми байтами — одно точное имя, не переразбирается (§6) |
| se_recv_in_index.lmx | `` v[`[]`] `` | `v [ `` `[]` `` ]` — точный атом внутри индекса |
| se_recv_three.lmx | `` `[]` `` / `` `x` `` / `[]` | атом, атом, пустая Square-структура — три чтения соседствуют |

Итог E1: на P0 ключ существует во всей полноте (4 байта) и различает `` `[]` `` от `[]` — как требует грамматика
токенов; но ни один маршрут P0 не связывает этот атом с ресивером: для head_is_call это декларативное точное имя.

## E2. Слой построителя — три названные функции

| факт | файл:строка действующей копии | чем проверено |
| --- | --- | --- |
| `lm_graph_name_bytes`: снимает внешнюю пару кавычек, сворачивает внутреннюю двойную — `` `[]` `` (60 5B 5D 60) → intern("[]", 2) | l2_graph_build.lm2:1085-1116 (условие пары 1093-1095, свёртка 1103-1114) | код; решение К8 (next_core_tasks_v3.md:509-513) |
| `lm_graph_p0_name_word` = name_bytes по тексту P0 — та же снятая форма | l2_graph_build.lm2:1119-1123 | код |
| `lm_graph_build_selector`: любой байт 96 в тексте → `lm_graph_build_indexed` (переразбор P0 + один строитель выражений) | l2_graph_build.lm2:940-954 (условие 944-946) | код |
| `lm_graph_index_text`: голова, начинающаяся с 96 или 91 — НЕ селектор с присоединённым индексом (комментарий: «[]/[][] are receiver heads, not selectors with an invented empty base») | l2_graph_build.lm2:890-911 (проверка 897-899) | код |
| Ветка фрейма: `written[0]='@'‖'['` — prefixed; иначе при memchr(96) селектор; если селектор свёлся к СЛОВУ, фрейм НЕ становится application — тело уходит в запись с именем селекторного слова | l2_graph_build.lm2:2002-2010 | код; пробы E3 (граф `[] (:= items ())`) |
| Голова фрейма записывается в чистый граф через name_word — имя записи `[]` | l2_graph_build.lm2:2011; :849 (`lmx_graph_name_address(result, head)`) | код; пробы E3 |

## E3. Слой ядра — есть ли ресивер с этим ключом

| факт | файл:строка действующей копии | чем проверено |
| --- | --- | --- |
| Список слов ресиверов: `lmx_language_receiver_words` — «dynamic L1 L3 … L2»; `[]` и `` `[]` `` В СПИСКЕ НЕТ | lmx_language_words.lm2:15-17 | код |
| Интернирование списка в `state\receivers` | lmx_graph.lm2:149-201 (`lmx_graph_receivers_in`); объявляющие «fn sub fm» :16-18 того же модуля | код |
| Отдельное слово `state\w_index := intern("[]", 2U)` — «операторное слово выражения [base, [], index] … и ресивер числа его полей» (комментарий) | lmx_graph.lm2:269-272 | код |
| Форма индекса: Structure из 3 полей, поле 1 — слово `[]` (`lmx_graph_index_form`); печатник выводит `base[index]` | lmx_graph.lm2:6187-6193; печатник 5450-5465 | код; se_recv_run_index |
| `lmx_graph_declaration_receiver`: `[]`-пары в начале → класс 4; НО вход — уже СНЯТОЕ имя (`name_of`/`name_word`), 4-байтовый ключ сюда не доходит | seed/c/driver.c:23689-23870 (ветка `[`=91: 23774-23811); вызовы с name_word: l2_graph_build.lm2:193, :2167; с name_of: lmx_graph_run.lm2:1702, :2760, :7338… | код |

Пробы прогона (square-cases/out/se-run-01, se-run-02):

| проба | исходник | ответ сегодня |
| --- | --- | --- |
| se_recv_run_decl.lm3 | `` `[]`: v `` в данных | **ok** — объявление строится и исполняется; печать `[]: v` |
| se_recv_run_bare_decl.lm3 | `[]: v` | **ok** — ТОТ ЖЕ отпечаток `[]: v`: точная и голая формы — одна запись |
| se_recv_run_call.lm3 | `` `[]`(items := ()) `` | build ok; **run 2** (без сообщения); граф `:=: (data \ done) ([] (:= items ()))` |
| se_recv_run_bare_call.lm3 | `[](items := ())` | **run 2** — граф идентичен точной форме: один ключ, один отказ |
| se_recv_run_index.lm3 | `v[1]` (пары к типовой форме) | run 11 (см. SQUARE-D D5 примечание) |

Итог E3: ресивера с ключом `` `[]` `` в ядре нет. Существующее слово `[]` (2 байта) — операторное слово выражения
индекса; договор нормы §9 (source/index/occurrence/slice/items/base/extent/op/axisRules) не реализован ни в одной
строке таблицы: явный вызов `` `[]`(…) `` строит запись с именем `[]` и телом как есть (то же делает голый `[](…)`),
и исполнитель отвечает 2 — голова `[]` в выражении неизвестный токен.

## E4. Сопоставление с нормой

| требование нормы | наблюдение | статус |
| --- | --- | --- |
| Ключ явного вызова — точный `60 5B 5D 60`, длина 4 байта в графе (§9, §10) | построитель снимает пару: ключ в графе `[]`, 2 байта; `` `[]` `` и `[]` неразличимы от построителя и выше | **РАСХОЖДЕНИЕ** (наследие текущего шага имён: К8 снимает внешнюю пару; «из десяти проверок приёмки проходит первая», next_core_tasks_v3.md:509-513) |
| Квадратная и явная записи проходят одну подготовку, один метод (§9) | на примере `[]: v` vs `` `[]`: v `` — подготовка действительно одна (отпечатки совпадают), но метода-ресивера нет ни у какой из двух | подготовка совпадает; договор отсутствует |
| `` `[* 1:0]` `` остаётся одним точным именем и не переразбирается (§6, §10) | P0 держит атом целиком; построитель intern'ит `[* 1:0]` как имя (name_bytes без пар внутри) | соответствует |
| Явный вызов начинается с одного идентификатора (§1) | `` `[]`(items := ()) `` P0 читает как вызов точного имени с именованным actual | синтаксически проходит |

Пробы: `dev/pointer_forms/helper/p2911/probes/square/cases/se_*.lmx` и `se_recv_run_*.lm3`;
журналы: `dev/pointer_forms/helper/p2911/square-cases/sd-p0-se_*.txt`, `square-cases/out/se-run-01/`, `out/se-run-02/`.

Запрос: CODER-HELPER-S3-SQUARE-20261204-S3.

## F. Продукции плана 454 (элемент 2 грамматического этапа): пары написаний, P0-деревья, записи графа

# SQUARE-F — продукции плана 454 (элемент 2 грамматического этапа): пары написаний, P0-деревья, записи графа

helper, 4 декабря 2026. **Request ID: CODER-HELPER-S3-SQUARE-20261204-S3.**
Только чтение и прогоны-пробы (прогоны не сборки). Пробующий инструмент — WINDOWS-бинарный
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` (далее T):
P0 — `T 0 entry 0 -- p0 FILE`; полные программы — `python -I -B dev/pointer_forms/coder/p2911/run_programs.py T NEW_OUTDIR --op run --entry none FILE`.
Пробы: `dev/pointer_forms/helper/p2911/probes/square/cases/sf_*.lmx` (P0), `rf_*.lm3` (прогоны).
Деревья: `dev/pointer_forms/helper/p2911/square-cases/sf-p0-*.txt`; журналы прогонов: `square-cases/run-*/`.
Пробы других работников (`sa_*`, `sg_*`) не тронуты.

Норма: `next_core_tasks_v3.md` :448 (пункт 2, перечисленные продукции) и :495–503;
`docs/spec/BRACKET_SUBPARSER.ru.md` (далее Б, ссылки по строкам). Определение дефекта задания:
два написания, которые норма держит ОДНОЙ продукцией, дают разные P0-деревья или разные записи графа.

## СПИСОК ДЕФЕКТОВ

1. **D1 — компактная продукция `[op`, приклеенная к основе, не распознана.**
   `A[*]B` → плоская структура 5 атомов `A [ * ] B` (узла Square нет, продукция не вызвана);
   `A [*] B` → `Square{ atom "*" }`. Пробел МЕЖДУ основой и `[` — вне продукции — меняет распознавание.
   Б:9 — «форму «[op» (без пробелов) надо закрепить как повод для вызова подпарсера»: у `A[*]B` скобка
   и знак склеены, это и есть форма повода; план :454 держит compact и пробельную группы в одном входе
   (Б:144). Пробы `sf_op01_a/b`; деревья `sf-p0-sf_op01_a.txt`, `sf-p0-sf_op01_b.txt`.
2. **D2 — компактные правила осей `[op <выражение>:<выражение>]` не читают полные выражения.**
   `A [*1:0] B` → `Square{ frame head="*1" body=(0) }`: designator стал `*1`, правило потеряло первую ось.
   `A [* 1:0] B` и `A [ * 1:0 ] B` → правильное `Square{ atom "*", frame head="1" body=(0) }`.
   `A [*f():f2(args)] B` и `A [* f():f2(args)] B` → отказ «P0 parse error 6: unexpected character in field list».
   Б:103 — «В `A [*1:0] B` и `A [*f():f2(args)] B` designator — `*`, а двоеточие связывает два выражения
   осей… Подпарсер передаёт их общему P0 целиком»; Б:32, :114 — те же склеенные написания в примерах нормы.
   Групповые выражения читаются верно и одинаково в обоих пробелах: `A [* (axis * 2):(other + 1)] B` ≡
   `A [*(axis * 2):(other + 1)] B` → `Square{ "*", frame head="(axis * 2)" body=(other + 1) }` (Б:75).
   Пробы `sf_op04_a/b`, `sf_op05_a/b`, `sf_op06_a/b`, `sf_op07_a/b`.
3. **D3 — ленивое `?:`: граница поля среза не попадает в запись.**
   `a[flag ? 1 : 2:6]` → тело — плоская структура 7 токенов `flag ? 1 : 2 : 6`; она ПОБАЙТНО совпадает
   с вариантом `a[flag ? 1 : 2 : 6]` (`sf_tn02_b`) и не отличает двоеточие условия от разделителя среза.
   Группированное написание `a[(flag ? 1 : 2):6]` → тело из 3 полей, начало — группа `flag ? 1 : 2`.
   Б:69 — «незакрытый `?` сначала потребляет свой `:`»; Б:77 — «в `a[flag ? 1 : 2:6]` выражение start —
   `flag ? 1 : 2`, выражение stop — `6`»; план :532 — устранить повторный парсинг делегированной области
   (восстановить границу из плоской записи можно только перечитыванием токенов). Пробы `sf_tn01_a/b`, `sf_tn02_a/b`.
4. **D4 — тело квадратной продукции не переходит границу строки: вариант «строка комментария» из плана :454 недостижим.**
   `x[a` / `# the separator colon` / `:b]` → отказ «P0 parse error 5 at 2:2: unclosed index bracket form»;
   то же без комментария (`x[a` / NL / `:b]`, `sf_cm02_a`) — тот же отказ на той же позиции. Вариант плана
   :454 «Проверить … строку комментария» для тел `[…]` не парсится вовсе. (Отказ при открытой `[` на пустой
   строке — норме СООТВЕТСТВУЕТ: грамматика :613, набл. 9; проба `sf_bl02`, позиция открытий указана.)

Не дефекты (проверены, различия требуются нормой): пустой против отсутствующего списка осей (Б:111/:113/:145),
`[:]` против `[::]` (Б:87), `::` на уровне INDEX против `::` в группе (Б:65), группа против срез-поля
(:458 «Явные скобки задают границу группы»), `[]` VALUE против `[]int` TYPE (Б:41), отказ третьего
разделителя (Б:77), отказ на EOF с исходной позицией (Б:52).

## По продукциям: написания — P0-деревья (сжато) — записи графа — один механизм или дефект

### 1. Компактная продукция `[op` (Б:32; план :454)
- Написания: `A[*]B` (склеено с основой), `A [*] B`, `A [+] B`, `A [**] B`.
- P0: `A [*] B` → `structure{ A, Square{ atom "*" }, B }`; `[+]` и `[**]` — то же дерево с другим атомом
  designator (поля Square=1); `A[*]B` → `structure{ A, "[", "*", "]", B }` fields=5 — узла Square нет.
- Граф: прогоны для `[op` не запускались — исполнение матричных операций NOT_RUN (Б:3, заголовок); приёмка
  численных профилей — тензорная (Б:218).
- Вердикт: **дефект D1** (склеенное написание) + один механизм для `[*]`/`[+]`/`[**]` (подтверждён).

### 2. Пробельная группа `[ op … ]` (Б:34; план :454)
- Написания: `A [ * ] B`, `A [ * 1:0 ] B` против компактных `A [*] B`, `A [* 1:0] B`.
- P0: `A [ * ] B` ≡ `A [*] B` (байт в байт); `A [ * 1:0 ] B` ≡ `A [* 1:0] B` и ≡ `A [* 1:0] B`-компакт
  (`sf_op04_a` == `sf_op05_a`), против `A [*1:0] B` (D2).
- Граф: см. п. 1 (NOT_RUN).
- Вердикт: один вход подтверждён (Б:34, :144 — «Проверить разные продукции `[op` и `[ op]` через один вход»);
  различие только там, где его требует D2.

### 3. Обычный индекс `base[i]` (Б:31; план :454)
- Написания: `x[i]`, `x[ i ]`, `x[\ti\t]`, `x[i()]`, `x[ i() ]`.
- P0: все пять — `structure{ x, "[", <тело>, "]" }`; тело `i` — атом, тело `i()` — `frame head="i" body=fields=0`.
  Пробелы и табуляция внутри скобок дерево не меняют (двойное подтверждение `sf_ix01`, `sf_ix02`, `sf_ix03`).
- Граф: `rf_ix_a.lm3` (`v[2]`) и `rf_ix_b.lm3` (`v[ 2 ]`) — run ok, записи ПОБАЙТНО совпадают
  (`:=: (Observed \ seen) (v [] 2)`, `int: seen 3`, нумерация с нуля по `address_array_type_refs.expected`).
- Вердикт: один механизм подтверждён. (Заметка о формате: индекс во всех написаниях держит «сырые» атомы
  `[`/`]`, а VALUE/оп — узел Square; это различие РАЗНЫХ продукций плана :454, не пары написаний — на решение
  кодеру, читает ли построитель сырую форму индекса без повторного скана, Б:15–22, :532.)

### 4. Вложенные срезы (план :454)
- Написания: `m[1:2][3:4]`, `m[(1:2)][3:4]`, `plane[i][:]`, `plane[i][::]`.
- P0: `m[1:2][3:4]` → тела `structure{1,:,2}` и `structure{3,:,4}`; `m[(1:2)][3:4]` → первое тело — группа
  `structure{ frame head="1" body=(2) }` (двоеточие группы — не разделитель среза); `plane[i][:]` → второе
  тело `structure{":"}` (два поля), `plane[i][::]` → `structure{":",":"}` (три отсутствующих поля).
- Граф: срезы до исполнения не доходят (см. п. 5).
- Вердикт: различия требуются нормой (:87 «`a[::]` сохраняет три отсутствующих поля; `a[()]` — одно
  присутствующее выражение»; :458). Один механизм цепочки `[` подтверждён (по 4 поля верхнего уровня на шаг).

### 5. Пустые границы `[:b]`, `[a:]`, `[:]` (план :454)
- Написания: `v[:5]` / `v[ : 5 ]`; `v[5:]` / `v[ 5 : ]`; `v[:]` / `v[::]`.
- P0: `[:5]` ≡ `[ : 5 ]` → `structure{":","5"}`; `[5:]` ≡ `[ 5 : ]` → `structure{"5",":"}`; `[:]` →
  `structure{":"}`, `[::]` → `structure{":",":"}` — различны.
- Граф: ЛЮБОЙ срез в полный граф не проходит: `rf_tn_c.lm3` (базовый `v[1:6]`), `rf_tn_a/b` (тернарное
  начало), `rf_tn_d/e` (форма `@: selected` из Б:132) — все `build-2` с одним отказом
  «`slice requires its expression projection`» (`square-cases/run-tn2/`). Состояние честное: срезы NOT_RUN
  (Б:3), пара написаний на исполнении сегодня неразличима.
- Вердикт: пробельные пары — один механизм (подтверждено); `[:]` ≠ `[::]` — требуется нормой (:87), различие есть.

### 6. `::` по контексту (Б:65; план :454)
- Написания: `x[a::b]`, `x[a:b:c]`, `x[(a :: b):c]`, `x[(a::b):c]`, `x[(f :: int -> int):end]`, `x[a::b:c]`.
- P0: `x[a::b]` → тело `structure{a,":",":","b"}` — два события разделителя, среднее поле отсутствует;
  `x[a:b:c]` → `structure{a,":","b",":","c"}` — три поля; в группе `::` остаётся ОДНИМ атомом
  (`structure{structure{a,"::","b"},":","c"}`), оба пробельных написания совпадают байт в байт;
  сигнатура в границе сохраняется целиком (`structure{f,"::","int","->","int"}`); `x[a::b:c]` → отказ
  «a third slice separator in an index» (2:7).
- Граф: не достигается (срезы NOT_RUN, п. 5).
- Вердикт: один механизм, различия по контексту подтверждены (Б:65 «на текущем уровне INDEX `::` даёт два
  разделителя среза. Во вложенной обычной группе `::` сохраняет смысл операнда сигнатуры»; Б:77, :148).

### 7. Ленивое `?:` внутри скобок (план :454)
- Написания: `a[flag ? 1 : 2:6]`, `a[(flag ? 1 : 2):6]`, `a[flag ? 1 : 2 : 6]`; вне скобок `v := flag ? 1 : 2`.
- P0: негруппированное — плоское тело fields=7 (`flag,?,1,:,2,:,6`), ПОБАЙТНО равно полнопробельному
  варианту; группированное — fields=3 с группой начала; вне скобок тернарник тоже плоский (fields=5) —
  свёртка отложена до группировщика (план :455, п. 3).
- Граф: обе записи среза отвечают `build-2` как весь срезовый путь (п. 5); различить написания на исполнении
  сегодня нельзя.
- Вердикт: **дефект D3** — граница поля, которую норма фиксирует за подпарсером (Б:69, :77), в записи нет.

### 8. Пустой и отсутствующий список осей (план :454; Б:111–119)
- Написания: `A [*] B`, `A [* ()] B`, `A [* ( )] B`, `A [* -> 1 0] B`, `A [* 1:0] B`.
- P0: `[*]` → `Square fields=1` (axisRules ОТСУТСТВУЕТ); `[* ()]` ≡ `[* ( )]` → `Square{ "*", structure fields=0 }`
  (ПРИСУТСТВУЮЩИЙ пустой); `[* -> 1 0]` → `Square{ "*", "->", "1", "0" }` (стрелка без списка);
  `[* 1:0]` → искажено (D2).
- Граф: NOT_RUN (п. 1).
- Вердикт: три состояния настройки различны, как требует Б:145 («`A [*] B`, `A [* ()] B`, `A [* -> 1 0] B`
  сохраняют три различных состояния настройки»); пробел внутри `()` дерево не меняет. Единственное искажение
  списка — дефект D2.

### 9. Квадратные литералы `[1 2 3]` (план :454, отдельная продукция литерала)
- Написания: `[1 2 3]`, `[1, 2, 3]`, `[arr2]`, `[ arr2 ]`, `[]`, `[]int`.
- P0: `[1 2 3]` ≡ `[1, 2, 3]` → `Square{1,2,3}` (запятая ≡ соседние значения, план :462); `[arr2]` ≡
  `[ arr2 ]` → `Square{arr2}`; `[]` → `Square fields=0` (присутствующий пустой Array, Б:41); `[]int` →
  `Square fields=0` + атом `int` (не заданная ось TYPE) — различно, как требует Б:41.
- Граф: `rf_lit_a.lm3` / `rf_lit_b.lm3` — run ok, записи ПОБАЙТНО совпадают; печатник нормализует запятую
  к соседству (`([]int: b [1 2 3])`), `int: seen 1133` (длины 3+3, элементы равны).
- Вердикт: один механизм подтверждён на обоих уровнях; различия литерала и TYPE требуются нормой (Б:41).

### 10. Mix `{…}` внутри скобок (план :454; Б:56, :77)
- Написания: `x[{k: 1}]`, `x[({k: 1})]`, `x[{k: 1}:2]`, `x[({k: 1}):2]`.
- P0: во всех четырёх тело содержит ОДИН узел `MIX structure{ frame head="k" body=(1) }` — делегирование
  однократное; различие пар — только явная групповая обёртка `structure{ MIX … }` (граница группы :458).
  Mix как начало границы среза делегируется тем же способом (Б:77) — поля `MIX, ":", 2` сохранены.
- Граф: не запускался (договор значения Mix в границе норма не задаёт; грамматическая точка — делегирование —
  закрыта на P0).
- Вердикт: один механизм подтверждён (Б:56 «не ищет `}` вперёд… делегируется один раз»).

### 11. `;` и запятая внутри скобок (план :454, :462)
- Написания: `[1;2]`, `[1; 2]`, `(1;2)`, `f(1;2)`, `f(a := 1; b := 2)`; запятая — п. 9.
- P0: `[1;2]` ≡ `[1; 2]` → `Square{ structure{1}, structure{2} }`; `(1;2)` → та же пара безымянных
  структур без обёртки Square; `f(1;2)` → `frame head="f" body=structure{structure{1}, structure{2}}`;
  короткая форма → `frame f{ frame a:(1), frame b:(2) }` — `;` закрывает каждую короткую форму.
- Граф: `rf_semi_a.lm3` (`f(1;2)`) и `rf_semi_b.lm3` (`f(1,2)`) — run ok, ОДИН вход в `f` (`int: calls 1`)
  с числами 1 и 2 (`int: r 12`) — план :466 выполнен. Печатная форма вызова различается
  (`(f (1) (2))` против `(f 1 2)`) — печатник держит структуру сегментов; договор печати — этап кодека.
- Вердикт: один механизм подтверждён на обоих уровнях (план :462 «Сверить поддеревья `f(1;2)`, `(1;2)`,
  `[1;2]` и блока» — поддерево сегментов одно).

### Прочие варианты плана :454 (пробелы/табы, `---`, защищённый текст, EOF, переходы)
- Пробелы/табы: п. 3 (три пробы, совпадения байт в байт).
- Пустая строка и избыточный `---` перед ней: `sf_bl01_a` ≡ `sf_bl01_b` (два заявления через пустую строку
  против варианта с оградой `---` перед ней) — деревья совпадают байт в байт, как требует грамматика :598
  («Ограда на корневом уровне непосредственно перед такой пустой строкой … избыточна»).
- Пустая строка при открытой `[`: отказ «blank line inside an unclosed form (the opening delimiter is at
  2:2)» — норме соответствует (грамматика :613, набл. 9 — «ошибка на полной границе»).
- Защищённый текст: `` `x[a:b]` `` → один атом с написанными байтами (без повторного разбора, Б:121);
  `"[a:b]"` → один атом `""[a:b]""` (Б:69 «Строки … защищают собственные разделители»).
- EOF: `x[a:b` → «unclosed index bracket form» на позиции скобки 2:2 — ошибка с исходной позицией,
  не успех на EOF (Б:52).
- Недопустимый многоуровневый переход: вне квадратных продукций (проверка дедента), не зондируется здесь.

## Сводка прогонов (графовые записи)

| пара | файлы | исход | наблюдение |
| --- | --- | --- | --- |
| индекс, пробелы | `rf_ix_a/b` | ok, ok | записи байт в байт равны, `seen 3` |
| литерал, запятая | `rf_lit_a/b` | ok, ok | записи байт в байт равны, `seen 1133`, печать `[1 2 3]` |
| сегменты `;` и `,` | `rf_semi_a/b` | ok, ok | один вход в `f` (`calls 1`), `r 12`; план :466 |
| срез (любой) | `rf_tn_a/b/c/d/e` | build-2 ×5 | «slice requires its expression projection» — срезы NOT_RUN, Б:3 |

## ФИНАЛЬНАЯ СВОДКА

- Продукций плана :454 описано: 11 (пп. 1–11 выше) плюс 5 вспомогательных вариантов той же строки :454.
- Пар написаний проверено: 32 пары P0 (64 пробы `sf_*`) и 8 одиночных проб `sf_*` (op03_a, op02_c, dc03,
  sc02, sc03 — разбор; dc04, bl02, eof — отказы-проверки по норме), из них 5 пар прогонов (11 файлов
  `rf_*`). Всего 83 пробных файла, 72 дерева `sf-p0-*`, 11 журналов прогонов в 5 директориях
  `square-cases/run-{ix2,lit,semi,tn,tn2}`.
- Дефектов: 4 (D1–D4, список в начале файла). Из них на запись графа прямо ложатся D1 и D2 (компактная
  продукция `[op`), D3 — запись границы поля, D4 — достижимость варианта «строка комментария».
- Худшие расхождения: D1 — форма повода из Б:9 (`[op` без пробелов) единственная не вызывающая подпарсер;
  D2 — designator искажается до `*1` и пример нормы Б:103 `[*f():f2(args)]` отказывает; D3 — норма Б:77
  фиксирует start/stop, а запись не отличает их от запрещённого чтения; D4 — тело `[…]` не переходит
  перевод строки, посему вариант комментария плана :454 не парсится вовсе.
- Исполнение: срезы и матричные операции до графа/исполнения не доходят в этой сборке (NOT_RUN, Б:3) —
  пары этих продукций на уровне записей графа сегодня неразличимы, отказ одинаков для обоих написаний.

## G. The empty line vs a redundant '---' before it

# SQUARE-G: the empty line vs a redundant `---` before it

Request ID: CODER-HELPER-S3-SQUARE-20261204-S3. Helper, 4 Dec 2026. Read-only + probe runs; no code edited.

## 1. Norm expectations first

| # | Norm | Source |
| --- | --- | --- |
| 1 | Plan item 2 of the square slice orders exactly this comparison: "Отдельно сравнить варианты с пустой строкой и с избыточным `---` перед ней." | [next_core_tasks_v3.md :454](../../next_core_tasks_v3.md) |
| 2 | A one-level drop closes the previous block without a closing word; "Пустая физическая строка даёт полное закрытие на виртуальном уровне −1, поэтому на этой границе не нужен дополнительный видимый отсекатель." | [LMX_grammar.ru.md, «Закрытие блоков»](../../docs/spec/LMX_grammar.ru.md) |
| 3 | The empty line outside protected payload = a closing fence `---` at virtual level −1: completes all open short and vertical forms regardless of indent; repeated, leading and root-level empty lines are idempotent; "Событие не создаёт поле, анонимную Structure, call, исполняемую инструкцию, return или значение"; the next line is checked from the reset root context | LMX_grammar.ru.md, blank-line paragraph |
| 4 | BLANK_LINE: repeated boundaries idempotent, "не синтезирует разделитель", and "Исходные диапазоны фиксируют фактическую границу, а не `---`, вставленный в текст" | LMX_grammar.ru.md, BLANK_LINE paragraph |
| 5 | The bracket wrapper adds no separator of its own: "Пустая строка не синтезирует разделитель." | [BRACKET_SUBPARSER.ru.md §7](../../../docs/spec/BRACKET_SUBPARSER.ru.md) |

**Derived expectation.** At a boundary where the plan expects an empty line (after a vertical body, before the next
root statement), an explicit `---` immediately before the empty line is redundant: §2 says that boundary needs no
visible cutter at all, the fence closes only what the drop closes anyway, and both completion events are idempotent
and create no node. The two spellings must give the **same tree**. If the fence instead materialized its own
anonymous section and captured the following statement, the trees would differ — that is what the probe decides.

## 2. Probes

Byte-identical except the one fence line. `probes/square/cases/sg_empty.lmx`:

```
fn: f
    [3]int: v [1 2 3]
    x: v[1]

int: y 2
```

`probes/square/cases/sg_dashes.lmx`:

```
fn: f
    [3]int: v [1 2 3]
    x: v[1]
---

int: y 2
```

| Fact | File | Verified by |
| --- | --- | --- |
| Probe 1 (empty line at the boundary) | `dev/pointer_forms/helper/p2911/probes/square/cases/sg_empty.lmx` | Written this run; LF endings |
| Probe 2 (redundant `---` at column 0 before the same empty line) | `dev/pointer_forms/helper/p2911/probes/square/cases/sg_dashes.lmx` | Written this run |

Run: `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe -- p0 FILE`
(the `--` separates the harness from the tool arguments; without it the arguments do not reach the dispatch —
observed: the bare invocation prints usage and runs the driver checks). Trees saved:

| Fact | File | Verified by |
| --- | --- | --- |
| Tree of probe 1 | `dev/pointer_forms/helper/p2911/square-cases/sg-p0-sg_empty.txt` | p0 run of 4 Dec 2026 |
| Tree of probe 2 | `dev/pointer_forms/helper/p2911/square-cases/sg-p0-sg_dashes.txt` | p0 run of 4 Dec 2026 |
| `diff` of the two files is empty | — | `diff` |

The trailing `FAIL [R0's program] …` / `l2_eternal_driver: 1 failed of 41` lines are this binary's own p0-mode
driver state and are input-independent: the same line appears for the untouched control case
`sa_decl_no_init.lmx`. They are not caused by the probes.

## 3. The two trees side by side (identical; left = sg_empty, right = sg_dashes)

```
structure fields=2                                   structure fields=2
  frame head="fn" body=structure fields=2              frame head="fn" body=structure fields=2
    atom "f"                                             atom "f"
    structure fields=2                                   structure fields=2
      frame head="[3]int" body=structure fields=2          frame head="[3]int" body=structure fields=2
        atom "v"                                             atom "v"
        Square structure fields=3                            Square structure fields=3
          atom "1"                                             atom "1"
          atom "2"                                             atom "2"
          atom "3"                                             atom "3"
      frame head="x" body=structure fields=4               frame head="x" body=structure fields=4
        atom "v"                                             atom "v"
        atom "["                                             atom "["
        atom "1"                                             atom "1"
        atom "]"                                             atom "]"
  frame head="int" body=structure fields=2             frame head="int" body=structure fields=2
    atom "y"                                             atom "y"
    atom "2"                                             atom "2"
```

## 4. Verdict

**The two spellings give the same tree** — `diff` of the saved p0 outputs is empty. Where they could have differed
and do not:

1. No fence node, no anonymous Structure, no extra field at the root: the root keeps exactly `fields=2`
   (`fn`, `int`) in both trees — the completion events stayed invisible, as the blank-line paragraph requires.
2. `int: y 2` did not become a child of a section opened by the fence: in `sg_dashes.lmx` the root-level `---`
   closed `fn` (the one-level drop that needs no cutter at all) and `y` attaches to the root exactly as in
   `sg_empty.lmx`.
3. The body of `f` is byte-for-byte the same structure in both, including the square VALUE `[1 2 3]` and the
   index head `v[1]` — the redundant fence neither split nor re-attached anything inside the closed body.

So at this boundary the `---` is redundant exactly as the plan's wording suggests, and the observation matches the
norm (§1 rows 2–4): one boundary, one completion, idempotent, no node.

**Open (норма молчит).** The p0 print carries no source ranges, so this probe proves structure identity only.
Norm row 4 says ranges fix the actual boundary rather than the inserted `---`, but range identity of the two
spellings is not observable through `p0` and stays unchecked here; a range-carrying dump or the round-trip check
of plan item 5 would close it. Also single-spot: the probes cover the boundary the plan names (a vertical body
closed before the next root statement); other spots where an empty line can stand were not probed in this task.
