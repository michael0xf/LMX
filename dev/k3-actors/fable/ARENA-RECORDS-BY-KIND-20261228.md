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

Figures: the tool's start, live after `load_graph` — 150.2 MB in 3 453 990 allocations (speed, the tree of 231); rows by
coder on the tool of 230. The graph of the kernel itself has about 587 thousand cells (Opus).

| # | What lies there | Today | The sentence | Verdict; what stands in its place |
| --- | --- | --- | --- | --- |
| 1 | A value record: TypeRef, then the value | part of «values and descriptions», 29 MB in 1.9 M allocations | semantics :298, :320 | **Stays.** One allocation a value. But 1.9 M allocations for 587 thousand cells is three a cell where the form gives about one (Opus: 0.59 M and 9.4 MB): **count awaited** — which records are the other two (coder names the makers, sonnet counts from the book upwards) |
| 2 | A Structure: TypeRef, the header of three fields, a storage of slots | Structures 6.6 MB | :2391, :2417 | **Stays.** Nothing beside the three fields |
| 3 | An Array: the same header, dense storage | in 1 and 2 | :2391; guide :40 | **Stays.** No second descriptor, no capacity in the header |
| 4 | Canonical strings: one for a spelling | literal texts about 6 MB | :284 | **Stays** — if it is one for a spelling. **Count awaited:** distinct spellings against string records |
| 5 | A row of the names relation: a Structure of 88 bytes with two boxed pointers, chained by `next` | 851 000 to 865 000 rows, 75 MB | none | **Goes.** An entry of the table: two addresses (NAME-TABLE-FORM-20261228.md; fifth) |
| 6 | The address index of names: `KernelNameIndex` and its slots, raw bytes of the arena | 33.6 MB (2^21 places of 16 bytes) | grammar :136 names a TABLE | **Becomes the table itself:** an ordinary Structure with a dense Array of rows. And see «the sealed table» below: 33.6 MB for 13.8 MB of pairs |
| 7 | More names than cells (851 thousand names, 587 thousand cells) | — | a name belongs to a value's address (:298) | **Count awaited** (speed): which addresses carry a name and are no cell; a name bound twice for one address would be garbage |
| 8 | Rows of `native`: a row of 88 bytes beside each descriptor | 3 342 × 144 bytes | :4047 names a table and a descriptor | **The row goes,** the descriptor stays (mac-opus) |
| 9 | Rows of TYPE, of conversions, of common TYPEs | 111, 4 and 7 rows, 64 to 220 bytes each | the conversion table of an actor (guide :1712) | **Become dense rows** of one module (coder) |
| 10 | Sets of modifiers | 0 rows; not connected | semantics :1653 — «арена хранит только отмеченные адреса — true»; the rules of 14 December :120 | **A table with a row of one cell** (mac-opus, 86bbf67a9, not built yet). The connection is a debt for the plan: the mark is read by the word over the node today in builder, calls, graph_transfer, interpreter, l1_emit_decl, l1_emit_fn (mac-finder, dev/k3-work/mac-finder/MODIFIER-LISTS-CALLERS.md) |
| 11 | Reserves of dynamic Arrays | 0 rows | :2391 names «запись вместимости» as something the header does not hold | **A table** (Array address, capacity) |
| 12 | The reader's lists of open levels | 31 MB asked at the start (my measure of 27 December); Opus: 46 MB more held at the reading | none: no part of the graph | **Lawful only as memory of the reading that is given back when the text is read.** Count awaited: what of it is still held after `load_graph` |
| 13 | The arena's own bookkeeping: chunks, the index of ownership | count awaited | none; it is the allocator's, not a record | To be counted and named; anything of it that is asked for each record goes |
| 14 | Drafts of the reading left in the arena of the graph: for `x :int 5` the reader's Frame `:int [5]`, the record of the literal `5` and the record of the word `x`, beside the value `{int 5}` that the builder makes | 137 802 named records of 865 114 are held by no cell (coder, dev/k3-work/coder/BUILDER-RECORDS-20261228.md); the unnamed ones are not counted yet | none; :215 and :298 say the value record stands there and «промежуточного поля `int` нет» | **Go.** The form: the arena of a graph holds the graph and nothing of how it was read; reading and building go in the scratch arena of the reading, the one copier puts the reachable graph into the arena of its owner (coder's road (b)). First a measure with no change of the kernel: the loaded graph copied by GraphTransfer into a fresh arena — the difference is the garbage of every kind |
| 15 | Whatever speed's account shows beside these | — | — | Comes onto this page with its line |

## The sealed table of the kernel is made at its exact size (proposed, D)

The kernel's own graph is sealed after the start and its names never change. Its table stands at 2^21 places for 851
thousand names: 33.6 MB where the pairs themselves are 13.8 MB. A table that never grows needs no room to grow: when the
graph is sealed, the kernel's table is put once into a storage of the count it has, at a load of seven eighths (about
15.6 MB), found by the same hashing. An actor's own table, which changes, keeps its room. Judge: speed's measure of the
start and of the time of a lookup before and after; if the time of a lookup suffers, the load is lowered, not the form
changed.

## The floor to compare with (Opus's rough count; mine agrees by another road)

About 587 thousand cells: a leaf is a record of 16 bytes and a slot of 8; a Structure is 32 and a slot; the pairs of names
13.8 MB; the strings 6 MB — some 35 MB for the kernel's own graph, against 150.2 today and about 75 after the names. So the
names are half of the way, and lines 1, 6, 7 and 12 are the other half.
