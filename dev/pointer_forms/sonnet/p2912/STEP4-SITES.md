# Plan 29.12, step 4: what writes into a pointer place today, and why `@[]int: p @a` answers 4

Sonnet, 2 December 2026, for Opus's design of step 4 (pointer assignment chooses its branch by the RHS obtained; norm `LMX_semantics.en.md#pointer-assignment`: ordinary pointer RHS rebinds,
numeric RHS is an address candidate admitted by the receiving requirement, pointer to Array with an Array RHS copies into the target Array). Read-only: no file of s5 changed by this document.
Lines are those of s5 at head `4aa7a618d` + `e65bbc655` (the a3c sources plus the emitter change): `lmx_graph_run.lm2` is `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2`, `lmx_graph.lm2`,
`l2_graph_tool.lm2`, `lmx_types.lm2` are in `dev/pointer_forms/sonnet/s5/src/l2src`. The answers are those of the built tool `a3c`; **every probe below answers the same on `r1a`**, so none of it is a step 2/3
effect. Probes: `scratchpad/aer/p4/*.lm3` (generator `aer/gen_step4_probes.py`), gdb traces `aer/gdb/trace.py` (recipe of `interp-run-host-and-gdb-pin`: starti, breakpoints by name, return values).

## 1. The cause of `@[]int: p @a` = run 4 (traced under gdb on a3c)

The declaration reaches `lmx_graph_block_declaration_record` (`lmx_graph_run.lm2:6264`; the head `@[]int` is a DECLARATION record). It opens the place (`place_site`, `place_declared`), then reads the
written value `@a` by `lmx_graph_read_received_value` (`:3971`) -> `lmx_graph_eval_value` (`:7971`) and gets **4 there**. The gdb trace, in order: `place_site = 0`, `place_declared`, `eval_value = 4`, the run answers 4.
`pointer_new` / `pointer_admit` / `pointer_holding` are never reached.

The failing site is the address-of operator itself, `lmx_graph_eval_value`, the branch `count = 2U && word = state\w_at` (`lmx_graph_run.lm2:8128`): it resolves `a`, then
`value := c.lmx_graph_ref_int(g, value)` (`:8148`) and `if value = 0 -> return 4`. `lmx_graph_ref_int` (`lmx_graph.lm2:452`) is "`@x` **of an int** (DESIGN-LEAF-WRITER 11.4)": it answers 0 for every target whose
`lmx_graph_target_kind` (`lmx_graph.lm2:418`) is not 1, i.e. for everything but an int cell or an int leaf. So **`@` of an Array (and of a double, a char, a pointer cell) is refused as an operator**, before any
pointer place is asked. The same function is emitted into native code (`l2_graph_tool.lm2:798`: `lmx_graph_ref_int(l2_g, ...)`), so native fails the same way.

Evidence that the pointer side is not the cause (all on a3c): `@[]int: p` (absent) exit 0; `@[]int: p 0` exit 0; `@[]int: p nil` exit 0 (the type composes and the leaf is made); `@int: p @i` exit 0;
`@: p @a`, `@[3]int: p @a`, `@[]double: p @a`, `@[]Model: p @a`, `@int: q @a` all answer 4 -- all of them evaluate `@a`.
The other address-of reader, for a Structure or a callable, is `lmx_graph_lmx_ref_of` (`lmx_graph.lm2:5947`, kind-6 places `@Model: p @m` / `@: p @m`); it answers 0 for a value that is not a Structure
(`lmx_graph_kind(target) != 4`), so an Array is not served by it either. What the admission asks of an Array target already exists: `lmx_graph_pointer_admit_in` (`lmx_graph.lm2:1811`), the branch
`ctor = LMX_TYPE_CTOR_ARRAY`: `lmx_types_admits(arena, element, lmx_types_record_reference(arena, target)) != 0` (a more general Array requirement admits a more specific Array).
So an address of an Array, once the operator gives it, is judged correctly; the missing piece is the operator.

## 2. The routes that write into a pointer place

`lmx_graph_eval_assignment` (`lmx_graph_run.lm2:2792`) dispatches on the KIND of the place, not on the RHS: kind 5 (pointer to a primitive, an Array or a pointer) or 6 (to a Structure or anything)
-> `if kind = 5 || kind = 6` (`:2916`); a pointer **leaf** in a path is graph kind 10 and is sent to the scalar branch instead (`:2837`-`:2848`: "a leaf field takes the scalar branch"). The RHS is read by CONTENT
(`contract` = 0, `:2919`; "never by the kind of the place"). Four ways of naming the place, each with its store, and the emitter's twin of each:

