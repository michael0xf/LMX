# Plan 29.12, step 2: the Array declaration creates its instance (code in `dev/pointer_forms/sonnet/s5`, helper's `lmx_graph_run.lm2`)

Sonnet, 2 December 2026. Design `design/revision-20261202/STEP2-ARRAY-INSTANCE.md`; sites [STEP2-SITES.md](STEP2-SITES.md); set rows [STEP2-SET-ROWS.md](STEP2-SET-ROWS.md);
controls `dev/pointer_forms/sonnet/controls` (`ARRAY-EXPECTED.md` section 4: `*_instance`, `A1`-`A11`).

## The one constructor

`lmx_array_new_declared(arena, parent, reference, profile, out)` in `lmx_array_owned.lm2` (export list `array_names[12]`, `build.lm2`). The TypeRef as written decides:

- every length of the rank given (a written count, or a computed one the reach has composed in; a zero is a given length) -- FIXED: storage for the product at once, no reserve;
  one length not given -- DYNAMIC: length 0, no storage (the kernel's Array has no reserve entry yet, so `sys\capacity` of a dynamic Array is the length: 0);
- the flat stores keep their constructors (`lmx_array_new_int_with_reference`, `_chars_with_reference`): int, char, and the void element, which has no layout: a fixed void Array of a
  nonzero length is `LMX_ARRAY_INVALID` (a build refusal), a zero or open length is an empty instance;
- every other element -- double, an address, a model -- goes through `lmx_array_new_typed` (the described store of ARRAY-ELEMENT-ROW). No branch per element type is added;
- `LMX_ARRAY_INVALID` also for a TYPE that is no Array and for a product that overflows.

`lmx_types_uninit_array` is gone (export list, prototype, source); `lmx_types_uninit_composed` answers 0 for an Array TYPE and still builds the record of a pointer or model requirement.

## The sites (STEP2-SITES.md P1-P7)

| site | change |
| --- | --- |
| `l2_graph_build.lm2` `lm_graph_build_absence` (P1, `nil: T`) | an Array TYPE: answer 2 |
| `lm_graph_build_typed_composition` (P2, `T: name nil`) | an Array TYPE: answer 2; before that, the pre-pass of 29.11 (`lm_graph_array_nil`) refuses the written text at its place: `graph: FILE:LINE:COL: an Array has no absent value` |
| `lm_graph_build_typed_composition` (P3, no initializer) | an Array TYPE: `lm_graph_array_instance` (the instance, `parent` = the declaring Structure); a pointer or model TYPE keeps the record |
| `lmx_graph.lm2` `lmx_graph_publish_typed` (P4) | the instance, `parent` = the holder |
| `lmx_graph_run.lm2` `lmx_graph_array_place` (P5) | the instance at the reach, `parent` = the declaration's parent; a pointer TYPE keeps the record |
| `l2_graph_tool.lm2` `lm_graph_emit_node` (P6) | an instance of a described element is emitted as a call of `lmx_array_new_typed` over its TypeRef and length; the record call stays for a pointer or model record; the int store keeps its emission |
| `tests/dyn/types_ref_prefix.lm2` row 120 (P7) | the unit test builds the instance with `lmx_array_new_declared` (a dynamic Array of three-level pointers: `ARRAY_OF_DENSE`, its TypeRef the reference) |

Readers (STEP2-SITES.md section 2A): the branches that test `LMX_TYPE_UNINIT_COMPOSED` stay for the records that remain (a pointer or model requirement without a value); an Array is no such record
any more, so no branch can meet one. `lmx_graph_own_kind` already answers 10 for an instance.

## Not decided here, for the build to show

- An Array formal of a method's DATA is now an instance from the build (the call machinery that filled the absent record is not changed): the call self-tests (`graph_call_*`) show whether admission of an
  actual into such a place still works.
- The native emission of the ELEMENTS of a described Array is not written (as before this step); the instance is built, the program writes the elements.
- `sys\capacity` and a reserve for a dynamic Array: the kernel has none; the control `A4` expects a multiple of 3 and a capacity of the length (0) satisfies it.

# Step 3: the Array assignment copies into the existing storage (side copies in `step3/`, not in s5 yet)

Design `design/revision-20261202/STEP3-ARRAY-ASSIGN.md` (rule 2a corrected 2 December: the shape is the existing directed admission plus an equal element count); sites [STEP3-SITES.md](STEP3-SITES.md);
controls `ARRAY-EXPECTED.md` section 5. Files: `step3/src/l2src/lmx_graph.lm2`, `step3/src/l2src/lmx_graph_run.lm2` (the s5 sources at head 39b6476ca plus the changes below), `step3/tools/build.lm2`
(`lmx_graph` export list 150: `lmx_graph_array_shape`, `lmx_graph_array_assign`).

## The operation (`lmx_graph.lm2`, after `lmx_graph_array_step`)

- `lmx_graph_array_shape(g, destination, source)`: both are dense Arrays with a TypeRef; the shape is `lmx_types_array_of(source element, destination axes, destination rank)` -- the destination's axes
  over the source's element -- judged by `lmx_types_admits` against the source's TypeRef (so `[]int` takes a flat `[2][3]int`; `[2][3]int` takes no `[3][2]int` and no `[][]int`); the source
  holds exactly as many elements as the destination holds now. Nothing is written. 0 or 4.
- `lmx_graph_array_assign(g, destination, source)`: the shape first; an empty destination is done. The same element description (`lmx_graph_array_same_element`: the canonical elements equal, or the same
  physical store of int or char) is one `memmove` -- the snapshot of an overlapping source is the copy itself. Another element is received one by one by the leaf writer
  (`lmx_graph_leaf_store`: the pair of the table or the throw convert) into a STAGING Array of the destination's own TypeRef, and only a completed staging is moved into the destination: a refused
  element leaves no write. A destination of the physical store of int or char takes only its own element (those stores have no element row yet: the gap of V8g/V8h).
  Descriptor, parent, TypeRef, length, storage and reserve are never touched; the source stays its own instance.

## The routes (`lmx_graph_run.lm2`; one operation for all of them)

| route | change |
| --- | --- |
| frame place by name; known place by name; the native emitter's `lmx_graph_place_store_scalar` / `lmx_graph_scalar_store_cell` calls | `lmx_graph_scalar_store_cell` starts with `if: dense_array(cell) -> lmx_graph_array_assign` |
| path `S\a := b`, `data\arr := b` | `lmx_graph_store_path_scalar` starts with the same arm; `lmx_graph_known_place` and the path refusal in `lmx_graph_eval_assignment` no longer refuse a dense Array place (4) |
| an Array actual into an existing DATA place | `lmx_graph_admit_value`: an Array formal admits an Array actual by `lmx_graph_array_shape`; `lmx_graph_work_open_row`: the row is taken as an unsupplied row (the place itself) and the elements of the actual are copied into it, instead of `row\cell := cell` of `lmx_graph_work_snapshot_value` |
| a write through a pointer to an Array | step 4 (the declaration `@[]int: p @a` answers 4 today) |

Not tried before the build: what `supplied\ref` is for an Array actual (the arm of `work_open_row` stands on it being the Array record; if it is not, the old rebinding stays and `S3_retained_actual` shows it).

# Step 4: the pointer assignment chooses its branch by the TYPE of the RHS (side copies in `step4/`, not in s5 yet)

Design `design/revision-20261202/STEP4-POINTER-ASSIGN.md`; inventory [STEP4-SITES.md](STEP4-SITES.md); controls `controls/ARRAY-EXPECTED.md` section 6, set rows `controls/STEP4-SET-ROWS.md`. Files: `step4/src/l2src/lmx_graph.lm2`,
`lmx_graph_run.lm2`, `l2_graph_tool.lm2` (the s5 sources at head `42a2166f6`), `step4/tools/build.lm2` (`lmx_graph` export list 153: `lmx_graph_ref_of`, `lmx_graph_pointer_assign`, `lmx_graph_pointer_leaf`).

| piece | change |
| --- | --- |
| the operator `@x` | `lmx_graph_ref_of` (`lmx_graph.lm2`): the pointer leaf `@T` holding the address of the value, T from the value's own TypeRef -- the int row, the record's TypeRef (an Array), the description of a leaf (a pointer's own, a double's, an element of a described Array). `lmx_graph_ref_int` is its int guard (kept for the places that need exactly `@int`); `lmx_graph_eval_value` (`@x`) and the emitter (`l2_graph_tool.lm2`, the emitted operator) call `ref_of`. A Structure or callable still gets 0 (`lmx_graph_lmx_ref_of`, step 5) |
| (a) a pointer RHS | `lmx_graph_pointer_admit_in`: when the RHS comes with a pointer TYPE (`source`), `lmx_types_admits(requirement, source)` decides and the address is not looked at (a bare `@` does not fit `@int`, `@int` fits `@`) |
| (b) a numeric RHS | `lmx_graph_pointer_store_value`: the number must be of an integer row (a double is refused, it was read as the null address), non-negative, representable; then the address check by the requirement as before (0, a bare `@`, the TypeRef before the value, an unknown address = 4) |
| (c) an Array RHS | `lmx_graph_pointer_assign` (`lmx_graph.lm2`): the Array the pointer targets takes it by `lmx_graph_array_assign`; a pointer without a value, a null pointer or a target that is no Array is 4; no rebinding |
| the one operation | `lmx_graph_pointer_assign(g, place, value)`: Array -> (c); a pointer leaf or a number -> the walker value through `lmx_graph_pointer_store_value` (the first write into a pointer without a value by `lmx_graph_leaf_establish_in`); anything else (a Structure, an untyped reference, a pointer without a value) keeps `reference_target` admitted by the target (branch (d), unchanged) |
| routes (`lmx_graph_run.lm2`) | frame by name: `lmx_graph_place_store_reference` calls the operation (the kind-6 declaration arm stays); known place: `lmx_graph_store_reference` -> `lmx_graph_pointer_assign_slot`; path: `lmx_graph_eval_assignment` sends a pointer leaf in a path to the reference branch (`kind := 5`), `lmx_graph_store_path_reference` -> `lmx_graph_pointer_assign_slot`, and `lmx_graph_store_path_scalar` has the same first arm for the emitted code; `lmx_graph_pointer_assign_slot` writes a pointer in place and REPLACES a pointer leaf of absence in its slot by a new leaf made WITH the value (`lmx_graph_leaf_with_value`, `lmx_graph_slot_leaf_store`) |
| valued declaration | `lmx_graph_leaf_with_value` -> `pointer_store_value` -> the same admission, with no code of its own |

Not done: the retained-DATA reception of a pointer actual (`lmx_graph_admit_value` / `lmx_graph_work_open_row` keep their admission by the target: the route has no probe yet and the design says the operation takes it; it needs a valid call
form to be tried), the typed never-read declaration row (deferred kind 5 in `place_store_reference`: by rule 1, read after the build), a Structure target of `@x` (step 5), the conversion of a numeric row other than an integer one (i8 and the like are refused as FOREIGN values, not converted).
Translated with a3c's frontend: `lmx_graph` 153 exports + header, `lmx_graph_run` 102, `l2_graph_tool` 3.
