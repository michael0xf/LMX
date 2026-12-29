# Who builds whose graph: the builder's working data are its own LMX data, and the collector removes them (fable_pc, 28 December 2026; a form, no code)

D, mine, for the form; the correction is the author's. It replaces my wording «a scratch arena of the reading, given back
whole» (ARENA-RECORDS-BY-KIND-20261228.md, line 14 and the section on the drafts); the order of the work there stands.
**Read:** semantics ru 15.6 (:3112-3127) and 15.7 (:3129-3137); DECISIONS :579-583; builder.lm2 :1-40; collection.lm2
:1-30 and what it frees (:413-414); stub.lm2 by its lines on sealing (:83, :286-303); coder's and sonnet's pages of today.
**Not read:** the reader, the stub's `load_graph` whole, thread.lm2, the mail. finder gathers what else is written
(dev/k3-work/finder/WHO-BUILDS-WHOSE-GRAPH-20261228.tsv). **Nothing run.**

## The author's words (28 December, Opus's chat, relayed; slips corrected)

Of the sentence «черновики должны лежать в другой, временной арене … временная арена освобождается целиком»:
«Нет, надо продумать так, чтобы сборщик мусора мог удалить. Так как ядро работает на самом lmx. … КТО ЧЕЙ граф строит? Не
свой же собственный. Бинарник из lmx может строить только чужой граф. Поэтому служебные данные лежат у построителя, и у него
они — нормальные данные Lmx с ссылками. Которые удалит сборщик мусора.»

## What the book says of the collector (semantics 15.6)

- «Значение остаётся живым, пока достижимо от корня Message, активных аргументов, удерживаемых мест, результатов, продолжений
  или явно сохранённых ссылок … Одно присутствие имени в индексе не удерживает значение.»
- «стабильный адрес не даёт недостижимому объекту неограниченной жизни.»
- «В конце каждого хода сначала определяется его исход. Подготовленные исходящие Message публикуются при успехе и
  отбрасываются при неудаче; затем освобождаются завершённые входные и временные корни, после чего собирается арена
  владельца. Это одна локальная последовательность действий. Обычный возврат, переход цикла, retry или пойманный отказ не
  запускают отдельную сборку.»
- «Сбор не обходит чужую изменяемую арену и не требует глобальной блокировки.»
And DECISIONS (26 December): «Имена графа, построенного при исполнении, лежат в арене этого графа. Чтение и печать текста
остаются у служб в их Thread.»

## What the kernel does today, against it

1. **The builder has no Thread.** builder.lm2, its head: «THE LIMIT: the graph of a program is built before any Thread, so a
   method that runs while it is built … declares no local Array: a local Array takes the arena of its Thread, and there is
   none yet … Such a method takes plain memory (`Memory\count_size\allocate`) and frees it». Its working data are not LMX
   data of an actor; part is plain memory, part lies in the arena of the graph it builds.
2. **It builds in the arena of the graph itself, in place:** the reader makes a tree there, the builder replaces a
   declaration by its value where it stands, «other structures keep their original slots». What it no longer needs stays in
   that arena beside the graph (coder: 28.7 MB of 152 at the start).
3. **The collector cannot remove it.** The collection frees whole chunks (collection.lm2 :413-414); a dead record between
   live ones in a chunk stays for ever. And the kernel's arena is sealed at the start and never walked (stub.lm2 :286-303).
So the drafts live «неограниченной жизнью», which the book forbids in so many words.

### The arenas at `sys.fromLmx` in 231 (coder's facts, 28 December; his reading of the code, not checked by me)

1. **The calling Thread's arena:** the reader builds the graph AND its drafts straight in it (reader `state\arena`), the
   builder works there too (l1_graph.lm2 :95-122).
2. **The canonical arena:** owned by the first Thread — the descriptions and the kernel's tables; the others only read it.
3. **The document's scratch arena** (source_document.lm2, chunks of 4096): owned by P0Document, holds the reader's lists,
   freed at `document\close` («the graph holds nothing of the scratch arena»); on a refusal it stays with the caller.
   **This is the arena of a special kind that the author's words refuse:** in the form it is the builder's own arena, with
   the same content and the ordinary rule.
4. The collector of an arena runs only at the end of its Thread's turn (turn.lm2 :197), never while the graph is built.
5. The name rows are weak: the collection keeps a row only where its record is reached, so in a PROGRAM's arena the rows of
   the drafts are unlinked at the next collection — but the memory of a dead record or row is given back only where its
   whole chunk is dead (collection.lm2 :413-414; mac-sonnet measures what the collection frees and costs).
