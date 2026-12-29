# An instance made whole comes from one piece of the arena (fable_pc, 26 December 2026; for Opus, mac-opus, speed)

> **29 December 2026, two words of the author in one night; the LATER one stands.** First: «Это пример не двух Model, а массива указателей на совместимые с Model структуры.» Then, his order: «В документации новый экземпляр создаёт только merge. Меняйте семантику на создание новых экземпляров, только делайте это без таких жестоких багов!» So a place declared with a Structure TYPE and no source DOES hold a new instance, and an instance is made only as merge makes it (the deep copy with one map, 14.3.3) by ONE maker, merge's copier. What this page says of instances stands in substance; the byte-copying maker it describes leaves (WALK-NOTES sections 105 and 106).

Asked by Opus for mac-opus: when an instance is made whole (an Array of Structures, `copy`, a frame), may its
header, its table of addresses and its value records come from one piece of the arena, in that order? Measured by
cloud-sonnet-3 (dev/k3-work/cloud-sonnet-3/CAUSES.md, 1б): a node of three fields takes 527 bytes against 24 in C,
and hand-written C with our layout is as slow as ours. Everything that is not a quoted sentence is D (mine). I ran
nothing; every number is a peer's.

**Read:** html/LMX_semantics.en.md :256, :2171, :2181, :2399-2413, :3103-3109, :3124, :3374;
docs/spec/L2_spec_en.md 6 and 6.1; arena.lm2 :66-130; records.lm2 :7-45, :127-168, :170-220;
arrays.lm2 :236-260, :460-517; collection.lm2 :384-415, :570-600, :636-670, :775-800; interpreter.lm2 :3295;
my ruling of 24 December on one allocation for a name's row (KERNEL-NAMES-AND-PROGRAM-NAMES-20261223.md) and
today's on one row for many instances (the same page, the last section).

## The answer: yes

The book fixes what a record is and how long it lives. Where its bytes come from it leaves to the kernel.

- :256 «A live Structure, Array descriptor, or local Message retains its physical address … Storage can grow by
  adding regions without moving existing records. Array element storage may be resized separately from its stable
  descriptor.»
- :3105 «Live nodes and descriptors remain stable when storage grows.»
- :3374 «`sys.resize` can change a variable Structure's length/storage while preserving its descriptor … Raw L2
  storage addresses retain relocation limits».
- L2 6.1 «The target TypeRef is stored before its value at a stable address.»

The kernel has the form already: `Records\arena_association\row` (records.lm2 :127) lays a Structure's header, its
table and two pointer records in one allocation, each record behind a TYPE word of its own. An instance in one
piece is the same form for any count of cells.

## The five points

**1. An address stays what it is.** Nothing in a piece moves, as nothing in the arena moves. Each part is a whole
record at an address of its own: the header record, the table, each cell.

**2. A field appended later: the table moves whole; the header and the cells stay.** The new cell is an ordinary
record from the arena. The table is one dense `[]@`: a view `slots :@[]@ @S` and `sys.storage` read it as one, so
it cannot continue in a second region; a table in two parts would be a second structural form that every reader
has to ask about. It moves as an Array's storage does today (arrays.lm2 :251-259: new backing, the addresses
copied, `storage` set), and the header, being the «stable descriptor», keeps its address. The cells do not move,
so every `@` to a cell and every name row stays true. The old table is dead bytes in its chunk. A raw address of
a slot taken before the growth is stale by the book (:2171, :3374), as it is today. No reserve of slots is kept in
the piece for a growth that may not come.

**3. Nothing frees a piece, because nothing frees a record.** The unit of release is the chunk
(collection.lm2 :393-407): a chunk leaves the arena when nothing in it is reached. A cell pointed at from outside
keeps its chunk, exactly as a cell allocated alone does today; the bytes of its dead neighbours lie there until
the chunk goes. So the parts of a piece need not have one lifetime. (My condition of 24 December for the name's
row, «the three have ONE lifetime», was for a row dropped as a unit. It does not carry over.)
Into another owner's arena a record goes by one of three roads, and none carries one record out of its piece:
- an attach of chunks, whole, addresses kept (L2 6: «transfers donor chunks without moving record addresses»);
- a copy (graph_transfer, a Message): the destination's maker makes the records there, in a piece if it makes
  them whole; the source is judged by its own collector;
- a store of an address, `moveField`, `sys.changeParent` inside one arena: an address and `parent` change, no
  byte moves (13.6).
