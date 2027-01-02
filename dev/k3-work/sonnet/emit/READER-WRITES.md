# R: the Reader writes the graph, no Emit (sonnet for fable_pc and opus, 29 December; no code; not in 234)

The author, 28 December: the builder builds ANOTHER's graph; its working data are its own ordinary LMX data with references, and they go «вместе с ним или уборщиком мусора». In R:
the open levels, the names that wait and the pieces of an expression not yet decided are records of the builder, in the builder's own arena, held from its root and let go with it;
a finished record is made once, in the arena of the graph being built. No second tree of the text is made.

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
`reserved`): same graph, proved by equal generations and the judge; a refused text must leave no unused spelling, so it waits on the donor (step 3). Then one class of records
at a time that the builder never changes, `Emit` keeping what already stands in the owner (as it does for `behind`), measured after each; `Emit` goes when nothing is left for it.
Which class first is decided by the count of which records the builder replaces (not measured).

**Decided: R** (fable_pc, 29 December). **The builder's life** (BUILDER-AS-ACTOR-20261228.md, decision D, chosen): the call that reads makes the builder an arena with its own root for
one job; the open levels, the names that wait and the pieces not yet decided are records of that arena held from its root, «нормальные данные Lmx с ссылками», and the arena goes
with the builder at the job's end, as a finished actor's does. Chosen over a builder with turns of its own because it is S1's form of today, needs no Thread before the first graph and
no collection; a cheaper second life has not been shown. **What does not meet the author's requirement today** (slice S4, plan point 78, not a debt of 233's S1): the document's
`scratch` arena holding raw C records (`source_document.lm2:14`, freed by `document\close`), `Emit`'s tables in C heap, plain memory under «THE LIMIT» (`builder.lm2:8-10`). R adds no new
temporary of that kind.

**Steps, each green and measured** (generations equal; the graph printed as `lmx.lmx` byte for byte as 233's; the whole table both roads; start, peak, rest):
0. The judge: a count of records in the graph's arena that nothing reaches from its root, in a debug build, on the kernel and every program of the table (fable_pc).
1. The list of every maker of a record in the Reader and the operators, by kind: stays / will be replaced / temporary (finder, haiku counts, fifth reads).
2. S4 (plan 78: 0 places of memory that is no LMX record in the code that builds; decision D): the temporaries become records from the builder's root. No change of what is built.
   finder's inventory on 233 (`READING-MEMORY-233-S4.tsv`, 171 places): 75 allocate (45 C heap, 24 raw bytes in the text's `scratch`, 6 in another arena), 96 free; 22 of the 75 are
   `Emit`'s and go with it, **53 are to be made records** (reader 27, builder 25, `l1_graph` 1). Places where a text is refused: 226 (`REFUSAL-POINTS.tsv`; reader 185, `Emit` 20,
   builder 13, `l1_graph` 8), for haiku's programs.
3. A refusal leaves the root and the graph's arena byte for byte (the donor below; fifth).
4. The Reader writes the spellings into the owner; then the records the builder never changes; `Emit` keeps what already stands there.
5. The `:` Frames and literals: temporaries of the builder, the final record written at settle; `Emit` goes when nothing is left for it.
Agreed before code with speed (one chunk: the Reader writes as a stream; the bound of 4 bytes of live memory a byte of source, tail returned) and fifth (72.1: one method for the
tool and the start).

**Step 1, so far.** finder's inventory, `dev/k3-work/finder/READER-MAKERS.tsv`: 101 places in the Reader and the operators make a record (81 and 20). Which of them are temporary is not
told by reading one method; haiku counts, on the released 233, for every making method, the records made and those `Emit` takes into the graph (the rest are temporary or replaced).
Step 0, the starting point on the released 233 (helper, `/tmp/k3-helper-size/summary.txt`): **at the start 42 records of the graph's arena are reached by nothing** (40 Structures, 2
values), 0 dead name rows; spoiled on purpose it says 43, so the judge sees a fault. After a program's text 44 (41 Structures, a string of 1 849 bytes, 2 values) and 24 dead name
rows, the same for a text of 1, 7, 70 and 700 lines. The translator leaves 18 777 dead name rows once a translation: T2's, not counted here. R's judge is 0, so the 42 are to be
told: a record the walk does not know how to reach, or garbage (helper lists them). By fable_pc: the 42 and the 44 and 24 after a text are plan point 78's, zero or explained record
by record; the translator's 18 777 (and 122 to 126 records) are T2's, judged by the same counter (mac-sonnet). The +1 of the spoiled run is the planted record, not a refusal's
rest: what a refused text leaves on 233 is still to be measured (helper); with the donor it must be nothing.