6. The start's drafts never go: the kernel reads its texts into sealed chunks (stub.lm2 :278-300), and the collector does
   not touch what is sealed. 138 377 draft rows, 28.7 MB of 152.

## The form

1. **The builder is an actor like any other** — reader, parser and builder together: a Thread with its own arena. Its
   working data — the lists of open levels, the tree as read, a Frame `:int`, a literal, a word, its stacks — are ordinary
   LMX records of ITS arena, with their TypeRefs, reached by its own references (its frames, its local Arrays) while it
   needs them. No plain memory, no arena of a special kind, no rule of freeing outside the language.
2. **The graph it builds is another's.** A finished record never stays with the builder: the graph leaves it as every
   graph leaves an actor — in a Message, whose arena holds the finished graph and nothing else — and is taken by its
   owner: the kernel's sealed part for the kernel's own texts, R0 for the program, the caller for `sys.fromLmx`, the
   receiver for a letter. The names go with the graph (DECISIONS, 26 December).
3. **The collector removes the rest, by the ordinary rule:** at the end of the builder's turn the outgoing Message is
   published, the turn's roots are released, and the builder's arena is collected. Nothing of that turn is reachable any
   more, so every chunk it took is free. The collector needs no new ability for this: the drafts and the kept graph never
   share a chunk, because they never share an arena.
4. **A text is a turn.** The book runs no collection inside a turn, so the unit that bounds memory is the turn: one text
   read and built, its graph sent, the arena collected. The peak is one text's working data and its graph, not the sum
   over the texts. (speed: the largest text's lists are 37.4 MB today.)
5. **The start.** The binary does not build its own graph. The stub makes the builder's Thread first; the builder reads
   the kernel's texts turn by turn and the finished graphs go into the kernel's sealed part; then the program's, which goes
   to R0; then R0 receives its launch Message. The builder's arena is collected after each text and is empty when R0
   starts.

## The builder is written anew: it CREATES another's graph (the author, my chat, 28 December, after this page)

His words, slips corrected: «Каким образом построитель может класть в арену того, кого он строит, свои данные? Кто такой
этот построитель? Он может быть только сам программой lmx со своей ареной. Тогда никакой проблемы нет — он строит чужой
граф, служебная информация в его графе, уходит вместе с ним или уборщиком мусора. КАК вы умудрились сделать баг, при котором
построитель хранит свои переменные в том графе, который строит?» And to my offer of two ways — to go on rewriting the tree
in place in the builder's own arena and copy the finished graph out, or to write the builder anew: «В общем переделывайте
все.»

**Ruled (D, my reading of his word, not asked again):** the builder is written anew.
- The result of the parse is the builder's own data in its own arena. The book's first paragraph on the graph says the
  same: «Из результата разбора построитель создаёт **чистый граф**» — two things, not one rewritten in place.
- Every finished record is made ONCE, in the arena of the graph's owner (every maker takes the arena as its first input).
  Nothing of the builder's own is ever put there, nothing is replaced in place, and at no moment does a draft exist in the
  owner's arena.
- No copier in the reading. «In place, then the one copier» (what I called (b), and way (i) of the first version of this
  page) is **withdrawn**: it would still build its own graph and then copy it. The copier's fault (21.5 s for 1.16 M
  records) is mended on its own line, for merge, `sys.thread` and the letters.
- For the kernel's own graph road C (plan item 49) is the same form with no parse at all: a table of commands creates the
  finished graph in the sealed part.

**How the bug came about** (told to him; from the code and git): reader and builder were written from their first versions
(14 to 16 December) as procedures of the kernel that work in the arena they are handed, the arena of the graph; they have no
Thread. On 24 December the consequence was written into builder.lm2 as «THE LIMIT» (e9c49862c) and worked around by plain
memory. Astra's architecture page has the same in-place step (03-KERNEL-3-ARCHITECTURE.ru.md :62) beside a `SyntaxGraph`
of constructors that nothing but a test calls (:28, :163). My part: on 24 December I applied «the kernel is actors» to R0
and the stub and never to the builder; on the 28th I proposed a scratch arena.

