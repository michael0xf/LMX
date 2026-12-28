# What lies in the arena, kind by kind: the sentence of the books, or it goes (fable_pc, 28 December 2026; grows as the counts come)

D, mine, for every verdict; the order is the author's. **Read:** records.lm2 :7-58, :78-122, :127-222 (the makers of a value
record, of a Structure, of a row); names.lm2 :40-130, :1176-1214; layout.lm2 :43-52, :123-131, :448-455; the books' lines
quoted below; the contract kernel-implementation.en.md :197-213, :283-293; coder's inventory
(dev/k3-work/coder/TABLES-A-STRUCTURE-A-ROW-20261228.md); speed's and Opus's figures as sent to me. **Not read:** the reader
and the builder (who makes what for a cell); speed's full account and sonnet's account from the book upwards are not in yet.
**Nothing run.** A line marked «count awaited» has no verdict yet.

## The author's words (28 December, Opus's chat, relayed; slips corrected)

«address → name это таблица!» · «В памяти в арене лежит {type value}» · «Весь мусор из памяти убрать и пока этого не сделаете,
пожалуйста, не продолжайте разработку!» · «Убирайте и тщательно исследуйте всё остальное. Нет ли там ещё мусора. Потому что
в 10 раз — тоже подозрительно много. Пока не сократить до минимума — нет смысла работать, ядро бракованное и нерабочее».

## THE KERNEL'S GRAPH IS NEEDED IN NO APPLICATION (the author, 28 December, late evening, my chat) — read this first

His words, slips corrected: «Всё или ничего относилось к либам, а не к графу, но это не важно, или точней важно, но вопрос
в другом, так как это вы поняли. Граф ядра не нужен и в приложении полном. То есть приложение полное — это компактная сборка
+ все графы всех программ, если их загрузить. Запишите это всё.»

- «Всё или ничего» of 26 December is about which LIBRARIES a product is built with. It never chose a mode of the kernel's
  graph; that was my reading (memory note of 26 December, marked there as mine), and Opus's and fifth's work followed it.
- The kernel's own graph is in memory in NO application, the full one included. A full application is the compact build
  and the graphs of the programs that are loaded.
- So every number on this page that measures «the start of the tool» measures a thing that should not be there at all:
  152.6 MB today, 27.8 MB by the book's forms — the right number for the kernel's graph at a start is 0, and what remains
  is the native part (2.2 MB measured on a gcc build of the tree of 231: 2.03 MB of code, 0.14 MB of data) and the graphs
  of the programs.
