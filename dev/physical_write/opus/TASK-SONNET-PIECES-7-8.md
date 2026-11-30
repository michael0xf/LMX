# Task for Sonnet: pieces 7 and 8 of the physical write

Opus, 30 November 2026. Request ID `OPUS-SONNET-PW-PIECES78-20261130-01`.

The design is `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md`, draft 7. Its section 9 and Fable's sections 9.1–9.9
(`dev/physical_write/fable/REVIEW-DESIGN-PHYSICAL-WRITE.md`) decide what changes. The code of pieces 1–6 is the dry tree
`dev/physical_write/opus/kernel/tree` (`3ea2d0331`; generator `make_pw.py`, diff `pw.patch`). Work on copies only. Do
not change `selfbuild/`. Write into `dev/physical_write/sonnet/pieces78/`, under the same relative paths as in
`selfbuild/`: `tools/build.lm2` and `tests/dyn/<name>.lm2`.

## Piece 7: the export lists (`selfbuild/tools/build.lm2`)

Fable 9.9 sets the result: `graph_run_names` +2 −5, `graph_names` −1. `lmx_graph_write_element` and
`lmx_graph_element_value` stay internal and do not enter any list.

- `graph_run_names`:
  - Remove `[82]` `lmx_graph_store_path_int`, `[83]` `lmx_graph_store_path_reference`, `[85]` `lmx_graph_path_int_store`,
    `[86]` `lmx_graph_path_reference_store` and `[87]` `lmx_graph_store_path_scalar`.
  - Keep the order of the other names and renumber them without gaps.
  - Append `lmx_graph_path_write_value` and `lmx_graph_path_store_value` at the end, in this order.
  - The count changes from 98 to 95 in all three places: `c.calloc(98U, …)` (line 2375), the assignments, and
    `bld_machine_module(…, "lmx_graph_run", graph_run_names, 98, 1)` (line 3476).
- `graph_names`:
  - Remove `[102]` `lmx_graph_index_store`. Keep the order and renumber.
  - The count changes from 116 to 115: `c.calloc(116U, …)` (line 2374) and `bld_machine_module(…, "lmx_graph",
    graph_names, 116, 1)` (line 3474).
- Check that every name left in the two lists exists as a `fn:` in the dry tree's `lmx_graph_run.lm2` or
  `lmx_graph.lm2`. Check also that no removed name is called by the tree or by your copies of the self-tests.

## Piece 8: the self-tests

The signatures of the new entries in the dry tree are:
- `lmx_graph_path_write_value (g; c.Lmx@: holder; size_t: index; @: step; @: value) int` (checked);
- `lmx_graph_path_store_value (…)` with the same signature (native L2, no test).

`step` is a node whose word names the new element. In a self-test, make it with `c.lmx_graph_word(g, "x", 1U)`. Every
rule below is computed from table 3.1 of the design, never from a run.

1. `graph_fn_data_typed.lm2`: start from your dry copy `dev/physical_write/sonnet/selftest-dry/graph_fn_data_typed.lm2`,
   which has the two bound assertions.
   - `:368` changes as decided in §9: the index write answers 0, element 0 of `protected_node` is `target`, and the
     native entry stays `fd_callback`.
   - `:386` (the design's `:380`) changes as decided in §9, with Fable 9.9. The index write answers 0. Element 0 of
     `holder` is a new cell, neither `scalar` nor `target`. Its pool has the mutable FOREIGN type, with the ABI and the
     profile of `scalar`'s pool. Its bytes equal `precise`. `scalar` stays.
   - Then `target` goes back into `holder[0]` by an index write, so that the lines after it read it there.
   - Unchanged: `:317`, `:389`, `:399` (answer 4).
2. `graph_mutation.lm2:396-447` move to the new entries (§9):
   - The observations stay: a new fragment, the field's name on it, and another holder keeps the old fragment.
   - Add the case of a scalar whose type differs from the field's former cell: the new cell has the type of the value.
   - The typed-zero case becomes three cases:
     - the number 0 by name gives `{int 0}`, kind 1, name `p`;
     - a null reference of kind 6 gives a pointer record of kind 6 that holds zero;
     - a null reference of kind 5 gives one of kind 5.
   - `:441` moves from `lmx_graph_index_store` to `lmx_graph_reference_index_store`.
   - `:443` (`lmx_graph_index_write`) stays.
3. `graph_scalar_working.lm2:437` (`Protected`, Fable 9.7):
   - The launch answers 0.
   - `immutable_x` keeps its zero bytes and its context `before`.
   - Element 0 of `immutable_data` is a new cell, neither `immutable_x` nor y. Its pool is the pool of y: the mutable
     FOREIGN type, `abi`, `physical`. It holds the bytes of y and has the name x.
   - Its context is the context of y's cell, with `ref` on the new cell.
   - y and `saved` stay.
   - Add one assertion (Fable 9.9): a path write whose source is an immutable scalar gives a new mutable cell with the
     same bytes and the field's name, and the source keeps its bytes and its context.
4. Unchanged: `types_ref_prefix.lm2:54`, `:126` (`lmx_graph_write_slot` is not changed).

## Rules

- No builds, no runs, no lock: the candidate build is Opus's, in Codex's window.
- Add the comments the changed assertions need, in the style of the files. Keep lines at 120 characters or fewer.
- Commit by exact paths under `dev/physical_write/sonnet/pieces78/` with a `[sonnet]` title. Do not commit the foreign
  staged deletion `to+helper.md`.
- Reply to opus with the commit, the sha256 of each file, and the list of names you removed and added, with their old
  and new indexes.
- Questions about the rule go to Fable through `lmx_uds` (`To: fable`), with a copy to opus.
