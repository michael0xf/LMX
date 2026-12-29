# The builder written anew: an LMX program with its own arena that creates another's graph (fable_pc, 28 December 2026; the slices; no code)

D, mine, for the slices and the judges; the form is the author's (WHO-BUILDS-WHOSE-GRAPH-20261228.md). **The ground is the
books and his words, not the draft:** when I wrote that I was reading Astra's draft he answered (my chat, slips corrected):
«Причём здесь этот дурацкий черновик, если в нём name она превратила в гигантскую структуру, когда там даже не строка, а
переиспользованная строка должна была быть?» The draft is read here only as a list of what goes.
**Read:** semantics ru, the first paragraphs on the graph («Из результата разбора построитель создаёт **чистый граф**») and
15.6; l1_graph.lm2 :88-122 (the one method that reads a text: the Reader, then the Builder, in the same arena); who calls
it (stub.lm2 :156, :292, :326; tool.lm2 :687, :1624, :1834; door.lm2 :393; parser_service.lm2 :116; interpreter_debug.lm2
:430, :476; and Reader with Builder called apart in catalogue.lm2 :166-181 and translator.lm2 :263-289); stub.lm2 :268-304
(the kernel's items read into the sealed chain); builder.lm2 :1-40. **Not read:** the reader and the builder whole, the
mail, thread.lm2. **Nothing run.**

## The form in four lines

1. The builder — reader, parser, builder — is an LMX program with its own arena, made for a job.
2. The result of the parse and everything it works with are its own ordinary LMX records.
3. It creates another's graph: every finished record is made once, in the arena of the graph's owner; no draft is ever
   there, nothing is replaced there in place.
4. Its own data go with it when the job ends (or, for a builder that lives on, by the ordinary collection at the end
   of its turn).

**S1 is not the form the author asked for; it is the way to it.** In S1 the present builder still settles the tree in
place — in the builder's own arena — and each finished record is made twice, once there and once by the Emit. The form is
reached at S3z, when nothing settles in place and every finished record is made once, in the owner's arena. Nobody stops
at S1.

## Opus's five points

**1. Which slice first: the builder's Thread with the present code in it.** A builder of 3 289 lines and a reader of 4 191
are proven by some three thousand rows; written anew in one piece they are proven by nothing until the last day. So the new
builder GROWS inside the form, and the form holds from the first slice:
- S1 gives the builder its Thread and arena; the reader reads there; the present builder still settles the tree in place —
  but the tree is now the builder's own data; a new pass, **the Emit**, walks the settled tree and creates the finished
  graph in the owner's arena by the makers that exist. From S1 on the owner's arena holds only what was made once.
- Then the present builder's steps move into the Emit one at a time, until nothing settles in place and the Emit is the
  builder. Each step is a slice with the whole table behind it.
The other order — the new makers first, the Thread last — keeps the bug alive until the end and has no judge on the way.

**2. The dense group of a TYPE: one place in the Emit from its first day, switched on as its own slice (S2).** The Emit is
written with one place where a group is created. In S1 that place makes today's form, because S1's judge is the stored text
and the C byte for byte and the dense form changes what four consumers read. S2 turns it to the book's dense `[n]T` together
with those readers. So nothing is «laid upon it later»: the place exists from the first day. The cases I have not ruled (a
member that is a computation; a group in CODE) wait for sonnet's count.

**3. The judge that nothing of the builder is in the owner's arena** — speed's guard, on every slice: after a read, in the
owner's arena «reached = made», in bytes and in allocations; and in the builder's arena after its turn no chunk is held,
or exactly what it keeps by a reference of its own, named and counted.

**4. What of today's reader stays: all of it.** Its reading of signs and levels is not touched. What changes is where it
writes: the builder's arena. Later (S4) its remaining memory that is no LMX record becomes one: the document's scratch arena
(source_document.lm2, P0Document, freed by `document\close`) and the plain buffers (`Memory\count_size\allocate`).

**5. The start's cost** is a judge of every slice: the tool's start in instructions and seconds beside the last one. S1 adds
the Emit's walk — the finished records are made a second time — and takes nothing else; the names as a table and the
fillers come before it. If S1 passes today's 3.8 s, the first step moved into the Emit is the one that makes the most
records twice (S3a). Not promised: measured. Road C (plan item 49) is the end for the kernel's own graph: no parse at all.

## The slices

| Slice | What | Judge, beside the present ones (equal generations, stored text and C byte for byte, the whole table) |
| --- | --- | --- |
| S0, in work | Names as a table; the other tables; the fillers out | speed's account before and after |
| **S1** | The builder's own arena. The one method that reads a text keeps its name and its callers; inside it a builder is made for the job: the reader and the present builder work in the builder's arena, the Emit creates the finished graph in the owner's arena with its names, the builder ends and its arena with it. At the start the same call under the stub: the kernel's items are created in the sealed chain already finished | points 3 and 5; the 28.7 MB of the start's garbage gone from the sealed chain |
| **S2** | The dense group in the Emit, with its readers (translator, interpreter, writer, `sys.translate`) | rows of groups by case; the stored text prints the group as written |
| **S3a…** | The present builder's steps into the Emit, one a slice, the dearest first: a declaration with a finished value and its typed literal made once, straight from the tree; folding of known expressions; composite names and TYPE heads; declarations that wait for a Model | point 5 beside the last; in the builder's arena the settled copies are gone |
| S3z | `Builder\arena_root\graph` (in place) deleted; the Emit is the builder | nothing calls it; «THE LIMIT» is gone from the head of builder.lm2 |
| S4 | The reader's and the builder's memory that is no LMX record becomes ordinary records and local Arrays of the builder's Thread | finder's list (dev/k3-work/finder/READING-MEMORY-20261228.md) is empty; ASan |
| S5 | Texts read at run through the same request: `sys.fromLmx` of a program, the tool's reading of a user's program, the debugger, the catalogue, the translator's two inner texts | point 3 in each caller's arena |

## The request inside a running turn: a builder is made for the job and goes with it (ruled after fifth's facts)

fifth (exchange.lm2 :2-5, :670-685, :1360-1398; turn.lm2 :157-172): `ask` only composes a letter; letters leave at the END
of the sender's turn; the receiver takes the call in its next turn; the answer is a letter too, taken by the sender in a
later turn of its own. So «ask the builder and go on in the same turn» does not exist by the mail. And the book gives the
graph by a call: semantics 15.3.4, «`sys.fromLmx(text)` строит чистый граф из текста LMX».

**Ruled (D):** the reading is a call, and the call makes a builder for the job — its own arena with its own root — runs the
reader, the builder and the Emit with it, has the finished graph created in the caller's arena, and ends the builder; its
arena goes with it. This is the first of the two lifetimes in the author's own sentence: «служебная информация в его графе,
уходит вместе с ним или уборщиком мусора». The second — a builder that lives on and has turns of its own, emptied by the
ordinary collection at the end of each — is lawful too and is not needed for S1. No mail, no turn nested in a turn.
- The builder's working collections (its stack of steps, the lists of open levels) are records of ITS arena held from its
  root — «нормальные данные Lmx с ссылками» — not local Arrays of a frame: a frame's local Array takes the arena of the
  Thread that runs it, which inside the caller's turn is the caller's.
- So nothing of the builder is taken from the caller's arena, not even for a moment: the judge of point 3 holds in the
  middle of the call as at its end.
- The same call serves the start under the stub; no Thread has to be made before the others for it.

## Facts wanted before S1 is written (each from the one who knows the code)

- **ANSWERED (fifth): what owns an arena in which no Thread runs, and by what means it is made and ended.** Its own
  root holds the owner's record (roots\owner, one for an arena: message.lm2 :100, :149). `sys.thread` makes its child so:
  the maker's turn opens the arena (`Message\canonical_chunk_size\open`), fills it by direct writing, makes the owner's
  record (child.lm2 :11-31); a failed turn discards it and the arena is freed (:168-188). **For the builder the same
  means:** its arena opened by the same call, ended at the end of the job by `Ownership\arena\release`; no list of
  prepared children, since it does not outlive the call. The finished graph is created in the caller's arena under a
  checkpoint, so that a refused text leaves the caller's arena as it was — a judge of S1.
- **What the builder reads of the graph it has already given away** (Models, TYPEs, names of earlier texts of one job) and
  how many declarations wait for a Model across texts — sonnet, coder. In S1 one job is one request (the stub gives the
  kernel's items as one text already, stub.lm2 :292), so nothing waits across turns.
- **What the Emit must create beside the cells:** type_rows, TYPE descriptions of the text, reserves, modifiers' marks —
  coder's list from the copy measure.

## Not ruled here

The dense group's two cases. Whether a job of many texts is one turn or a turn a text once jobs grow (the peak is the
builder's own data of one job; it is freed after the turn).

## After sonnet's page (dev/k3-work/sonnet/BUILDER-REPLACES-20261228.md, e6dcca228): four rulings

1. **A builder serves a session of appends:** open, append a text (any number of times), close. The stub: one builder for
   the kernel's items and the program after them; the tool: one for its whole reading (it appends at tool.lm2 :578, :584,
   :863, :869, :1459, :1467, :1480, :1640, :1697; the catalogue at :186); `sys.fromLmx`: open, append, close in one call.
   Between appends its arena is collected by the ordinary collection and keeps only its knowledge; at the close it goes
   whole. Both halves of the author's sentence.
2. **The builder's lists move to the builder:** `waiting_cells`, `waiting_lost`, `packages_found` lie in the owner's arena
   today (builder.lm2 :160-175, :1187-1205) and are the builder's own data. `aimed_methods` and `aimed_addresses` stay with
   the graph (native_rows.lm2 :293 and unit.lm2 :2673 read them); their form is asked of sonnet.
3. **A declaration that waits for a Model:** not ruled before the count (waits to the end / settled by a later append; who
   reads the graph between appends).
4. **Reads that allocate go.** `arena_place_declared_to_ref_lmx\head` makes a Structure of one cell at every read of a
   declaration (:3172-3177), canonises the word `@…` (:2399); `arena_slot_to_ref_lmx\plain` makes a copy of a declaration
   for the writers (:2414-2421). A read of a graph allocates nothing in the graph's arena: the parts go back by the
   call's outputs. A slice after S1, or the judge «reached = made» does not close.
The table of sonnet's page («записи в ячейки дерева») is the list of the slices S3.

## How the Emit lays the records (28 December, night; by the author's two words of the night)

«это ядро, все решения делайте максимально оптимизированные как по скорости, так и по памяти.» And of what the arena held:
«Многократное превышение использования памяти не может не отражаться косвенно на производительности … поток {type value}
даёт многократный прирост скорости по сравнению со случаями, когда данные перепутаны. И вы как специально хранили в куче
какой-то мусор прямо вслед за {type value}.» (In an arena that gives memory in order, a row of 88 bytes was asked right
after each record at its bind, a filler for each field right after each new Structure, the drafts beside the value.)
1. **One stream in the order of the text, and nothing else among the records:** a Structure's header, its storage and its
   leaves one after another; names in the table, apart; no filler, no draft, no row between two records of the graph.
2. **A record with a storage of known length is one request:** header and storage together.
3. **Data and text in chunks of their own:** the value records of declared places apart from the Structures of the text,
   so that a program's data lie together. (The other reason given here, `sys.dropGraph()`, is withdrawn by the author on
   the same night; the point itself is among the parked optimizations.)
