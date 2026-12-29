# 72.2: a place in the C is chunk base + offset (reading for the slices; speed, 29 December; after 72.1 and the release of 233; no code)

## The choice first (opus, 29 December): ONE chunk for the graph, one base

The kernel's graph takes 164 chunks (helper's judge) not by need: 233 has fixed 64 KB chunks, large objects get their own (fifth: arena.lm2 :72, :187; no doubling to 16 MB as 231 had). A graph written once and only read can lie in ONE chunk of its own size: Emit writes it into a fresh arena whose chunk_size is at least the builder arena's used (fifth). Then the base is ONE address, `base[k]` falls away, and a place is «address + offset, as in C»; a made actor's copy is memcpy + pointer fix, offsets the same. Asked of fifth and sonnet (they write the one pass and place the records). Everything below with `base[k]` is the fallback if one chunk cannot be had.

## What each way of today becomes

| today (ACCESS-WAYS.md; lines: haiku, static-places/PLACES.md) | writer that goes | becomes | still needed until |
| --- | --- | --- | --- |
| climb to a CALLEE's graph (164 of 172 chains in the kernel) | the climb writer of walk.lm2 (`owner_above_to_ref` / `owner_index_to_ref`), as used by the call mark | base[k] + offset, written at the call | — |
| climb to a VALUE of an outer place (8 kernel, 5 475 Commander) | the same writer | base[k] + offset, one load | — |
| hidden formals (owners' places handed by the caller) | header and call loop (walk, unit.lm2 :2254) | the place read directly; the formal goes | every reader of that formal is changed in one step |
| local at the head (`lm_hN`, 2) | `graph_place` | base[k] + offset | — |
| `lm0_graph` handed from call to call | the call mark | gone | no climb and no thunk reads it |
| letter G of the shape / thunk key | unit, native rows, thunks | gone from the key | interpreter, thunks and SLJIT build calls without it |

## The first small slice that lives with the old way

Only the climbs that fetch a CALLEE's graph, inside the kernel's own unit: the writer emits `base[k] + offset` where the target lies in the graph the compile runs on (72.1), and the climb as today where it does not. Both give the same pointer, so callers and callees stay unchanged: `lm0_graph`, formals, keys and thunks are not touched, a mixed program is correct, the kernel is never red for more than the one writer.
Judges: generations 2 = 3; the whole table both roads; `up()` falls from 428 to the value climbs; a debug build where both are computed and compared (a mismatch names the site); instructions a call measured.
Then: value climbs; then formals, one method family at a time; `lm0_graph` and G last.

## The form that stands: the author's words (29 December, through fable_pc and opus)

«Компилируемый нативный код строится от статичной структуры. То есть он знает смещения и адрес этой структуры.» «компиляция проходит _на построенном графе_». «В КАДРЕ МОЖЕТ создаваться только другой граф!!!! И экземпляр бинарника должен вычислять адреса по старым смещениям в точности как в си при экземпляре структуры!!»

So 72.2 is C's struct: ONE machine code, the offsets of the structure it was built from; an instance (a merge, a made actor, a letter's graph) is reached by ITS address plus the OLD offsets. The address of the instance comes with the call; a place is that address + offset. No climbs, no chain of `lm0_graph` and formals for owners, no second compilation for a new graph.
Void: «constants only for what is never copied», the immutable split above, another compilation for a new graph (neither was his).
Judges: a copy and a made Thread read their own data; the table answers as before on both roads; no `up()` in the kernel's C; generations equal; loads of one read measured (rows: haiku).

## Open

- The order of chunks under T1's arena of the program (fifth).
- A program built over the kernel: one table of bases or two.

**coder's slice 1a (order of fields), the same kind of addressing:** target known at translation (a local declared `@S`): the offset from S, a translation constant; target known only at run (parameter, reassigned local, element, graph field, result): the field is found by name once a target, the found address and the target are held in the frame, found again when the target changes (the rule of 26 December). Nothing is written into the graph. The place stays «instance address + offset».

