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

## marks (modifiers.lm2 :56-90): into a table of one cell a row, NOT cut

I proposed to cut them for want of a caller; that was wrong. The sets of marked addresses are the author's decision (lmx-dev/redesign/astra/01-LMX-rules.ru.md :120) and modifiers.lm2 is Astra's draft of them, not joined yet (03-KERNEL-3-ARCHITECTURE.ru.md :127-131, :166); the kernel reads the word above a node in the meantime (fable_pc, 28 December). So each set becomes a table whose row is one address, by the common module with the width 1; the judge is tests/repair_graph.lm2 :27-33 as it stands. The five places of the contract stay. Joining the sets to the builder, the checkpoint and the collection is a line of the plan for later: it changes behaviour.

## Judges

Generations equal; the C and the stored text of a product byte for byte as before; every row with Threads, letters, checkpoints, collection, resize, sys.compile; under ASan; mac's measure of live blocks before and after.

## State

slice3/apply.py: tables, native_rows, thread, calls, arrays, modifiers, layout, on row_table.lm2 of fifth (main 5539150f5, apply_table.py first), over base231. It lies; NOTHING IS BUILT. Left, after fifth's slices 1 and 2: stub.lm2 (the sealed table of `native`), the calls of his three methods in collection and ownership for `native` and `reserves`, their headers in CheckpointFields; a join and a return to a checkpoint clear the graph of arena\context, so that its descriptor is asked again; native_index and KernelReserveFields out of layout.lm2 and types.lm2; the lines of tests/memory.lm2 :333-350 and tests/sljit_places.lm2 :137, :212-219 that name them.
