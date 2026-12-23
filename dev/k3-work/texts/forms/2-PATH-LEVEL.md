# 2. `path_level`: a path through a TYPE group, and the dense `[2]int` of it (texts, 23 December 2026)

Blocks 23, 67; 112 and 114 are another case, at the end. `S` is `html/LMX_semantics.en.md`, `G` the grammar. **D** is mine, not his. The kernel was read, not run.

**Two slices, by the ruling of `opus`.** A, for `examples`, behind `call_result`: the path over the group as the graph holds it today, the written tree. B, later and alone: the dense `[2]int`.
**What he did not name.** A: the value is taken at translation, and a write by such a path is refused until B. B: nothing; that a group is a tree until its values are there is his own S:436.

## Slice A: `S\int\x` and `S\(1)int\x` over the written tree

Today S holds a Structure named `int` with the cells `:=`(`count`, `1`), `:=`(`limit`, `12`). The builder, the reader and the printer do not change.

**The walk** (`walk.lm2`):
- the step `int`, in `state_step_to_int\advance`: `state_holder_name_to_ref_lmx\level` finds no Structure of that name, because a block that only declares is none for it. There the step asks for a Frame of
  the name that `state_frame_to_int\declaring` says only declares, and makes it the container. More than one: the refusal that stands there, «the name is declared more than once at this level; write (i)name»;
- `S\(1)int`: `counted` already makes such a Frame the container; nothing to do;
- the step `x` in such a container: the names are the ones `state_slot_limit_to_int\headed` tells, with the TYPE of the head. `state_container_limit_to_int\scan` does not see them, because it looks for a block
  INSIDE the container and here the container is the block;
- the text: the literal at the right of `:=`, converted to the TYPE of the head. Not `graph_place`: the record of `1` says how the number is written and has the width of the first TYPE that holds it, so a read of
  it as `@long` or `@char` is wrong.

**The interpreter** (`interpreter.lm2`): `structure_name_to_ref_lmx\field` finds the block, but `state_holder_to_int\reached` looks for a record of the name x. In a block that only declares it takes the right operand
of `x := v` and makes a value of the head's TYPE, as `blocked` does.

**Refused in A.** By name, `errors`: the group declares no such name; two groups `int` without `(i)`. `unwritten`: `path_level write` and `path_level address` (there is no record of the TYPE to write or to point
to), `path_level computed` (the value is no finished number), `path_level value` (`int: a b := 1`, the path to `a`).

**Cases of A.** 67: `Object\int\count` 1, `Object\int\limit` 12, `Object\remaining()` 11. 23: `Point\int\x` 4, `Point\int\y` 5. `long: big := 1`: `S\long\big` 1. Two groups in S: `S\(1)int\x` the second; `S\int\x`
refused. A write: refused by name. All native and interpreted alike. The kernel's C stays byte for byte: no source of it has such a path today, else it would be refused.

# Slice B: the dense `[2]int`

## His sentences

- S:274 «The group `S: int: x := 10, y := 20` remains a named `int` field containing a dense `[2]int`. Its values are contiguous, and element names come from the same common table. The paths
  are `S\int\x` and `S\int\y`. Repeated type groups use ordinary occurrence selection, for example `S\(1)int\x`.» The same: S:400, S:473, G:136.
- G:1472 «In DATA/CODE a grouped type head retains a dense named array.»
- S:278 «Source restoration distinguishes a single record from a declaration group».
- S:436, a group whose values are not there: «The concrete type and dense storage are created after the required values become available in the frame.»
- S:2041 «Ordinary dense elements hold their declared T values.»

## Which cells the builder makes

`S: int: x := 10, y := 20`, at `arena_structure\settle`, where a Frame headed by a TYPE is left as written today:

| Address | What stands there | Its name in `address → name` |
| --- | --- | --- |
| the slot of S | the address of one record of the TYPE `[2]int`: `Lmx {parent S, length 2, storage}` | `int`, by the address of the record |
| `storage` + 0 | the `int` 10, no TypeRef before it | `x`, by the address of the element |
| `storage` + 1 | the `int` 20 | `y` |

The Structures `x := 10`, `y := 20` are no longer in the graph. The values are converted to the TYPE of the head as a single `x :int 10` is.

**Which groups (D).** Only a block all of whose cells are `name := value` with a finished value, of a scalar or a pointer TYPE. Every other one stays the tree it is today:
- a name without a value or with a computed one (`int: a b c := 1`, `int: a := f(), b := 2`): by S:436, and because an element has no TypeRef, so a dense Array cannot say «absent»;
- a block that holds `return:`, a method, a comment or a Mix mark: the Array has no place for them (a group may be named by a TYPE word and hold methods, `tests/losses_type_groups.lm2`).

So every reader below meets BOTH forms; over the tree the path stays as slice A made it.

