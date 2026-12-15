# L1.3 site catalogue: kind 1 and 3 tests, int-only calls, c.* heads

Request OPUS-HAIKU-L1-3-SITES-20261130-03. Read only: no code was changed.

Source: `dev/leaf_writer/opus/l1/tree1c/src/l2src` (the L1.2 tree). `lmx_walk_values.lm2` there is identical to the committed copy at `8a5429be1`.

Classes: **L** = a graph leaf of a declaration (it moves to the restorer, writer or leaf store; the L1.2 sibling is named). **E** = an expression or evaluator int cell, stays until L2. **B** = both, or it cannot be told from the code (reason in the B list).

Table: `SITES-B.tsv` (file, line, function, test, action, class, sibling, note), 64 rows: L 32, E 18, B 14.

## Counts per class

| class | rows |
|---|---|
| L | 32 |
| E | 18 |
| B | 14 |
| total | 64 |

By category: graph kind test 20, call of a graph kind test (`lmx_graph_kind(...)`) 6, int-only call 20, kind test and int-only call on one line 2 (656, 1066), c.* head or door-word site 16.

## Method

Patterns over the scoped files: kind 1 or 3 compared directly (`kind = 1`, `kind != 3`) or through a call (`lmx_graph_kind(...)`, `lmx_l3_type(...)`) with no U suffix (so counts like `1U` are not tests); int-only graph calls (`lmx_graph_*_int`, `*int_store`, `lmx_graph_int(`, `lmx_graph_scalar_integer_source`); c.* heads (`= 99 &&` prefix tests, `door_word(`, `intern("c.`); `lm_compiler_graph_number(` (door words count as numbers). The script checks that every row's line contains its test text and lies in the function the row names, and that every matching line of the scoped files is a row or an explicit exclusion.

## B cases

- `lmx_walk_values.lm2:1041` lmx_walk_value_magnitude: evaluation: integer category of a FOREIGN value. Why B: not int-only by name; a FOREIGN value of a declared leaf and of an expression both reach it.
- `l2_graph_tool.lm2:165` lm_graph_emit_node: emit native code: int cell made again by lmx_graph_int. Why B: a kind 1 node is a declared int place when its slot is named (frontend 292 decides so) and an expression cell otherwise; this generic branch does not see the slot.
- `l2_graph_tool.lm2:166` lm_graph_emit_node: emit native code: the int cell of the same node. Why B: same node as 165.
- `l2_graph_tool.lm2:213` lm_graph_emit_node: emit native code: refusal of the kinds that have no branch. Why B: generic over all kinds; kind 1 passes, so declared int places and expression cells both pass.
- `l2_graph_tool.lm2:527` lm_graph_emit_record: emit native code: pointer read of an operand that is a place without value. Why B: the operand is a declared uninit place (L) or an expression pointer (E); the generated program decides at run time.
- `l2_graph_tool.lm2:656` lm_graph_emit_operand: emit native code: pointer read of a place without value, then the int through it. Why B: same test as 527; the int call on the same line is the int-only call.
- `l2_graph_tool.lm2:742` lm_graph_emit_number: emit native code: int: l2_t = the value of an int cell operand. Why B: holder and index are passed: the slot name decides (declared when named); the function serves declarations and operands alike.
- `l2_graph_tool.lm2:844` lm_graph_emit_number: emit native code: int read through a reference (deref). Why B: the reference names a declared place (L) or an expression pointer (E); the kind 5 test is not a 1/3 test.
- `l2_graph_tool.lm2:860` lm_graph_emit_number: emit native code: int of an operand. Why B: an operand is a declared int place or an expression.
- `l2_graph_tool.lm2:1649` lm_graph_context_value: evaluation: an index operand must be an int cell, else refused. Why B: a literal index (expression) or a declared int variable (place); at L1.3 a declared int is kind 10 and this test refuses it.
- `l2_graph_tool.lm2:5047` lm_graph_emit_merge: emit native code: a literal field of a merge is emitted as an operand. Why B: a place `int: name [literal]` (declared) and a literal operand (expression) have the same kind 1 field.
- `l2_frontend_graph.lm2:78` lm_compiler_graph_type: print: a C door word spelled as its type. Why B: spells formal, result and cast types alike; the caller decides the class.
- `l2_frontend_graph.lm2:124` lm_compiler_graph_door_word: evaluation: the predicate for a C door name. Why B: used for place names (132, 317), formal and result types (142), calls (431, 851) and expressions (939).
- `l2_frontend_graph.lm2:142` lm_compiler_graph_number: frontend type word: a C scalar word or a C door type. Why B: callers: formal leaves 184 and formal types 198 (L), result 225 (E), casts 683 and 960 (E).

## Open points for the decision