| route | how the place is found | store | emitter (`l2_graph_tool.lm2`) |
| --- | --- | --- | --- |
| frame place by name (mode 0) | `lmx_graph_place_site` -> `lmx_graph_place_name` (`:2041`, `:1981`) | `lmx_graph_place_store_reference` (`:2153`) | `:2048`, `:2538` (`lmx_graph_place_store_reference(l2_g, lmx_call_code, l2_s, l2_v)`) |
| known / visible place by name (mode 2, 3) | `lmx_graph_known_place` (`:2347`) | `lmx_graph_store_reference` (`:2669`) -> `lmx_graph_assign_reference` (`lmx_graph.lm2:4144`) | `:2050`, `:2540` |
| path `S\p := rhs`, `data\p := rhs` | `lmx_graph_path_field` + `lmx_graph_place_type` | a pointer **leaf** (graph kind 10): `lmx_graph_store_path_scalar` (`:2630`) -> `lmx_graph_leaf_store` -> `lmx_graph_leaf_store_in` (`lmx_graph.lm2:2395`) -> `lmx_graph_pointer_store_value` (`:2340`); `lmx_graph_store_path_reference` (`:2573`) is reached only for a field whose graph kind is not 10 | `:2042` `lmx_graph_path_reference_store` (`:2603`, native only, unchecked), `:2045` `lmx_graph_store_path_reference`, `:2038` the scalar path store |
| retained DATA reception (a pointer actual into a DATA place) | `lmx_graph_work_open_row` (`:1469`) -> `lmx_graph_admit_value` (`:5560`) | admit_value: a REFERENCE value whose source type has payload kind 2 is made a pointer leaf by `lmx_graph_pointer_new` (`:5716`-`:5718`); the row then takes it through `lmx_graph_work_snapshot_value` (`:392`, the call at `:1586`) | the call machinery is shared |
| declaration with a value (`@T: p value`) | `lmx_graph_block_declaration_record` (`:6264`) / the kind-5/6 arm of `lmx_graph_block_declaration` (`:6342`) | `lmx_graph_leaf_with_value` (`lmx_graph.lm2:1741`) -> `lmx_graph_pointer_new` (`:1919`); the kind-5/6 arm `lmx_graph_place_store_reference` | `lm_graph_emit_pointer` (`:295`); build time: `lm_graph_build_pointer` (`l2_graph_build.lm2:740`), `lmx_graph_publish_typed` (`lmx_graph.lm2:4504`, arms at `:4535`-`:4540`) |

All stores meet in two kernel functions: `lmx_graph_pointer_store` (`lmx_graph.lm2:1905`: `pointer_read`, `pointer_admit`, `pointer_set`) for an EXISTING pointer leaf that holds a value, and `lmx_graph_pointer_new` (`:1919`) for a NEW leaf.
`lmx_graph_pointer_store_value` (`:2340`) is the leaf writer's arm for a walker value and calls `pointer_admit_in` too. There is **no store that takes the RHS kind into account**: what the RHS is has
already been flattened into an address by the time the store runs (section 3).

### 2.1 What each route does with each RHS (a3c; same on r1a)

The address a store writes comes from `lmx_graph_reference_target` (`lmx_graph.lm2:4131`), used by `place_store_reference`, `store_path_reference`, `assign_reference`: a pointer gives the address it holds
(none without a value); **an int with a value is its number as an address** (zero the null address -- the author, 2026-11-23); any other value, `lmx_graph_address_of` (`:5737`) -- the address of the record. The leaf-writer
arm (`lmx_graph_pointer_store_value`, `:2340`) does the same for a walker value: a REFERENCE gives `value\ref`, a NUMBER gives its magnitude (a negative nonzero is refused 4), anything else 4.