4. **A word is made once** (one record for a spelling in the context).
5. **A declaration that waits for a Model is emitted as written at once** (sonnet: 25 653 wait at the tool's start and not
   one is settled by a later append); a late settle replaces the address in the slot and the judge counts the dead record.
The judge of the layout: speed's walk of the whole graph — instructions, seconds and cache misses — beside the same walk
of today's arena.

**S2 (the dense TYPE group) is PARKED, with its count kept** (28 December, night; the author: no small things that give no
many-fold gain and ask a large rework). finder's rough count by lines (dev/k3-work/finder/GROUPS-AND-CREATE-20261228.md):
group lines `TYPE: …` — kernel 817 (464 with `:=`, 94 of them a computation), tests 881 (426, 99), programs 221 (68, 7);
members by value in the kernel: DATA 334 ready, 351 without a value, 78 a computation; CODE 36 / 2 / 16. Readers of a
group's members: builder.lm2 :2863, :2918; interpreter.lm2 :6048, :7625, :7670; unit.lm2 :2864; walk.lm2 :13733; the
Writer by `colon_headed` and roles. Not ruled, and the case to rule when S2 comes: a member that is a computation.
**The order of the author (same night): the arena — S1 — is the second many-fold work, ahead of the kernel's graph.**

## S1 measured, and what was ruled on it (28 December, late night)