**Next:** the design of the new builder, one page with slices and judges, after the draft is read (`SyntaxGraph`; the
architecture's order of completion, steps 1 and 2), the entries of the reader and the builder, the stub's load, the making
of a Thread, and finder's list. No code of the reading before it.

## What must be true before code of the reading

- the names are a table (fifth) and the fillers are gone (sonnet): the builder's arena then holds what the reading really
  needs;
- what the new builder makes in the owner's arena beside the graph is named and ruled: type_rows, reserves, modifiers,
  TYPE descriptions of the text, cells that wait for a Model;
- the builder's «THE LIMIT» is lifted: it runs in a Thread, and its local Arrays are local Arrays;
- a collection of an arena with no reachable record is shown to free every chunk (a row).

## Not ruled here

- Whether `sys.fromLmx` called by a program is served by a letter to the builder's Thread or by a call that works in the
  builder's arena. The form is the same either way: the drafts are not in the caller's arena. finder's list first.
- The cells that wait for a Model across texts (`arena_root_from`): they are the builder's knowledge of what it has sent;
  how it keeps that between turns is a design point of its own.

## The collector of 230, read by mac-sonnet (dev/k3-work/mac-sonnet/COLLECTOR-20261228.md, 6f638a36a; by the text, part 1)

The collection runs only at the end of a turn; the stack of a running method is not walked; only whole empty chunks are
freed and there is no free list; the walk does not go through a sealed record; a name does not hold a value. So the
form above asks nothing new of it: an arena whose turn has ended with nothing reachable gives back every chunk. Its cost
and a probe of `sys.fromLmx` follow on his page.

## The collection measured (mac-sonnet, COLLECTOR-20261228.md, 40d1c378f; kernel 230)

1. **Nothing alive:** the collection of 10 thousand, 100 thousand and 1 million records costs 11, 12 and 24 microseconds;
   one chunk of 8 KB stays (the arena's root) of 7, 11 and 16; the dead is not walked. So an arena that a builder leaves
   with nothing reachable is given back for nothing.
2. **One live record in each chunk:** EVERYTHING is held — 1.04, 16.8 and 100.7 MB for 7, 11 and 16 records. This is what
   a program pays today for keeping a graph that was read into its own arena beside the drafts.
3. A text of 1 MB read by `sys.fromLmx` takes 57 MB of the arena; released and collected, 8 KB stay.
4. The collection of 230 is quadratic in what is alive (100 thousand records with nine tenths alive: 20 s for 38 ms),
   from the hash of the set of the walk; Opus has the mend in work.

**What row 2 says beyond the builder (D, proposed to Opus, not ruled):** the chunks of an arena grow by doubling, so one
live record can hold half of all the arena ever asked for — for ANY actor, not only one that reads a text. The book's
«стабильный адрес не даёт недостижимому объекту неограниченной жизни» wants a bound on what a live record can hold: chunks
of one modest size (a large request takes a chunk of its own) bound it by that size with no new mechanism; room reused
inside a chunk is a larger step and only if a measure asks for it.

**How the chunks grow** (mac-sonnet, arena.lm2 of be5e0b91d): the first chunk has the arena's `chunk_size` (4096 for a
program's root, stub.lm2 :374; a child takes its parent's); each next ordinary chunk is twice the last (:122-133), up to
16 MiB (:69-70); a request that does not fit the arena's own size takes a chunk of exactly its size and does not take part
in the growth (:102, :156). So one live record can hold 16 MiB, and half of all that was asked while the whole is under
32 MiB. His probe with chunks of one size, 64 KiB, is in the queue: one live record, sixteen, one a chunk.

**Chunks of one size, measured (mac-sonnet, COLLECTOR-20261228.md, 6487aaead; the cap turned in a copy, the kernel
untouched).** One live record after a turn: doubling holds 0.53, 8.4 and 16.8 MB of 1, 16.8 and 100.7 MB; chunks of
64 KiB hold 0.13 MB. Sixteen live records spread evenly: doubling holds 1.02, 16.5 and 94 MB — nearly all; chunks of
64 KiB hold 0.98, 1.1 and 1.1 MB. One live record in every chunk: all, either way. The collection of 1 465 chunks costs
0.5 ms.
**RULED (D), 28 December:** an arena's chunks have ONE size and do not grow by doubling; a request larger than the size
takes a chunk of exactly its own (as today). The size is the arena's own `chunk_size`, which exists already — by the
author's word of the same evening on the wait's period, «это настройка каждого актора, как и всё остальное» — with a
default of 64 KiB. What a live record can hold is then bounded by that size, and the chunks' unused room (31 MB at the
start today, speed) by one chunk an arena. Judges: mac-sonnet's three rows on the kernel itself; the start's time and the
whole table's beside the last; speed's «unused room».

