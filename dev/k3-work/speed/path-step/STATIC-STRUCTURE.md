# Native code built from a static structure (fable_pc's five questions, 29 December; by reading main, no runs)

**1. Places that exist only because the code does not know the address** (handed graph pointer, climb writer, hidden formals, local at the head, shape letter G): listing with lines by finder (STATIC-PLACES-20261229.md, to follow); counts in the C of kernel / Mix / Commander are in ACCESS-WAYS.md.

**2. Loads of one read** (by reading the emitted C; not measured). Climb of U levels and D steps: U `parent` loads, then per step `storage` and the cell: about U + 2D, plus calls of `up()` and `index_to_ref_read` when TinyCC does not inline (3 up, 2 down: 7 loads and 5 calls). Hidden formal: 1 load of the argument (0 in a register) then the value: 1-2, and the passing at every call. Address + offset: address a constant of the C: 1 load (the value); one global base read once into a local: 2 loads the first time, 1 after.

**3. Constant or base pointer.** The emitted program does NOT hold the graph as static data. At start `stub.load` reads the TEXT of the program beside the binary (`lmx.lmx`), parses it (Reader, Builder) into the arena of R0 (stub.lm2 :341 `load: graph`, `program_to_ref_lmx\read`), then native code runs; unit.lm2 :595 and :1010 write `lm0_graph :@KernelLmx …(arena, argc, argv)` and R0's pointer by `Thread\item_to_ref_lmx\graph(thread)`. So an address is known at run only. What stands in the way of static data: the graph is read from the text at every start (the text is the program's carrier, and may be edited without a build); arena cells are allocated, their records bound in tables (names) filled by the reader; a made actor's graph is a copy, so one constant cannot serve it. As things are: a base pointer read once. With static data: emitting the cells, records and name-table rows as C initialisers, and the reader no longer run for them.

**4. SLJIT** (docs/runtime_server/sljit, not in the kernel): YES, it puts addresses as constants: `SLJIT_IMM, (uintptr_t)` of records, rows, literals, bodies and contracts (links.lm2 :230, :515-519, :570-601). The graph exists when it compiles, so a place is a constant there.

**5. Stale code.** The book: an edit leaves native entries in place; an update is guaranteed only after explicit compilation followed by `endturn` (semantics :1546, :2465, :3390). The kernel today keeps no mark of staleness on a method (not found in sys, native_rows, splice); code changes only by compiling again. A call of a method with no code is refused by words (interpreter.lm2 :4866, :12565). So a constant address in code is not endangered by edits: the code is rebuilt only by explicit compilation; what moves cells without compiling (a graph edit that replaces a Structure the code names) keeps the OLD address in the code, which is what the book states (the code does not see the mutation before a new compile).

(Point 3 above answered a wrong question: the author, «ЧЕМ построение графа при fromLmx отличается от статичного? НИЧЕМ»; static data as C initialisers is not the direction.)

## A. Build paths (by reading; not yet agreed with fifth)

| path | graph built by | compiled by | run | built addresses alive at run |
| --- | --- | --- | --- | --- |
| kernel self-build (generations) | the running tool, from all sources of the recipe + program into ONE graph (tool.lm2 :15) | cc, another process | later process: reads `lmx.lmx` again (stub.lm2 :341) | no |
| product by the tool and cc | same | cc, another process | later process | no |
| TinyCC from the installer | same (the tool emits C) | tcc, another process | later process (no `tcc -run`/libtcc found in the kernel) | no |
| SLJIT (docs/runtime_server) | the running program | in the same process | same process | yes: constants (SLJIT_IMM) |

## B. Is the layout the same from run to run? (by reading; no run)

- Chunks come from malloc (16-aligned); offsets inside a chunk depend only on the sequence of allocations. Ordinary chunks start at the arena's size (4096 U) and double to a cap of 16 MB (arena.lm2 `growth\cap`); a large object gets its own chunk, put before the others. So for the SAME text built by the SAME kernel, record = (chunk ordinal, offset) repeats. The environment is not read by the build (tool.lm2); addresses of the process do not enter the offsets.
- **But the two graphs are not built by the same sequence**: the compile runs on the graph built from the SOURCES joined (the figure of 137 802 name rows of dead drafts is coder's count of 28 December BEFORE S1, not today's: in 233 (S1) `continued` builds in the builder's arena and Emit carries only what cells hold; sonnet found 0 dead rows at start on 232L; fifth will confirm on 233D), the run builds from the written text `lmx.lmx`. Offsets of the compile graph therefore do NOT hold at run. They would if the compile ran on a graph read back from the very text that is written (one more read in the compile process; cost: a second build of the graph), or if the run built from the same sources the same way.
- Chunk count of the kernel's graph: NOT measured. ESTIMATE from 152.6 MB live at start: about 13 doubling chunks (4 KB … 16 MB, ~32 MB) plus ~8 of 16 MB, plus one per large object (the name tables among them). Commander: not measured.
- What the code would read once: one chunk-base table (about two dozen words for the kernel), then base + offset; with a single base only if the graph is in one contiguous block.

**fifth (by reading 233C, no runs): agrees with table A.** To B, three more causes that move (chunk, offset): the product reads the kernel in pieces of 256 KiB and more (stub.lm2 :298-314) and the tool appends its own texts (tool.lm2 :578, :863, :1459), each continuation a builder pass and an Emit of its own; Emit copies in the order met, but the walk of the `native` table goes by hash slots of ADDRESSES (emit.lm2 :409-416), so the order may depend on ASLR (not tried); under T1 (not in 233) the program's arena does not shift the kernel's offsets, the set of kernel name rows does. The chunk counts and the price of 72.1: helper, after the 232 table (MEASURE-72.md).