**A refusal** (fable_pc accepts; fifth agrees). A text appended is built in a private donor, as a letter's graph is («A letter has a private donor. If preparation fails its owner will
discard that donor», `graph_transfer.lm2:1676`); this stands instead of the checkpoint in the owner's arena that decision D named. Success is the ordinary join of the donor into the
owner (`ownership.lm2`: names bound into the owner's table, chunks linked, no record copied); a refusal discards it: the owner's arena is byte for byte as before and no spelling of the
refused text is in its table. The donor reads with the owner's names behind it; the records of the graph lie in chunks of their own, spellings and growing tables in ordinary ones.
**One rule** (fable_pc): a text is always built apart from the one it will go to and handed over on success; for the first text of a graph «apart» is the future graph's arena itself
(its reserved chunk, the kernel's pieces being one text), for an appended text a donor that joins. One method reads in both (72.1). The finished graph goes to its customer **with its
chunks, no record copied** (opus). Names and unchanged values the owner already has are taken at the owner from the first (step 4), so nothing is joined at the handing over.
**Bases** (for speed): each joined donor brings a chunk of its own, standing before the owner's (`ownership.lm2:55`). Donors joined: at the kernel's start none; at a program's start
one (the program's text, `stub.lm2:352`); the tool, reading a program, one for each text it appends (`tool.lm2:578`, `:863`, `:1459`, `:1467`: the head and each needed module);
a `sys.fromLmx` call one. A small text must not leave a nearly empty chunk at the owner: the donor's first chunk is sized by the text's length. **One line today** (233, helper, three runs alike; on a `gcc -g -O0` build: the arena's bytes do not depend on the compiler, opus's ruling as helper passes it, not measured again):
`x :int 1` appended at the tool's start takes 6 084 bytes of the owner's arena, of them 6 072 the root's list made anew with 759 cells (`Emit\appended` allocates `old + more`
cells; by reading) and about 12 the record of the line. With the donor the record lies in the donor's chunk, whose unused room is the waste (not measured: no donor yet); the root's
list is remade either way, unless the root's list gets room to grow (not part of R).

**Queue (opus).** Steps 0 and 1 now. `builder.lm2` is fifth's until the places of compilation and start coincide (72.1), then mine to the end of R; step 3 is fifth's, over my tree; 72.3
does not begin while R runs. Steps 2 to 5 on the released 234. After each step, against one base: generations equal, the graph printed byte for byte as the step before, start, peak,
rest.

**After the break (2 January 2027; the break was the weekly limit).** The history was rewritten: old hashes are void, 233 is `034847e3d`. 234 is not out, its tree is built anew
(`/tmp/k3-tree-opus-gn234`). On the earlier 234 (before the break, helper, `judge-copy/TABLE-unreached.md`): 43 records reached by nothing at the start, 45 after a program's text,
24 dead name rows after it; the translator's dead name rows are 0 there (T2 in). The list of those records by the place that makes them was queued and its outputs went with `/tmp`:
helper makes it again on gn234's tool, with step 1's counts (they moved from haiku to helper, opus). haiku writes the programs with a refused text (step 3's judge); finder lists the
memory that is no LMX record (S4) and the places where a text is refused. Code from step 2 on only over the released 234; `builder.lm2` is mine then.

**On gn234's tool (2 January, helper's listing, read in its raw lines): as on the earlier 234.** The reports of one run: the kernel at start 43 records reached by nothing, after
APPEND #2 44, at APPEND end 14; translating the 7-line program 43, 44, 43, 44. No growth by a line of text. (The table `unreached-234-20270102.md` first gave 101 and 174: the sums over
the reports.) The judge's build ends the translation with a segmentation fault after its REST line; the same C unpatched, by TinyCC -g, exits 0: the fault is the judge's.

**Who makes the 43 at start (helper, gn234, the method above `Records\arena_description_parent_count\create`):** 37 the interning of a TYPE row (`Types\arena_family_…\intern`),
4 `Graph\arena_parent_count\create`, 1 `RuntimeRecords`, 1 the canonical TYPE of `Message\canonical_chunk_size\open`. Not yet told whether the judge misses the road to them or they
are garbage: helper adds «who holds this address» to the judge (a reached record, a table, only unreached records, nobody).

**Refused texts (2 January, opus asked; read on gn234's code).** No text was found that the builder itself refuses: of 111 failure places in `builder.lm2` 88 are memory or a binding by
their condition and 23, read, are yes/no answers; a repeated field, an unknown TYPE, a bad extent do not refuse a text (helper's probes: accepted). So the private donor FOR REFUSED
TEXTS above falls away. On the usual road (`apart`) the Reader and the builder work in the builder's arena and only `Emit` writes the owner's, after success; three guards of `Emit`
(an Array of records, a computed TYPE, no TYPE in the owner's arena) have no text shown to reach them; `include:` (splice) not looked at. **The other road, `direct`,** reads and builds
straight in the owner's arena: taken by the text appended after a collection (`collection.lm2` sets `waiting_lost`, `owing` clears it). With a collection on each turn it may be the
usual road of the tool's texts (not measured; helper). R has to say for that road: the Reader refuses before its first record, or R always builds in the builder's arena.

**First slice (2 January, opus: do not wait for 234): ONE road, `apply_one_road.py`** over hn234 + `fifth/static/apply_libname.py`. `direct` is gone; a text appended is always built
in the builder's arena; where a collection has dropped the list of waiting cells, the pass of the Builder goes after the `Emit` over the root's cells that stood before the text
(`arena_root_from` takes `last`; the root is then neither settled nor marked, as on the road with the list). Generations equal. The tool's own texts never took `direct` (helper:
72 calls, all `apart`, `waiting_lost` 0), and no case of the table appends after a collection (finder, `TEXT-AFTER-BUILT-GRAPH-20270102.tsv`): haiku writes one.
Of the 43 at start 38 are referred to from reached bytes (a table the judge does not walk; helper names it), 5 only from unreached ones.

**The order after slice 1 (2 January).** «The spellings straight into the owner» does not go alone: the Reader interns while it parses (`reader.lm2` 765, 785) and may refuse
later, so a refused text would leave spellings with the owner. The builder's arena is therefore the donor itself: R builds there and on success JOINS its chunks to the owner
in place of `Emit`'s copy. For that the temporary records must lie apart from the final ones: the next slice, over helper's count by maker (records made / taken by `Emit`).
haiku's text with a collection between the two texts (`haiku/builder-continue/`) passes on the base and on slice 1.

## The join: opus's three questions (2 January; fable_pc reads this before any code)

The form: the Reader and the builder make the FINAL records in the builder's arena (the donor) and the TEMPORARY ones in a second arena of the job, released whole; on success the
donor's chunks are linked to the owner, no record copied; on refusal both go. This is the letter's join (`ownership.lm2`, `arena\splice`), which already joins the names, the
native rows, the reserves and the marks. The cells' `parent` goes from the shadow to the root (`sys.changeParent`, as `direct` did).

**1. Names** («Имена переиспользуются, не размножать одинаковые!»). The donor is opened with the owner's two tables behind it (`Names\arena_next_to_int\fronted`, as today): a
spelling the owner has is FOUND there and nothing is written; only a new one is made in the donor. At the join the donor's new strings go into the owner's one table
(`Names\arena_donor_to_int\joined`) and its address-to-name rows into the owner's. Temporaries bind their names in their own arena's table, so no row of theirs is joined.
Judge: after a hundred appended texts, 0 spellings with equal text.

**2. Small texts.** An arena's chunk size is 4 096 here (`stub.lm2`), the builder takes the owner's, and a chunk under 64 KiB is `malloc`'s and cannot be cut afterwards
(`Arena\arena\trim` works on the system's pages alone). So a donor joined as it is today would cost a one-line text 4 096 bytes of chunk for about 12 bytes of records (the
text's cost today: 6 084 B, of which 6 072 is the root's list made again, which the join does not change). Proposed, by SIZE and for every text alike: the donor's first chunk is
sized by the text before the Reader starts — `max(256, 4 × bytes)`, the bound agreed with speed; from 64 KiB it is the system's pages, reserved as today and its tail given back
by `trim`. One line: 256 B of chunk and its head and page-index entry, beside the 6 072. Open: 256 and 4 are to be measured (records' bytes by source byte, helper's counts); a
text that outgrows its first chunk takes a second of the usual size. The other form, not proposed: final records straight into the owner's tail chunk with a mark to go back to on
refusal (decision D's checkpoint). It costs nothing by a text, but the places of a text's records then depend on what stood before it (question 3).

**3. Places.** The kernel at start does not change: read into its reserved sealed chunk, by the same method for the tool and the product (`splice.lm2`,
`arena_text_split_bound_refusal_to_ref_lmx`), no donor. An appended text gets chunks of its own, so a record's offset is a function of that text alone (the first chunk's size is
too). For the program the two sides must cut at the same places: the product reads its program as ONE text (`stub.lm2` 360–363), the tool appends what it was given (`tool.lm2`,
several appends). fifth's check compares the kernel's places only today (plan 72, «в»); where the program's places are to be known to native code, either the tool appends the
program as one text too, or the chunk boundaries are written beside the graph's text. This is fifth's and fable_pc's to say.

**The collector** takes a joined chunk as any of the owner's.

**fable_pc, 2 January: the form is accepted; code may go.** (a) The donor's first chunk by the text's size, one rule for every text, no separate case for short ones; the
checkpoint in the owner's tail is not taken (a second way, names harder to undo, places depending on what stood before). 256 and 4 are to be MEASURED (records' bytes by source
byte) and named. Judges: a one-line append's cost whole (chunk, head, page-index entry); a thousand one-line appends in a row: the owner's growth and one build's time before
and after; a text from a kilobyte up: at most 4 bytes live by source byte. (b) The program is read as ONE text on both sides, the one that goes into the product, by one method
(72.1's rule, as for the kernel); no chunk boundaries beside the graph's text; judge: fifth's place check carried to the program (N of N records, a small program, Mix,
Commander). Texts appended while running need no repeatable places and go as donors.

**Slice 1, fifth's place check (2 January): all places agree**, the own kernel 863 643 records of translation and start, the changed kernel 863 649. Hands (fifth): `builder.lm2`,
`reader.lm2`, `emit.lm2` and the call in `splice.lm2` are mine; how the tool reads the PROGRAM (`tool.lm2`, as one text) is fifth's. A product with its own text of items carries
none of the kernel's and reads the program by the ordinary chain, not sealed (fifth).

**The base before the join (helper, 2 January, hn234's generation-3 tool).** Unreached 43, 44, 14 at start; 43, 44, 43, 44 with a program of 7 or of 700 lines. The owner at start:
used 41 709 476 bytes in 22 chunks (26 after the second append). After the program's text: 7 lines (185 bytes) used 41 748 728; 700 lines (15 243 bytes) 41 850 517, that is 101 789
bytes more for 15 058 bytes of source (6.8 by byte, tables and names in it). **A one-line append `x :int 1`: used +6 156, capacity +6 151, one chunk more** (the root's list, larger
than a chunk, takes a chunk of its own). Records' bytes by source byte: helper is counting.

**Step 1 measured (helper, 2 January, the start of the kernel, hn234).** Final records (those `Emit` takes) 342 145, 6 939 809 bytes: **0.83 final bytes by source byte**
(source 8 369 871 bytes, 107 files). Outside the owner 2 085 928 records of 176 199 210 bytes are made: 96% of the bytes are temporary. Pure temporaries by maker (first report,
records made, 0 taken): the Reader's closed lists 208 243, `Operations` infix lists 177 176, `state_kind_head_level` 124 654, `settle` 23 604. Mixed: `parent_count\create`
608 468 (taken 169 974), `description\fresh` 402 412 (141 688), `Literal` records 75 099 (28 833). A join needs the final records born in the donor, so the mixed makers have to
be split by their callers (helper: one level up, with bytes).

**fable_pc, 2 January, later: (b) «one text» is withdrawn** (it means printing and reading again, a second graph). A record's place is its place in the GRAPH: in the text's chunk
in the order the nodes of the whole text close, children in cell order before the parent; so the final record takes its place at closing and what is decided later is written
into it; spellings, growing tables and TYPE descriptions stay out of the graph's chunk; the tool lays a program of several files once in that order (fifth). (a) stands.
**Answered: not at the READER's close** (read on hn234): `settle` makes the canonical `:` form as a new Structure two cells longer with two new atoms (`builder.lm2` 3466–3495,
by what the head names); a literal under a declared TYPE and a folded constant are sized by the TYPE or result; a waiting declaration's record is made when its name arrives
(from a later text, in that text's chunk). **At the BUILDER's settle it can:** that pass already closes nodes children first in cell order. Proposed: the Reader makes only
temporaries, the builder makes the final record in its pass (a forward reference by a forwarding word in the temporary record, no table); survivors are copied once, as `Emit`
does, and `Emit`'s own walk goes. Waits for fable_pc.

## The form decided (fable_pc, 2 January, evening): the Reader makes temporaries only, the builder makes each final record once

It is A of `ONE-PASS.md` with the order turned: a node's record is made when the node CLOSES (children first, in cell order), not before its children; the Reader writes nothing
of the graph. fable_pc: the book's «Из результата разбора построитель создаёт чистый граф» (semantics :62); the temporaries are the builder's ordinary data and go with it; one
pass, the waiting cells settled in it; `Emit` and the rewriting in place go.

**1. Estimate, the same start profile** (`Emit` 2.35 G: making records 0.66, the walk that meets them 0.52, filling cells 0.46, references 0.28, spellings 0.19, reserving 0.14,
the rest 0.11). Goes: the walk and its tables (0.52, certain); of filling and references, the look-up from the old record to the new, now one read of a forwarding word in the
temporary record (part of 0.74, not known, half at most). Stays: making each final record (0.66), the cells written, names bound (once), spellings interned into the graph (0.19).
Forwarding costs one write a final record and one read a reference (under 0.02 G). **About −0.5 to −0.9 G, not −2**; from 12 653 M the start comes near 11.8 to 12.1 G, and
11 212 M needs the other places of the profile (making a Structure 0.45, `Names\arena_slot_lookup` 0.80, `type_of` 0.49).

**2. Peak.** The temporaries of one text live to the end of its pass: they are made in the order of reading and walked after, so no level can be given back early. The kernel is
read in pieces (three modules), each with its own builder arena, so the peak holds one piece's temporaries, as today. Gone from the peak: `Emit`'s met and made arrays and its
hash in the C heap (not measured). The peak is expected not above today's (about 100 MB, 47 at rest); helper measures both.

**3. Order.** Final records lie in the order of the builder's pass, children first, on both sides (the kernel is cut into the same pieces; today's order after `Emit` changes on
both sides at once, fifth's check sees it). Appends: a text's items close in the same order whether it came whole or in files; what can differ is a record made for a declaration
that waited: where its size is known when it is met (a pointer's value, 8 B) the place is taken then and filled later, and the cut does not matter; where it is not, the record is
made at the end of the pass and the program must be cut alike on both sides (fifth).

**Offered: no join.** After reading, nothing refuses a text, so the builder may put final records straight into a chunk reserved for this text in the owner (as
`apply_chunked.py` does) and bind names there, once; a want of memory leaves what `Emit` leaves today. The donor and the second insert of every name by the join fall away.

**Judges (fable_pc):** 0 records unreached in the graph's arena (the kernel and every program of the table); after a refusal the owner byte for byte; places N of N; the Reader's
raw structures become records of the builder's arena (S4); generations and the whole table; start and memory in numbers (helper).

**Against A** (`ONE-PASS.md`): A keeps the Reader's tree until the end and saves 0.4 to 0.7 G; R saves about 2 G (all of `Emit` that does not move into the builder; an estimate).