1. `l2_graph_tool.lm2:458` (named int actual): at L1.3 a declared int actual is kind 10; the test lists kind 1 with a name, so the actual takes the else route (`lm_graph_emit_record`). The L1.3 change has to add kind 10 there.
2. `l2_graph_tool.lm2:1649` (index operand): a declared int index becomes kind 10 and is refused by `!= 1`. `l2_graph_tool.lm2:1768` tests the receiving place's kind (passed by the caller), not the right side: an int place that becomes kind 10 at L1.3 leaves the int store route.
3. `l2_graph_tool.lm2:1679` and `:1870` (fields): a kind 10 field has no native store route. `:1870` answers 2 and nothing is written at run time, which is the current behaviour; L1.3 needs the leaf store (`lmx_graph.lm2:1776`) on that path.
4. `l2_graph_tool.lm2:1947`, `:1963`, `:1972`, `:2086` (declarations and blocks): no kind 10 branch at L1.2. The leaf writer is `l2_graph_tool.lm2:143` (`lmx_graph_leaf_write`, `lmx_graph.lm2:1598`); the leaf read is `lmx_graph.lm2:2522`.
5. `lmx_walk_values.lm2:9828`, `:9830`, `:9835` (frame kinds): the kind comes from `lmx_walk_work_make` (lines 4446-4466) by slot content. The numeric branch at 4466 calls `lmx_walk_numeric_type`. Check which kind a leaf slot gets before L1.3.
6. `l2_frontend_graph.lm2:317`, `:379`, `:383` (door-typed places): refused as not translated yet. The L1.2 leaf route (`:305`) takes scalar words only. Formal leaves of door types have a route (`:182`, `:184`); the Frame form of a formal (`:198`) has none. Decide whether locals of door types enter the leaf route.
7. The B sites (`l2_graph_tool.lm2:165`, `:742`, `:5047`, `:844`, `:860`): a kind 1 node is a declared int place when its slot is named (the frontend test at `l2_frontend_graph.lm2:292` decides so). These emitter branches do not test the slot. L1.3 needs the slot test or the split at the caller.
8. `lmx_walk_values.lm2:1041` (`lmx_graph_scalar_integer_source`) is not int-only by name; it is listed as B.

## Excluded (checked, not rows)

- `l2_graph_tool.lm2:3265` lm_graph_bounds_kind_name: parser bounds row kind (ROUND/SQUARE/MIX), not a graph kind.
- `l2_graph_tool.lm2:3582` lm_graph_p0_bounds: p0 bounds probe row kind, not a graph kind.
- `l2_graph_tool.lm2:3588` lm_graph_p0_bounds: p0 bounds probe row kind, not a graph kind.
- `l2_graph_tool.lm2:3647` lm_graph_p0_bounds: p0 bounds probe row kind, not a graph kind.
- `lmx_gc_graph.lm2:553` lmx_gc_mark_execution: collector activation kind, not a graph kind.
- Lines that match the loose pattern but are not kind 1 or 3 tests: 21 lines in the scoped files (8 kind 10 tests, 13 counts with a U suffix such as `!= 1U`). Examples: `l2_graph_tool.lm2:143` (kind 10 test), `l2_graph_tool.lm2:949` (count with U suffix), `l2_graph_tool.lm2:1036` (count with U suffix), `l2_graph_tool.lm2:1048` (count with U suffix), `l2_graph_tool.lm2:1053` (count with U suffix), `l2_graph_tool.lm2:1298` (count with U suffix), `l2_graph_tool.lm2:1431` (count with U suffix), `l2_graph_tool.lm2:1637` (count with U suffix).
- `lmx_graph_copy_owned.lm2:2513` tests `lmx_l3_type(...) = 10` (kind 10, not 1 or 3): not a row, but a candidate L1.2 sibling for a copy site.

## Coverage

| file | role | kind 1/3 lines | kind call 1/3 | int-only lines | c.* head or number lines | rows |
|---|---|---|---|---|---|---|
| lmx_walk_values.lm2 | scoped | 3 | 0 | 1 | 0 (+0 number) | 4 |
| l2_graph_tool.lm2 | scoped | 17 | 7 | 19 | 0 (+0 number) | 38 |
| l2_frontend_graph.lm2 | scoped | 4 | 0 | 2 | 9 (+5 number) | 22 |
| lmx_checks.lm2 | scoped | 0 | 0 | 0 | 0 (+0 number) | 0 |
| lmx_range.lm2 | scoped | 0 | 0 | 0 | 0 (+0 number) | 0 |
| lmx_gc_graph.lm2 | scoped | 1 | 0 | 0 | 0 (+0 number) | 0 |
| lmx_types.lm2 | scoped | 0 | 0 | 0 | 0 (+0 number) | 0 |
| lmx_pool.lm2 | scoped | 0 | 0 | 0 | 0 (+0 number) | 0 |
| lmx_arena.lm2 | scoped | 0 | 0 | 0 | 0 (+0 number) | 0 |
| lmx_value_owned.lm2 | scoped | 0 | 0 | 0 | 0 (+0 number) | 0 |
| lmx_graph_copy_owned.lm2 | scoped | 0 | 0 | 0 | 0 (+0 number) | 0 |
| lmx_graph_run.lm2 | helper (run/core/builder) | 42 | 20 | 68 | 0 (+0 number) | 0 |
| lmx_graph.lm2 | helper (run/core/builder) | 18 | 12 | 19 | 3 (+0 number) | 0 |
| l2_graph_build.lm2 | helper (run/core/builder) | 3 | 0 | 10 | 1 (+0 number) | 0 |
| l2_frontend_emit.lm2 | out of scope | 13 | 0 | 0 | 4 (+0 number) | 0 |

Other `.lm2` files in the tree with no match: 0.

Int-only names in the helper and out-of-scope files (number of lines): `lmx_graph_admit_int` 2, `lmx_graph_assign_int` 8, `lmx_graph_deref_int` 2, `lmx_graph_int` 23, `lmx_graph_known_int` 3, `lmx_graph_local_int` 2, `lmx_graph_named_int` 5, `lmx_graph_path_int_store` 2, `lmx_graph_place_store_int` 7, `lmx_graph_read_int` 2, `lmx_graph_ref_int` 9, `lmx_graph_result_int` 9, `lmx_graph_scalar_integer_source` 1, `lmx_graph_store_path_int` 3, `lmx_graph_uninit_int` 5, `lmx_graph_value_int` 18.

The helper's run, core and builder files (`lmx_graph_run.lm2`, `lmx_graph.lm2`, `l2_graph_build.lm2`) are counted, not classified. `l2_frontend_emit.lm2` is out of scope: it does not call `lmx_graph_kind`, and it has the counted kind 1/3 and c.* lines.