**What the process gives back when an arena ends** (mac-sonnet, macOS, an arena of 100 MB, resident by `ps`): by `free`
NOTHING at any chunk size — doubling to 16 MiB: 117 MB held, 117 after; chunks of 64 KiB: 105 → 105; of 256 KiB:
105 → 105. Chunks taken by `mmap` and given back by `munmap`: everything returns, 2.4 to 2.5 MB stay, at any of the three
sizes. Linux (glibc) and Windows (VirtualAlloc) are being probed by helper.
**RULED (D), 28 December, night:** the chunks of an arena are taken from the system and given back to it directly — `mmap`
and `munmap`, `VirtualAlloc` and `VirtualFree` on Windows — not through the C heap. The size of a chunk bounds what a live
record holds; only this returns memory to the system, and the approved limit says «nothing freed stays with the process».
The default of 64 KiB stands: it is a whole number of pages everywhere and is the granularity of `VirtualAlloc`. The two
calls are one small pair in the platform layer, on L2 by the C libraries. Judges: helper's probe on Linux and Windows; the
start's time beside the last (one call of the system a chunk).

**CORRECTED the same night after Opus's question (every Message has an arena of its own, thousands a second):** «64 KiB
for every arena» was wrong. (1) An arena's FIRST chunk has the size of what is known at its making — a letter's content, a
child's copied graph; the default of 64 KiB is for the chunks that follow in an arena that grows by itself. A thousand
queued letters of 200 bytes are 200 KB, not 64 MB. (2) Where a chunk comes from is decided by its size: of the default
size or larger — from the system directly; smaller — from the C heap, which answers in tens of nanoseconds and uses the
block again at once; what stays after a burst is bounded by the small blocks alive at the peak, and that bound is
measured. (3) No empty chunks kept by a lane (64 to 128 KiB an actor, idle too), no pool shared by lanes (a lock outside
the mail). Judges (mac-sonnet): letters a second before and after; resident after a burst of ten thousand letters and
after it drains; the same for one-turn Threads; a thousand letters lying queued.

## The same class at the other services (28 December, night) — judged from finder's list and speed's account

The author: «Арена не должна быть мусоркой, как и таблица имён.» «Эти две вещи плохи не столько тем, что жрут память,
сколько тем, что это жестокие баги архитектуры.» **Read:** finder's WHOSE-ARENA-20261228 (2bbc82bad); walk.lm2 :21-34 (the
state's open), the callees of walk.lm2's `…(arena` creators by count; unit.lm2 :36; tool.lm2 :1828-1838; speed's account of
the kernel translating itself (f11806491). **Not read:** the 12 `Graph\arena_parent_count\create` of walk.lm2 one by one,
the interpreter's 19. **Nothing run.**

| Service | Where its working data lie today | Verdict |
| --- | --- | --- |
| The reader and the builder | in the arena of the graph they build | the fault the author found; S1 |
| **The translator** (Walk, Unit) | its state is a C-heap struct (walk.lm2 :26); its table of signs and list of operations are made in the arena it is given (:30-34); that arena is the one the program's graph was read into — the tool opens ONE arena, `own`, for the recipe, the texts, the graph and the translation (tool.lm2 :127, :332, :1834; unit.lm2 :36); no arena is opened in walk.lm2 or unit.lm2. At the peak of the kernel translating itself that arena holds, beside the graph, 53 MB of text records (literals and the printed C) | **the same fault**: a service's working data and its product in the graph it works on |
| Every lookup by a spelling | `Names\arena_bytes_count\intern(arena …)` — find OR ADD — 148 places in walk.lm2, 62 in interpreter.lm2: asking for a name that is not there adds its spelling to the arena asked (sonnet: 137 new spellings at the start) | **a fault**: a lookup writes |
| The interpreter | works in the arena of the actor it runs, which it is (an interpreted actor is a clone of the interpreter) | lawful, the lookups apart |
| The printer (`sys.toLmx`) | writes into the arena its caller gives | lawful: the text is the caller's value |
| The copier | opens a scratch arena of its own (graph_transfer.lm2 :1193, :1230, :1256) | lawful |