| RHS | `@int` place, frame by name | `@int`, path / DATA field | `@[]int` (pointer to Array), frame | `@:` (universal), frame |
| --- | --- | --- | --- | --- |
| pointer value (`p := q`, `p := @i`) | stored as given: `a11` `@int` <- `@int` exit 0, `a1` `p := @i` exit 0, `a4` rebinding to `@j` exit 0 | **run 4** while the field is absent (`p1`, `p4`); see 2.2 | `@a` as RHS: **run 4** (`a5`, the operator, section 1); `@[]int` <- `@[]int` pointer: **run 4** (`a14`, because `p := @a` could not be made first) | `@: p @a` / `p := @a` **run 4** (`a8`, the operator) |
| number 0 | admitted as the null address: `a2` exit 0 (checks_pointer_nulled passes) | `p2` run 4 while absent; with a value `checks_pointer_null_path_write` passes | `a7` `p := 0` exit 0; `d3` `@[]int: p 0` exit 0 | n/a |
| number, nonzero (`p := 7`) | **run 4** (`a3`): `pointer_admit_in` asks the arena for the type at address 7 (`lmx_l3_type`, `lmx_range_type_of`) and does not find a value; declaration form `@int: p 7` is a **build refusal 2** (`d9`, `lmx_graph_literal_address` -> `pointer_admit_in`, `lmx_graph_leaf_record_literal` `:2433` answers 1) | same | not probed (same function) | not probed |
| an int variable (`p := i`) | **run 4** (`a10`): the number 5 is the address candidate, refused like `p := 5` | | | |
| an address the arena does not know | refused by the same `pointer_admit_in`; there is no "unknown address is admitted" path | | | |
| `nil` (`p := nil`) | **run 3** (`a12`; `nil` as an assignment RHS is not read as a value) | | | |
| Array value (`p := a`, no `@`) | `@int` <- Array: **run 4** (`e4`) | | **exit 0** (`a6`): stores the ADDRESS of the Array (`reference_target` -> `address_of`; `pointer_admit_in` `ctor = ARRAY` admits it): a **rebinding**, where the norm says an Array RHS into a pointer to Array is an element copy into the target Array | **exit 0** (`e5`): the same rebinding, universal pointer |
| double / char / string RHS | not probed; they are not an int (`lmx_graph_int_value` needs target kind 1), so they fall to `address_of` of the value record | | | |

### 2.2 The path route, in particular

`data\p := @i` with `@int: p` declared in DATA without a value answers 4 (`p1`; also `p3`, `p4`, and the set rows `k3_reference_places`, `uninit_reference_visibility`, `physical_reference_records`).
The gdb trace of `p1`: `eval_assignment` -> `path_field` (the owner and slot found) -> `place_type` -> `eval_value(@i)` (a `ref_int` is made, it works) -> `eval_assignment` **returns 4 without reaching
`lmx_graph_store_path_reference`**. Reason: the field is a pointer leaf (graph kind 10), so `kind := 0` (`:2840`) and the store is `lmx_graph_store_path_scalar` -> `lmx_graph_leaf_store_in`, whose second line
is `if: lmx_graph_leaf_absent(held) != 0 || value\present = 0 -> return 4` ("a record of absence has no value place"). The FRAME route has the missing arm
(`place_store_reference`, `lmx_graph.lm2` `lmx_graph_leaf_establish_in` at `:2592`, reached at `lmx_graph_run.lm2:2234` when `pointer_read = 1`, an absent pointer takes its first address in place); the PATH route does not.
A pointer leaf field that already holds a value (`checks_pointer_null_path_write`: `p := 0` after a value) works through `pointer_store_value`.

## 3. Where `satisfies` and the conversion table are reached

* **`satisfies`: not reached, no entry point.** The word does not occur in `lmx_types.lm2`, `lmx_graph.lm2`, `lmx_graph_run.lm2` (grep -i, 2 Dec). The only type-level admission the pointer stores use is
  `lmx_types_admits` (`lmx_types.lm2`), called from `lmx_graph_pointer_admit_in` for an Array requirement (`lmx_graph.lm2:1835`-`:1837`) and for a primitive/pointer requirement as `lmx_types_admits(arena, want, held)`
  (`:1859`; `held` = the description of the target leaf, or the row description of the code cell). `lmx_graph_pointer_admit_in` says of itself: "the common contract of pointer requirements ... **not the conversion table**".
