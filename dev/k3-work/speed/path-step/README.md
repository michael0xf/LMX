# The constant step of a written path: target, owner, place without a search (speed, 29 December; a draft for sonnet, then opus → fable_pc; Astra is the consumer)

**WITHDRAWN as a form (29 December).** The author: «merge и создание актора никак не меняют чистый граф!!! Это операции кадра»: no resolution is written into the steps of the graph's paths. The new form is fable_pc's: `dev/k3-actors/fable/OUTER-PLACE-IN-THE-FRAME-20261229.md`. The counts below stand for any form.

**Today.** The steps of `\` are name atoms in the graph; the translator finds each name among the owner's cells and writes positions into C (`up(graph)…storage[746]…[778]`). Nothing in the path holds the owner of the first step or the index, so merge must keep every position of every ancestor (plan 66), and a reader can only find them again by walking the owner's width.

**What a reader needs per static step.** TARGET: the ready pointer (LMX_semantics 13.1 already says a step holds it). OWNER: the target of the step before; only for the FIRST step is it new: the Structure at whose level the name was found. PLACE: the index of the cell in its owner.

**Proposal (after fable_pc's three changes).** The `\` Structure stays the one home of the path (13.1: a cell of the path's own Structure is no parallel table). Its cells, in order: the steps, positions 0..s−1, each the ready pointer, in source order (13.1); then the owner of the first step, an ordinary pointer cell (the collector and merge's map treat it as any stored pointer); last, one packed record (TYPE `path places`): per static step a 32-bit word, the index with two bits `independent`, `immutable` inside it (bound 2^30 members, beyond it a refusal by words). A step that needs a run-time value stays as written and has no index.
**Bytes a path.** `Out\k`: 8 (first owner cell) + 8 (the record's cell) + 8 (its TYPE) + 8 (two indices) = 32 B beside the steps.
**Which reader uses what.** Compiled code reaches its own path record from the method graph handed in, by positions INSIDE the method body (merge carries them; so those positions stay in C, and only those: a few loads), then reads the LAST step's ready pointer there (one C for the original and every copy; merge's map has turned it): it does not walk owner → `storage[index]` at run; a slot replaced in an owner at run is seen after an explicit compilation, as the book says of every executable edit. The first owner and the indices are for the copier (a partly used owner, places in source order) and for the interpreter.
**Who makes the resolved form.** The builder under the four conditions of 25 December, with the one resolver it shares with the translator; a target later in the text is completed at the end of the build or refused by words; a step that needs a run-time value stays as written.
**Prefix 0.** A path whose first name is not static (found through `import` or `include`): merge takes the place of the search used whole, which can be a whole root: counted below (finder), a question of its own if many.
The modifier bits are a copy of what the graph says above the target; they are stale after a graph edit exactly as the step is.

**When the owner changes.** `sys.resize` moves the table of cells whole: the index survives, the cell's address does not (compiled code holds the target pointer, not a cell address). `sys.moveField` empties the former slot: the step is stale exactly as native code is, until an explicit compilation; the resolver is the same one (the builder and the translator share it, 25 December). merge turns the step's pointers (owner, target) by its map; the index of a partial owner is rewritten by the same map of places (Astra's «поправки ссылок с внутренними смещениями»).

**The cost in compiled code.** An outer place: the positions inside the body to the path record, then the last step's pointer: a few loads; no climb of the parents, no positions of ancestors in C.

## Astra's five conditions (her reading as the consumer, 29 December; TO-OPUS b77fef93d)

1. **A single outer name `k`, and the climb from a nested method.** The same form: a name that resolves outside the method's frame is recorded as a `\` path of one step; its cell 0 is the Structure at whose level `k` was found, however many parents up. No climb at run.
2. **Where the static prefix ends.** At the first step that needs a run-time value (a computation in the step, a computed index, a dereference). The packed record holds indices only for the static steps, so its length IS the length of the prefix; for a consumer the last static target is taken whole, and the rest stay as written.
3. **Through a pointer.** The owner of the next step is what the reference holds, known only at run: a dynamic step (it ends the prefix, rule 2).
4. **A resolved path against the written record or plain data; the owner reference against handing out an address.** The packed record has a TYPE of its own (`path places`); its presence as the last cell of a `\` Structure means resolved. Then cell 0 and the step pointers are the path's own references, not addresses handed out: the common walk follows them by the places recorded and does not take the owner whole.
5. **The modifiers in force.** Beside each index, in the same word: two bits, `independent` and `immutable` (index in the upper bits), so no further bytes; her walk over the width for the empty neighbours goes.

Judged by fable_pc: within 13.1. For Emit nothing changes (sonnet): references are carried as ordinary, the record of 32-bit words as bytes.

## Readers of `\` to change (a list before code: finder)

Today every cell of a `\` is a step. With the owner cell and the places record, each reader must tell them from steps: Printer, Walk, Interpreter, the translator, SLJIT, the copier. The list is taken whole, not found one by one (sonnet).

## Numbers (before any code)

From finder (`PATH-COUNT-232.md`, 19d133154): 70 437 paths (30 558 of one step, 39 596 of two, 283 of three), 42 887 distinct (method, path) pairs. Computed steps the scan cannot see (1 085 lines with `[index]`, 9 with `\(…)`); prefix 0 and imports not counted.
Bytes added (32 B a path of 1-2 steps, 40 of three): **per occurrence 2.26 MB**, **once a method about 1.37 MB**. Of the kernel's live graph: 3.3 % of 69 MB (names in the table, fillers gone), 6 % of a clean 37 MB: above fable_pc's 2-3 %.


## What T1 needs of the form (fifth, 29 December; agreed, to fable_pc with the slice)

1. An outer place is resolved to the owner RECORD itself (it may lie in the kernel's arena, behind) and the index inside that owner, never a cell index in the reading unit's root: the first-owner cell and the step pointers give exactly that; the program root then holds no references into the kernel.
2. A path that lies in the graph behind (the kernel's methods) is resolved at the kernel's build and never rewritten by translating or running a program: the kernel is read-only to a program; a program that needs its own resolution keeps it in its own graph.
3. Names of a level behind are found by the chain (unit_root / behind), without copying its cells into the program root.

## Counts by reading (finder, PATH-COUNT-232.md, 667d7a2f2; names matched by spelling, not checked by the build)

| first name not declared in the file | kernel | libraries | Commander |
| --- | --- | --- | --- |
| a root-level Structure of the tree (static) | 23 833 | 252 | 6 700 |
| through `import:` / `include:` | 231 | 473 | 339 |
| neither | 0 | 0 | 3 |

Kernel, all 63 620 paths: static to the end 28 494, ending in a call 33 913, stopping at an index 1 213. Pointer stops are not tellable from the text.
