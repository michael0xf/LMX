# Does a copy keep every cell at its index? (fifth's request, point 2; join200 graph_transfer.lm2)

Base: C:/Nyasha_Planet/worktrees/join200 (9cfe2b026), read only.

Short answer: a copy of an ordinary Structure keeps the cells at the same index and order (`into[index]` from `from[index]`, graph_transfer.lm2:528–537 in `filled:`). The exceptions below change what a cell holds, and none of them skips or reorders; a linked ancestor is the case that keeps only some cells.

## Places where a cell is changed, absent, linked, or not copied as itself

- graph_transfer.lm2:528–537 `filled:` — the normal path: `into[index] := child` for each index, `child = copy of from[index]`; a non-zero cell whose copy is 0 is an error (:531–533). Zero cells stay zero (`child = 0`).
- graph_transfer.lm2:530 — `context_value\copy(context, from[index], 0)`: every cell is copied through the one map by address (:290–…); a cell already copied is the same copy, so a shared cell stays shared.
- graph_transfer.lm2:432–436 — a cell whose description has no bytes (`Types\item\bytes(description) = 0`) becomes a fresh `absent` record of the carried type: the cell is replaced, not copied.
- graph_transfer.lm2:412–413 and :400–409 — a description that is not the source's own (owner outside the source arena and canonical) is kept as a description, not copied byte for byte; a message or thread description is kept as the source (`return: source`).
- graph_transfer.lm2:417–420 — a value that is itself a description made outside the prepared set (a `:T` cell of the graph) is found or made in the destination.
- graph_transfer.lm2:355–362 — a pointer into the storage of an Array: the Array is copied (or shared) and the pointer keeps its place inside it.
- graph_transfer.lm2:463–467 — an element array (taken cells) is copied byte for byte with `Memory\destination_source_count\copy`, then `copied\length := length(old)`.
- graph_transfer.lm2:470–474 — a Structure met as an ancestor only is copied as a LINK: its `linked` flag is set and the copy returns before its cells are filled; its cells are filled later by `linked:` (559–584).
- graph_transfer.lm2:559–584 `linked:` — the cells of a link: a cell the copy already holds (`known`) takes that value at its place (:572); every other non-zero cell becomes a fresh absent pointer (:577). So the cells that are not shared are absent, not dropped: the index stays.
- graph_transfer.lm2:250 `context_copied_body\carry` — a body is not copied when `external` is set or there is no body (`return: 1`): the body cell is then not carried.
- graph_transfer.lm2:133 — `fields\external` is set for an external preparation: copies then answer errors for values that need the Thread (:400–405).
- graph_transfer.lm2:386–388 — a reference that reaches a linked ancestor itself: the link flag is cleared and the Structure is copied whole (:386–392).
- graph_transfer.lm2:641–649 — the linked chains are checked after the copy (`context_structure\linked`).

## Cells not seen as dropped

- Comments, disabled structures and marks: no line in graph_transfer.lm2 mentions them (grep: no `comment`, `skip`, `disabled`, `mark` in the copier); they are ordinary cells and are copied at their index.

Caveat: this is the reading of the copier's branches, not a run. The names of the cells are carried by `context_cell\named` (graph_transfer.lm2:591–604), which binds the name at the same index.
