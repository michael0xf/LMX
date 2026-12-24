# `int: a := 7, b := 8` — a dense Array of named values (coder; Opus, 23 December 2026)

## Decided (nothing left open)

- LMX_blog/2026-12-23-declaration-with-a-number.md: the second form lies in memory as an `int` Array of fixed length; its elements are named in address->name for the translator and the interpreter. (`int: a 7` is the old record, not written any more.)
- html/LMX_grammar :136: «`int: a := 1, b := 2` creates a dense `[2]int` whose named values are reached through `S\int\a`».

So the builder makes ONE cell, a dense fixed-length Array of the TYPE, and gives each element's address its name in the arena's names; a path `S\int\a` goes through the TYPE's word to the element of that name; bare `a` in a method is that element; a write goes into the Array.

## Slices

1. DATA in the graph, read by a path and by the bare name.
2. Written.
3. CODE's local block, if it is not that already.

Cases: book e067 (`Object\int\count`, `limit - count` in a method), g023.

## Before code

What the builder, the interpreter and `sys.toLmx` do with such a block today (the text must come back as `int: a := 1, b := 2`); tell mac-sonnet what the interpreter needs. Probe seen (23 December): the step `int` into the block works with a match of a frame headed by a TYPE word; the names inside are not declarations there.

## What stands today (finder, 23 December)

- Builder: a Frame headed by a TYPE stays the tree it was written as (builder.lm2:338-339; `settle` leaves it).
- Walk: `block_declares` (walk.lm2:6163) reads such a block in CODE; no DATA read of its names.
- Interpreter: `blocked:` declares each name of the block (interpreter.lm2:1724-1732).
- Writer: writes it back as its line (writer.lm2:51-52, :306-307).
- A dense Array with element names in address->name: nowhere (names.lm2 gives addresses of dense elements, no names).

## Slice 1, the plan

1. Builder: a DATA block headed by a TYPE whose every cell is `name := value` becomes one record, a dense `[n]T` in the block's place, and each element's address is bound to its name (Names\arena_address_record\bind). Blocks with a bare name (formals, `size_t: capacity count`) stay as they are, so the kernel's own C is unchanged.
2. Walk: a step `T` on a path finds that record among the container's cells by its head word; the next step finds the element by its name; a bare name in a method the same.
3. Writer / toLmx: the record comes back as `T: a := v, …` from the element names.

## Laying order (mac-sonnet)

The builder change does not go into main without the interpreter part: the interpreter's `blocked:` declares the names one by one and would stop finding them. Slice 1 stays in this folder; its hash and one case (e067 with its expected value) go to mac-sonnet, who reads elements by their address bindings.

## The first case and what moves (23 December, 23:40)

- `block_defaults` (3, 7, 8: `F\sum()`, `F\sum(5)`, `F\sum(b := 7)`) PASSES as the kernel stands (:403-406): it is the guard of the change.
- A mixed block `int: a b c := 1` stays a tree for now; by :1472 («a grouped type head retains a dense named array») it belongs to the dense Array too, once an element without a value has its mark.
- The kernel has three all-valued DATA blocks, all input defaults: l1_emit_fn.lm2:20-23 (`@KernelLmx:`), l1_emit_stmt.lm2:14-17 (`size_t:`), l1_path.lm2:10-14 (`@KernelLmx:`) (finder).

## Size and order (24 December)

- The walk tests `:=` in 25 places (the interpreter in 8); other readers iterate a block's cells without that test. They read names and values of declarations from the tree.
- A dense Array holds finished values only: a block with a computed initializer (`b := limit`, `b := f()`) cannot be one at build time. Only a block whose every value is a literal becomes the record; the others stay trees.
- Order: (1) one way in walk.lm2 to go over the declarations of a block (name, value), every reader through it, no behaviour change: the generated C stays the same byte for byte; (2) the builder makes the record for all-literal blocks and that one way learns to read it, with the interpreter and the Writer (mac-sonnet), in one laying.

## Step 1 is already there (24 December, read in walk.lm2)

