# ARRAY-ELEMENT-ROW, Sonnet part: side copies (not in s5 until promoted)

Sonnet, 1 December 2026. Base: the s5 files at HEAD bb2ed5580 (haiku's struct fields in the build script included). Promote
by a three-way merge of each file against that base into `dev/pointer_forms/sonnet/s5`, after the translate check and
Opus's word; `lmx_array_owned.lm2` is a new s5 file (its base is `selfbuild/src/l2src/lmx_array_owned.lm2`).

- `src/l2src/lmx_types.lm2`: `lmx_types_head_cell`, `lmx_types_head_number` (checked), `lmx_types_size`, `_align`,
  `_payload_kind`, `_array_element`.
- `src/l2src/lmx_arena.lm2`: `lmx_arena_take_dense`; `take_leaf` reads size and alignment by `head_cell`.
- `src/l2src/lmx_gc_graph.lm2`: dense pools (scalar for payload kind 1, key description marked); `head_cell` for the leaf.
- `src/l2src/lmx_graph.lm2`: the restorer and `leaf_kind` read by `head_cell`.
- `src/l2src/lmx_array_owned.lm2`: `lmx_array_new_described`.
- `tools/build.lm2`: the pool role and field, the layout codes, the answer codes, prototypes and the name tables.
- `INTERFACE.md`: item 13.

No translator has run on these yet (the quiet-window check is pending).
