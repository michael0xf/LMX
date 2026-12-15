# Plan 29.12, step 3: where a value of Array TYPE is written into an existing Array place today

Sonnet, 2 December 2026, for Opus's design of step 3 (`A := B` copies the admitted elements into the existing storage; descriptor, parent, TypeRef, length, storage pointer and reserve stay;
shape and admission before the first write; the RHS snapshot before the first write; norm `LMX_semantics.en.md#pointer-assignment`, `ARRAY_STORAGE.en.md#array-assignment`,
`REVISION_2026-12-02_ARRAYS.md` section 1). Read-only: no file of s5 changed. Lines are those of the sources at head `6285c2894` (the build `a2a` sources): `lmx_graph_run.lm2` is
`dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2`, `lmx_graph.lm2`, `l2_graph_tool.lm2`, `lmx_types.lm2` are in `dev/pointer_forms/sonnet/s5/src/l2src`, `lmx_graph_copy_owned.lm2` is
helper's overlay. The answers are those of `r1a` (the last built tool), probes in the scratchpad `defect/probes/s3_*.lm3`.

## 1. In one sentence

**Nothing writes an Array into an Array place today.** There is no element copy and no rebind of an Array descriptor in the interpreter or in the emitted code: every assignment whose
destination is an Array place and whose right side is an Array is refused with answer 4, at a different function for each way of addressing the place. The pointer routes exist and are
used for pointers; a pointer **to an Array** cannot even be declared on `r1a` (`@[]int: p @a` answers 4), so no pointer-to-Array assignment is reachable.

## 2. The assignment consumer and its routes

Entry: `lmx_graph_eval_assignment` (`lmx_graph_run.lm2:2769`). It dispatches on the KIND of the place, not on the type of the right side:

