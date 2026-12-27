# The record of the active places of an owner (mac-opus, 27 December 2026; plan item 33)

For kernel 227, over the parts of 226: index-entry, aim-callable, copy-path, found-arith, cast-found, and `apply_rootowner.py`, `apply_threadfree.py` of coder. `python3 -I apply.py KERNELFOLDER` (layout, message, thread, unit, walk, interpreter). The design and its reasons: [DESIGN.md](DESIGN.md).

`LMX_semantics` 17.2: «The active frame of `outer` supplies the place». An owner calls a stranger, and the stranger calls a method of the owner back: that method takes the place of the owner that is active. Before, compiled code refused it by words and the interpreter took a copy at each call where the owner did not read the place: 45 and 45 for 45 and 50.

- **One question for both roads**, `state_owner_to_int_doubtful\brought`: which places of an owner a method of it takes when a stranger that the owner reaches calls it. Read once an owner, and only where a group inside takes a place of it.
- **Compiled.** A stranger calls through the entry of the method. The entry looks for the place in the records of the Thread, the nearest first; where there is none it makes the place from the graph, links it, calls, unlinks. A method of the owner itself links its own places at its head. A direct call pays nothing.
- **Interpreted.** The activation holds those places under `lm_name` and hands them on; an Array too.
- **A turn** begins with no record, and so does a letter and another Thread.

## Proof

Generations equal, C 3d21d34f4ba5ffa7. The kernel before the part gives the same C by the new tool but for the signature line. The kernel, astra_mcp and the Commander hold no owner with a doubtful call: 0 links written; no line of a program differs but the kernel's own. Cost of translation 1.01 and 1.00. The interpreter on a program with no doubtful call, 20 000 calls: 28.97 and 28.99 thousand million instructions before, 28.93 and 28.88 after. Rows: 201 of 202, the one being `entered_helper`, 12 now (`ACCEPTANCE-CHANGED.tsv`); after that run the closure of an owner of a program was made to skip the kernel's text, and the rows of the owner were asked again. Eleven programs right in the interpreter.

## Refused by words, not written

- A method so called that can fail (`throws`), takes a place by `context:`, or stands under a `catch: interpreter`: `record_thrown`, compiled. The interpreter answers 40.
- A method so called that takes a place of another owner above the caller too.
- `entry_own_through`: the address of a method whose signature is no general one and which takes a place of an owner, as in 225. The interpreter answers 67.

## Known, not refused

- A call through an address is not seen by the question: an owner whose method is called back by its address alone links nothing, so the entry makes a copy.
- An interpreted method under a compiled owner, and a compiled one under an interpreted owner, do not find each other's places.
- `record_turn` was asked of compiled code alone.
