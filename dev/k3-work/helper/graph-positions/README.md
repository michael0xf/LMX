# graph-positions (helper, 29 December 2026; fifth's probe «один ли порядок построения», through fable_pc)

Status: the gdb script is not yet written in full. Nothing is run: no run before fifth's line «инструмент 233D готов».

## Facts (finder, from the repository seed, read with grep and sed, not run)
- The seed (seed/linux/lmx.c) and the release tool's C (/tmp/k3-coder-fast-jm232/generations/b/3/lmx.c) differ: sha256 of the seed is 27bda1d1…484dc4b, of b/3 is 411c7371…eab8add. The line numbers of the seed do not match b/3; line numbers are taken from b/3 only. b/3 has 194 324 lines.
- The names exist in b/3: l_Records_value_type_of_c049245e97768a6c (732 occurrences), struct KernelTypeFields (once).
- KernelArena (seed lmx.c:600): first, last, eternal_first, eternal_last (the chunks), chunk_size, root, context, scratch, mark, …, kernel_end, program_graph. The next chunk is KernelChunk.next.
- KernelChunk (seed lmx.c:582): next, capacity, used, bytes (the address of the data).
- KernelLmx (after KernelArena in seed): parent, length, storage. Fields are reached through storage by TYPE (Records_value_type_of).
- KernelTypeFields (seed lmx.c:331): family, bytes, alignment, target, axes, requirements, numeric, width_rank, template, rank. The fields are read as description->storage (seed lmx.c:14758, 14836). The function that gives the number of fields of a TYPE was not identified.
- The stub load: l_Stub_load_graph_6d17a2e7c92190b7, called in seed at 3501, 14111, 188785 (b/3 line numbers differ).

## What the script does (planned)
1. The stop point: the tool — before the translation; the product — after the stub load returns (symbol above). The stop point is taken by function name in b/3, not by line number.
2. The chunks: from arena->first along KernelChunk.next; chunk number = its place in this chain (1-based); the range of a chunk is [bytes, bytes + used).
3. The records: breadth first from the root, sampled to about 2000; a record's name is its path by indices (root cell i, then its child j, …).
4. For every record: the path, the chunk number that holds its address, and offset = address − chunk->bytes.
5. Two runs on one text with the normal ASLR (no setarch); the two outputs compared line by line; the first differences printed.

## Resolved by fifth (29 December)
- No kernel function: the record is read from memory. KernelLmx is {parent, length, storage}; the children of a Structure are ((void**)storage)[i] for i < length; the TYPE word is *(void**)(rec - 8) (records.lm2:117). The C API is not used.
- The stop point of the tool: l_Splice_arena_root_text_size_table_count_to_int_held (splice.lm2:318), arguments arena (rdi) and root (rsi), called at unit.lm2:165; if it does not work, l_Unit_arena_entries_declarations_methods_errors_to_int_write.
- The stop point of the product: right after the statement that writes lm0_graph (run_probe.sh fills the line and the arena name of the frame).

## Files
- walk.py: the breadth-first walk (gdb Python, reads memory only).
- probe_tool.gdb: the tool, stop at the Splice function. probe_product.gdb: the product, stop after lm0_graph.
- run_probe.sh: two runs under the ordinary ASLR, the lines compared by position; not run before fifth's line «инструмент 233D готов».

## Outputs
dev/k3-work/helper/graph-positions/ (both outputs, the comparison and the table) — to fable_pc (uds cc-msg-8297e51f34fca3633f6a6a929a4bccda) and to fifth.

## Symbol names in the 233D build (nm, 29 December 11:20)
- The names are cut to about 50 characters and carry a 16-digit hash, so the source names do not match the binary literally.
- Stop point of the tool (Splice): l_Splice_arena_root_text_size_table_count__c1c539008e07afdf (t, static).
- Fallback (Unit): l_Unit_arena_entries_declarations_methods__e4abcdfa284f729f (t, static).
- The first try with the full source name exited with: Function "l_Splice_arena_root_text_size_table_count_to_int_held" not defined (kept in run-233g-try1-symbol-missing).