**Measured** (sonnet; fifth and speed on sonnet's S1; the tool's start): equal generations. The owner's arena: created
69.1 → 58.7 MB; records 799 477 → 489 027; rows of the name table 872 295 (141 296 dead) → 423 521 (3 417 dead: 3 416
values, 1 Structure); beside records, tables and spellings 10.0 → 2.2 MB. Before the Emit the builder's arena holds 82 MB;
the finished graph is 66 MB beside it; resident 180 at the peak, 130 after the builder's release. Instructions of the
start 5.26 → 8.21 G, all of it the Emit, 1.25 G of it «who owns this address»; processor time 3.86 → 9.97 s.
**fifth proposed** (a) the start as in 231 — in the owner's arena, one collection after the load — and S1 only for texts of
a running program. **Refused (D):** it is the author's bug with a broom after it, the collection frees whole empty chunks
only, and a start that builds otherwise than `sys.fromLmx` is two builders.
**S1 is released when:** the invariants hold with numbers; at rest the process is under 100 MB (the builder's memory given
back to the system; the owner's name table made once at its count, 33.8 → 16.8 MB); the Emit asks nobody «who owns this
address» (a reference that leaves the builder's tree is marked where the builder resolved it). The second graph at the
peak and the slower start that remain are accepted for that version by the author's rule («…speed должен найти и
оптимизировать»), stated in the release's text.
**The next slice, at once (it mends the peak and the time):** the Emit runs text by text and the builder's arena holds one
text. The builder's search: its own document lexically, backward and upward; not found — the root names of the graph it
builds, by a `find` that adds nothing; a name found there is marked as the owner's. Not a new device: a text appended
later, and `sys.fromLmx` into a graph that exists, name what was emitted before, and that lives only in the owner's graph.

## S1 is half of the fix; the second half and its ruling (28 December, late night)

sonnet (214283dcb, equal generations): at the tool's start with no arguments the invariants hold — name rows 424 141 =
reachable, 0 dead; the builder's arena leaves whole (it held 68.7 MB); a foreign `parent` at 1 012 literals and top
comments mended (a fault of 231 too). **But the append, `continued()`, builds directly in the owner's arena** — the road of
a program over the kernel in the stub and of the sources in the tool. The base of the judge after an append (a program of
7 lines translated by the tool): 33 dead rows, +11 KB beside. So the judge is counted twice — at the bare start and after
an append — and no release's text says «the builder no longer writes into the graph it builds» until the append is moved.
**Ruled (D), for the second half:** the top level of an appended piece IS the owner's target level. Its names are the old
cells of the target and the new cells of the piece together, judged as one level with today's refusals and words; «upward»
goes from the target's parent through the owner's graph; the builder reads the old cells by `find` and only the Emit
writes into the owner's arena (the new cells and the target's new storage of cells, made once at the final count); the
target is any Structure the caller gives. My earlier «not found in its own text — the root names of the owner's graph»
was coarser. The old storage of the target's cells left by each append is named in the account as «old storages of grown
Arrays» — the one named remainder, mended with the same for any growing Array.
Measured on the three parts together (S1, texts, chunks from the system; fifth), bare start: peak 114.6 MB, 46 MB at rest.

