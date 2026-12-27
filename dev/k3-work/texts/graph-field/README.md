# A step beyond a field of the graph declared with a bare `@` (mac-opus, 27 December 2026)

For kernel 227, over `../store-name`. The rule of `fable_pc`: WALK-NOTES-20261222.md, «Section 57, the assumption withdrawn», point 3; `opus`: no measure first (48 such steps in the whole project, none in the kernel).

`left :@ @SharedValue` was read by the slot of SharedValue whatever the field held: another method stored another Structure there and `copied\left\value` gave a wrong field with no word. Now the known beginning of the path, `copied\left`, is the address, and the rest goes by the path by name that is there already: read, store, comparison, a value for a stated TYPE.

- The walk of the TYPE of a path of words stops at the first bare field that has a step beyond it, and keeps that step by the node of the path (kind 6 of the act table): `state_node_size_to_int_from`. The question «is it a path by name» asks the memo.
- A path that ENDS at a bare field is an address: `c\left := @Other` through a copy was refused.
- A TYPE written at the field, `left :@SharedValue`, is the direct step, no cost.

By the matrix of mac-haiku (`dev/k3-work/mac-haiku/graph-field-227`, 37 rows on both roads, no silent answer): the bare field at the end of the known beginning is read as the `@` it is. It was cast to the TYPE of its written value, for which C has no name where the target has a method: refused through a copy.

NOT YET, refused by words: a call beyond such a field, `x\left\plus(1)` (4 in the interpreter). An index beyond it, `x\left\list[1]`, and a path that begins with `\` are still to be asked: they may go by the written value.

Rows: `ACCEPTANCE-ROWS.tsv`, eleven.

## NOT IN 227: endless recursion (found by `opus` in walk_check, 27 December 2026)

`state_node_size_to_int_from\known` asks the TYPE of the path where the memo has no entry, and the path asks `known` of the same node before the entry is made: the stack ends. The entry has to stand before the question; whether «0 for now» is right inside is to be proven, not assumed. Its rows are to include walk_check, check_forms and check_storage, which my neighbours did not.
