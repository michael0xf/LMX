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