The declarations of a group have one walk: `state_places_names_ensure\collect` gathers name, cell, owner and head; `state_places_view_build\build` makes the list; every reader of a group's places goes through `state_places_ensure\ensure` (14 calls): defaults of inputs, named actuals, views. The `:=` tests of finder's table A are statements of method bodies, which a DATA record does not change.

So the walk's part of step 2 is: `collect` learns the record (name from address->name, cell = the element, head = its TYPE), and the readers that take a place's cell as a `name := value` Frame (`state_default_to_ref\value`, my `graph_place` step) take the element as a written literal.

## Before slice 1: where the Array stands while the tree is still read (open, 24 December)

The builder keeps a TYPE block as the Frame it was written as (builder.lm2, `settle`: only `name :T value` becomes a record). An Array built BESIDE that tree would hold each value twice (no shadow structures, author, 7 December). Without two copies there are two ways:

- A: in each `a := 7` Frame the value cell becomes a record on element i of one dense `[n]int`, the names bound to the element addresses; Frames and names stay. The readers that now take a literal there read a record instead.
- B: the whole block becomes the Array record; every reader moves in the same step (the former slice 2 joins slice 1).

## Answer: (B) (24 December, read in records.lm2)

`Records\value\type_of` is one load of the word before the address (records.lm2:117-121). An element inside `[n]int` has its neighbour there, not a head, and no lookup from an inner address to the owning Array exists. So an element cannot stand in a cell for (A) without every asker of a head learning it; it is (B) at once.

The record of (B): one `[n]T` record in the block's place, its cell named by the TYPE word; each element's address bound to its name (`Names\arena_address_record\bind`). Readers that must learn it in one laying: walk `state_places_names_ensure\collect`, `state_default_to_ref\value`, the path steps (`graph_place`); interpreter `blocked:`; Writer; copier (graph_transfer) and toLmx. Only a block whose every value is determined becomes the record (LMX_semantics :177). The kernel's three all-valued blocks (input defaults) move with it.

## Readers agreed with mac-sonnet (24 December)

- mac-sonnet: interpreter `declared_in_graph` (:122), `reached`/`pathed` (:423, :2161), `filled` (:2492), `gathered`/`declared` (:3146, :3204), `blocked:` (:1498) — one helper «a name in a block → cell or element»; the Writer; toLmx; the copier (graph_transfer.lm2:596 carries the name binding of a cell only: the elements are bound again in the copy).
- coder: builder.lm2 (the record and the bindings); walk `state_places_names_ensure\collect`, `state_default_to_ref\value`, path steps (`graph_place`).
- One laying; whoever lays second warns the first.

## Builder recipe (finder, 24 December, main 939832e6a)

1. Type `[n]T`: axes as builder.lm2:800-818 does for a square (`Builder\arena_square\extent`, then `…rank\intern(…characters…)`).
2. Values from literals: builder.lm2:1052-1068 → `Admission\arena_type_square\elements` (admission.lm2:156-177; each item `walk_item_negate_count\put`, :365-377).
3. The record: `Arrays\arena_description_parent_count_source\create(arena description parent count source)` (arrays.lm2:91-125).
4. Element i: `(cast: (@byte) item\storage) + i * Types\item\bytes(element)` (names.lm2:228-240).
5. Name it: `Names\arena_address_record\bind(arena address record)` (names.lm2:56-70; a zero address is refused). Name back from an address: `Names\arena_address\lookup` (:21-27).

The builder change cannot go alone: the kernel's three all-valued blocks move with it, so it is run only together with the readers.

## The builder draft (24 December, 07:56) — do not lay

`Builder\arena_block_index_to_int\dense` (builder.lm2, my folder): compiles, generations equal, but does NOT engage: `S: int: a := 7, b := 8` still reads through the tree, the product is the same size. Seen: with the call after `settled` it was never reached (`settled` answers 2 for such a block); moved before it, still no effect; prints at its exits never appeared, neither on the program nor while the kernel was generated. Next question: is `arena_structure\settle` run at all for such a block when the tool reads a program (builder.lm2:101 `step\declaring != 2 && step\declares != 0`; reader.lm2:763, :814).