* **The conversion table is not reached for a pointer place.** `lmx_graph_admit_convert` (`lmx_graph.lm2:2374`, `lmx_types_convert_find`) is called from exactly one place: `lmx_graph_leaf_store_in`
  (`:2395`) for a leaf of another row; but that function takes `lmx_graph_pointer_store_value` first (`if lmx_graph_leaf_kind(held) = 2`), which returns before the table is consulted.
  A NUMBER RHS for a pointer place therefore never meets the table; it is `address candidate -> pointer_admit_in -> write or 4`. The number is not converted: `(cast: (@) magnitude)` (`:2352`).
  The norm sentence "apply pointer admission through the existing conversion table" has no code behind it: the closest thing is `pointer_admit_in`, and the table has no row from int to a pointer description.
* **An address the arena does not know** reaches `lmx_graph_pointer_admit_in`'s primitive branch: `lmx_l3_type(arena, target)`, then `lmx_graph_code_row(lmx_type_base(lmx_range_type_of(arena, target)))`. For an address that is
  no cell of the arena the lookup does not give a row and the function returns 4 (observed: `p := 7` run 4; `@int: p 7` build 2). The address 0 is admitted before the lookup (`if target = 0 -> return 0`).
* The Array requirement branch (`ctor = ARRAY`) is the only place where an address is judged against an Array TYPE: it reads `lmx_types_record_reference(arena, target)` (the TypeRef prefix before the record), so an
  address that is not an Array record gives a null/foreign reference and `lmx_types_admits` refuses.

## 4. What an Array RHS does when the pointer targets an Array

Only the frame-by-name route has been observed: `@[]int: p` (absent), `p := a` -> **exit 0** (`a6`), and by the code it stores the address of `a` into `p` (rebinding). What `p` holds afterwards could not be read by a probe
(`length(\p)` is not an accepted form: run 2; the dereference of a pointer to an Array has no read form in the interpreter yet). Two rules of the norm are therefore both unmet today:
(a) an Array RHS into a pointer **with** a target Array copies into that Array (the routes above never look at the target: `place_store_reference` is `pointer_store(cell, source, reference_target(value))`);
(b) an Array RHS into a pointer **without** a target has nothing to copy into (a refusal by the norm; today a silent rebinding).
The pointer itself carries the information the design needs: `lmx_graph_pointer_read` (`lmx_graph.lm2:1872`) gives 0 + the held target, or 1 for a pointer without a value; the target is a record whose TypeRef prefix
`lmx_types_record_reference` answers; `lmx_graph_dense_array(g, target)` tells an Array; `lmx_graph_array_assign(g, target, source)` (step 3) is the copy.

## 5. Controls and set rows that assign to a pointer, with the current answers

Controls (`dev/pointer_forms/sonnet/controls`, a3c; r1a identical):

| row | program | answer |
| --- | --- | --- |
| `T01_assign` | `@Model: p`, `p := Model`, `p\x := 5` | **run 4** (differs; r1a the same) |
| `T02_assign` | `@int: left`, `left := @v`, `\left + 2` | exit 0, ok |
| `L08_later` | `@: p`, `p := myModel`, `p\x + 2` | exit 0, ok |
| `G8_admits` | `[3]int: s`, `@[]int: p 0`, `p := @s` | **run 4** (the operator, section 1) |
| `G9_refused` | `[]int: t [1 2]`, `@[3]int: q 0`, `q := @t` | run 4 (refusal; for the operator's reason, not the shape's: the row is **empty** until `@t` of an Array is made) |
| `D04_*` (`@(1 + 2)int: ptr3`) | declaration only | accept ok, same_type differs (r1a the same) |
| `V3p_same_type` | `@[]([2 3]): shaped`, `@[2][3]: other` | exit 0, ok (no value, no operator) |
| `Q02_*`, `Q_order` (`@[]Lib\T`) | declaration only | run 3 (plan 29.9) |

Probes of this document (`aer/p4`, a3c = r1a): `a1` `@int` <- `@i` exit 0; `a2` `p := 0` exit 0; `a3` `p := 7` run 4; `a4` rebinding exit 0; `a5` `@[]int` <- `@a` run 4; `a6` `@[]int` <- `a` exit 0 (rebinding);
`a7` `@[]int` <- 0 exit 0; `a8` `@:` <- `@a` run 4; `a9` `@int` <- `@a` run 4; `a10` `@int` <- int value run 4; `a11` pointer <- pointer exit 0; `a12` `nil` run 3; `a14` run 4; `d1`..`d4`, `d6`, `d10`..`d12` run 4 (the operator);
`d2`, `d3`, `d5`, `d7`, `d8` exit 0; `d9` build 2; `p1`..`p4` run 4 (the path route, 2.2); `n1` `q := p + 0` run 4, `n2` `p = @i` run 4, `n3` `@i + 0` run 2 (arithmetic and comparison on pointers are not read);
`e4` `@int` <- Array value run 4, `e5` `@:` <- Array value exit 0. `r1` (a retained pointer actual) is not a valid probe (the call form was guessed); the retained-DATA pointer route is documented from the code only.

