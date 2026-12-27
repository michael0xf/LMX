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

## NOT IN 227: the translation of a program with refused methods in its fields (27 December 2026)

Found by `opus` with the forms of Mix (`docs/com.mtk.map/validation/native/check_forms.sh`): the translation never ended. A method written in a field of the program (`f :@ @(Other\go)`) is translated last; a refused one is left out (`arena\aimed_left`) and the WHOLE program is translated again. One that calls it leaves with it by the record of the call; a call through an entry had no such record, so the refused one came back in every pass and was noted as new.

`apply_delta.py`, over this part: a call through an entry is recorded apart (`enter_from`, `enter_to`, read by `left` alone), and a method that is in `aimed_left` already is nothing new. It ends: every pass makes the list longer or is followed by the last one. Equal generations, C 2c2411a62f742283.

| instructions, thousand million | clean 226 | with the delta |
| --- | --- | --- |
| eight lines that are refused (`opus`) | 11.32 | 11.66 |
| forms of Mix, one translation | 284, two passes | 506, three passes |

The limit of `opus` is 10 %, so the three parts go to 228. The clean 226 needs two passes by chance: its first pass is broken off among these methods and it writes none of them. The hole in `left` is in 226 too.

`apply_delta_one_gate.py` is NOT to be merged: the record made in `reached` itself, 734 thousand million and a refusal of Mix, «a declaration spells a type word that is no system TYPE and no type of the unit», lm_shape_32. Why 38 methods still come back in its second pass is not known.

For 228: do not begin again. Keep the place where the methods of the fields begin (the list, the sinks, the tables), and go back to that place alone; the 2526 methods before it are written once.

## On 227 (7098bae00), 27 December, the evening

Laid over `left-known`, `root-group`, `assembly-refusal`, `asked-by`. `apply_delta.py` and `apply_delta_one_gate.py` are not needed any more: `../asked-by` is what they looked for. The numbers of `size_t_to_ref_char_group` are 36 to 38 now (35 is of the number library), `called` stands where the base has it.

Generations equal. The forms of Mix: 70.69 thousand million instructions, 68.88 without this part, +2.6 % (it was +78 % in the morning), exit 0.

NOT READY: the C of the forms of Mix does not compile with it, «assignment to cast is illegal». 40 methods of fields are written for the first time, and one of them stores an address into a field found by name, `dictionary\constructor := factory`. That C is wrong in 226 and 227 as well (a program of seven lines shows it); it is the place of `../store-name`, which has to be laid and asked.

The refusal `lm_shape_30`/`lm_shape_32` («a declaration spells a type word…») is NOT of this part, though I said so: the clean 227 gives it too by a tool of the first generation. The TYPE is `Calls_Host`.

## Ready for 228, 27 December, the evening

Over 227 with left-known, root-group and its delta, assembly-refusal, asked-by, need-shadow, and with store-name, pointer-input, alias-typedef after it: generations equal, C 400cd676d8c97400, 21 rows of 21, the forms of Mix 70.47 thousand million instructions (68.7 by the clean 227), their C compiles and the run answers 0. It needs store-name and pointer-input: without them the C of the forms of Mix does not compile.

THE NEIGHBOURS of the whole stack, 27 December, 18:04: 408 rows of the table by the names field, address, callback, call, store, bare, hidden, alias, catch, owner, formal, root, walk_check and check_*: 401 right. The seven: `refused_callback_hidden` has its new words (ACCEPTANCE-CHANGED.tsv); `bare_deref_result` answers 3, which is what 227 expects; `kw_bare`, `kw_bare_compound`, `bare_thread_path`, `include_bare`, `include_alias` cannot be asked by the runner of this folder (its preparation of the root is old) and are red with the clean kernel too.