**Invariants (the judges):** (1) a lookup adds nothing to the arena it asks — the number of spellings of an arena before and
after a translation of its graph is the same; (2) after a translation the arena of the translated graph holds what it held
before; the translator's working data and the C it printed lie in the translator's own arena and leave with it.
**Form, the same as the builder's:** the translator is given TWO arenas — the graph's, which it only reads, and its own,
where everything it makes is made; a lookup uses a `find` that does not add. **Order:** the lookups — mechanical, right
after S1 (with «the reads that allocate», which they are); the translator's own arena — the next work of this kind after
S1, its slices to be cut when S1 is green.

## The translator's own arena: the slices (29 December ~03:30; D, mine; nothing run)

**Input.** sonnet's judge on 232r (S1 with the second half): right after every Emit 0 dead rows of the name table, at
the start and for a program; after the TRANSLATION of a 7-line program 18 437 dead records (Structure 5 825, values
5 573, atoms 7 027, strings 12). Their makers, by his counter: the translator reads its own unit back by the Reader
into the owner's arena (translator.lm2 :263, :277, :373 — read by me: `Reader\arena_source_count\read(arena …)` and
`Builder\arena_root\graph(arena …)` on the declarations and the methods of the unit the walk wrote), about 12 900 atoms
and values; the settle after that reading, about 4 100 Structures; `Operations` prefix/infix, about 1 270; and 24 rows
left when the tool cuts the cells of its program file off its OWN root (tool.lm2 :1881, `onto\length := items`; not
read by me). The book, semantics ru :239 (finder, TRANSLATOR-AS-THREAD-WORDS-20261228, 8b178007f): «Транслятор и
интерпретатор работают в отдельных L3 Thread и используют общие для процесса таблицы типов… До передачи графа на
компиляцию должны быть доступны описания, на которые ссылаются его готовые записи.» The contract, ARRAY_STORAGE.en.md
:243: a Thread's own arena is «the only arena that a Thread writes or whose tables it reads».

**The form.** A translation is given two arenas: the graph's, which it only reads, and its own (`work`), opened by the
caller for this translation and given back whole when the result is out. Everything the translator makes is made in
`work`. Only the result outlives it, and it is made once, where the caller says (for the tool: the file). This is the
shape a translator Thread of its own will have (its arena is `work`, the graph handed for compilation is read); the
Thread and its letters are NOT designed here — the mail's tools come first, by the author's order.

**Slices, each a part with numbers of its own:**
- **T0, lookups do not write.** `find` beside `Names\arena_bytes_count\intern`, sharing the walk of the chain of
  contexts; the places that only look up (haiku's and finder's catalogue, dev/k3-work/haiku/intern-places: 70 look up,
  125 create, 39 unclear to be decided one by one) call `find`. Judge: the count of spellings of the graph's arena is
  the same before and after a translation and after an interpreted run. Mechanical: haiku or helper.
- **T1, the program's graph in an arena of its own.** The tool stops building the program onto its own root and
  cutting it off: the builder's Emit is aimed at an arena opened for that program, the tool keeps a reference. Judge:
  the tool's root, its count of cells and its name table are the same before and after a translation; the 24 rows are
  gone. No «forget the names of what was cut» in the tool: that would be a special case; whether the collector drops
  the name rows of the records it frees is asked of sonnet, and if it does not, that is one line in the collector.
- **T2, the translator's working graph in `work`.** The methods of `Translator` that read the unit back and build it
  (:240-300, :362-380) and what settles it take `work` for everything they make; the signs table and the list of
  operations of the walk's state (walk.lm2 :30-34) and `Operations` prefix/infix are made in `work`. Judge: after a
  translation the graph's arena has the bytes allocated, the records and the rows it had before, to the byte; `work`
  is given back whole (with the chunks taken from the system the resident memory returns).
