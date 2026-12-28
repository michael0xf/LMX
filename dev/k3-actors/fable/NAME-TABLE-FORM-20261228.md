# The table `address → name` holds (address, name) itself (fable_pc, 28 December 2026; the author's order; the form, no code)

D, mine, for the form; the order and the rule are the author's. **Read:** names.lm2 :40-130; records.lm2 :118-175
(`arena_association\row`, the comment of 24 December that names me); layout.lm2 :123-131, :448-452; collection.lm2 :296-330,
:378, :398; ownership.lm2 :226-244; the lines of tables.lm2, modifiers.lm2, stub.lm2 :284-300, checkpoint.lm2 :26, :81,
native_rows.lm2 :245, types.lm2 :102 that touch the rows (by grep, not whole); the contract kernel-implementation.en.md :860
(5.1), :875 (#no-service-structures), :416; lmx-dev/redesign/astra/03-KERNEL-3-ARCHITECTURE.ru.md :52-58 and 01-LMX-rules.ru.md
:16; DECISIONS :543, :579. **Not read:** graph_transfer.lm2, the arena's join, the text index of names.lm2 beyond its calls,
checkpoint.lm2 whole. **Nothing run.** The counts are speed's and are not here yet.

## The author's words (28 December, Opus's chat, relayed; slips corrected)

«address → name это таблица! Вы … на атом структуру заводить? КТО и где вам разрешили? Останавливайте всё немедленно и доводите
граф до состояния по ТЗ!»

## What the specification says

- The contract, 5.1 (:860): «The arena's `{address, name}` table associates value addresses with canonical name strings.»
- The rules (01-LMX-rules.ru.md :16): «Имена записей, включая числовые атомы, доступны через общую таблицу `address → name`.»
- The architecture of 14 December (03-…ARCHITECTURE.ru.md :56): «Текстовые имена также представлены в этой единственной
  таблице. В черновике поиск идёт по её строкам. Это выбор простой реализации подготовительного прохода … Единую первичную
  таблицу можно заменить сортированной или хешированной реализацией; нельзя возвращать независимую таблицу имён слотов.»
- The contract, :416: «Dense elements have no individual type prefix; their description comes from the array».

## What the kernel has (230)

For every bound name `Records\arena_association\row` makes a Structure in one block of 88 bytes: a TYPE word, the header
`KernelLmx`, the fields `key`, `value`, `next`, and two boxed pointer records with their own TYPE words. The rows are chained
from the root field `names` by `next`. Beside them stands an address index (`KernelNameIndex`: slots of two words, the address
and the ROW; `count`, `mask`; `kernel_table`, «the table asked where this one does not hold the key») and an index by text.
The same row serves the relations `native`, the modifiers and `reserves`.

**Measured (speed, 28 December, the tool's start, the tree of 231; scripts in dev/k3-work/speed/memory):** live after the
start 150.2 MB in 3.45 M allocations. Name rows about 851 000 × 88 bytes ≈ 75 MB; their table of pairs 33.6 MB
(2^21 slots × 16 bytes); together 72 % of the graph's memory. Records' payloads about 29 MB, Structures 6.6 MB, literal
texts 6 MB. The slot holds (address, ROW) and the row holds the same address again as its key.

**How we came there, said plainly** (the commits are Opus's finding, not checked by me). The row was a Structure from the
first draft of the kernel (855f26379, 6 December, a patch): a linear list of rows. On 8 December a bucket index was put
beside the rows (9f2fc5ad5), on 15 December the address index (4a52dc806) — each time an index BESIDE the rows and never in
their place, though the architecture page of 14 December said the search by rows was «выбор простой реализации
подготовительного прохода» and that the table may be replaced by a hashed one. The contract's «Service tables and
structures … are built on the same Lmx and are part of the graph» was read as «each row is a Structure». On 24 December I
approved joining the row's four requests into one block (454d64c65): I made the wrong form cheaper instead of asking why a
row exists. That comment in records.lm2 is mine to answer for.

## The form

**One table, a dense Array of entries; an entry is two words — the address of the value and the address of the canonical
name string. Nothing else belongs to an entry: no Structure, no header, no TypeRef, no record, no link.** The table is one
LMX value in the arena, a field of the root, part of the graph. A free place is an entry whose address is zero.

It is the address index of today with the NAME in the second word where the row stood. The probe, the growth and the load
stay as they are; a lookup loses a step (no row to read), a bind makes no allocation unless the table grows. The canonical
string is one text record for each distinct spelling of the arena, as today; the index by text becomes a second dense table
of those strings' addresses, with no rows either.

## What stands in place of the chain `names` / `next`

| What the chain gave | What stands in its place |
| --- | --- |
| **The kernel's sealed part** (`arena\rows_sealed`, stub.lm2 :284-300) | The chain of TABLES that exists already: an actor's table asks the kernel's sealed table where it does not hold the key (`kernel_table`). No mark inside one table. |
| **The collection** (collection.lm2 `associations`: unlink the rows whose key was not reached) | One sweep of the actor's own table: an entry whose address was not reached is cleared, the strings of kept entries are marked; then the table is put again in place (open addressing wants it after removals). The kernel's sealed table is not swept. |
| **A checkpoint and its return** (checkpoint.lm2 :80-88: the head put back, the rows leave with the freed chunks, the index is forgotten and made again from the rows that remain — a cost of the whole table at every return) | A list of what the trial bound, kept while a checkpoint is open: (address, former name), a zero name for a new address. The checkpoint keeps the table's header as it stood at the point (storage, count, size): a storage grown inside the trial leaves with the freed chunks, the return puts the kept header back and undoes the list in that storage, backwards — at the cost of the trial's own binds and not of the whole table. |
| **A transfer to another arena** (ownership.lm2 :234-244 walks the rows of `names`, `native`, `reserves`; graph transfer) | The walk goes over the table's entries. For a copy: the name of the source address is looked up, its spelling interned in the destination, the new address bound there. |
| **The arena's join** | The joined arena's entries are put into the receiver's table; if a join must stay cheap, its table is linked in front and put at the next collection. To be chosen by a count of joins and their sizes. |
| **The way without a table** (no memory for the index: `Tables\head_key\find` over the rows) | None. The table is the relation; a growth that fails is «memory is short», as any allocation that fails. |
| **«The newest row»** of an address | One entry for an address; a new bind replaces the name. |

## The table as a whole, and one module for every service table (ruled 28 December, evening)

The author's measure, as Opus relays it: a value is `{type value}`, a Structure has its header, a name is a row of a table;
whatever else lies in the arena needs a sentence of the books, or goes.
- **The table as a whole is an ordinary Structure with its TypeRef:** a dense Array of rows, the count of occupied rows
  (`size_t`), and the address of the table asked next where one exists. Nothing of it is raw bytes of the arena — today's
  `KernelNameIndex` and its slots are (names.lm2 :1176-1214), and go with the rows.
- **A row is W cells of that Array** (W from 1 to 4, a parameter of the module; the first cell is the key) and nothing else.
- **The dense TYPE** is `@` where every cell of a row is an address, `size_t` where a row holds a number or a flag.
- **Two uses of the one module:** found by hashing the first cell; appended in order.
- **The collection does not mark through a table, it sweeps it;** the transfer and the join walk its rows by their own step.

| Table (coder's inventory, dev/k3-work/coder/TABLES-A-STRUCTURE-A-ROW-20261228.md, tool 230) | Live rows, bytes a row today | Row in the form | Who |
| --- | --- | --- | --- |
| names | 864 983 × 88, and the index 33.6 MB | (value address, name address), hashed | fifth |
| native `{method → descriptor}` | 3 342 × 144 | (Structure address, descriptor address), hashed; the descriptor stays an ordinary Structure (contract §7; the book on `sys.native`) | mac-opus |
| reserves | 0 | (Array address, capacity), `size_t`, hashed | mac-opus |
| TYPE rows | 111 × 64 | one cell, appended, the newest last | coder |
| conversions | 4 × about 220 | {from, to, receiver, forbidden}, appended; «the newest by from» by a plain index | coder |
| common TYPEs | 7 × 64 | {left, right, common}, walked | coder |
| sets of modifiers (modifiers.lm2 :56-90) | 0; only tests/repair_graph.lm2 :27-33 calls them | **NOT cut:** the rules of 14 December, 01-LMX-rules.ru.md :120 — «в арене находятся таблицы адресов, помеченных соответствующим модификатором. Хранятся только записи со значением `true`». A table with a row of ONE cell for each modifier. Astra's draft of the sets is not connected (architecture :131, :166): the kernel still reads the word over the node; the connection is a debt for the plan, after the stop | mac-opus |

**Moved as is, a debt written down:** the conversions and common TYPEs lie in `arena_canonical`, shared by all actors, while the
book gives every actor its own table (guide :1712). Making it per actor changes behaviour; it waits for the lift of the stop.

**Contract (mac-opus, read in place by me):** 5.1 and #no-service-structures (0c2b89256) — a row is two addresses and nothing
more; the table as a whole is built on Lmx. CORE.md #base-bring-up (3f282fdc1) — «a service table of the arena is, as a
whole, one ordinary Lmx Array»; the primary descriptions name «the address and the Array of addresses of which a service
table is made» in place of «the records of the service tables». Finder's list of 679 sentences
(dev/k3-work/finder/NAME-TABLE-SENTENCES-20261228.tsv): outside the two places mended, the books and the contract speak of
the table as a whole.

**Not a table at all:** the «28 MB of records' descriptions» are the value records of the graph itself (each with its
TypeRef, contract §2.0) — speed's parts 2 and 3 say whether three allocations a cell is what the contract asks.

## Size

By speed's figures the rows are 75 MB and the table 33.6 MB of 150.2 MB live. In this form the rows are gone and the table
is the one that stands already (851 000 entries in 2^21 slots): about 75 MB live at the start instead of 150, and 0.85 M
allocations fewer. An estimate from measured parts; the judge is the same measure after slice 1, with the time of the start
beside it (a bind no longer allocates; a lookup reads one place less).

## Where the table lies

In the arena of its graph (DECISIONS «Связь „адрес → имя“ лежит вместе с графом, в его арене»; the contract: no service data
outside Lmx data): one header and one dense storage asked from the arena. Today's index is there already — names.lm2
:1176-1214 asks the arena for `KernelNameIndex` and for its slots — so the storage stays where it is. The root's field
`names` holds the table, where it held the head of the chain; a second field for an index is not needed. Whether the
header stands as an LMX record with its TYPE before it, the executor says; if it does not, it gets one — the table, never
its rows.

## The contract

mac-opus's two insertions (dev/k3-work/texts/name-table/CONTRACT-TEXT.md) say the form and are right: 5.1 — «Это одна таблица:
плотный массив строк. Строка — два адреса, адрес значения и адрес канонической строки имени, и ничего больше …»;
#no-service-structures — «На Lmx устроена таблица целиком: один заголовок и одно плотное хранилище на все строки. Отдельная
Structure на строку не создаётся.» One sentence to add to 5.1: «Свободное место таблицы — строка с нулевым адресом; другой
памяти на имя таблица не занимает.» The way of hashing is not the contract's.

## Slices, each with its judge

1. Names: the entry holds the name; `arena_association\row` is no longer called for a name; lookup and bind on the table
   alone; the kernel's sealed table by the link. Judge: the generations equal, the whole table, the stored text and the C of
   a product byte for byte as before; speed's memory of the start.
2. The collection's sweep and the table put again; the checkpoint; the transfer and the join. Judge: the rows of collection,
   of checkpoints (the translator's trials), of made Threads and letters, under ASan.
3. `native`, the modifiers, `reserves`.
4. The layouts and the methods of the rows removed (`KernelAssociationFields` where nothing uses it, `Tables\head_key`).