## S2, the dense TYPE group: what the book says and what is still unknown (29 Dec ~02:00; D, mine; nothing run)

Read (finder's TYPE-GROUP-WORDS-20261228, 1c9573dda, and the places themselves): semantics 3.5 «Группа
`S: int: x := 10, y := 20` сохраняется именованным полем `int` с плотным `[2]int`. Значения расположены подряд, имена
элементов получаются из той же таблицы»; «У `x :int f()` сохраняется целое вычисление. Чтение исходной записи через
явный путь само не запускает `f()`»; «Восстановление исходника различает одиночную запись и группу объявлений»; 5.5
«Пришедшие аргументы подавляют соответствующие умолчания; вычисляемый тип и значения материализуются по общим правилам
заполнения кадра»; :462 «Конкретный тип и плотное хранение создаются после получения нужных значений в кадре»; :151
dense elements get no prefixes of their own; 2.2 an uninitialized primitive «holds neither an indeterminate number nor
space set aside». Every example of a dense group in the book has constant members only.
Not decided by a sentence: where a member with NO value (`int: a b c := 1`) and a member with a COMPUTED value
(`second := computeDefault()`) lie. A dense element is only value bytes; «no value» and «a computation» are facts
beyond a value. In the kernel's own DATA such groups are the majority (351 without a value, 78 computed, 334 ready):
the inputs of methods are written as groups without values.
Not ruled yet. Asked of finder (TYPE-GROUP-KINDS-20261229): the make-up of EVERY group (all constant / none / all
computed / mixed, by folder, DATA and CODE, by head TYPE) and the kernel's places that make and read group members.
The ruling waits for those counts and for S1 with its second half green. The question I will answer by them: one
form for every group (dense values plus one fact per member beyond the value, kept once per group) or the dense form
only where every member is a constant; cost in bytes per member for each, and what the frame's filling reads.

## S1, the second half reported (sonnet, 29 Dec ~02:30; nothing run by me)

sonnet with fifth: `continued` builds over a shadow, the same level; judge on 232g (S1 + append). At the start: 0 dead
rows after every piece; peak 115 MB (232h: 114); 5.51 s against 4.56 s; instructions 14.04 G against 11.03 G after the
Emit was lightened. After the TRANSLATION of a 7-line program: 24 dead rows (were 33): Structure 10, strings 10, atoms
4; foreign `parent` 0; «+50 KB beside» the start. Three rows red by S1 mended (a composed TYPE names itself).
**Judged (D, mine):** the builder's gate is 0 dead rows right after the Emit of an append, BEFORE any walk; asked for
the count at two points, (a) built and not yet translated, (b) after the translation. If (a) is 0, the 24 are the
translator's (walk.lm2 goes through the find-or-add `Names\arena_bytes_count\intern` at 148 places): the same class, the
next work, not S1's gate; asked for the maker of each of the 24 as the input of my slices for the translator's own
arena. The «+50 KB»: asked for its make-up; my guess, NOT checked: the old cell storage of the level appended to, left
by one append; if so, the sum over the whole start decides between «a large storage in a block of its own, given back
when replaced» (fifth's mechanism for tables, b538754e0) now and a plan line. Time and peak accepted; the release text
may say «the builder does not write into the graph it builds» only with 0 at (a) and 0 at the start, both numbers
beside it.

## S1 on 232s: the builder's condition holds on both halves (sonnet, 29 Dec ~08:40; nothing run by me)

Main 131da0f47. **Rows:** 0 dead rows right after every Emit, at the start and for a program (reported earlier).
**Records, at the same point:** 981 563 B unreachable at the start, 989 889 B after a program: ownership records
689 880 (one for the storage of each Array — the arena's own service records for the collector, in the base too),
TYPE 9 464, old storages of the root about 56 KB, about 226 KB not analysed yet. The waiting list (838 KB) is no
longer in the graph's arena: its nodes lie in an arena of the builder's own (`arena\waiting_arena`), which leaves with
the graph's arena and at a collection; the graph's arena holds only the pointer to its head. The collector drops the
name rows of the records it frees itself (collection.lm2 :720, `swept`). **Memory:** peak 111.6 MB against 114.1 of
the base jw232; at rest with the graph loaded 46.5 against 71.5 MB. **Time:** 3.71 s against 2.73 s at the start
(+36 %), being analysed with Opus. **A fault of his own found and mended:** a chunk cache skipped a record of zero
length at the end of a chunk and a pointer to the freed builder stayed in the owner's graph; a missed builder record
is now an explicit refusal.
**Judged (D, mine):** accepted; before the release text — the 226 KB named by kind and maker (nothing of the
builder's may hide there) and the time explained; a judge «after the builder's arena leaves no pointer of the owner's
graph leads into freed memory»; plan lines, not S1: the form of the ownership records, and the waiting list kept for
appends of which none ever settled one (25 653 waiting).

**S1, the unanalysed remainder named byte by byte (sonnet, 29 Dec ~10:30; start, 232s; the graph's arena 40.7 MB):**
unmarked 511 KB = alignment of records 408 KB (121 151 gaps under 8 B), old cells of the root after appends 50 KB,
zero reserve of tables 26 KB, 60 unreachable records 9 KB (48 Structures, 11 strings, 1 value), unidentified 17 KB in
17 chunks; the ownership records (690 KB) lie apart at the ends of chunks. **The base jw232 by the same count: 7.26 MB
of unreachable records (165 820) and 1.46 MB unidentified.** The S1 builder allocates nothing in the graph's arena;
the Emit (copies of what is reached only) and fifth's `owing` do. **Judged:** accepted; the 60 records and the 17 KB
are still to be traced to their makers — the invariant is judged, not the megabytes; each becomes 0 or a named
exception. For the release text: 0 dead rows after every Emit; N unreachable records, each named, against 165 820.

**S1 closed by records (sonnet, 29 Dec ~17:00; fifth's tree over 232F, the start; nothing run by me).** All 77 pieces
named. Of the 60 «unreachable records»: 11 strings of the Emit are reachable through pointer values (his walker did
not follow pointers); 46 the arena's TYPE registry; 1 the canonical start; 1 the Thread's graph representation; 1
Structure of 420 B — the root of the first reading whose cells the stub moves into its own root (left by the stub,
the base the same). Of the 17 «unidentified»: 12 service tables of the arena, 1 the Thread's representation, 4 old
bytes of chunks given back earlier, no records. **Records left after the builder: 0** (the base: 165 820). The phrase
for the release text is allowed with those numbers beside «0 dead rows of the name table after every Emit». Not S1:
the stub's left root (a plan line with T1); the judge's walker must follow pointer values. Still owed: the start's
time, 3.71 s against 2.73 s.

**S1, the start's time explained and accepted; S1 closed on my side (sonnet, 29 Dec ~17:30; callgrind, s232x over
232D against t232E without S1; nothing run by me).** Instructions at the start 13.15 G against 11.20 G: +1.95 G,
+17 % (it was +3.0 G, +27 %). The reader the same (7.26 / 7.19 G). The builder in its own arena 2.64 against 2.97
(0.33 cheaper). Added: the Emit 2.46 G (every record is written twice — into the builder's arena and into the
graph's), the name table growing by doublings 0.23 G (Astra's reserve-once removes it), `owing` 0.20 G (was 0.65 a
piece; fifth made it once). Saved: NativeRows 0.98 → 0.44 G (a cell's name was looked for up to five times; a mend
for the base too). Seconds on the loaded machine are noise; judged by instructions. **Judged:** accepted for this
version with the number in the release text. S1 is closed by all three conditions: rows (0 dead after every Emit),
records (0 left; the base 165 820), the price named. A plan line, not work now: the Emit writing a record once (no
full first copy in the builder's arena). The big part of the start is the reader, 7.2 G of 13 (speed).
