# The tables of the modifiers in the kernel: how they are kept (mac-opus, 29 December 2026; for 233)

The form is fable_pc's: `dev/k3-actors/fable/MODIFIER-TABLES-20261229.md`. The count is beside this page (COUNT.md). Read on the tree of 232K with
assign-array-field and execution-roots (`build/texts/mc/f34`). Nothing is written in the kernel yet.

## The draft

`modifiers.lm2` has the set of addresses already: `head_address\contains`, `arena_head_address\add` and `\remove`, over the common module RowTable
(width 1). It was drafted on 14 December. Only one test calls it (`repair_graph`); no graph has such a table, and the root of an arena has no field for one.
It is the set to connect; no new module is needed.

## What asks today

- `arena_node_to_int\frozen` climbs by `parent` and compares the TEXT of every name with «immutable». It is asked at six places: the
  interpreter's three writes, `Names` (the write through an address), the copier (`\sound`), the translator (`state_immutable_to_int`).
- `independent` is asked by the search of a name upward (builder, walk, interpreter: about fifteen places, one lookup of the word at each level) and by
  the copier (`\qualified`, `\cut`).
- `const`, `case`, `context`, `required` are asked by the word of the block itself, while its cells are read: such a reader stands at the block already
  and needs no table. Only a reader that comes from the child needs one. mac-finder's list (MODIFIER-READERS-20261229.tsv) is to be divided so.

## Who lays content under a word

1. the reader and the builder: a text (`Builder\arena_root_from\graph`, and `\continued` for a text added to a root that stands);
2. `GraphPut`: a graph made ready at the start and `sys.fromLmx` of one;
3. the copier: `merge`, a made Thread, a letter, `sys.translate` (Astra's file: the call is mine to describe and Astra's to write);
4. what changes a finished graph: `sys.append`, `sys.resize`, `sys.changeParent`, an assignment that puts another record in the slot.

The builder replaces cells while it works (a literal takes the record of its value), so a mark set when a cell is laid may stand for a dead address.
The marks are therefore set at the END of the construction, over the blocks met: a block is noted when its name is given (one comparison of two
addresses, the word being interned), and at the end the direct children of each noted block are marked.

## Order of the work

1. The fields in the root, the marks of 1 and 2, the sweep by the collection, the checkpoint, the sealed tables of the kernel. Nobody reads the tables.
2. The judge (mac-haiku): for every address of a graph, the table's answer and the climb's; differences by word and by line.
3. The marks of 3 (Astra) and of 4; the judge over a merge, a made Thread and a letter, on both roads.
4. The readers of `immutable`, then of `independent`, change over; then those of the four other words that come from the child.
5. The checked write through an address (dev/k3-work/texts/immutable-address).

## Told by fable_pc (29 December)

1. **The block itself is marked too**, by one row of the same table: a field added to it later would stand under the word without a mark. So the
   tables answer as `frozen` answers today. 104 rows more in the graph of the kernel.
2. **An empty word beside a Structure is no form of the language** (9.3.4: a modifier receives a value or a declaration; 14.3.3). Its neighbours are not
   marked; `frozen` stays as it is; the copier's reading of it (`\qualified`, `\cut`) goes, by Astra's hand, but only after a list of the places
   where such a word stands (mac-finder; to fable_pc, and to the author if his own texts have one).
3. **The key is never the address of a slot** (the architecture of 14 December, for names; the same for marks). `required: left` marks the declaration of
   the input that the name means. A declaration with no value has a record by the book (:133: the TypeRef of the absent type and no byte of value), and
   that record is marked. A place under `context:` or `required:` whose slot has no record at all departs from :133: two or three such cases, with what
   is in the slot, go to fable_pc.
4. The tables are done because the specification has them, not for speed.

## Step 1 (apply.py; written on 29 December, UNPROVED: not built yet)

Over 232K, assign-array-field and execution-roots. A new module `modifier_marks.lm2`; the root has one field more, `marked`: a Structure of six sets, one for
a word, each made by its first mark. A block is marked when its cells are laid: by `GraphPut\put\settle` for a ready graph, by the builder at the end of a
Structure and when a waiting cell takes its record. The collection keeps the sets and sweeps their rows; a checkpoint returns them; a joined arena gives its
marks. Behind the arena's own sets others are asked, as with the names: `arena\marks_behind`, the kernel's sealed sets or those of an arena behind this
one (found by mac-sonnet: whoever sets the names behind sets this too). `required: left` marks the declaration of `left` that stands beside the block.
Nobody reads the sets yet. To be done after it builds: three generations, the judge of mac-haiku, the memory and the time of the start.

The empty word beside a Structure (mac-finder): two programs of the acceptance and no text of the books: `merge_retain_beside` and `merge_held_twice`
(`independent:`, under it an empty `immutable:` with `Branch:` beside it).

## The readers of `independent` (29 December; the list is mac-haiku's, READERS-independent.tsv, 19 places without the copier)

They stay as they are. All but two climb the ancestors and ask whether the level they stand at IS the block `independent:`; they stop there and have read the child
below it already. The table marks the child as well as the block, so `holds(level)` would stop one level too early, before the child's own fields are read. The place is the
same as with `const`, `case`, `context`, `required`: the reader stands at the block already, and asks one name, the same price as one question of the table.
`walk.lm2:23989` asks the parent of the container; the container may be the block itself, which is marked too, so it stays as well. `modifiers.lm2:112` compares a word.
The set of `independent` is for whoever asks of a child: the copier (its question «both `independent` and `immutable`», ASTRA.md).

## Step 1 is judged (29 December, macOS, generation 1 over 232K)

The judge (tests/judge_modifiers.lm2, by mac-haiku, mended here): on **494 837 addresses of 494 837** the answer of the tables is that of today's climb; no difference.
Yes on both sides: immutable 492 947, const 131, independent 5, context 7, required 5, case 2. **`context`, `required`, `independent` and `case` are proved on the sample
alone** (Sample in the judge): the kernel's own graph has no such block.

The first run found 15 differences: a place that only bears the name of a modifier (`context :@CollectionFields …`) was marked as a block. A declaration is one cell whose
first is the colon (Builder\arena_place_declared_to_ref_lmx); such a one is passed over now.

Next: the readers of `immutable` ask the table (mac-sonnet, dcdc99c20). The same judges, asked by fable_pc: the source graph, after a merge, in a made Thread, in a letter,
both roads; equal generations; the whole table; the instructions of a checked write and the memory of the start (301 against 856 at four levels on the page).