- **T3, the product.** The printed C and the text records of literals (53 MB of the graph's arena at the peak of the
  kernel translating itself, speed's account) are made in `work`, or go to the file as they are printed; the result is
  made once where the caller says. Judge: the peak of the kernel translating itself, and the rest after it.
**Order:** T0 and T1 side by side at once; T2; T3. T0 and T1 do not wait for T2.
**Not decided here:** whether reading the unit back is needed at all (it is the translator's check of its own text;
its cost is to be measured before anyone removes it); the translator as a Thread of its own with the graph handed by a
letter.

**T1, the question of the root (fifth through Opus, 29 Dec ~04:00; D, mine; nothing run).** The kernel's root cells
(about 760) have `parent` = the tool's root, and the walk climbs by `parent` to the root at about a hundred places;
with the program in an arena of its own there are two roots. fifth's (a): set those cells' parent to the program's
root for the time of the translation and put it back. **Refused as the form:** it writes into a graph the translation
only reads; it makes a foreign parent (kernel's arena → program's arena; S1's judge shows 0); it needs an undo on
every failure path; a translation in a running program (sys.translate, sys.fromLmx, registration) cannot do it while
another Thread walks those cells. It may finish as a trial that measures T1's judges and cost, «trial, not laid».
**The form (Opus's (c), taken):** the program's root has parent 0 (semantics, #null-parent); the kernel's cells keep
their parent; the two roots are one level by the chain of contexts the arena already carries (fifth's «behind», the
chain `find` walks, the order of the Emit's append). A pair of methods answers it in one place: «the root of this
cell as this unit sees it» (a top that is the unit's root or a root behind it in the chain answers the unit's root)
and «is this cell of the top level»; the climbs call them. Cost: one or two address comparisons at the end of a climb
made anyway. The places that ENUMERATE the root's cells are judged one by one by fifth (the unit's own cells, or the
whole level in the chain's order). Work: fifth the pair, five climbs as the pattern, the enumerating places; finder
the list of climbs; haiku or helper the rest. Judges: T1's, foreign parents 0 after a translation, the whole table,
byte-equal C of program rows.

**T1, the class of «the child is mine if child\parent = node» (fifth, 29 Dec ~11:30; D, mine; nothing run).** With
nobody's parent changed, 63 of 116 programs that reach the kernel refused («имя не объявлено: Thread.ref_lmx»):
`Builder\arena_package_to_ref_lmx\reached` climbed from a kernel module while parent != top, and a kernel cell in the
program's root has the tool's root as parent. He mends it by top_level; but about forty checks of that kind stand in
walk, builder, unit, interpreter, writer, graph_transfer, stub, literal, operations. He asked for a third method,
«the parent of a cell as this program sees it». **Refused:** a kernel cell in the program's root IS a reference — the
program does not own the kernel's Structures — and `child\parent = node` is the kernel's one way to tell containment
from a reference; a helper that hid it would make every owner's question (writer, copier, printer) say the program
owns the kernel: the old fault back. **The form:** the forty ask two questions. Q1, the LEVEL (top level as the unit
sees it; where a climb ends; is the name declared here): his existing pair; these change. Q2, OWNERSHIP (walk in as
mine, write out, copy, collect): stays, «a reference» is right; a place that then fails says what it really needs. A
climb FROM a kernel cell is the pair's first method. Work: finder lists every comparison of a parent with a node and
what each branch does; fifth marks Q1/Q2; haiku or helper convert Q1; the rest to me. Judges added to T1's: the 116
pass; no copy of a kernel Structure in the program's arena after a translation and a run; the written own-start
product holds none it did not hold; `sys.toLmx` of the program's root byte-equal with the base. Note: the program's
root keeps the kernel's 760 reference cells in position only because compiled code reads kernel places by position;
speed's half (the ready pointer of a written path) lets the shadow hold what the program uses.

**T1, fifth's verdict page and the three places he left to me (29 Dec ~13:30; D, mine; nothing run).**
dev/k3-work/fifth/t1/VERDICT-ROOTS.md: finder's lists (ROOT-CLIMBS-232.tsv 279 lines, ROOT-CELLS-232.tsv 99,
PARENT-NODE-232F.tsv); 12 climbs turned; the 99 enumerations of the root's cells unchanged (the program's root holds
the kernel's cells first, at the same indices, their parent the tool's root); Q1 turned at 5 places (helper), Q1 by
meaning without change at about a dozen, Q2 kept at about twenty. **His three «neither plainly» — all Q1:**
(1) walk `declared_below`, `declared_else`, `owned`: what the unit can see, asked to choose the words of a refusal;
at the top step they go into every cell of the level, the kernel's by reference included. (2) walk
`name_to_int\reads`, `given` and `reaches`: «is the called method a member of the level whose places I hand it»; a
kernel method in the root reads the root's kernel places, which the program's root holds at the same indices.
(3) walk `passed` and `spot`: `passed` as (2); `spot` decides whether the unit records the code of a method it met —
the product needs the code of the kernel methods the program uses; recording C reads the kernel's graph and takes no
record. Q2 is about owning the RECORD (walking in as mine to write the graph, to copy, to collect). **The test that
decides:** T1 changes where the program's graph lies, not what the translator gives — the C of every program row
byte-equal with the base and every refusal by the same words; with the three ownership judges.