A reference from another Message is «an external terminal for its collector; ownership stays with the branch's
owner» (:3124).

**4. The collector asks nothing about allocations.** Of an address it asks: which chunk holds its bytes, by range
(`state_chunk\find`); its TYPE, the word before it; and, for an address inside an Array's storage, whose storage
it is, by the entry at the end of the chunk. It never asks where an allocation begins or ends, and no reader walks
a chunk record by record (I found none: every use of `chunk\bytes` is a range test or a free). A cell in a piece
is to it the record it is today. The table of a Structure is no owned region today (records.lm2 :199-213 enters
one only for characters) and stays none. `arena\allocated` is only compared for change (collection.lm2 :432).

**5. A value record as it is.** TYPE word, then the value, aligned as `Records\…\write` lays it: 16 bytes for an
`int` or a pointer. `type` of the place, an untyped `@` to it, the name row keyed by its address and a store
through a typed place stay the same. A cell without its TYPE word is another matter, the dense type group, which
the author made dense by rule (23 December) and which the programmer writes.

## What the piece must not become

1. **No road but header → `storage` → slot → record.** No code, compiled or the kernel's, computes a cell's
   address from the header's, or the table's from the header's. A slot can be given another address
   (`slots[k] := …`, `moveField`) and the table can move, so position in the piece says nothing after the making.
   The three reads stay; what the piece buys is that they fall into one or two cache lines. This is the same line
   as in today's ruling on names: by the record, not by the position.
2. **No bookkeeping of the piece.** No header of its own, no entry, no count. It is no unit of release, of
   naming or of transfer.
3. **One place that knows how a record lies.** The span of a record and its laying (the TYPE word, the alignment,
   the zeroes) stand in one method; the single `write` and the piece both use it, and `arena_association\row`,
   which lays three records by hand, becomes its first user. No third copy of the layout.
4. **What a cell owns is not in the piece.** The fixed record of an Array field or of a nested Structure lies in
   the piece; the elements of the Array (an owned region with its entry) and the table of the nested Structure
   are allocated as today.

## Which instances

- **An instance of a Model** (arrays.lm2 :484 `instance_owner_to_ref_lmx\made`; an Array of instances and its
  growth): header, table and cells. First, since it is the measured case. interpreter.lm2 :3295 makes the same
  instance by a second method: one maker for both.
- **`[n]Model` as a slab:** the n pieces one after another from one allocation, by the same rule, the name rows
  behind the slab and not between the instances. A slab no larger than an ordinary chunk, cut where it would be:
  a chunk made for one large object lives while one cell of it is reached.
- **`copy`:** it makes no cells («`copy` preserves target-record addresses»), so its piece is header and table.
- **A frame of the interpreter:** its places «grow as they are reached» (interpreter.lm2 :1894), so it is not
  made whole today. Not in this slice.

**The order and the alignment in the piece** (Opus's: header, table, cells) are the writer's, by the measure of
misses. Nothing reads them.

## Beside it

- The shared name row of today's other ruling gets its base here: in a slab every cell stands at a fixed
  distance from the start, so one row can answer for a range of addresses. The two are separate slices.
- A local instance in the C frame of a compiled method needs the piece first and the fact «the address cannot
  outlive the call» of LOCAL-ARRAY-STORAGE-20261226.md. Not ruled here.

## Checks

- `sys.toLmx` of every program of the acceptance byte for byte; equal generations; the whole table.
- Rows, on both roads:
  - a pointer to one cell kept after the Array of instances is dropped and a turn has ended: the cell reads its
    value;
  - a field appended to one instance: every field read by name and by index, and an `@` to an old cell taken
    before the growth still reads that cell;
  - a slot store between two instances and a `moveField`: the names go with the records;
  - a revert over a piece made after the point;
  - an Array of instances sent to another Thread and read there;
  - an instance with an Array field and with a nested Structure field.
- The collector's live counts and the count of name rows for kept.lm2 unchanged.
- Measured, both machines, against speed's numbers after the reorder and the hand C: bytes a node (527 before),
  misses and seconds for the list, the tree and the n bodies.

## Closed (speed, 26 December)

Closed for Arrays: the second pass of the names (speed/listtree/apply.py) already laid an instance of Node in one piece, 256 -> 80 bytes, header, table and cells back to back (addresses measured); a piece for `copy` only if a program shows the need (opus).
