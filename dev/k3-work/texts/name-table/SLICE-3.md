# Slice 3: the native descriptors, the reserves, the marks of the modifiers (mac-opus, 28 December 2026)

Order: opus, after the author's word that the graph is to stand as the specification says. Form: dev/k3-actors/fable/NAME-TABLE-FORM-20261228.md. Contract: 0c2b89256. Base: dev/k3-work/opus/base231 (tables, modifiers, native_rows, arrays, collection, checkpoint, stub, thread are there as in 230). Counts: dev/k3-work/coder/TABLES-A-STRUCTURE-A-ROW-20261228.md. Read, nothing run.

## native: address of the method -> its descriptor (3342 live, 144 bytes each)

- The row (88 bytes, tables.lm2 `install`) and its chain go; the pair stands in the dense table of fifth's module. The root's field `native` holds the table, `native_index` goes.
- The descriptor stays: "an ordinary Structure" by section 7 of the contract (NativeEntryFields and the record of its pointer). To be confirmed by fable_pc.
- `Tables\arena_key\native_row` gives a ROW today, and it is kept across calls: thread.lm2 `body_row` (context\row), calls.lm2 `arena_graph_row_result`. A place in a dense table moves when the table grows, so what is kept must be the DESCRIPTOR, never the place. `Tables\row_body\read(row ..)` takes the descriptor.
- thread.lm2 tells "the table has changed" by the head of the chain (`context\table = (roots\native)@`). With a table the head does not change: the count of its pairs is kept and compared instead. A method bound while the count stands (a replaced descriptor) must not be missed: a replacement has to clear the context too.
- The kernel's sealed part (stub.lm2 `natives_sealed`): the link to the sealed table, as for names.
- native_rows.lm2 `coded` looks a method up by its descriptor: a walk over the places of both tables, the program's and the sealed one.
- collection.lm2 `associations(roots\native)`: keep the descriptor of each reached key, then sweep. ownership.lm2: the walk of the rows becomes a walk of the pairs.

## reserves: Array -> its capacity (none live)

arrays.lm2 `arena_item\find`, `arena_item_capacity_count\put`; the second word is a number, not an address: it is never marked. `find` gives the address of the capacity (`@size_t`), and arrays.lm2 :319 writes through it: to be read before the table can grow between the two.

## marks (modifiers.lm2 :56-90)

No caller in the kernel, the programs or the tools; tests/repair_graph.lm2 alone (its codes 5-8). Proposed: cut, with these lines of the test.

## Judges

Generations equal; the C and the stored text of a product byte for byte as before; every row with Threads, letters, checkpoints, collection, resize, sys.compile; under ASan; mac's measure of live blocks before and after.