- The forms ruled on this page stay: they are the forms of every graph, a program's first of all. What changes is the
  target and one part of the order: the tool must start with no graph of the kernel; road C (plan item 49, a table of
  commands that builds the kernel's graph at the start) has no purpose any more; the contract's sentence that the kernel's
  binary «in its full mode» builds its whole graph (kernel-implementation.en.md :153-161) is to be mended.
- **The author to Astra-2, the same evening** (docs/DECISIONS.md#no-kernel-graph-in-memory, acd24825b): «Запиши правило для
  компактной сборки: граф пакуем только загрузчика. Граф ядра по новому правилу … не хранится никогда в памяти и,
  соответственно, не поставляется ни с какими сборками. В полную сборку также не входит граф ядра, он только в git.» The
  contract says it at #start-modes, both editions, with the present kernel's two modes written apart as a state of
  transition (read by me in place). So the text beside a product holds no item of the kernel, and a build of a product
  from the kernel's text is a developer's work on the Git tree, never a delivered application's.
- **To be found before any design (not ruled):** who reads the kernel's graph at run today — the tool's walk of the kernel's
  methods for a product, the interpreter's finding of a kernel method, the binding of native rows by the kernel's nodes
  (stub.lm2 :292-296), `sys.native`, the debugger — each with what it really needs of it (a name, a signature, an entry).

## THE LIMITS, APPROVED BY THE AUTHOR (28 December, night, my chat)

His words, slips corrected: «Спасибо, утверждаете это правило. Астра постепенно добавляет приложений, которые полную сборку
слегка увеличивают — это понятно.»
1. **The full application started, nothing opened: not above 25 MB of process memory.** Today: the published terminal
   Commander 229-r2 on Windows, file 9.0 MB — 181 MB at rest, 190 at the peak, 2.3 s of CPU to start (Opus, 28 December);
   the text beside it is 7.3 MB, mostly the kernel's. To be confirmed by a build; it grows a little as applications are
   added to the full build, which he accepts.
2. Started, no program's graph loaded: live data in the arenas up to 1 MB; the process = the binary + 4 MB.
3. Each loaded graph: no more than 4 bytes of live memory for a byte of its source.
4. While a text is loaded: for that time no more than as much again, given back to the system after.
5. The process above the live data: the binary, about 2 MB of the C runtime and stacks, one chunk an arena; nothing freed
   stays with the process.
Every release is checked by these; speed's account by kind is the judge.

## The author's measure of the whole (28 December, evening, my chat): the graph is not much larger than its source

«Бинарник + Граф в памяти, а последний не сильно больше исходника.» And he asked the width of `size_t` and of a pointer on
Windows: 8 bytes each in a 64-bit build (ours); `long` there is 4.

**What that measure says of us** (my count of the files; the rest from the accounts above):
- the kernel's source: 104 files, **7.6 MB** (4.2 MB without comment lines and indentation; 490 thousand words);
- the graph of the start today: 152.6 MB live — **twenty times** the source;
- the «floor» I gave, about 37 MB by today's forms of record — still **five times** the source. So that floor is not his
  measure, and I had named it as the goal.
- Why five times even when clean: 781 thousand cells for 7.6 MB of text is about 10 bytes of text a cell, and a cell costs
  about 47 bytes of memory on a machine of 8-byte addresses — a slot of 8; a record with its TypeRef of 8 and a value, or
  a Structure's TypeRef and header of 32; an entry of the name table of 16.

**The count by the book over the whole graph** (mac-numbers, dev/k3-work/mac-numbers/BOOK-FLOOR-20261228.md, 551fe815d
and 1bc427697; the five small texts agree with sonnet's to the byte): **27.8 to 35.4 MB** against 152.6 — 4.3 to 5.5 times,
not ten; against the source 3.7 to 4.7 times. The two bounds differ in one thing: whether a bare word has a record and a
name of its own. By kind, the upper bound: Structures with a head 295 100 cells, 14.5 MB and as many names; bare words
311 448 cells (places of a method 135 901, steps of a path 70 454, words of the language 42 192, outer names 44 522, names
of TYPE 18 379), 2.5 MB and as many names; Structures without a name 55 897; comments 9 951; declarations 21 170; number
literals 62 831; 9 470 distinct spellings.

**RULED (D), 28 December: a bare word is ONE record for its spelling in a context; the occurrence is the slot.**
- The book: semantics :105 — «**Link** — упоминание структуры по имени, атом `Struct` в тексте; своей ячейки у него нет»;
  :2417 — «Если два слота содержат один адрес, таблица имён вернёт для них одно имя. Чтобы выбрать одно из вхождений, нужна
  содержащая структура, а при неоднозначности ещё и номер вхождения»; :217 — «В `Numbers: 7 7` два вхождения имеют одно
  имя `7`». The author: «Имена переиспользуются, не размножать одинаковые!»
- What said otherwise is the contract's :210 and records.lm2 :676 («Distinct source atoms need distinct value addresses»):
  its reason holds between different names only. Narrowed: a DECLARATION without a value keeps its own record.
- Nothing writes into a word's record: `S\x := value` writes into a declared place, a store by index replaces the address
  in the slot (:2206-2208). A mark of a modifier belongs to an object or a declaration, never to a bare word.
- The work is in the kernel's habits: whatever is kept «by the address of a cell» for a word is kept by the slot; the
  line of a refusal; `sys.indexof` with one word twice under one owner. Lists and rows asked before the code.
- 311 448 records and as many entries go: the lower bound, 27.8 MB. Into the Emit of the new builder from its first day.
- **What breaks, read by sonnet** (dev/k3-work/sonnet/ADDRESS-OF-A-WORD-20261228.md, fd608dd55): two places only.
  `sys.indexof(field parent)` (records.lm2 :463, interpreter :5613) counts every cell that holds the address, so a word
  twice under one owner gives «does not stand once» — the right answer by :2417, its words to name the form with the
  occurrence number; a count of who calls it so. `ask` (exchange.lm2 :301, :427) renames the record of the last actual:
  it must be the letter's own record — no other name is bound to a word's record. The rest goes by the slot, by the
  Structure or by the line; refusals take no line from the graph.
- The free number literals are the same rule (key: TYPE and spelling), a step later, after a row showing that nothing
  writes into a free literal's record by a path of its name.
- The heads of Structures keep their names: each is the name of its own record.

## The measure

A value is `{type value}`. A Structure has its header. A name is a row of a table. Whatever else lies in the arena needs a
sentence of the books — not of the contract, which is ours — or goes.

## What the books give

Read by me in place; found by finder's list dev/k3-work/finder/BOOK-MEMORY-SENTENCES-20261228.tsv (ae5710d3c: 1 154
sentences chosen by words, noisy; I read its kinds 4, 5 and 11 whole; the English pairs are not matched there).
- The graph: semantics ru :58 — в графе «сохраняются структуры и типизированные примитивные листья».
- A leaf: :111 — «TypeRef расположен непосредственно перед `value`. Примитивный лист сам не является Structure.»; :365 —
  «Примитив хранится непосредственно как тип и значение; у неинициализированного примитива есть тип, но нет байтов значения».
- No value yet: :133 — «Запись в графе содержит только TypeRef на каноническое описание отсутствующего значения `int` и
  **ноль байтов значения**».
- A number in an expression: :213 — «Значение записи парсера с типом `literal_spelling` указывает на полный текст с
  основанием и суффиксом»; :217 — «Свободный атом числа имеет собственное имя — полное написание».
- A place of a known TYPE: :215 — «построитель читает исходное написание по правилам допуска и создаёт запись значения
  этого места».
- A link: :105 — «упоминание структуры по имени, атом `Struct` в тексте; своей ячейки у него нет».
- The writing is not kept: grammar ru :998, :1677 — «способ записи, он не сохраняется».
- Modifiers: :1653 — «Для каждого модификатора арена хранит только отмеченные адреса — true; отсутствие означает false.
  Модификаторы не добавляются к TypeRef и не создают комбинаций типов. Записанные формы сохраняются в графе».

- A value: semantics ru :298 — «…именованную запись `{int 10}` непосредственно под S … Имя `x` находится в таблице
  `address → name` арены. В `storage` S находится указатель на значение; промежуточного поля `int` нет.»; :320 — «содержащий
  слот ссылается на запись инициализированного int в арене, а таблица имён связывает count с адресом value этой записи».
- A Structure: :2391 — «три первичных поля» (`parent`, `length`, `storage`), and no more: «не открывает сведения о типе и
  форме, запись вместимости или нативную таблицу и не создаёт дополнительный дескриптор массива»; :2417 — «**Слот** — место в
  хранилище структуры, где записан адрес значения».
- Names: grammar ru :136 — «Все имена, включая имена элементов плотной группы, хранятся в таблице `address → name` арены»;
  semantics :284 — «**Interning** хранит одинаковые написания одной общей строкой в таблице имён».
- A dense group: guide ru :40 — «группа int — плотным `[2]int`, где α и β названы через общую таблицу».
- The native descriptor: semantics :4047 — «Служебная таблица арены сопоставляет адресам Structure эти дескрипторы …
  Таблица является данными LMX».

## The kinds

Figures: the tool's start, all live arena memory — **152.6 MB asked in 3 510 814 allocations** (speed's full account,
dev/k3-work/speed/account/README.md, the tree of 231; resident 207 MB with the Reader's 47 MB given back to the heap; the
chunks' unused room 31 MB). Rows by coder on the tool of 230. The graph has 781 thousand cells by coder's count.

| Kind (speed) | Allocations | MB | Over |
| --- | ---: | ---: | --- |
| name rows of 88 bytes | 876 160 | 77.1 | all of it |
| name tables of pairs (2^21 places) | ~17 | 34.1 | ~20 |
| Structures: header and storage | 1 018 767 | 24.6 | not split yet |
| fillers: an `absent` record of 8 bytes for every new field | 990 408 | 7.9 | ~8 |
| values, literal texts and their type records | ~572 000 | ~8 | not split yet |
| the builder's root rows; the kernel's tables; the rest | ~35 000 | ~1.3 | — |

Of the 876 thousand names (coder): 714 220 name records that cells hold, 13 092 the strings themselves, 137 802 dead drafts
of declarations. **From the book upwards** (sonnet, dev/k3-work/sonnet/GRAPH-BY-THE-BOOK-20261228.md, five small texts by
`sys.fromLmx`, every allocation caught by gdb): `x :int 5` needs about 100 bytes by the book and the kernel makes 661 in 19
allocations, of which 60 stay in the graph; five name rows where one is asked.

| # | What lies there | Today | The sentence | Verdict; what stands in its place |
| --- | --- | --- | --- | --- |
| 1 | A value record: TypeRef, then the value | values and texts about 8 MB in 572 thousand allocations | semantics :298, :320, :111 | **Stays.** The «three allocations a cell» are answered: lines 14, 16 and 17 |
| 2 | A Structure: TypeRef, the header of three fields, a storage of slots | Structures 6.6 MB | :2391, :2417 | **Stays.** Nothing beside the three fields |
| 3 | An Array: the same header, dense storage | in 1 and 2 | :2391; guide :40 | **Stays.** No second descriptor, no capacity in the header |
| 4 | Canonical strings: one for a spelling; each an ordinary `[]char` (TypeRef, header, storage) | 13 092 strings, about 0.5 MB | :284, :286; 3.4 — «Ключом здесь служат длина и байты значения `[]char`» | **Stays,** and stays a `[]char`: a name is handed to a program as one. One for a spelling **in a context** (:286, «При переносе графа написания имён интернируются в принимающем контексте»): the kernel's sealed part serves every actor, an actor's own word lies once in its arena. The contract's «на процесс» is mended to say so (mac-opus). The author, 28 December: «это таблица address → address name. Имена переиспользуются, не размножать одинаковые!» |
| 5 | A row of the names relation: a Structure of 88 bytes with two boxed pointers, chained by `next` | 851 000 to 865 000 rows, 75 MB | none | **Goes.** An entry of the table: two addresses (NAME-TABLE-FORM-20261228.md; fifth) |
| 6 | The address index of names: `KernelNameIndex` and its slots, raw bytes of the arena | 33.6 MB (2^21 places of 16 bytes) | grammar :136 names a TABLE | **Becomes the table itself:** an ordinary Structure with a dense Array of rows. And see «the sealed table» below: 33.6 MB for 13.8 MB of pairs |
| 7 | More names than the graph asks: a row for the spelling's index, a row for the reader's temporary atom, a row for a literal by its spelling, a row `:int` for the declaration's Structure, a second row when the builder names the record again (sonnet, with the makers: names.lm2 :146, :1052; reader.lm2 :326, :395, :3484, :3498; builder.lm2 :2161) | five rows for `x :int 5` where one is asked | a name belongs to a value's address (:298); one string for a spelling (:284) | **All but one go:** one entry for an address (a new bind replaces the name); the index by text is a table of the canonical strings with no rows; the reader's names leave with its drafts (line 14) |
| 8 | Rows of `native`: a row of 88 bytes beside each descriptor | 3 342 × 144 bytes | :4047 names a table and a descriptor | **The row goes,** the descriptor stays (mac-opus) |
| 9 | Rows of TYPE, of conversions, of common TYPEs | 111, 4 and 7 rows, 64 to 220 bytes each | the conversion table of an actor (guide :1712) | **Become dense rows** of one module (coder) |
| 10 | Sets of modifiers | 0 rows; not connected | semantics :1653 — «арена хранит только отмеченные адреса — true»; the rules of 14 December :120 | **A table with a row of one cell** (mac-opus, 86bbf67a9, not built yet). The connection is a debt for the plan: the mark is read by the word over the node today in builder, calls, graph_transfer, interpreter, l1_emit_decl, l1_emit_fn (mac-finder, dev/k3-work/mac-finder/MODIFIER-LISTS-CALLERS.md) |
| 11 | Reserves of dynamic Arrays | 0 rows | :2391 names «запись вместимости» as something the header does not hold | **A table** (Array address, capacity) |
| 12 | The reader's lists of open levels | 31 MB asked at the start (my measure of 27 December); Opus: 46 MB more held at the reading | none: no part of the graph | **Lawful only as memory of the reading that is given back when the text is read.** Count awaited: what of it is still held after `load_graph` |
| 13 | The arena's own bookkeeping: chunks, the index of ownership | count awaited | none; it is the allocator's, not a record | To be counted and named; anything of it that is asked for each record goes |
| 14 | Drafts of the reading left in the arena of the graph: for `x :int 5` the reader's Frame `:int [5]`, the record of the literal `5` and the record of the word `x`, beside the value `{int 5}` that the builder makes | 137 802 named records of 865 114 are held by no cell (coder, dev/k3-work/coder/BUILDER-RECORDS-20261228.md); the unnamed ones are not counted yet | none; :215 and :298 say the value record stands there and «промежуточного поля `int` нет» | **Go.** The form: the arena of a graph holds the graph and nothing of how it was read; reading and building go in the scratch arena of the reading, the one copier puts the reachable graph into the arena of its owner (coder's road (b)). First a measure with no change of the kernel: the loaded graph copied by GraphTransfer into a fresh arena — the difference is the garbage of every kind |
| 15 | A comment: a kept cell whose head is `#` | a record named `#` | :318, :2380 — a comment is kept and counted as a field; grammar :130 — «Голова хранится отдельно от полей тела» | **Stays as every head is kept:** one entry of the table. No name of its own beside the head |
| 16 | Fillers: `Graph\arena_parent_count\create` (graph.lm2 :23) gives every field of a new Structure its own `absent` record of 8 bytes, overwritten at once | 990 408 records, 7.9 MB | none | **Go.** A field holds 0 until it is set; no shared «empty» record either (two names would meet on one address; records.lm2 :676, contract :210). A place WRITTEN without a value keeps its own record of a TypeRef alone (:133), made where it is left. sonnet, four points agreed |
| 17 | The reader's second graph: the reader makes Structures of its own (reader.lm2 :298, :361, :392, :625), the builder makes the graph, the first stays in the arena; two literals of 12 bytes for one number (numbers.lm2 :66, types.lm2 :1307, literal.lm2 :664) | part of the Structures' 24.6 MB: not split yet | none | **Goes** with line 14: the same form |
| 18 | **A group of a TYPE is not dense.** `int: a := 1, b := 2` lies as a Structure `int` of two Structures `:=`: 224 bytes kept where the book's form is 80 | count awaited (sonnet: groups by case, and who reads them) | semantics 3.5, :300 — «сохраняется именованным полем `int` с плотным `[2]int`. Значения расположены подряд, имена элементов получаются из той же таблицы»; grammar :134; the author, 23 December: «лежит в памяти как массив int фиксированной длины, его элементы именованы в address->name» | **A fault of form,** ruled already on 26 December (WALK-NOTES section 69). After the names, the drafts and the fillers, since it changes what translator, interpreter, writer and `sys.translate` read. Not ruled yet: a member whose value is a computation, and a group in CODE — the book beside it: «У `x :int f()` сохраняется целое вычисление» |
| 19 | `aimed_methods` and `aimed_addresses`: chains of bare nodes in the arena, 2 or 3 words each (record, next, kind), no TypeRef, searched by walking (builder.lm2 :700) | count awaited (sonnet) | none | **Become tables of dense rows** on the common module: a part of the finished graph (native_rows.lm2 :293 and unit.lm2 :2673 read them), created by the Emit |
| 20 | Reads that allocate: a Structure of one cell at every read of a declaration (builder.lm2 :3172-3177), a canonised word (:2399), a copy of a declaration for the writers (:2414-2421) | count awaited (sonnet) | none; a read does not create (:2391) | **Go:** the parts go back by the call's outputs |
| 21 | The builder's own lists in the owner's arena: `waiting_cells`, `waiting_lost`, `packages_found` (builder.lm2 :160-175, :1187-1205) | — | none | **Move to the builder** (BUILDER-AS-ACTOR-20261228.md) |
| 22 | Whatever else the accounts show | — | — | Comes onto this page with its line |

## The drafts: what the copy measured, and the road (28 December, evening)

**CORRECTED BY THE AUTHOR the same evening — the wording, not the order:** no «scratch arena given back whole». The
builder builds another's graph; its working data are ordinary LMX data of its own arena, and the ordinary collection
removes them at the end of its turn. The form is on WHO-BUILDS-WHOSE-GRAPH-20261228.md; read «the scratch arena of the
reading» below as «the builder's own arena», and «the copy» as «the builder's outgoing Message».

coder's measure (dev/k3-work/coder/COPY-MEASURE-20261228.md, 8403df535), nothing changed in the kernel: the loaded graph
copied by GraphTransfer into a fresh arena is 123 MB of 152 — **28.7 MB (19 %) is garbage of every kind:** 12.2 MB the rows
of 138 377 dead names, 16.5 MB unreachable records (the 7.9 MB of fillers among them). What the graph reaches without its
names is 24.0 MB in 1 161 150 records: 379 698 headers, 378 628 storages, 384 416 values, 17 794 texts (Opus's reading of
the page). **The floor under today's record forms:** 24 MB and the pairs of 738 thousand live names at seven eighths,
13.5 MB — about 37.5 MB.

The price as measured does not pass: the copy took 21.5 s of CPU against 3.8 s for the whole start, and the peak was about
185 MB. 18 microseconds a record is a fault of the copier itself (merge, `sys.thread` and every letter go through it);
speed profiles it.

**Ruled (D):** the form stands — the arena of a graph holds the graph and nothing of how it was read. Of the two roads:
- «the builder writes each finished record into the target» is **withdrawn**: the builder rewrites in place (builder.lm2,
  its head: «other structures keep their original slots»; it comes back over a root partly built, `arena_root_from`), so
  that road is the builder written anew with a second map of addresses inside it — against one copier, one map;
- **(b) with the copier mended:** names and tables; fillers out; the copier mended; the copy measured again, bytes and
  time, and what the copier does not carry ruled (type_rows, reserves, modifiers, pending cells, TYPE descriptions made in
  the scratch arena); then each text read and built in the scratch arena of its reading and the reachable graph put into
  the target.
For the kernel's own graph the end is road C (plan item 49): the built graph put from a table of commands made from the
CLEAN graph — no reader, no builder, no drafts, no copy; its cost was an estimate and is measured when the graph is clean.

## The sealed table of the kernel is made at its exact size (proposed, D)

The kernel's own graph is sealed after the start and its names never change. Its table stands at 2^21 places for 851
thousand names: 33.6 MB where the pairs themselves are 13.8 MB. A table that never grows needs no room to grow: when the
graph is sealed, the kernel's table is put once into a storage of the count it has, at a load of seven eighths (about
15.6 MB), found by the same hashing. An actor's own table, which changes, keeps its room. Judge: speed's measure of the
start and of the time of a lookup before and after; if the time of a lookup suffers, the load is lowered, not the form
changed.

## The order of the work

1. Names: the table of two addresses (fifth), then the other tables on the same module (mac-opus, coder).
2. Fillers (sonnet): nothing visible changes.
3. Drafts of the reading and the reader's second graph: first the measure by a copy into a fresh arena (coder, speed).
4. The sealed table at its exact size.
5. The dense group — a page of its own when sonnet's counts are in.
Each with the same judges: the stored text and the C of a product byte for byte, equal generations, the whole table, and
speed's account before and after on one page.

## The floor to compare with (Opus's rough count; mine agrees by another road)

About 587 thousand cells: a leaf is a record of 16 bytes and a slot of 8; a Structure is 32 and a slot; the pairs of names
13.8 MB; the strings 6 MB — some 35 MB for the kernel's own graph, against 150.2 today and about 75 after the names. So the
names are half of the way, and lines 1, 6, 7 and 12 are the other half.