Set rows (`selfbuild/tests/graph/*.lm3`, listing `aer/scan_ptr_assign.py`; the verdict is the one of the a3c run, `build2/opus-lw/a3c/graph-part*/graph-rows/<row>.verdict`). Rows that assign to a pointer **by a number or an address**:

| row | assignment | a3c verdict |
| --- | --- | --- |
| `checks_pointer_nulled` | `p := 0` | PASS (interp ok) |
| `checks_pointer_null_path_write` | `p := 0` (path) | PASS (interp answer 4 expected) |
| `checks_pointer_null_step`, `checks_pointer_null_call` | `p := 0`, `m := 0` | PASS |
| `checks_data_pointer_nulled`, `checks_data_pointer_null_read` | `q := 0` (DATA pointer) | FAIL (interp 4); native PASS for the second |
| `checks_pointer_nulled_path` | `shared\Observed\p := A`, `:= 0`, `\q := @x` | FAIL (interp 3) |
| `checks_pointer_takes_number` | `p := 5` | FAIL (no interp answer); the row says a number is an address candidate |
| `checks_reference_structure_takes_int`, `checks_reference_path_structure_takes_int` | `p := @x`, `\p := A[0]` | FAIL |
| `checks_reference_int_takes_structure`, `checks_reference_path_int_takes_structure` | `q := A`, `\q := A[0]` | PASS (the refusal is expected) |
| `reference_model_refused` | `x := B` | interp FAIL, native PASS |
| `reference_int_work`, `declaration_site_reference`, `scan_free_name_address_assigned`, `root_frame_snapshots`, `uninit_reference_places`, `uninit_reference_visibility`, `k3_reference_places`, `reference_state_in_frame` | `q := @(data\y)`, `p := @(B\x)`, `p := @x`, `node\p := @(node\right)`, `p := @(S\y)`, `D\p := @(data\i)` / `D\p := 0`, `sink\Observed\typed := @n` | FAIL (interp answers 3, 4 or 11; most of these were failing before step 2: the set is "equal to a2a", not "equal to pwc02") |
| `bind_place_reference`, `bind_place_chain_reference_read` | `selected := shared\Second` | PASS |
| `deferred_reference_places`, `physical_reference_records`, `slot_atom_copy`, `slot_fact_growth`, `reference_work`, `admission_structure_snapshot`, `received_assignment_snapshots` | assignments of a path / an indexed slot / a structure to a pointer name | FAIL (3 or 4) |

(The 24 rows `sc_*` match the filter because the name `result` is a pointer in one program; they assign the result of a call and are not pointer rows.) None of the set rows assigns an Array to a pointer or an address of an Array: the
norm rows of section 4 have no control except `G8_admits` and `G9_refused`.

## 6. Smallest list of defects, in the order the routes meet them

1. **The operator `@x`** (`lmx_graph_eval_value` `:8148` + `lmx_graph_ref_int` `lmx_graph.lm2:452` + the native twin `l2_graph_tool.lm2:798`) serves only an int. Everything in 2.1 marked "operator" waits for it. One mechanism
   for all targets would give the pointer description of the target (`lmx_types_pointer_of(arena, <the target's TypeRef>, 1)`) and `lmx_graph_pointer_holding`; `lmx_graph_ref_int` is the int arm of it and `lmx_graph_ref_lmx`
   (`lmx_graph.lm2:5664`) the Structure arm.
2. **The path route to an absent pointer leaf** (2.2): the frame route's `leaf_establish_in` arm is missing in `lmx_graph_store_path_scalar`/`lmx_graph_leaf_store_in`.
3. **An Array RHS into a pointer** (section 4): rebinding today, copy-into-target / refusal by the norm; the store has no branch by RHS kind.
4. **A nonzero number** (`p := 7`): refused by `pointer_admit_in` because no value stands at the address; the norm's "satisfies/conversion table" has no code (section 3).
