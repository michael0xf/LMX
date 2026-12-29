# merge-carry: merge takes with the copy what its code names above it (LMX_semantics 14.3.3; plan 66)

In 230, 231 and the tree of 232 `merge` in one Thread copied the ancestors of a Structure as shells whose cells it had not reached stood empty. A method of the copy that names an outer Structure read an empty
record: the compiled program fell (139), the interpreter answered «a path whose Structure is not found is not interpreted yet» (merge_outer.lm2). The book: «Merge копирует весь используемый граф, включая
необходимые ссылки и лексические цепочки до нулевого parent». The author, 29 December 2026: the book is right; `independent` at the Model stops the climb.

`python3 apply.py KERNEL` over dev/k3-work/opus/base232: graph_transfer.lm2 alone. The making of a Thread had it (`free_carry`); merge calls the same, for each source, after its cells are copied. A chain that meets
an `independent` block ends there (9.3.3). The copies share one map: two methods that name one outer Structure share its one copy; two merges are two copies.

## Before one touches graph_transfer.lm2 (for the copier of 233)

Read and run on the tree of 232, 29 December; what I only read is said so.

1. **One map, two entrances.** `context_value\copy(context value link)`: the whole copy of a value, or with link = 1 an ancestor met as a parent alone: its header and room for its cells, the row of the map marked
   `linked`. If a reference reaches it later, the mark falls and `context_structure\filled` copies it whole. `merge` of a Structure enters by `context_merge\merged`: the result is made there, not by `filled`, so
   what `filled` does for a tree (free_carry, a body, NativeRows) has to be done there too. That was the fault of 14.3.3.
2. **The shell.** `env\pointers`, at the very end, fills every ancestor that stayed `linked` (`context_structure\linked`): each cell asks the map; a cell with no copy gets an absent record of its own. Root of 750
   names: about 12 KB and 750 questions for one merge, whether the code names anything above or not.
3. **Compiled code reads an ancestor by position** (`up(up(g))->storage[i]`), one body for the original and the copy. A cell may be empty, its position may not move. The interpreter goes by name.
4. **free_scan** walks the graph of the code: names declared on the way down are its own; of a path only the first step is a name; of a declaration only the value. Limits: 4096 names of each kind, depth 64; past the
   names it fails, past the depth it is silent (read, not tried). A name found is copied whole. The search stops at an `independent` block. It cannot see what a body bound at run time reads: with such a body
   (`Tables\arena_key_body`) `filled` copies the whole chain above.
5. **The two rules of keeping** (14.3.3): a branch under both `independent` and `immutable` stays the original (`keeps`, `arena_node_to_int_retained\qualified`; refused with why 5 where it refers to what is not
   immutable); `sound` asks that. `rootless` is new: a value made of a Structure written under `independent`, other qualifiers between them or not, has no parent.
6. **Who else calls it.** The making of a Thread (thread.lm2, `copy_free`: lexical, and the operators of its maker); a child arena (child.lm2, with eternal_roots); letters and their paths and inputs
   (exchange.lm2, five places); parser_service.lm2; reparent.lm2 with a context of its own (`external`, `materialize`: a source whose Thread may run, so nothing may be written into its tables: `Names\arena_slot\held`,
   never `lookup`); `merge` of an Array (arrays.lm2, not through `merged`); the interpreter through arrays.lm2. `lexical` and `keeps` are set for merge, `lexical` alone for a Thread, neither for letters.
7. **What is returned uncopied**: a value of canonical or of the eternal set, a Message, a Thread, an address no reachable arena holds (a number to the copier). The ownership question goes by the word before the
   address: ../../mac/copy-fail.
8. **Each merge opens an arena and a checkpoint of its own** and takes them away; the pairs of the map live there. For a flat Model at -O0 the time has no peak: making the pairs, the arena, the scan, munmap.
9. **What broke when I tried**: instances whose parent was made the Array: the chain of a method then led into the Array and read its elements; a snapshot of values made by merge: pointers inside it led into the
   snapshot. A question of the bytes of a TYPE before the question whether it is a Structure: bytes of a Structure are those of its header, never 0.
10. **Judges**: merge_* (kept branches: merge_held_*, merge_retain_*, merge_copy_independent), the rows here and in ../instance-own, lmx-dev/review/astra/29-Dec-2026, the rows of Threads and letters.

State (29 December, 04:10, macOS: the four parts together (merge-carry, instance-own, structure-assign, merge-used, over base232 232bac907): three generations equal, C abd91835a43b882f, 48, pointers clean). Green on both roads; merge_outer_levels and merge_outer_array are right on the interpreter (41, 92) and refused by words by the translator, as before. Astra's independent_merge: 0.
