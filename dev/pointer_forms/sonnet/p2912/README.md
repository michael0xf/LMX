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
