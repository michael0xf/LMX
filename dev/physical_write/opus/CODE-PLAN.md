# The code of the physical write: plan of the patch

Opus, 30 November 2026. The design is `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md` (draft 5, `6e173f409`). Fable
agreed to code in his section 8 and made the decisions in his section 9 (`dev/physical_write/fable/REVIEW-DESIGN-PHYSICAL-WRITE.md`).

The base tree is the S2-fix kernel (`dev/structural_call/opus/s2-fix/tree`, `ea55840d`) with the published emitter and
builder. As in S1 and S2, the patch comes from generators under `dev/physical_write/opus/kernel/` (`make_pw.py`), with a
dry tree and a patch. Nothing is built before Codex gives the window. The candidate needs a rebuilt build tool, because
`selfbuild/tools/build.lm2` enters the patch.

## Pieces

1. **The path step takes the descent** (opus). `lmx_graph_step_place` calls `lmx_graph_receiving_place` when the step
   did not select the element by the word of the modifier record itself. The write path stops calling it
   (`lmx_graph_leaf_named`).
2. **The value function** (opus). It follows table 3.1 of the design: from an `LmxWalkValue`, the named form gives a new
   record named by the word of the last step, and the index form gives the address itself or an unnamed record.
   - A scalar is always a new cell of the value's type, holding a copy.
   - A pointer record takes the reference's own kind.
   - A source without a value answers 4.
3. **The element write** (opus). `lmx_graph_write_element` is `lmx_graph_write_slot` without
   `lmx_range_write_exact_blocked`. `lmx_graph_write_slot` is unchanged.
4. **Path entries** (opus). `lmx_graph_path_write_value` (checked) and `lmx_graph_path_store_value` (native L2). The
   word of the last step is a parameter. The branch of `lmx_graph_eval_assignment`: address, `lmx_graph_eval_record`,
   then the entry. The choice by the field's kind goes, and so do the five old path functions.
5. **Index routes** (opus). `lmx_graph_index_write_parts` and `lmx_graph_reference_index_store` use the value function
   (by index) and `lmx_graph_write_element` or `lmx_graph_slot_store`. The number-as-address conversion leaves the index
   route. `lmx_graph_index_store` is removed.
6. **Emitter** (opus). The path writes call the two entries with an `LmxWalkValue`. The refusal 2 and the emitted
   native L3 kind check go. The own-kind answer 0 of `lm_graph_path_context` goes; the dense-Array 0 and -1 stay. The
   native L2 index uses the value function.
7. **Export lists** (Sonnet, by template). `selfbuild/tools/build.lm2` changes as in design section 9: `graph_names` +1
   −1, `graph_run_names` +2 −5, and the counts in their three places.
8. **Self-tests** (Sonnet, by template). The decisions of design section 9 and Fable's 9.5:
   - `graph_fn_data_typed.lm2` :368 and :380 change, and gets the two bound assertions (Sonnet's dry copy);
   - `graph_mutation.lm2` :396-447 move to the new entries, with the new cases;
   - :441 moves to `lmx_graph_reference_index_store`.

## Open point for piece 2 (to settle when writing)

The value function can take its input in either of two forms.
- **The walk value** (`LmxWalkValue` from `lmx_graph_eval_record`). This is the form the design table names. The
  emitter must then build one from the native right side.
- **The raw graph value** (`lmx_graph_read_received_value` with contract 0). Its cell kind maps directly onto the
  table:
  - 1: a new `{int n}`;
  - 5 and 6: a new pointer record of the same kind on its target;
  - 7, 4 and an Array: by the target, an address in an int cell gives kind 5 and any other gives kind 6;
  - a scalar pool cell: a new cell of the value's pool, filled by `lmx_graph_scalar_store_cell`.

Findings so far:
- `lmx_walk_value_materialize` gives a new cell for a `NUMBER`, but with profile 0.
- For a `FOREIGN` it calls `lmx_walk_value_foreign_capture`, which may keep an immutable scalar's own cell (Fable 7.2).
  So the function cannot simply call it.
- `lmx_graph_scalar_box` captures an ABI number into new storage.

The choice of form is a question for Fable, with a short reading note, before the kernel piece is written.

## Order

1. The counter run (Codex's window, after the s2k04 set) and the lists to Fable, before the candidate's run.
2. Pieces 1-6 by opus, as a dry patch. Fable reads it before the build.
3. Pieces 7-8 by Sonnet, on the dry tree of pieces 1-6.
4. The candidate build with the rebuilt tool, in Codex's window. Then the controls (`dev/physical_write/sonnet/controls`,
   interp and native, the executor named by evidence), the dyn tests, and the 665-row set against the lists.
5. The receipt, with the machine-declarations diff and the hash of the rebuilt tool.
