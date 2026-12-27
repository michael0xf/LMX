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

The last form, over the kernel of 226 as it stood that morning (225 with index-entry, aim-callable, copy-path, found-arith, cast-found, then coder's `apply_rootowner.py`, `apply_threadfree.py`, `apply_ownwords.py` of f8d304669). To be repeated over the commit of 226 when it is out.

- Generations 2 and 3 are equal, C 2c70f6a0d7821981. The kernel holds no link, so its own C is the C it had but for the head line.
- 363 rows asked, 362 as before. The one that differs is `entered_helper`: a refusal before, 12 now (ACCEPTANCE-CHANGED.tsv).
- The rows of ACCEPTANCE-ROWS.tsv are right on both roads; twenty twins by the interpreter.
- The cost of a translation: 1.02 for astra_mcp, 1.01 for the Commander, in instructions; the limit is 1.25.

## Refused by words, not written

- A method called back from outside its owner that takes a place by `context:`, or stands under a `catch: interpreter`.
- A method so called that takes a place of another owner above the caller too.

## Added since the first form

- The function around a method, and the one around a guarded call, carry the whole header: the inputs, the places of the owners above, of the context and of a failure. Before, `record_both` gave C that does not build, and so did `guarded_place` in 225 without this part.
- A method called back that can fail (`throws`) hands its failure and its values on: `record_thrown` 40, `record_failing` 52.
- A local that bears the name of the owner's place stands apart from it in the interpreter: `record_local`, `record_local_single` 58, `local_alone` 3, `local_after` 43. It reads the bits `masks` of the table of needs as coder's part fills them.

## Known

- `entry_own_through` stands in `programs/` with a signature of its own name; the older text in `../entries/open` gives its Structure to `Calls\Host`, which 225 refuses for another reason.
- An address of a method that itself needs a place of an owner, KEPT in a variable, is refused by words as in 225; handed to a call, it is right.
- `record_turn` was asked of compiled code alone.

The numbers of `size_t_to_ref_char_group`: 35 to 39 are taken in the joint tree of 227 (39 is `number\power\real_into`, which had 35 as well and was never seen). New rows begin at 40.
