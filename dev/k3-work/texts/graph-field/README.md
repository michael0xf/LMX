# A step beyond a field of the graph declared with a bare `@` (mac-opus, 27 December 2026)

For kernel 229, over `../store-name`. The rule of `fable_pc`: WALK-NOTES-20261222.md, «Section 57, the assumption withdrawn», point 3; `opus`: no measure first (48 such steps in the whole project, none in the kernel).

`left :@ @SharedValue` was read by the slot of SharedValue whatever the field held: another method stored another Structure there and `copied\left\value` gave a wrong field with no word. Now the known beginning of the path, `copied\left`, is the address, and the rest goes by the path by name that is there already: read, store, comparison, a value for a stated TYPE.

- The walk of the TYPE of a path of words stops at the first bare field that has a step beyond it, and keeps that step by the node of the path (kind 6 of the act table): `state_node_size_to_int_from`. The question «is it a path by name» asks the memo.
- A path that ENDS at a bare field is an address: `c\left := @Other` through a copy was refused.
- A TYPE written at the field, `left :@SharedValue`, is the direct step, no cost.

By the matrix of mac-haiku (`dev/k3-work/mac-haiku/graph-field-227`, 37 rows on both roads, no silent answer): the bare field at the end of the known beginning is read as the `@` it is. It was cast to the TYPE of its written value, for which C has no name where the target has a method: refused through a copy.

NOT YET, refused by words: a call beyond such a field, `x\left\plus(1)` (4 in the interpreter). An index beyond it, `x\left\list[1]`, and a path that begins with `\` are still to be asked: they may go by the written value.

Rows: `ACCEPTANCE-ROWS.tsv`, eleven.

## The endless recursion of 227, mended (27 December, the evening)

`opus` found it in walk_check: `state_node_size_to_int_from\\known` asks the TYPE of the path where the memo has no entry, and the walk of the path asks `known` of the same node before the entry is made. Now the entry stands before the question. The answer inside is 0, «does not go by name from a field of it», and it is the right one: a bare field on the way needs a path of three words, and the walk of such a path opens its entry itself before it asks; a shorter path, or one that begins with `\\`, has no such field.

PROVED on the Mac over `../bare-local`, `../store-name`, `speed`'s carried and the parts of 228: generations equal, C 9317aeb68cf89300, pointers strict: clean; own rows 11 of 11, bare-local 20 of 20, store-name 13 of 13, walk_check right. The forms of Mix 28.05 thousand million instructions, 27.98 without the part; their run answers 0. The neighbours, 396 rows: 393 right; the three others the runner of this folder cannot ask (`graph_copy_bytes`, `start_by_path`, `bare_thread_path`).
