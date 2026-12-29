# The graph in one chunk (sonnet, slice 2 of path A; 29 December; read with ONE-PASS.md; no code yet; refs/opus/233M)

**Today.** `Emit` writes into the owner's arena, whose chunks are 64 KiB (`arena.lm2`): 164 chunks for the kernel, so a place is chunk base + offset with many bases.

**Path A.** The builder writes the records of one text into a neighbour arena (the owner's names in front, as the builder's arena has them today): one chunk, opened with an upper bound of
the size. At success the chunk goes to the graph's arena and the new spellings and name rows go into the owner's tables; on a refusal the neighbour is released whole (fifth).

1. **The size.** The exact size is not known before the writing; the bound is a multiple of the text's length (the multiple is to be measured). A chunk of 64 KiB and more is taken as
   pages of the system (`chunk_bytes\take`): pages never written are not resident. With the chunk larger than all that goes in, no object is "large" and none gets a chunk of its own.
2. **The kernel is read in pieces** of 256 KiB and more (`stub.lm2`, a `continued` each): one neighbour arena lives across all of them, so the kernel is one chunk and one base.
3. **Giving back what is over.** The entries of owned storage stand at the END of a chunk (`chunk_to_ref_KernelOwned\end`, from the capacity): move them down behind what is used, lower
   the capacity, return the tail pages (Linux `munmap` of the tail, which `pages_address_bytes\give` already does; Windows `VirtualFree(.., MEM_DECOMMIT)`: a new platform line). No record
   moves. The chunk enters the owner's page index after this.
4. **A cell that waits for a name** (fifth's list) gets the record it will need in this chunk at the first writing, and is filled in place; a record made later lies elsewhere and has no
   base. `owed` and `aimed` write one record of a fixed size, `blocked` one a line of its block, which the block's length tells at the first writing (by reading).
5. **The program** is a text of its own: its own chunk, its own base.
6. **A text appended to a root later** (opus's question): a chunk of its own. No record moves, so the bases already known stay; the code compiled before the append addresses only what stood
   then; code compiled after it knows the new chunk's base. A collection does not move records; it returns whole chunks (`collection.lm2` ~268-273, by reading).

**Judges:** the graph cell for cell as today's; one chunk for the kernel (count of chunks of the owner arena after the start); 0 dead rows; memory at rest not above 47–48 MB; the start.

**The first part measured** (`apply_one_chunk.py` over 233M, the builder unchanged, 29 December, one run each; helper): generations equal, 5/5 cases, 0 dead rows. Sealed chain 388 chunks → 13: one
chunk with every record and every Structure's cells, and the same 12 chunks of their own for what is over 64 KiB (17.2 MB, the grown tables' storages; none of it is a record of the graph).
Start 13 208 → 13 222 M instructions; peak 101 076 → 101 488 KiB; resident at `arena_launch` 47 436 → 47 904 KiB. The "before" of these three is the tool of 233J with
`apply_shadow_hide`, not 233M without the change: the differences include 233K to 233M and do not single out the chunk (the count of chunks does). Not run: the whole table, Windows, macOS.

**Where it is found.** `arena\graph_base` holds the bytes of the graph's chunk (0 where the reserve failed or there was none), set once at the start (speed asked for a field). The chunk is
the sealed chain's last one; `eternal_first` is a large object's chunk, not the graph's.

**A first attempt that failed:** with the large objects taken into the reserve too, memory at rest rose by 16 MiB: the former storage of a grown table cannot go back from inside a chunk.
