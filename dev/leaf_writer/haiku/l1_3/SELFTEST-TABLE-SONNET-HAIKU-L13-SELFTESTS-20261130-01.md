# Self-test rewrite for the int row (SONNET-HAIKU-L13-SELFTESTS-20261130-01)

Suites: `dev/leaf_writer/haiku/l1_3/tests/dyn/` (13 files). Base copies: commit 4b747a0db. Table: `SELFTEST-TABLE-SONNET-HAIKU-L13-SELFTESTS-20261130-01.tsv` (one row per check or group of checks).

**Not built and not run.** `check_dedent.py` gives 0 deep dedents for each of the 13 files, and `l2_check.sh` against `build2/opus-lw/stage-lw12j/src` gives `ok` for each. The translator does not check the C names, so these checks say nothing about the core API or the expectations.

## Rule lines used in the table

- **R1** An int that is a code atom or an expression value (an actual, a value put into an expression) stays an int cell (`lmx_graph_int`, kind 1). A declared int place is kind 10, so a kind check on a declared place becomes `!= 10` (or `= 10`).
- **R2** A hand-built place with value: `d := c.lmx_graph_row_description(g, c.lmx_graph_intern("int", 3U))`, `leaf := c.lmx_arena_take_leaf(arena, d)`, `c.lmx_graph_leaf_store_int(g, leaf, v)`. Helpers: `fd_int_leaf`, `gn_int_leaf`, `gx_int_leaf`, `gv_int_leaf`, `gm_int_leaf`.
- **R3** A hand-built place without value: `c.lmx_graph_leaf_write(g, d, 0, @ leaf)` (an absent leaf). Helpers: `fd_uninit_leaf`, `gm_uninit_leaf`.
- **R4** The leaf is named as the cell was named.
- **R5** A read of a place goes through `c.lmx_graph_int_value` (or `lmx_graph_read_int`). Helpers that answer a number: `gx_read`, `gv_read`, `gs_read`. A refused read answers -1000 (or 1 from the core), which never equals an expected value in these tests.
- **R6** A write goes through `c.lmx_graph_leaf_store_int(g, c.lmx_graph_binding_leaf(g, <slot>), v)`. A write into an absent record answers 4 and changes nothing (the rule), so the first and later writes into an uninit place are expected to answer 4.
- **R7** An uninit check becomes an absent-leaf check: kind 10 and `lmx_graph_leaf_read` with `lmx_graph_leaf_absent` (helper `gm_absent`).
- **R8** Every other expectation is unchanged. Where the call changed but the expectation text was not decided, the row is UNDECIDED.

Translator constraint (not a semantic choice): a store whose first actual is a call (`binding_leaf`) must not be followed by an actual that runs a call. Where it was, the binding leaf is taken into a local first (`calls_leaf`, `loops_leaf`, `entered_leaf`, `cell_leaf`, `counter_value`).

## Judgment calls the rule does not state

- **J1** An int put into a record slot without a name (`lmx_graph_put_in(..., lmx_graph_int(n))`) is not converted: the rule does not say whether a hand-built record slot is a declared place. Its checks are UNDECIDED.
- **J2** A hand-built int that is the target of an int reference (`first`, `second` in `gm_reference`) is treated as a place (R2). The core takes a leaf for an int reference (commit e6fe42ae1).
- **J3** A name bound in a space (`lmx_graph_space_put(..., nested)` in `graph_context_ownership`) is treated as a named place (R2).
- **J4** `graph_call_values` metadata tags (`gv_node`, `gv_tag`) are arena cells, not places: unchanged.
- **J5** FOREIGN C-int cells (`gs_cell`, delivery and result cells of `graph_scalar_working`) are not in the int row: unchanged.

## Undecided checks, listed apart

Each row keeps the old expectation text in the suite; the suite does not state a new expectation for these. The rule does not decide them.


