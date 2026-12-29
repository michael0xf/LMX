# The constant step of a written path: target, owner, place without a search (speed, 29 December; a draft for sonnet, then opus → fable_pc; Astra is the consumer)

**Today.** The steps of `\` are name atoms in the graph; the translator finds each name among the owner's cells and writes positions into C (`up(graph)…storage[746]…[778]`). Nothing in the path holds the owner of the first step or the index, so merge must keep every position of every ancestor (plan 66), and a reader can only find them again by walking the owner's width.

**What a reader needs per static step.** TARGET: the ready pointer (LMX_semantics 13.1 already says a step holds it). OWNER: the target of the step before; only for the FIRST step is it new: the Structure at whose level the name was found. PLACE: the index of the cell in its owner.

**Proposal.** The `\` Structure stays the one home of the path (no parallel table). Its cells are, in order: cell 0 the owner of the first step (a ready pointer), then one cell per step (the ready pointer), and after them one `size_t` per step, the index, as one packed record that is the last cell (all steps in one record, not a Structure per step). A step that needs a run-time value stays as written and has no index (the resolver says which).
**Bytes.** Today 8 a step. New: 8 (first owner) + 8 a step (index) + one record of the indices: `Out\k` = 2 steps: +24 B and one record header. If fable_pc prefers no packed record: index beside each pointer as two cells a step (same bytes, no extra record).

**When the owner changes.** `sys.resize` moves the table of cells whole: the index survives, the cell's address does not — a step is read through `owner->storage[index]` at run, never by a kept cell address. `sys.moveField` empties the former slot: the step is stale exactly as native code is, until an explicit compilation; the resolver is the same one (the builder and the translator share it, 25 December). merge turns the step's pointers (owner, target) by its map; the index of a partial owner is rewritten by the same map of places (Astra's «поправки ссылок с внутренними смещениями»).

**The cost in compiled code.** An outer place: two or three loads from the method's own record (path → owner → `storage[index]`), no climb of the parents, no positions of ancestors in C: one C for the original and all copies.