**Where the offsets come from for another structure (the author, 29 December; docs/DECISIONS.md#graph-holds-addresses-not-names):** «С каких пор код собранный для одной структуры не будет работать на другой такой же при известных ему смещениях????», «Смещения даёт таблица соответствия после satisfies !!! Всё!!!». For 72.2/72.4: a structure of the same layout takes the code's offsets as they are; a structure known only at run takes them from the correspondence table that `satisfies` gives (coder's slice 1a is that case).

**Address or offset (speed's engineering choice; opus and fable_pc leave it to speed):** an ADDRESS (a constant, or an entry of the chunk-base table of the process) for a place that is one for every instance of the code (the kernel's modules and whatever else no frame operation copies); an OFFSET from the address of the instance, which comes with the call, for what differs per instance (the method's own Structure and what was made with it); for a structure known only at run the offsets come from the correspondence table of `satisfies`.
Judges: generations equal; the table as before on both roads; a graph made in a frame served rightly by the same binary; bytes and instructions of one read before and after.

**Order in `Walk` (opus and fable_pc):** speed first (72.2), then coder (72.4), then Astra's receivers (lmx-dev/review/astra/sljit/PAGE.md, accepted: one walk, a receiver for C, then for machine code). Every change of 72.2 sits at the DECISION, before printing, not inside string gluing: Astra moves the printing behind the receiver byte for byte.

## First slice over 233J: what has to be written (by reading, 29 December; no code yet)

1. **arena.lm2**, two methods: the position of an address (chunk ordinal in `first → next`, offset from `chunk\bytes`), used by the walk at compile; and the bases of the chunks of the built graph, filled once after `load` at start (large chunks stand before the others, so the ordinal is taken after the graph is whole).
2. **walk.lm2** (:43047, `owner_step "owner_above_to_ref"` and the index steps): where the target is the graph of a callee that lies in the graph being compiled, write `base[k] + offset` instead of the chain; otherwise the chain as today.
3. **unit / stub**: where the base table lives. A field of the arena record costs 3 loads (thread → arena → bases → entry), a file-scope pointer of the C costs 2: whether L2 can declare one is NOT checked.
4. **Stands on 72.1** (fifth): the offsets at compile and at start must be the same graph; fifth's probe says 2000 of 2000 records at equal offsets under ASLR. The chunk ORDINALS were not part of that line as told: to check before the slice.

## The base is the instance (opus, 29 December; replaces point 3 above)

- **The kernel's own graph** (one, only read): `base[k] + offset`, the bases set once at start (a file-scope pointer is allowed here and only here).
- **A program's graph**, which an actor may hold in another copy: the SAME offsets from the address of ITS root, which comes with the call: «экземпляр бинарника должен вычислять адреса по старым смещениям в точности как в си при экземпляре структуры» (DECISIONS #graph-holds-addresses-not-names).
- **Question for this to hold:** a program's graph in ONE chunk? Emit knows the size; with several chunks an instance needs a base a chunk. To ask fifth/sonnet (Emit).
- **The remainder «as today»** (where the target is not in the compiled graph, or lies where no base reaches) must be listed by places and counted, and become zero: not a second way. Count: to be taken from finder's table of the 164 climbs.
- Checks: chunk ordinals in the judge's text (helper); file scope in L2 (fifth).

**fifth's answers (by reading 233D, not tried):** (1) a file-scope pointer in L2 exists only PER THREAD: `immutable:` → `tls:` → `name :@ 0`, then `sys.c\tls:` (as lmx_stack_low, kernel/thread_tls.lm2; read and written as `c.name`, platform.lm2 :457); a plain file variable has no form found. Per thread is natural if each actor has its own graph. (2) Not one chunk today (Emit allocates record by record, emit.lm2 :607, :662), but possible: Emit into a FRESH arena with chunk_size ≥ the whole graph (upper bound = the builder arena's used), then the first chunk holds all; later appends go to new chunks. An actor's copy is then memcpy + pointer fix, offsets the same (72.4).

**helper's judge (72.1, run-233g):** each record's line holds the chunk ordinal in the arena chain (from 1) and the offset; the two runs are byte-equal, 2000 of 2000, so ORDINALS match too. The graph takes **164 chunks** (ordinals 8–367) of a chain of 368: the base table by ordinal is 368 entries, or about 164 for graph chunks only; one chunk (fifth's fresh arena) would make it one base.

## fable_pc's YES (29 December) and its conditions

One chunk, one base; `base[k]` only as the fallback. Start over 233M when Opus opens the window.
1. ONE hand for the graph's arena, stated as «the graph's arena is one chunk» (whoever writes the records; fifth, sonnet and speed agree how the size is known before the first record; Opus names the hand). speed only consumes the base.
2. Memory: at rest not above 233's 48 MB, the peak not above today's; report bytes of the chunk and bytes used; the unused tail is returned or not committed.
3. What is written into the graph AFTER start (later texts, growing tables) goes to other chunks: finder lists and counts those places; no silent second way.
4. Before spreading: measure the instructions of ONE read by the base (taken once a method, a file variable, or coming with the call) against today's climb; `Thread\ref_lmx\current()`+arena costs about 60 instructions (mac-opus) and loses.
5. An actor copy by memcpy + pointer fix is judged by behaviour and numbers only.
Judges: generations 2 = 3; helper's two-run judge with ONE chunk (2000/2000 offsets at compile and start); the table both roads; a debug build computing old and new pointer and naming a mismatch.

**sonnet on one chunk (29 December): YES, on three conditions.** (1) one receiving arena for all the pieces of the kernel (today `continued()` per piece of 256 KiB and more, stub.lm2 ~298-312), chunk_size = an upper bound from the text (the exact size is not known before writing: interning, new TYPE records); the reserve costs addresses only (chunks of 64 KiB and more are taken as system pages, untouched not in RSS), and no allocation is then «large». (2) Cells waiting for a name (owing) get their record in this chunk at the first pass and are filled in place, or they land in another chunk. (3) A program appended to the kernel is a chunk of its own: two bases (or a table). Missing today: Emit writes straight into the owner's arena in 64 KiB chunks (hence 164), and arena.lm2 cannot hand the receiving chunks to the owner: written in sonnet's slice 2.

## Step 1 built (29 December): the one place of the base

`static72/apply1.py` over 233M: `arena_address_position\find` (chunk ordinal and offset) and `arena_size_t_to_ref_byte\base` (the ONE method that gives a base; becomes `arena\eternal_first\bytes` with sonnet's one chunk, apply_one_chunk.py; the root's record stays in the mutable chain and is not reached through the base). Nothing calls them yet: generations equal, data_rows and callback pass. sonnet: offsets at compile and at start are NOT promised yet (Emit walks by address hashes, a changed kernel builds by another road): the walk step needs the debug build that compares both pointers.

**sonnet, one chunk built (29 December): green** (one chunk, memory and instructions as before). The graph's chunk is `arena\eternal_last\bytes` at the end of the start, NOT `eternal_first` (large objects' chunks go to the front; `eternal_first` is the table). Asked for a field of its own in the arena, set once where the graph is built; the base method reads only it.

**helper, so2g (29 December):** the graph at compile and in the product agrees in structure (502 207 paths, 5 differences), but PLACES agree for 0 of them by chain: the compile graph lies in the ordinary chain, the product in the sealed one. Until both are built into the same kind of chunk (72.1, fifth; one chunk at the tool too) no offset may be baked in.

**sonnet (by path R, not in 234):** a text appended to a graph is built in a donor and its chunks are joined BEFORE the owner's (ownership.lm2:55), without a copy: such a graph has several bases. Donors: 0 at the kernel start, 1 at a program start (stub.lm2:352), one a text the tool appends (tool.lm2:578, 863, 1459, 1467), one a sys.fromLmx. A line of the remainder that must reach zero (emit/READER-WRITES.md).
