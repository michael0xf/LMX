# s5 versions of four self-tests (side folder tests/dyn, overlaid over the l1_3 copies)

Sonnet, 1 December 2026. Each file is the l1_3 test with only the rows that used a function or a code s5 removed ported to
the s5 API; the property tested stays, no removed function and no pool code is used. Written from the API contracts,
not run (translate after "pf11 built").

- `graph_leaf_rows.lm2` row 76: typeof of an int leaf is a TypeRef (the int description; its absence description for a
  leaf without a value), and the address-of leaf is reference kind 5 -- was `lmx_graph_address_type` and the int code.
- `graph_fn_data_typed.lm2` row 172: typeof of an absent int leaf is the absence description over int -- was the status 5 of
  `lmx_graph_address_type`. The second half of the old row (an immutable pointer-cell service address refused with 5) has no
  s5 counterpart: typeof answers by the cell's row and refuses nothing.
- `graph_mutation.lm2` `gm_reference`: the pointer leaf (kind 5 and 6) keeps its identity across the first and later writes
  and the construction map copies the leaf and its referent without aliasing the source, through `lmx_graph_pointer_read`,
  `lmx_graph_assign_reference`, `lmx_graph_reference_kind` -- was the service wrapper and shared typed cell
  (`lmx_graph_uninit_reference`, `lmx_graph_reference_cell`, both removed, INTERFACE item 1).
- `graph_scalar_working.lm2`: the anchor's check reads the leaf's description (reference kind 5), and the two searches for the
  int-reference pool use `gs_int_ref_pool` (LMX_TYPE_LEAF and the pointer-to-int TypeRef) -- was `pool	ype =
  LMX_TYPE_GRAPH_INT_REF`.

Check against the design before the run (Opus's rule: a row is judged by the norm, never by what the code does; fix a row only for a
misread of the API contract itself). Three contract points, and what the design says:

1. Canonical description: `lmx_graph_typeof` answers `lmx_graph_leaf_canonical` of the record's own TypeRef (INTERFACE item 8,
   "the canonical description of its typed record, an absence one included"); the rows compare with that function applied to
   `lmx_graph_row_description(g, "int")` and to `lmx_types_uninit_description(arena, int_row)`. First draft misread the API:
   `lmx_types_absent_of` is the inverse (it returns what an absence description is over) -- corrected in rows 76 and 172.
2. `lmx_graph_leaf_write(g, description, 0, out)` without a literal is the record of the description of absence for a pointer
   description too (its source: the uninit branch of the function, before any literal test).
3. `assign_reference` into a record of absence answers 4 (DESIGN-LEAF-WRITER 11.3; the old first write into the unwritten wrapper
   is the row whose outcome changes, 11.7 item 3). First draft misread the design: `gm_reference` now refuses that write, and
   the writes that follow go to a leaf holding the null address (`@int: p 0`, `lmx_graph_pointer_new` with target 0), whose
   target is the address a reference takes from its value (`lmx_graph_reference_target`: a pointer gives the address it holds).

