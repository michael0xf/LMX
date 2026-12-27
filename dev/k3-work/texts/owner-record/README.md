# The record of the active places of an owner (mac-opus, 27 December 2026; plan item 33)

For kernel 227, over the parts of 226: index-entry, aim-callable, copy-path, found-arith, cast-found, and `apply_rootowner.py`, `apply_threadfree.py` of coder. `python3 -I apply.py KERNELFOLDER` (layout, message, thread, calls, unit, walk, interpreter). The design and its reasons: [DESIGN.md](DESIGN.md).

`LMX_semantics` 17.2: «The active frame of `outer` supplies the place». An owner calls a stranger, and the stranger calls a method of the owner back: that method takes the place of the owner that is active. Before, compiled code refused it by words and the interpreter took a copy at each call where the owner did not read the place: 45 and 45 for 45 and 50.

- **One question for both roads**, `state_owner_to_int_doubtful\brought`: which places of an owner a method of it takes when a stranger that the owner reaches calls it. Read once an owner, and only where a group inside takes a place of it.
- **Compiled.** A stranger calls through the entry of the method. The entry looks for the place in the records of the Thread, the nearest first; where there is none it makes the place from the graph, links it, calls, unlinks. A method of the owner itself links its own places at its head, and the function around it, `…_lm_owned`, written as the guard of a catch is, unlinks them; a direct call of such a method goes through that function. A direct call of an owner with no doubtful call pays nothing.
- **A call through a kept address** is a doubtful call too: a method whose address the program takes, `@m`, `@(G\m)`, and which takes a place of its owner.
- **Interpreted.** The activation holds those places under `lm_name` and hands them on; an Array too.
- **A turn** begins with no record, and so does a letter, another Thread, and a body that is started with a graph of its own (:3686). A guard of `catch: interpreter` gives the records back after a leap.
- **The interpreter inside a compiled owner** refuses by words: the places are variables of C there. It copied in silence before, 40 (`record_compiled_owner`).

## Proof

Generations equal, C 15df81435b1dff0a. The kernel before the part gives the same C by the new tool but for the signature line. No owner of the kernel has a doubtful call, 0 links; cost of translation 1.01 and 1.01. Rows: 251 of 252, those of Threads, turns, letters and lanes among them; the one is `entered_helper`, 12 now (`ACCEPTANCE-CHANGED.tsv`). Twelve programs right in the interpreter. On this last form, both slices: astra_mcp and the Commander hold no link and no function around a method, and no line of a program differs but the kernel's own; the interpreter on a program with no doubtful call, 20 000 calls: 28.82 and 28.75 thousand million instructions before, 28.94 and 28.90 after.

## Refused by words, not written

- A method so called that can fail (`throws`), takes a place by `context:`, or stands under a `catch: interpreter`: `record_thrown`, compiled. The interpreter answers 40.
- A method so called that takes a place of another owner above the caller too.

## Known

- Two programs of a local that bears the name of the place, `programs/record_local.lm2` and `record_local_single.lm2`, 58: compiled code is right on the first, the interpreter answers 8 on the single form in silence and refuses the other by B5. coder mends the cause (`apply_ownwords.py`, the scan of the places a method reads); they become rows when that is laid.
- `entry_own_through` stands in `programs/` with a signature of its own name; the older text in `../entries/open` gives its Structure to `Calls\Host`, which 225 refuses for another reason.
- An address of a method that itself needs a place of an owner, KEPT in a variable, is refused by words as in 225; handed to a call, it is right.
- `record_turn` was asked of compiled code alone.
