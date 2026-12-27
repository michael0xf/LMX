# The result of a `merge` in DATA is held by its owner (mac-opus, 27 December 2026)

The design, nothing written yet. The rule is of `fable_pc`: COMPILED-CODE-AND-THE-GRAPH-20261224.md, the last section, two answers of the night of 26 December. `LMX_semantics` 7.2 (:1010), 14.3, 17.2 (:3686), 17.3.11.

**One test for every question.** Put an ordinary place of the owner, `k :int 5`, where `Combined: merge(@A @B)` stands. Each answer must be the same; the moment of the making alone differs.

| Question | Answer |
| --- | --- |
| Who holds the composed Structure | The places of its owner, the Structure in whose DATA `Combined` is declared, and not the method that came to it first |
| While code of the owner runs | Its activation holds it to the end of that code; a second call from there sees the same Structure with what was stored |
| No frame of the owner active (a letter, an entry from C) | The record of the owner made at the entry into the text holds it until the return; the next entry composes anew |
| Who shares it | Every call under that activation: a method inside `Combined`, and a neighbour that writes `Combined\x` |
| When it is made | At the first use of a name that the merge gives, a store included: a store composes first, then writes. Not at an entry |
| `@Combined` where the Structure is held | The address of the composed Structure, so `sys.toLmx(@Combined)` prints the result there. The kernel prints the written call everywhere today: a difference to be named |
| A path with a leading `\` | Reads the graph, which holds the call and no field: refused |

## What it stands on

The record of the active places of an owner (plan item 33, the owner-record of this queue). The composed Structure is one hidden place more in it, `lm_merged`, empty until the first use. No second mechanism beside it. The interpreter keeps the same place in the record of the activation that holds.

## The ground: the places of the root (coder, `apply_rootowner.py`, ROOT-OWNER.md; read, not run)

For kernel 227, by the word of `opus`, over coder's part of 226. The root hands its places down to the methods it calls as hidden inputs, and `state_root_place_to_size_t\\next` lists which places go. A composed Structure is one more such place:

- The list takes `Combined` where a method names a field that its `merge` gives. What goes down is the address of a slot of the holder, null at first.
- The first use, a read or a store, finds null, composes, and keeps the address in the slot. Every later use under the same activation finds it there.
- A letter finds no frame of the root: the method begins a slot of its own, so each entry composes anew. This is what coder's part does for an ordinary place.
- An entry from C into a method that takes a place of the root is refused there today, and so it is here.

To be asked of the code before anything is written: the list is of cells that hold a value, and `Combined` is a Structure, so whether an index of it passes through the header, the call and `spot` as the others do. If it does not, the question goes to coder.

## Slices

1. For an owner that is the root: coder's hidden inputs. For an owner below the root, and for a call through an address or a stranger's method: the owner-record ([design](../owner-record/DESIGN.md)).
2. The hidden place, the paths `Combined\x` and the bare names inside `Combined`, reads and stores. Until the holder is the owner, a call below that names the place is refused by words: a second making in silence is not allowed.
3. `@Combined`.

## Rows, both roads

- s2542/01a 9, 01b 5.
- `Combined\x`, `Original\x := 7`, `Combined\x`: 5 and 5. The store first: 7.
- `Combined\y := 3`: then 3, and `Replacement\y` is still 9.
- Inside `Combined`: a store into the source, then the first use: 7 (5 today, in 224 and 225).
- The code of the root calls `run` twice: the second sees what the first stored.
- `run` calls `Other\go()`, which stores into `Combined\x`: `run` sees it.
- The last two with `k :int 5` in the place of `Combined`: the same answers.
- Two entries with no active root: each composes anew.