| branch | lines | when | with an Array place and an Array RHS |
| --- | --- | --- | --- |
| index form `a[i] := rhs` | 2789 | `lmx_graph_index_form(left)` -> `lmx_graph_eval_index_write` (2716) | an element write; the right side is read with contract 2 (an element's value), never an Array. Not an Array assignment |
| kind 0 / 10 (scalar and leaf) | 2830 | `lmx_graph_place_site` / `lmx_graph_known_place` / `place_type` answer 0 or 10 (an Array declaration is `lmx_graph_own_kind` 10, `lmx_graph_run.lm2:11522`) | **the route an Array place takes** -- see 2.1 |
| kind 5 / 6 (pointer) | 2893 | the place is a pointer leaf | `lmx_graph_place_store_reference` / `lmx_graph_store_reference` / `lmx_graph_store_path_reference`: they store an ADDRESS (`lmx_graph_reference_target(value)`) by `pointer_store` admission; no Array-RHS arm, no copy. See 2.3 |
| kind 1 (int) | 2904 | an int place | not an Array |

### 2.1 Array place, Array RHS: five ways to address the place, five refusals (all answer 4 on r1a)

The right side is read first by `lmx_graph_read_received_value` (3948, contract 0) -> `lmx_graph_eval_value` (7923), whose Array arms answer **the Array record itself**
(`ARRAY_OF_INT` 7944, `ARRAY_OF_CHAR` 7949, `ARRAY_OF_DENSE` 7954: `out[0] := raw`), i.e. the live source with no snapshot (nothing copies the RHS before a write; the scalar paths take their own
snapshot, `lmx_graph_work_snapshot` 304). Then the store:

| how the place is addressed | where it refuses | line |
| --- | --- | --- |
| a frame place by name, an active frame (mode 0: `a := b` in a CODE body, a DATA field of the running method) | `lmx_graph_place_site` (2032) accepts it (`own_kind` 10 is allowed, 2044) -> `lmx_graph_place_store_scalar` (2270) -> row cell is no kind-10 leaf -> `lmx_graph_work_scalar_contract` (104; calls at 598, 2011, 2304: `lmx_graph_scalar_pool(row\cell) = 0` gives 4, 131) -> `lmx_graph_scalar_store_cell` (2241) -> `lmx_graph_scalar_store_place` (2247): `pool = 0` -> **4** (2261) | 2261 |
| a known place by name in the clean graph (mode != 0, a root or DATA place outside a frame) | `lmx_graph_known_place` (2327): `actual` is 10, neither 1/5/6, no kind-10 leaf, no scalar pool -> **4** | 2341 |
| a path `S\a := b`, `data\arr := b` | `lmx_graph_eval_assignment` itself: `place_type` (2382) answers kind 10 -> turned into 0 -> `graph_kind != 10 && scalar_pool = 0` -> **4** | 2820-2824 |
| the native route of the same (generated code) | emits the same kernel calls, 3 below | |
| a write through an index of the destination (`a[i] := b`) | an element write (2716), not this | |

So the three kernel functions that would need an Array arm are exactly the three stores the dispatch ends in: `lmx_graph_scalar_store_place` (2247), `lmx_graph_known_place` (2327, the refusal that
stops a clean-graph place before any store) and the path case in `lmx_graph_eval_assignment` (2820), plus the frame-row store `lmx_graph_place_store_scalar` (2270) that keeps `row\cell` in step with
the store (`row\cell := cell` at 2320, `row\value` rebuilt after it): after an element copy the row's cell stays the destination's own record, which is the rule.

### 2.2 Results on r1a (programs `s3_*.lm3`)

| program | answer |
| --- | --- |
| `[3]int: a [1 2 3]`, `[3]int: b [4 5 6]`, `a := b` (local) | run 4 |
| the same, then `b[0] := 9` | run 4 |
| `[3]int: a`, `[4]int: b`, `a := b` (shape differs) | run 4 |
| dynamic `[]int: a [1 2 3]` ← `[]int: b [4 5 6]`; ← `[]int: b [4 5]` (length differs); `a := a` | run 4 each |
| `[2]double: a`, `a := b` | run 4 |
| `a := [7 8 9]` (an Array literal on the right) | run 4 |
| `data\arr := b` (a DATA field), `S\arr := b` (a path into a Structure field) | run 4 each |
| `@[]int: p @a` (alone), `p := b`, `\p := b`, `p := q`, `p := @b`, `p[1] := 21` | run 4 -- the **declaration** of a pointer to an Array already answers 4 |
| `Take(b)` with `[3]int: held` in the DATA of `Take`, with or without reading `held`, with a second actual | run 5 (also for `Take()`: a required place) |

The answer 4 of every refusal row of mine (G2, G4, G5, G7, G11, V5, V7, V10) is the same 4: those rows pass on r1a because nothing is assigned, not because the shape or admission was judged.

## 3. The native emitter

`lm_graph_emit_assignment_value` (`l2_graph_tool.lm2:1976`) and `lm_graph_emit_assignment` (2049) emit calls of the SAME kernel stores, chosen by the place kind (`fixed_kind`, `place_kind`):
the kind-10 branch (1986-2008) emits `lmx_graph_store_path_scalar` (2000), `lmx_graph_place_store_scalar` (2003) or `lmx_graph_scalar_store_cell` (2005-2007); the pointer branch
`lmx_graph_path_reference_store` / `lmx_graph_store_path_reference` / `lmx_graph_place_store_reference` / `lmx_graph_store_reference` (2018-2028); the int branch the int stores. The checked-code
refusal `l2_k != 1 && != 5 && != 6 && != 10` (2135) lets an Array path through as kind 10. So a step that gives the three kernel stores an Array arm serves the native route with no emitter change; the
emitter changes only where an Array RHS needs a different `emit_received_operand` contract (for the snapshot). `lm_graph_emit_assignment` also special-cases `nil` on the right (2071) and the index form (2077).

## 4. A later Array actual into an existing DATA place (the retained frame)

The call machinery decides; nothing in it is Array-specific, except where a typed record is read as a leaf:

| site | what it does with an Array |
| --- | --- |
| `lmx_graph_work_open_row` (1469) / `lmx_graph_work_open_marked` (1596) / `lmx_graph_work_open_data` (1830) | build the rows of a call's DATA; a supplied actual goes through `lmx_graph_work_snapshot_value` |
| `lmx_graph_work_snapshot_value` (392) | copies the actual's Value into `row\value` and, for the non-scalar kinds, **materializes a cell and takes it as `row\cell`** (`row\cell := cell`, 458): the row rebinds to the actual's cell, no element copy (the rule for a first reception into a new DATA field; the later reception into an existing active DATA field is the step) |
| `lmx_graph_work_load` (521) | loads a row on demand; for a kind-10 declaration without a value calls `lmx_graph_array_place` (563 -> 7702): the instance of the formal is made here (since step 2 an instance, before it the record) |
| `lmx_graph_admit_field` (5449) / `lmx_graph_admit_value` (5537) | admission of an actual by the formal: for a leaf formal the type pair is judged by `lmx_types_admits` (5572: `ARRAY_STORAGE 2.2`, a void requirement admits any element); a typed Array record has no leaf description, so the pair is not judged here (`actual_description = 0 || formal_description = 0 -> 5`, 5568) |
| `lmx_graph_call_data` (9745) / `lmx_graph_call_explicit` (9827) / `lmx_graph_call_single_*` (7130, 7217, 7224) | the call entries that supply DATA; a given DATA is reused (`#retained-data-frame`); not traced further for an Array |

What r1a answers (2.2): an Array actual into an Array formal -> 5, with or without reading it, before step 2. After step 2 (`a2a`) the formal is an instance and the answer is the next thing to measure.

## 5. Pointers to an Array

- Declaration `@[]int: p @a`: answers 4 on r1a (probe `s3_p_decl`), with `a` `[2]int: a [1 2]` or `[2]int: a` alike; the cause is not traced (the pointer admission of the address of an Array against the
  requirement `@[]int`; `lmx_graph_pointer_admit_in` `lmx_graph.lm2:1811-1837` reads the target's TypeRef by `lmx_types_record_reference` and `lmx_types_admits`).
- The pointer stores, once a pointer to an Array exists: `lmx_graph_place_store_reference` (`lmx_graph_run.lm2:2144`), `lmx_graph_store_reference` (2646), `lmx_graph_store_path_reference` (2553),
  `lmx_graph_assign_reference` (`lmx_graph.lm2:4028`): all take the RHS as an address (`lmx_graph_reference_target`), rebind by `pointer_store`. An **Array RHS into a pointer to Array** needs an arm before
  the address is taken: the rule is "copy into the target's storage" (step 4 of the plan names the pointer dispatch; step 3 names the copy).
- The author's examples `docs/spec/examples/array_storage/021_declaration_and_array_copy.lm3` (normative `(0 8 13 2)`, destination descriptor and storage pointer "same") and
  `022_pointer_assignment_dispatch.lm3` (`(8 13 21 7)`: `p := second` copies into `first`, `p := @second` rebinds, `p[1] := 21`) are the acceptance of this step and of step 4; both need the pointer to an
  Array to be declarable.

## 6. Other writers of Arrays that are NOT assignment (so step 3 leaves them)

`lmx_graph_copy_owned.lm2:743-783` (the Structure copier copies an Array by base type: `ARRAY_OF_DENSE` 743, `_CHAR` 777, `_INT` 783) and `lmx_copy_dense_new` (2442, builds a NEW dense Array); `merge` / `copy`
of Structures with Array fields (REVISION section 1: `copy` shares addresses, `merge` copies); `lmx_graph_publish_typed` (a new place); `lmx_graph_array_literal*` (construction). What an element copy can reuse:
`lmx_graph_dense_array` (`lmx_graph.lm2:2059`), `lmx_graph_array_step` (2070, element size from the TypeRef), `lmx_graph_index_write_parts` / `lmx_graph_eval_index_write` (the element places), the
leaf writer for kind-10 elements (`lmx_graph_leaf_store`), and `lmx_types_admits` (the pair judgement, `lmx_graph_run.lm2:5572`).

## 7. Rows and controls that assign one Array to another, with the current answer on r1a

My controls (`dev/pointer_forms/sonnet/controls`, `EXPECTED.tsv`; r1a: `candidate-r1a/RESULTS.md`). **The rows marked `old` expect the earlier reading (the left side takes the shape of the right):**

| row | program | expected now | r1a | under the rule of step 3 |
| --- | --- | --- | --- | --- |
| `G10_admits` | `[]int: u [1 2 3]`, `[3]int: b`, `u := b`, `length(u) + 39` | exit 0, 42 | run 4 | holds: the lengths agree, `[]int` admits `[3]int`, the copy runs |
| `G1_admits`, `G1_keeps` | `[][]int: a` (no value), `[2][3]int: m`, `a := m`, `length(a)` 6 | exit 0, 42 | run 4 | **old**: `a` is a dynamic empty Array and the assignment resizes nothing; the length 6 cannot appear (008_shape_change_refused). The admission by type stays, the assignment is refused for the length |
| `G6_admits` | `[]int: a`, `a := m` | exit 0, 42 | run 4 | **old**, as G1 |
| `G3_admits` | `[]Model: a`, `[3]Model: m`, `a := m`, `length(a) + 39` | exit 0, 42 | run 4 | **old**, as G1 |
| `V4_admits` | `[]: a`, `[2][3]int: m`, `a := m`, `length(a) + 36` | exit 0, 42 | run 4 | **old**: a void dynamic Array has no layout to hold six ints; the assignment cannot resize |
| `V9_admits` | `[](2): a`, `a := m`, `length(a) + 36` | exit 0, 42 | run 4 | **old**, as V4 |
| `G2_refused`, `G4_refused`, `G5_refused`, `G7_refused`, `G11_refused` | an exact-shape destination `[2][3]int` / `[3]Model` / `[3]int` and a source that is not it (the type decides, never the current length) | refusal | run 4 (ok) | still refusals, but only because everything answers 4 now: they test the admission of the pair and must stay after the copy exists |
| `V5_refused`, `V7_refused`, `V10_refused` | `[]@: r := []int: u`; `[]: a := u` then `[]int: b := a`; `[](3): a := [2][3]int: m` | refusal | run 4 (ok) | V5/V10 stay (pointer element vs int; a three-axis void vs two axes); V7: the first `a := u` meets the length rule as G1, the refusal of `b := a` is by type |
| the `A*` and `*_instance` rows (step 2) | none assigns an Array to an Array | | | |

In the author's material (not part of the 478-row set): `array_storage/021` and `022` (above); `docs/spec/examples/assignment_forms/003_element_assignment_identity`, `013_comparison_is_not_assignment`,
`021_flat_row_places` (`values := other`, `left := right`, `values := swapped` -- declared void or typed Arrays; not run); the pending `tests/array_pointer_revision/src/001_storage_copy.lmx`
(`destination := source`, a `[]int` of 3 from a `[3]int`; asserts descriptor, storage, TypeRef, length and capacity unchanged, `source[0] := 70` not visible), `003_declared_array_exists.lmx`
(`fixed := initial`) and `008_shape_change_refused.lmx` (`[2]int ← [3]int` refused, nothing written). `001` also reads `sys\capacity`, `sys\storage` and `@destination` as an address, none of which r1a has.

The 478-row set: the scans of STEP2-SET-ROWS.md found no program in `dev/test_migration`, `selfbuild/tests/graph` or `tests/l2/current` that writes an Array into an Array place (the assignment scan, `x := y` between two names declared as Arrays in one file,
found no `.lm2` program and no `.lm3` file of the set; its `.lm3` hits are my controls and the author's examples above, its `.lmx` hits the pending revision tests). The set is therefore unaffected by the rule of step 3; the controls above are the rows.

## 8. For the design (not decided here)

1. A dynamic destination receiving a longer or shorter source: the rule says length is preserved and resize is separate, so G1/G3/G6/V4/V9 become refusals unless the destination already has the length.
   Who rewrites these rows (I rewrite them when the design says which): the admission by type is still tested by a destination of the matching length.
2. The snapshot: `lmx_graph_eval_value` answers the source record itself, so a write that overlaps the source (`a := a`, or two views of one storage) reads what it has already written. The step needs
   the snapshot where the RHS is an Array (an element buffer, or an overlap test and a backward copy).
3. The three stores of 2.1 are scalar-pool functions by name and contract (`lmx_graph_scalar_*`); an Array arm belongs before them (by the destination's kind 10 and a TypeRef with ARRAY ctor), not inside
   `lmx_graph_scalar_store_place`, to keep the one mechanism the step 1/ARRAY-ELEMENT-ROW rule asks for.
4. `@[]int: p @a` answers 4 on r1a, so step 4's pointer assignment is untestable until the pointer-to-Array declaration is understood; I did not trace it.
