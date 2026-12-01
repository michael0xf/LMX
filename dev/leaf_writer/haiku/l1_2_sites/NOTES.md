# L1.2 sites (Haiku) -- request OPUS-HAIKU-L1-2-SITES-20261130-01

Code by specification only: no build and no run. Opus builds. The four changed files are in `src/l2src/`.

Bases (old line numbers below are function start lines in these files):
- `lmx_walk_values.lm2`, `l2_graph_tool.lm2`: `dev/leaf_writer/opus/l1/tree1b/src/l2src/`
- `lmx_graph_copy_owned.lm2`, `lmx_value_owned.lm2`: `selfbuild/src/l2src/`
- Not edited: `lmx_graph_run.lm2` (helper's file).

## Output

| file | new lines | sha256 |
|---|---|---|
| lmx_walk_values.lm2 | 11181 | 01bdecb481fcfe37a5dab389a9c711fa0b0986188ed9e0d93cffbc36b5f46fb3 |
| l2_graph_tool.lm2 | 5227 | 7d5c7e127a99d4fbfec935a091e3cf053f47af263e42db47e22266e179a9c86c |
| lmx_graph_copy_owned.lm2 | 4671 | 1b665aef9aa18de2fc11eb1470f6245adc3e3a8ef8af858ca9210bb5cd5c3e51 |
| lmx_value_owned.lm2 | 714 | ca99930bbe311fd8706ff91320e1853fa9a9dfcb3f1c24784b0f1c4348378e4e |

## Rules applied

- **Rule 1 (walker readers that take a FOREIGN scalar cell).** A leaf is recognised by its pool: `pool\kind = PRIMITIVE` and `pool\type = LMX_TYPE_LEAF` (`lmx_walk_is_leaf`). Its description is the TypeRef `sizeof(@)` bytes before the value, read as `lmx_graph_leaf_read` reads it (`lmx_walk_leaf_description`). Its size is field 1 of the description (`lmx_walk_leaf_size`). Storage is the value address. A size that differs from the ABI size is refused.
- **Rule 2 (copy and value copy).** A copy of a kind 10 value is a new record of the same description (`lmx_arena_take_leaf` in the target arena). A present leaf copies its value by the row's ABI over `size` bytes. A value-less leaf copies to a value-less record of the same absence description.
- **Rule 3 (emitter).** A present leaf (kind 10) takes the same core readers as a scalar of kind 0 (changes R3a, R3b). Opus addition (sys\typeof): a value-less leaf is made again from its absence description (R10).
- **Rule 4.** No change to kinds 1, 3, 5, 8 or any int path. The new code runs only when a leaf is present or `kind = 10`.
- **Rule 5 (Fable).** New tests: the pool type `LMX_TYPE_LEAF` (rule 1 itself), the absence count (`c.lmx_graph_leaf_absent`, as the core), a bound on the row number (`lmx_types_row_of(...) >= lmx_primitive_profile_count`, as the core's `lmx_graph_leaf_store`), and identity of the row ABI record (`row_abi != expect`). No test on int, row name or kernel type code. See U8.

## Changed functions (base -> new)

Edit labels E2-E16 (used below) are the walker edits in this order: E2 foreign_take, E3 foreign_capture, E4 scalar_storage, E5 load, E6 place_write, E8 call_scalar_result, E9 scalar_witness_storage, E10 call_receive_formal_in, E11 argument_storage, E13 store_place, E14 arg_place_scalar, E15 cell_place, E16 graph_cell_place. E1 is the helper block.

`lmx_walk_values.lm2`:
- NEW helpers, rule 1 and 2: `lmx_walk_leaf_description` 437, `lmx_walk_leaf_size` 450, `lmx_walk_is_leaf` 462, `lmx_walk_leaf_take` 476, `lmx_walk_leaf_store` 515, `lmx_walk_leaf_witness_abi` 540, `lmx_walk_leaf_deliver` 550 (new numbering; inserted before the foreign capture comment).
- `lmx_walk_value_foreign_take` 437 -> 562 (rule 1: leaf captured as a new leaf record, ABI required).
- `lmx_walk_value_foreign_capture` 466 -> 593 (rule 1: leaf branch before the scalar contract).
- `lmx_walk_value_scalar_storage` 495 -> 624 (rule 1: leaf accepted, storage = value address, size = field 1 = ABI size).
- `lmx_walk_values_arg_place_scalar` 611 -> 744 (rule 1: a leaf is refused, U3).
- `lmx_call_scalar_result` 688 -> 823 (rule 1: result delivered into a leaf place through the leaf store).
- `lmx_walk_value_load` 1254 -> 1391 (rule 1: FOREIGN place that is a leaf is captured by its description).
- `lmx_walk_scalar_witness_storage` 2654 -> 2793 (rule 1: validation against a leaf witness's ABI).
- `lmx_walk_cell_place` 2690 -> 2831 (a leaf cell is a FOREIGN place for the walker, U4).
- `lmx_walk_graph_cell_place` 2769 -> 2912 (a leaf slot is a FOREIGN place with no companion context, U7).
- `lmx_walk_place_write` 2868 -> 3014 (rule 1: FOREIGN place that is a leaf is written by the leaf store).
- `lmx_walk_value_store_place` 3301 -> 3449 (rule 1: FOREIGN store into a leaf place is the leaf store).
- `lmx_call_receive_formal_in` 5979 -> 6129 (rule 1: validation against a leaf witness's ABI).
- `lmx_walk_argument_storage` 6315 -> 6467 (rule 1: validation against a leaf witness's ABI).

`l2_graph_tool.lm2` (function `lm_graph_emit_node`, start 73 in both):
- R10 (Opus addition): new branch for `kind = 10` before `if: kind = 1`, base 139 -> new 139..153; the `if: kind = 1` line moves 139 -> 154.
- R3a: base 150 -> new 166 (`kind = 0 || kind = 10` in the name-based typed reader).
- R3b: base 159 -> new 175 (`kind = 0 || kind = 10` in the spelled reader).
- Refusal line for unknown kinds: base 187 -> new 203 (unchanged text; see U1).

`lmx_graph_copy_owned.lm2`:
- NEW rule 2 helpers: `lmx_copy_leaf_description` 2286, `lmx_copy_leaf_value` 2300.
- `lmx_copy_value` 2287 -> 2319: new branch `if: kind = PRIMITIVE && c.lmx_l3_type(src_arena, v) = 10` before the FOREIGN scalar branch (base 2481 -> new 2513).

`lmx_value_owned.lm2`:
- NEW rule 2 helpers, inserted before `lmx_pointer_value_known` (base 570): `lmx_value_leaf_size` 571, `lmx_value_leaf_owned_copy` 585. No existing function changed.

## Unchanged places and why

`lmx_walk_values.lm2` (functions that test pools or FOREIGN, left as they are):
- Covered through a changed function (no edit): `lmx_walk_value_foreign_owned` (capture, E3), `lmx_walk_scalar_snapshot` and `lmx_walk_values_detach_scalar` (capture: a leaf is copied into a leaf record), `lmx_walk_value_materialize` (capture), `lmx_walk_place_read` (foreign_take), `lmx_walk_value_receive` (receive_scalar accepts a leaf by ABI identity), `lmx_walk_result_receive` (it snapshots, E3), `lmx_walk_values_arg_place` and `lmx_walk_scalar_default_place` (arg_place_scalar refuses a leaf, U3), `lmx_walk_place_mode_in` (its store goes through store_place, E13), `lmx_walk_values_arg_read_scalar` (scalar_storage accepts a leaf, E4; snapshot, E3), `lmx_call_result_value` (FOREIGN results go to `lmx_call_scalar_result`), `lmx_walk_value_storage` (returns the value address for a FOREIGN value already).
- Refusal kept (the leaf is not a FOREIGN cell): `lmx_walk_arg_place_witness` (a leaf witness gives INVALID; a formal place needs a leaf cell, U3), `lmx_walk_arg_write_witness` (validates, then the same refusal), `lmx_walk_native_result_context`, `lmx_walk_result_storage`, `lmx_walk_result_dest` (result cells are FOREIGN scalar cells; the leaf's pool type fails their check, U3), `lmx_walk_value_prepare_scalar_place` (prepared, uncommitted leaf writes are not in part 6; the pool test refuses them).
- Kind-agnostic reads, no leaf semantics in the spec, unchanged (U13): `lmx_walk_snapshot_args` (a FOREIGN scalar argument, a leaf included, is skipped by kind and ABI, as before), `lmx_walk_value_foreign` (builds a FOREIGN value that references the storage without a copy, so a leaf value points into the LEAF pool, as the Sonnet notes say), `lmx_walk_value_truth`, `lmx_walk_value_magnitude` (ABI and source integer test; a leaf of an integer row would pass it; no int test added), `lmx_walk_value_receive_graph`, `lmx_walk_value_unary`, `lmx_walk_value_bin`, `lmx_walk_eval_result_in`, `lmx_activation_inputs_find`, `lmx_activation_resolve_input`.
- Pointer kinds, rule 4: `lmx_walk_value_pointee`, `lmx_walk_value_receive_pointer`, `lmx_walk_value_receive_c_pointer`, `lmx_walk_is_pointer_cell`, `lmx_walk_pointer_cells_alike`, `lmx_walk_source_mark`, `lmx_walk_place_pointer_access` (CHILDREN/REF/pointer pools).
- Function-role pools (code objects, not cells): `lmx_walk_input_width`, `lmx_walk_activate_values_origins`, `lmx_call_unary_data`, `lmx_call_formal_reception`, `lmx_call_launch_rows`, `lmx_walk_call_in`, `lmx_activation_input_cell`.
- No pool check: `lmx_walk_place_address`, `lmx_walk_place_context` (for a FOREIGN place it returns the cell's companion context; a leaf has none, U7).

`lmx_graph_copy_owned.lm2`: `lmx_copy_value` FOREIGN scalar branch, `lmx_copy_scalar_context`, `lmx_copy_scalar_finish` (leaves never reach them); `lmx_copy_value_context`, `lmx_copy_reference_*`, `lmx_copy_context_target`, `lmx_copy_ensure_graph` (kind-agnostic context and structure copies). The `leaves` and `leaf_count` parameters are existing lexical code-leaf parameters of qualification, not kind 10.

`lmx_value_owned.lm2`: `lmx_value_address_context` (base 562) is unchanged: for a leaf domain it returns the pointer context (U6). Constructors and known-value readers are scalar cells and not touched.

`l2_graph_tool.lm2`, the 60 rows of SITES.tsv with `leaf = yes` (base line numbers):
- Changed: 150 (R3a), 159 (R3b). New: R10 at 139.
- Kind 0 only (the leaf kind is excluded by the test): 105 (type-record recreation), 1913 (declaration of a kind 0 record reference), 2060 (declared-kind list; a leaf is not in it, U11).
- Int paths, rule 4: 140, 569, 640, 716, 719, 746, 834, 1306, 1310 (kind 1 part), 1625, 1623, 1653 (kind 1 part), 1742, 1921, 1937, 1938, 1946, 1947, 1949, 2279, 5021, 432 (kind 1 part), 630 (kind 3 uninit int, rule 4).
- Word, kind 2 (not a scalar leaf): 141, 471, 614, 645, 657, 722, 1542, 1024 (word text of a literal call target).
- Structure, kind 4: 102, 164, 205.
- Pointer and reference kinds 5, 6, 8, 9 (rule 4 for 8): 174 (kind 3), 176, 178, 180, 182, 818, 1952, 1956, 1971, 2247.
- Generic reads whose branches below decide: 74, 501 (emitted record scaffold), 538, 710, 1305, 1464, 1901, 2049, 4889 (intern check, unrelated).
- Refusal kept: 187 (kind not 1, 2, 4 and no scalar): a present leaf without a scalar route is refused here, U1.

## Uncertain places (for Opus)

- **U1. Core readers for present leaves (status after lw12g).** Sonnet's 1f17ae39e makes `lmx_graph_scalar_typed_text` accept a present leaf (its kind-10 branch goes through `lmx_graph_leaf_literal`). `lmx_graph_scalar_text`, the reader of R3b, keeps only the old scalar cells, so R3b does not change leaves. `lmx_graph_number_in` and `lmx_graph_number` have no leaf branch in the committed core. The present-leaf image branch is Sonnet's (built stage `l2_graph_tool.lm2` lines 143-163); my R3a and R3b conditions are not the route for present leaves any more.
- **U2. Present-leaf payload: closed in the lw12g build by Sonnet's branch** (`lmx_graph_literal_read` and `lmx_graph_leaf_write`). Its native compile is wrong: `	ext` is applied to a value at stage line 160 (ROWS-B.md, fact 1).
- **U3. Walker-made cells for a leaf.** Formal, result and argument cells are FOREIGN scalar cells built by copying bytes; copying a leaf into one would lose kind 10. Hence `lmx_walk_values_arg_place_scalar` refuses a leaf (UNSUPPORTED, change E14), and the arg, result and witness-place readers refuse a leaf witness. Captures and snapshots copy into leaf records (kind kept). Decide whether formal and result cells of a leaf type must be leaf records.
- **U4. sys\typeof disagrees for a leaf place.** `lmx_walk_cell_place` now types a leaf place as FOREIGN (change E15). The core `lmx_graph_address_type` (Sonnet `lmx_graph.lm2` 4106) gives `lmx_range_type_of(address)`, which is LEAF for the same address. The walker has no typeof in `lmx_walk_values.lm2`; any typeof built on a place type elsewhere must be checked.
- **U5. Store refusals.** The walker's `lmx_walk_leaf_store` refuses an absent place or value with INVALID (the core returns 4), and returns THROWN + NAME_CONVERT for a source that is not the place's canonical description or for a value without a source (a literal). The conversion table of step L1.4 is not implemented.
- **U6. Address context of a leaf.** `lmx_value_address_context` (value_owned, base 562) sends a leaf domain to `lmx_pointer_cell_context`. Not changed; not verified what a leaf address should return.
- **U7. Context of a leaf place.** A leaf has no companion context: `lmx_walk_graph_cell_place` sets `context := 0`, and `lmx_walk_leaf_take` ignores the reader's context argument.
- **U8. Rule 5 wording.** Rule 1 requires the pool test on `LMX_TYPE_LEAF`; Fable's condition reads as no kernel type code test. Also new: the row-number bound (copied from the core) and the ABI identity test `row_abi != expect` (identity of a row's ABI record, not a row name). Please check these against Fable's condition.
- **U9. Generated names.** `c.lmx_primitive_profile_scalar`, `c.lmx_primitive_profile_count`, `c.lmx_types_row_of` (L2 in `lmx_types.lm2`) are called as the core calls them; the profile functions have no L2 definition (generated). `lmx_walk_value_clear` has no L2 definition in the three trees; the new code calls it plainly, as the base does.
- **U10. Duplicate definition.** `lmx_graph_leaf_store` is defined in `lmx_graph_run.lm2` (selfbuild and tree1b) and in Sonnet's `lmx_graph.lm2`. If both are linked, the build conflicts. Not edited: helper's file.
- **U11. Declared leaves in blocks.** Base 2060 (declaration-kind list of `lm_graph_emit_block`) does not list kind 10. A declared leaf may be refused there; not changed.
- **U12. Emitted names.** R10 emits `lmx_arena_take_leaf` with plain names, as the kind 0 branch emits `lmx_types_uninit_composed` and `lmx_array_new_int_with_reference`. The C-level test `c.lmx_graph_leaf_absent` runs in the emitter.
- **U13. Arithmetic and truth on leaf values.** Unary, binary, truth and magnitude keep their FOREIGN branches; the spec gives no leaf arithmetic.

## Checks made (by reading; no build)

- Every replacement anchor matched exactly once (the scripts assert it); no control bytes; LF line endings.
- New calls through assigned function-pointer fields use `(cast: (int) ...)`; new locals use the `const: (c.LmxScalarABI@: x 0)` form that the core uses.
- Dedents of two or more levels use `---` at each level; one-level `if:` blocks close as in the base.
- Core names used by the new code exist: `lmx_graph_count`, `lmx_graph_leaf_absent`, `lmx_graph_leaf_canonical`, `lmx_arena_take_leaf`, `lmx_l3_type`, `lmx_types_record_reference`, `lmx_types_row_of`, `lmx_call_note_walk_fail`, `lmx_walk_boundary_status`; status constants `c.LMX_GRAPH_COPY_OK/INVALID/NOMEM/UNSUPPORTED`.
- Not checked: any compile, translation or run.

## Status after the build lw12g (OPUS-HAIKU-L1-2-ROWS-20261130-02)

- Twelve rows classified in `dev/leaf_writer/haiku/l1_2_rows/ROWS-B.md`: A 3, B 3, C 6.
- U5 is the cause of answer 11 in `path_write_double_field`: a literal has no SOURCE, and `lmx_walk_leaf_store` (line 528 of the built walker) refuses it as a convert throw. The norm says a contextual literal takes the place's type. Fix after Opus decides.
- The store refusals of `sc_typed_place_unsigned`, `sc_typed_place_char` and `sc_typed_place_wide_copy` return the same code 11 from `lmx_walk_leaf_store` or from the core `lmx_graph_leaf_store`; the logs do not show which one answered.
- Native emit refusals (`construction_shape_presence`, `declared_model_interface`, `c6_call_argument`, `c6_sub_argument`, `formal_quoted`, `select_operator_u8`) have no reason in the logs; the refusing branch is one of the candidates listed in ROWS-B.md row 10.
- Native compile defect on present leaves: the stage emitter writes `	ext` on a value (stage `l2_graph_tool.lm2` line 160).