| file | check | old expectation | new expectation | rule | status |
|---|---|---|---|---|---|
| graph_fn_data_typed | fd_merge_shared_slots:153 (replacement, unnamed) | hand-built int cell 9 (expression value, not named) | unchanged: an unnamed int put into a slot (undecided, see the note) | UNDECIDED: unnamed int put into a record slot | UNDECIDED (left unchanged) |
| graph_fn_data_typed | fd_index_storage:170 (array element cell = 23, int_store_known + value_int) | numeric element is an int cell; lmx_int_store_known(cell, 23); lmx_graph_value_int(cell) = 23 | UNDECIDED: the rule does not say whether an int array element is a declared place (leaf) or an expression cell; left unchanged | undecided | UNDECIDED (left unchanged) |
| graph_fn_data_typed | fd_index_storage:172 (address_type of giving_uninit = 5 and of immutable_service = 5) | uninit pointer address type 5 | UNDECIDED: giving_uninit is an absent leaf (R7 shape: leaf_read + leaf_absent), but the rule does not fix the address type of an absent leaf; immutable_service is a pointer typed LMX_TYPE_UNINIT_INT, not decided; left unchanged | R7 candidate, undecided | UNDECIDED (left unchanged) |
| graph_fn_data_typed | fd_index_storage:173 (index_write of giving_uninit and immutable_service = 4) | index write of an uninit pointer is refused with 4 | UNDECIDED: refusal code of an index write of an absent leaf is not decided by the rule; left unchanged | undecided | UNDECIDED (left unchanged) |
| graph_fn_data_typed | fd_index_storage:174 (explicit pointer to giving_uninit reads back) | fd_index_value(holder, explicit_reference, giving_uninit) passes | UNDECIDED: pointer to an absent leaf is not decided by the rule; left unchanged | undecided | UNDECIDED (left unchanged) |
| graph_call_frames | cf_frames_check:108 (a slot 0 = 7 put) | lmx_graph_put_in(a, 0, lmx_graph_int(7)) = 0 | unchanged | UNDECIDED: an unnamed int put into a record slot; the rule does not say whether it is a place (kind 10) or a value (kind 1); kept as a cell | UNDECIDED (left unchanged) |
| graph_call_frames | cf_frames_check:121 (a slot 0 = actuals[0] = 5 put) | lmx_graph_put_in(a, 0, actuals[0]) = 0 | unchanged | UNDECIDED: as above | UNDECIDED (left unchanged) |
| native_descriptor_storage | nd_copy:51 and :73 (payload 19 put into the code slot 0 and read back) | lmx_graph_int(19) unnamed; lmx_graph_value_int(slot 0) = 19 | unchanged | UNDECIDED: unnamed int in a hand-built slot; kept as a cell (value_int still reads it) | UNDECIDED (left unchanged) |
| native_descriptor_storage | nd_selected_merge:218 (unnamed hand-built ints 1234, 5678, 31, 41, 42 put into slots) | lmx_graph_put_in(..., lmx_graph_int(n)) = 0 | unchanged | UNDECIDED: as above | UNDECIDED (left unchanged) |
| native_descriptor_storage | nd_selected_merge:248-249 (marker = 1234 read from merged parent slot 1) | lmx_graph_value_int(slot 1) = 0 and number = 1234 | unchanged | UNDECIDED: the marker is a lexical field in the test's comment but unnamed in the graph | UNDECIDED (left unchanged) |
| native_descriptor_storage | nd_changed_leaf:282-295 (number = 3 put into the variant slot 1 as replacement data) | number = lmx_graph_int(3) put into the variant slot 1 | unchanged | UNDECIDED: replacement data of a typed leaf slot; kept as a cell | UNDECIDED (left unchanged) |
| native_descriptor_storage | nd_qualified_preflight:335 and nd_qualified_alias:388 (unnamed 19, 23 put into code and root) | lmx_graph_put_in(..., lmx_graph_int(19 or 23)) = 0 | unchanged | UNDECIDED: as above | UNDECIDED (left unchanged) |
| graph_call_values | gv_native:174 (kind of collected = 1) | lmx_graph_kind(collected) != 1 fails | unchanged | UNDECIDED: collected is the unnamed data slot 0 of Collect in the gv_values program; the rule does not say whether it is a leaf (kind 10) or a cell (kind 1) | UNDECIDED (left unchanged) |
| graph_call_values | gv_native:176, 178, 191 (collected reads before and after the call) | lmx_int_value_known(collected) | unchanged | UNDECIDED: as above | UNDECIDED (left unchanged) |
| graph_call_values | gv_pending_value:174 (identity: slot 2 of use_data is not used; the old used cell stays 0 after the path write) | lmx_graph_get(use_data, 2) != used; lmx_int_value_known(used) = 0 | unchanged | UNDECIDED: after a path write of a leaf the rule does not say whether the slot holds a new leaf or a new cell, or whether the old leaf is written in place | UNDECIDED (left unchanged) |
| graph_call_values | gv_values_check:142 (witness = lmx_graph_int(0) put into data slot i for i = 1, 3, 5) | lmx_graph_put_in(data, i, lmx_graph_int(0)) = 0 | unchanged | UNDECIDED: an unnamed int put into a record slot, as above | UNDECIDED (left unchanged) |
| graph_scalar_working | gs_pending_collect:217-219 and gs_pending_actuals:268-283 (reference chunk pools GRAPH_INT_REF, anchor chunk, pending reference) | pool type and chunk checks of int references to number | unchanged | UNDECIDED: the references now point to a declared leaf; the rule does not say whether the reference chunk shape is unchanged | UNDECIDED (left unchanged) |
| graph_mutation | gm_mutation:184 (literal: the code atom of the expression and the data alias of data slot 0) | lmx_graph_int(1) as a code atom and as the data alias | unchanged: kept as a cell (code atom) | R1 (code atom) with the data alias undecided | UNDECIDED (left unchanged, see literal rows) |
| graph_mutation | gm_mutation:213 (identity: pointer_void_read(uninit) = same_cell; kind(same_cell) = 1) | pointer read of the uninit cell is same_cell; kind(same_cell) = 1 | unchanged | UNDECIDED: the uninit place is a leaf now; the rule does not say what the pointer read of a leaf is, nor the kind of the place cell after a refused write | UNDECIDED (left unchanged) |
| graph_mutation | gm_mutation:215 (identity: pointer_void_read(uninit) = same_cell) | pointer read identity | unchanged | UNDECIDED: as in gm_mutation:213 | UNDECIDED (left unchanged) |
| graph_mutation | gm_mutation:221-222 (literal write through the data alias keeps native) | status = 0 for lmx_graph_assign_int(data, 0, 7) | lmx_graph_leaf_store_int(binding_leaf(data slot 0), 7): the slot holds the literal code atom (a cell) | R6 call; expectation UNDECIDED (the rule does not say what the store answers for a cell that is not a leaf) | UNDECIDED (call changed, expectation left) |
| graph_mutation | gm_method:311-312 (product literal 10 written to 20, status 0) | assign_int(product, 2, 20) = 0 | lmx_graph_leaf_store_int(binding_leaf(product slot 2), 20) (the slot holds the literal code atom, a cell) | R6 call; expectation UNDECIDED (as gm_mutation:221) | UNDECIDED (call changed, expectation left) |
| graph_mutation | gm_method:334, 337, 341 (walker literal write; answer 61 and 59) | assign_int(product, 2, 20); answer = 61, answer = 59 | leaf store on the literal cell; expectations unchanged | UNDECIDED: the answers depend on the literal write, which the rule does not decide | UNDECIDED (left unchanged) |

## Counts

- rows: 117
- changed by the rule (call, kind or expectation): 77
- unchanged: 17
- undecided, listed above: 23

`native_descriptor_storage` has no change: all its int sites are unnamed (J1) and are listed as undecided.