**The question of `opus` to fable_pc:** could the description of the group say that an element is absent, so that one form lives in the graph? Mine (D): no. «Absent» could be said so, but `a := f()` has to
keep its computation (S:276 «The complete computation in `x :int f()` is retained»), and an `int` element has no room for it: the description would become a second store of the values. **fable_pc's answer:** two forms, and they are his, by S:436; a table of «absent» beside the Array would be a shadow structure.

## What each reader then sees

- **The kind of the cell.** `Graph\cell_asked\kind` answers `record` for such a cell, the same as for `name :[2]int [10 20]`. What tells them apart (D): the name of the record is the word of its element TYPE.
  One method should answer «a dense group», and all readers ask it.
- **The printer** (`sys.toLmx`). Without that question it writes `int :[2]int [10 20]`, and the names are lost; a `char:` group becomes a string. With it: `int: x := 10, y := 20`, each name from the address of
  the element, each value by the scalar speller of the element TYPE. Text → graph → text → graph gives the same graph.
- **The reader** (`sys.fromLmx`) changes nothing: it gives the written tree, and the builder makes the Array.
- **The walk.** `state_member_to_ref_lmx\declared` tells the names of a block for five callers in `walk.lm2`; the list of places keys a place by its slot (`PlaceEntry\cell`), and an element has none: it needs the Array and
  the number of the element. Inputs, defaults, `const` and the locals of CODE go through these places.
- **The interpreter.** `blocked` declares the names of a block from its cells: it takes them from the elements. A place it aims at is the address of a record with a TypeRef before it (`state\target`); for an
  element the TYPE comes from the Array and must be carried beside the address. Reading before the address of an element is an error.
- **`copy`** shares the Array; **`merge`** and the transfer of a graph copy it, and must bind the names of the new elements. **The collection** asks whether a name's address is live by its chunk, which holds for an element too.

## The path in C, and what is known at translation

The slot of the group and the number of the element are known. A record is read today by `graph_place`; here the owner is the Array itself, which has a parent, so `graph_node` reaches it, and one index follows:

```text
((cast: (@int) (<the node of S\int>)\storage))[0U]      read, store and address are this one place
```

In `state_step_to_int\advance` the step `int` meets no Structure of that name and refuses; it has to make the Array the container, and the next step chooses an element by its name. `counted` (`S\(1)int\x`) likewise.
A write `S\int\x := 7` changes the element. A constant group is replaced by its literals, as today.

## Refused by name

By his sentence, into `errors`: the Array has no element of that name; two elements of one name without `(i)`. Not written yet, into `unwritten`: 
`path_level element`, a group of Arrays or Structures (`[]int: short := [1 2], longer := [1 2 3]`, S:2064).

## Cases

| Block | What | Value |
| --- | --- | --- |
| 67 | `Object\int\count`, `Object\int\limit`, `Object\remaining()` | 1, 12, 11 |
| 23 | `Point\int\x`, `Point\int\y` (G:436) | 4, 5 |
| — | `Object\int\count := 3`, then `Object\remaining()` | 9 |
| — | two groups `int:` in S, `S\(1)int\x`; then `S\int\x` | the second; refused |
| — | `sys.toLmx(@Object)`, read again and printed again | the same text; `int: count := 1, limit := 12` in it |
| — | `length(@(Object\int))`; the difference of `@(Object\int\limit)` and `@(Object\int\count)` | 2; one `int` |
| — | all of the above interpreted | the same |

Only the paths and 1, 12, 4, 5 are the book's; the rest is mine from his rules.

## Slices

1. The one question «a dense group» and all the readers, over a graph made by a test; no source changes its graph. 2. The builder, for DATA, with the path to an element, its write and its address. 3. The builder, for CODE: a commit of its own, never with 2, with a measure of what it does to the walk's list of places and to the kernel's C.
**The gate.** The kernel's own sources hold 567 blocks under a TYPE head (counted by a text search, with and without values), most of them locals in CODE. A literal `0U` becomes the value 0 of `size_t`, so the C text may change where the meaning does not: slices 2 and 3 are proved by the acceptance and a new fixed point, not by equal bytes with the old C.

## 112 and 114 are no TYPE group

`Copied: copy(@Original)`, then `Copied\x`. The builder makes no cell: «The `copy` syntax stays in the source graph; the surrounding namespace consumes the operation's result when its role requires it» (S:2374).
- **`copy` (112), D:** «new slots that initially hold Original's addresses», so `Copied\x` is the record of `Original\x`, known at translation: 5 and 8, and a write through one is seen through the other (S:2399). A
  view of the slots of `Copied` needs real slots: refused, `path_level copy_slots`.
- **`merge` (114):** the result has records of its own (S:2428), 5 and 9. Refused, `path_level merge` (ruled by `opus`).
  **The gap, for the author:** 1. `Combined: merge(@Original @Replacement)` makes new records. 2. No call enters `Combined`; the book says only that «the surrounding namespace consumes the operation's
  result when its role requires it» (S:2374). 3. When are the records made: once, at the start of the program, or at the first read of `Combined`?
- **106** (`math\double\sqrt`) is a branch under `case:`: page 3.
