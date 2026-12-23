# Step B of WALK-STATE-IN-THE-FRAME: the place a path ends at is part of the answer of its type walk (texts, 23 December 2026)

**A mechanism the author did not name:** none. The fact moves from the state of the walk into the record that the walk of one expression already fills.
Read: every use of the six fields in `walk.lm2` of step A (d235c412f), 166 of them. Nothing run.

## What the six fields are, by their uses

| Field | Written by | Read by | What it is |
| --- | --- | --- | --- |
| `path_cell`, `path_owner` | `advance`, `counted`, `computed`, the call's typing | the text side, AFTER a whole `type(state slot cell)`: `graph_place`, `constant`, `immutable_address`, `empty_target`, `lexical_path`, `path` | the ANSWER of one walk: the place the path ends at |
| `method_ref` | `path` (the last step is a method that is not called) | the same readers | the same answer, of the other kind |
| `container` | `start`, `advance` and its steps | the next step | where the walk of ONE path stands now |
| `path_owner` again | `written`, `array_local`, `view`, `framed`, `path`, `bind_write`, `hidden` | `graph_node`, `pointed_field`, `graph_input`, each at its first line | an ACTUAL handed over through the state |
| `first_cell`, `first_owner` | `hit` only | whoever has just called `find` or a scan | the answer of a LOOKUP: group D of the page, not a path |

## The move (D, mine)

1. **The answer goes into `WalkType`.** Every caller of `type` has a record of its own for it (`state_to_ref_type\cell`), and `type` clears it at its first lines.
   Three fields more: `path_cell`, `path_owner`, `method_ref`. A path inside an index, an actual or a `type(x)` has another record, so it cannot overwrite the outer one, and nothing is saved.
2. **`container` goes into the same record**, `out\container`: `start` and `advance` get `out` (`path`, `call` have it already). `advance`, `counted`, `computed`, `indexed` move to a group with `out` in its signature.
3. **`path_owner` as an actual becomes an input**: `graph_node`, `pointed_field`, `graph_input` get the Structure by name.
4. **`first_*` stay until D.** They are written in one place, by the lookup. Their three saves stay with them, and so does nothing else of the six: 4 of 6 fields and 11 of 17 saves go.

Order, each its own share with the same proof: 3 (small), then 1, then 2.

## Where the result may differ, and what I do then

Today a place left in the state by an EARLIER walk can be read by a later reader: `counted` clears it by hand, «the place of the last of them is no place of this call». With a record of its own such a remainder is gone.
If the C of a kernel source or a case changes by that, it is a fault found: I report it with the program and do not fit the code to the old text.

**Proof:** the C and the text of main byte for byte, three generations, the cases of paths, calls and constants, then the whole acceptance.
