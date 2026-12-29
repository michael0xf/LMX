# R: the Reader writes the graph, no Emit (sonnet for fable_pc and opus, 29 December; no code; not in 234)

The author, 28 December: the builder builds ANOTHER's graph; its working data are its own ordinary LMX data with references, removed by the collector. So no arena is freed as a
whole by a rule of its own, and no second tree of the text is made. In R: the open levels, the names that wait and the pieces of an expression not yet decided are records of the
builder, in the builder's arena, let go by reference; a finished record is made once, in the arena of the graph being built.

**1. What must be known before a record is written.** Its cells' count and its kind. A list, an Array without extent, a group: the count is known at the close, so the record is made
then, after its elements (the Reader already keeps a place for an open list, `ReadState\hold`); each element's `parent` is set by one write at that moment. A cell the builder
decides (a `:` Frame it settles, a literal left as written) is a kept place filled once by the builder; the count with such a pair is decided by the input alone (fifth). A record
that stays as written (a literal no TYPE holds) is made in the graph by the builder then. Not yet known: which of the operators' rewrites can change a list after its close (finder
lists every maker of a record in the Reader and the operators, and what abandons it).

**2. The order of records.** The order is the order of closes, then of the builder's filling: it comes from the text alone. `Emit` walks a hash by address today (fifth), so this
also makes places repeatable. Compilation and start agree only if both read by one method (fifth's common reading, 72.1); R changes that one method.

**3. Peak memory.** Today at the start: peak 101.5 MB, resident at `arena_launch` 47.9 MB; the difference is what stands beside the graph while a piece is read (the largest piece met
326 000 records with 648 000 allocations in the builder's arena, plus Emit's tables of about 32 bytes a record). R removes Emit's tables and the finished records from the builder's
arena; what remains is what is open and waiting. A number needs the finder's list and a count; no estimate yet. A translation reads by the same method, on less text.

**4. The first slice measurable alone, before Emit goes.** The Reader interns the spellings of the text into the owner's tables (today `Emit\spelled`, 0.19 G, and part of
`reserved`): same graph, proved by equal generations and the judge; a refused text must leave no unused spelling, so it waits on fifth's neighbour arena. Then one class of records
at a time that the builder never changes, `Emit` keeping what already stands in the owner (as it does for `behind`), measured after each; `Emit` goes when nothing is left for it.
Which class first is decided by the count of which records the builder replaces (not measured).

**Decided: R** (fable_pc, 29 December), with the author's form for what is temporary. **What is temporary today and how it goes** (read in 233M's sources, which 234 is built on):
the Reader's `ReadState\scratch` is `document\scratch`, a plain arena of its own (`source_document.lm2:14`), freed whole by `Document\document\close` (`:38-40`); the builder's arena
(S1) is `Message\canonical_chunk_size\open`, a plain arena with no Thread, freed whole after `Emit` (`builder.lm2`, `Arena\arena\release(builder)`; `l1_graph.lm2` the same);
`Emit`'s tables and the steps are C heap, freed by hand. **All three are the rejected mechanism, and 233 has it.** The builder cannot lean on the ordinary collector today because
it has no Thread: «the graph of a program is built before any Thread» (`builder.lm2:8-10`).

**How it goes in R.** The builder works on a Thread of its own, made before the first text is read; its temporaries are ordinary records of that arena; a text is a turn, and the
ordinary collection at the turn's end frees them (they are reached by nothing by then, so it returns chunks; its price is near that of the release, not measured). The estimate of
about −2 G stands; the unknown is making that Thread at the start before the kernel's graph exists (it needs the common TYPEs and native code only; to be checked).

**Steps, each green and measured** (generations equal; the graph printed as `lmx.lmx` byte for byte as 233's; the whole table both roads; start, peak, rest):
0. The judge: a count of records in the graph's arena that nothing reaches from its root, in a debug build, on the kernel and every program of the table (fable_pc).
1. The list of every maker of a record in the Reader and the operators, by kind: stays / will be replaced / temporary (finder, haiku counts, fifth reads).
2. The builder on its own Thread, temporaries collected at the turn's end; no arena freed by a rule of its own. No change of what is built.
3. A refusal leaves the root and the graph's arena byte for byte (fifth's neighbour arena).
4. The Reader writes the spellings into the owner; then the records the builder never changes; `Emit` keeps what already stands there.
5. The `:` Frames and literals: temporaries of the builder, the final record written at settle; `Emit` goes when nothing is left for it.
Agreed before code with speed (one chunk: the Reader writes as a stream; the bound of 4 bytes of live memory a byte of source, tail returned) and fifth (72.1: one method for the
tool and the start).

**Step 1, so far.** finder's inventory, `dev/k3-work/finder/READER-MAKERS.tsv`: 101 places in the Reader and the operators make a record (81 and 20). Which of them are temporary is not
told by reading one method; haiku counts, on the released 233, for every making method, the records made and those `Emit` takes into the graph (the rest are temporary or replaced).
Step 0 is helper's (the count of records of the graph's arena that nothing reaches, tried also on a graph spoiled on purpose).

**A refusal (fable_pc's question; to agree with fifth).** No arena of a new kind: a text's graph is built as a letter's is, in a private donor («A letter has a private donor. If
preparation fails its owner will discard that donor», `graph_transfer.lm2:1676`). Success is the ordinary join of the donor into the owner (`ownership.lm2`: the donor's names bound
into the owner's table, its chunks linked, no record copied). A refusal discards the donor, the way of a letter that never leaves: the owner's arena is byte for byte as before and no
spelling of the refused text is in its table. **fifth agrees, with two checks:** the donor reads with the owner's names behind it (as the builder's arena does today), or the join leaves
two spellings of one name while names are compared by address; and for 72.1 the records of the graph lie in chunks of their own, the spellings and the growing tables in ordinary ones
(what the owner reuses depends on the owner, so offsets would move).

**Queue (opus).** Steps 0 and 1 now. `builder.lm2` is fifth's until the places of compilation and start coincide (72.1), then mine to the end of R; step 3 is fifth's, over my tree; 72.3
does not begin while R runs. Steps 2 to 5 on the released 234. After each step, against one base: generations equal, the graph printed byte for byte as the step before, start, peak,
rest.

**Against A** (`ONE-PASS.md`): A keeps the Reader's tree until the end and saves 0.4 to 0.7 G; R saves about 2 G (all of `Emit` that does not move into the builder; an estimate).
