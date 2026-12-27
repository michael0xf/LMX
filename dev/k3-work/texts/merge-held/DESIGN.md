# The result of a `merge` in DATA is held by its owner (mac-opus, 27 December 2026)

The design; nothing of the kernel is written yet. The rule is of `fable_pc`: COMPILED-CODE-AND-THE-GRAPH-20261224.md, the last section, two answers of the night of 26 December. `LMX_semantics` 7.2 (:1010), 14.3, 17.2 (:3686), 17.3.11.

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

For kernel 227, by the word of `opus`, over coder's part of 226. The root hands its places down to the methods it calls as hidden inputs, and `state_root_place_to_size_t\next` lists which places go. A composed Structure is one more such place:

- The list takes `Combined` where a method names a field that its `merge` gives. What goes down is the address of a slot of the holder, null at first.
- The first use, a read or a store, finds null, composes, and keeps the address in the slot. Every later use under the same activation finds it there.
- A letter finds no frame of the root: the method begins a slot of its own, so each entry composes anew. This is what coder's part does for an ordinary place.
- An entry from C into a method that takes a place of the root is refused there today, and so it is here.

### Asked of the code (27 December, 06:10; read in the kernel of 227 with the owner-record, not run)

- `Combined` does not pass as it stands. `state_root_place_to_size_t\next` walks the list of places of the root (`PlaceList`, `state_places_ensure`), and that list holds declarations and records alone; a Structure whose body is `merge(..)` is a group there.
- The three mechanisms ask one and the same list: coder's hidden inputs of the root, the table of needs (`NeedTable\places`), and the owner-record (`state_owner_to_int_doubtful\brought`). So ONE new entry of the list serves all three, and no fourth mechanism is written.
- The entry: the name `Combined`, the TYPE `@Combined`, a first value of 0, a mark «composed». Only where the body of the Structure has a written `merge`; a `copy` keeps its own way.
- What is to be added beside the entry:
  1. the scan of needs: `Combined\x` needs the place by its first step; a bare name inside `Combined` that its `merge` gives needs it too, and the scan does not know that today;
  2. the use: `Combined\x` and such a bare name are written as a step through the place, after a call that composes where the place is 0. The refusal at the step of a path («a path into a Structure written as a `merge`») goes, and so does the copy at the head of a method, `lm_c_<name>`, which takes each name by itself before the first line of the method: that is why a store into the source before the first use is not seen (row 3, 5 for 7);
  3. the interpreter: the same entry in the list of the names of an activation, kind 5 of the owner-record.
- coder changes the scan of needs once more in 226 (`apply_rootneed.py`), so step 1 is written over the commit of 226 and not before.

The programs are of mac-haiku: `dev/k3-work/mac-haiku/merge-held/`.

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
