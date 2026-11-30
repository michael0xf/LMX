# The code of the physical write: plan of the patch

Opus, 30 November 2026. The design is `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md` (draft 5, `6e173f409`). Fable
agreed to code in his section 8 and made the decisions in his section 9
(`dev/physical_write/fable/REVIEW-DESIGN-PHYSICAL-WRITE.md`).

The base tree is the S2-fix kernel (`dev/structural_call/opus/s2-fix/tree`, `ea55840d`) with the published emitter and
builder. As in S1 and S2, the patch comes from generators under `dev/physical_write/opus/kernel/` (`make_pw.py`), with a
dry tree and a patch. Nothing is built before Codex gives the window. The candidate needs a rebuilt build tool, because
`selfbuild/tools/build.lm2` enters the patch.

## Pieces

1. **The path step takes the descent** (opus). `lmx_graph_step_place` calls `lmx_graph_receiving_place` when the step
   did not select the element by the word of the modifier record itself. The write path stops calling it
   (`lmx_graph_leaf_named`).
2. **The value function** (opus). Its input is the graph value `@: value` (Fable, 9.6). The mapping follows table
   3.1 of design draft 6, in order a-g: a place without a value answers 4; an int becomes a new int cell; a profile
   scalar becomes a new cell of its pool; a pointer becomes a pointer record of its kind; another address takes kind 5
   or 6 by its target; an ordinary numeric cell is boxed when it carries an ABI; anything else answers 4. The named
   form names the record by the word of the last step. The index form stores the address, or an unnamed record. A
   primitive's input cell is never put into the element.
3. **The element write** (opus). `lmx_graph_write_element` is `lmx_graph_write_slot` without
   `lmx_range_write_exact_blocked`. `lmx_graph_write_slot` is unchanged.
4. **Path entries** (opus). `lmx_graph_path_write_value` (checked) and `lmx_graph_path_store_value` (native L2) take
   the holder, the index, the word of the last step and `@: value`. The branch of `lmx_graph_eval_assignment`:
   address, `lmx_graph_read_received_value` with contract 0, then the entry. The choice by the field's kind goes, and so
   do the five old path functions.
5. **Index routes** (opus). `lmx_graph_index_write_parts` and `lmx_graph_reference_index_store` use the value function
   (by index) and `lmx_graph_write_element` or `lmx_graph_slot_store`. The number-as-address conversion leaves the index
   route. `lmx_graph_index_store` is removed.
6. **Emitter** (opus). The path writes call the two entries with the operand of `lm_graph_emit_received_operand`
   at contract 0, as emitted code passes it today (`l2_vN`). The refusal 2 and the emitted
   native L3 kind check go. The own-kind answer 0 of `lm_graph_path_context` goes; the dense-Array 0 and -1 stay. The
   native L2 index uses the value function.
7. **Export lists** (Sonnet, by template). `selfbuild/tools/build.lm2` changes as in design section 9: `graph_names` +1
   −1, `graph_run_names` +2 −5, and the counts in their three places.
8. **Self-tests** (Sonnet, by template). The decisions of design section 9 and Fable's 9.5:
   - `graph_fn_data_typed.lm2` :368 and :380 change, and gets the two bound assertions (Sonnet's dry copy);
   - `graph_mutation.lm2` :396-447 move to the new entries, with the new cases;
   - :441 moves to `lmx_graph_reference_index_store`.

## Decided: the input form of piece 2

Fable chose the graph value (9.6, `OPUS-FABLE-PW-VALUE-FORM-20261130-01`), with four conditions:
1. the total mapping a-g;
2. a new cell for every primitive;
3. contract 0 for the path forms and contract 2 for the index form;
4. the texts follow the code.

The design is draft 6.

To check while writing piece 2 (Fable, after 0ba7936ce):
- Does `scalar_copy`'s bare `d` take rule c or rule f? By Fable's reading it is rule c: a declared `size_t: d 3` is
  snapshotted into a profile-scalar row cell (`lmx_graph_work_snapshot`, `lmx_graph_run.lm2:300-315`), and int
  arithmetic over `d` answers 4, as for a scalar-pool row (`:1650`). Either rule gives a copy and exit 43. Correct the
  closing paragraph of the design if it is c.
- Where does rule f take the ABI? A row that received a `NUMBER` of another type keeps its ABI in the row's value
  record (`lmx_graph_work_scalar_contract`, `:103-109`), and the value function receives only the cell. Name the
  source: the cell's context, or the numeric type of the pool. If neither gives it, rule f answers 4 for every such
  cell, and the design says so plainly.

## Order

1. The counter run (Codex's window, after the s2k04 set) and the lists to Fable, before the candidate's run.
2. Pieces 1-6 by opus, as a dry patch. Fable reads it before the build.
3. Pieces 7-8 by Sonnet, on the dry tree of pieces 1-6.
4. The candidate build with the rebuilt tool, in Codex's window. Then the controls
(`dev/physical_write/sonnet/controls`,
   interp and native, the executor named by evidence), the dyn tests, and the 665-row set against the lists.
5. The receipt, with the machine-declarations diff and the hash of the rebuilt tool.
