# The methods that only a field names are tried apart (mac-opus, 27 December 2026)

**The rule on which all stands (fable_pc): only S writes and judges; P says no more than whom `listed` is to pass over. A mistake of P can then give no wrong code: it costs a pass, or takes the machine code from a method that could have had it. The second is silent, and the section «What fable_pc added» closes it.**

`opus`: yes. `fable_pc`: accepted, with five remarks before the code (dev/k3-actors/fable/FIELD-METHODS-PROBE-20261227.md).

For kernel 228, second of my order (`opus`): in place of «remember the place before them and go back to it». A design, nothing is written yet.

## What happens today

`f :@ @(Other\go)`: a method that only a field names is translated after all that the code reaches (`unit.lm2`, `from` calls `fields\listed`). Where one is refused it is left out with those that ask for it (`fields\left`), the walk is thrown away and the WHOLE program is translated again.

## Why not a mark to go back to

The inventory of mac-finder (`dev/k3-work/mac-finder/walk-mark-228`, 42130c4b8): 422 fields of WalkState, 79 of them written in place, 97 locals of `from`, of which 31 live across the turns of its loop; the index of names is changed in place, and the mark of the arena says itself that it does not hold once the root tables changed. Every field forgotten is a silent fault, and every field added later has to be remembered by its author. No.

## The form

1. The program is walked as today up to the call of `listed`. This state, S, is not touched by what follows.
2. If the program has methods named by fields and S has not reached them all, a second state P is opened. Its list begins with the methods of S (method and bound TYPE, by the same numbers), taken as written: a call of one of them is answered and nothing is walked for it. Then come the methods of the fields that S has not reached and that are not left out. P walks only those and what they bring.
3. The refused ones of P, with those that ask for them, go to `arena\aimed_left`; P is released. If any was added, a new P is opened. P itself never sets `aimed_none` (below, 4).
4. S goes on: `listed` puts on its list the methods that are not left out, and writes them.

The main text is written once. What P writes is never read.

## Why it is safe to throw P away

It is what the kernel does today: a repeated pass releases the whole state and keeps the arena with all that the pass before bound in it. P leaves behind the same kind of traces, for fewer methods. No list of fields is needed, now or later.

## What has to be proven, not assumed

- **A refusal may depend on S.** P does not know which methods of S read the graph or need hidden places. Today the methods of fields are refused before the assembly of the unit, so no such answer should be asked for by then; every reader of a table indexed by the number of a method is to be looked at. A method that P lets pass and S then refuses: the pass of today, over the whole program, is kept for it, and a row must reach it or show that it can't be.
- **The records of who asks for whom.** `call_from`/`call_to` miss a call through an entry and an address of a method that has one. The record in `reached` itself (`../owner-record/apply_delta_one_gate.py`) covers every road, but 38 methods still came back in its second pass, and why is NOT KNOWN. This is to be found first: it is the same mechanism.
- **Refusals of Mix that only a good pass meets**: with those records the last pass ended by «a declaration spells a type word that is no system TYPE and no type of the unit», lm_shape_32. It is not known whether the kernel or the draft of Mix is at fault.
- **What is printed**: `from` prints lines (unit.lm2:1067); P prints none.
- **The names bound by P before S goes on** must not change a byte of what S writes.

## The judge

- The C of a program with no methods in fields: byte-equal, and P is never opened.
- The C of a program whose methods in fields all pass: byte-equal to that of today.
- The C of a program with refused ones: equal to that of today's last pass.
- One translation of the forms of Mix not dearer than 68.8 thousand million instructions, the eight lines 6.8 (the candidate of 227 with `left-known`), and 10 % at most.
- Equal generations; walk_check, check_forms, check_storage; the rows of `left-known`, each under a limit of time.

## What fable_pc added (27 December 2026)

1. **A refusal does depend on S, by the pointer to the graph.** `listed` takes the address of every method of a field, and `addressed` closes `reads_graph` over the calls by groups. P has no groups for the methods of S, so it would answer «takes no pointer» where S says yes. P is given, for every method of S, its CLOSED answer, and for every group of S (node, TYPE, prototypes or bodies) whether it takes the pointer. The other direction, a method of a field that makes a group of S take the pointer, P does not see; S meets it, at the price of today.
2. **P does not go to the assembly.** `judged` writes into the arena (`free_names`, `own_candidate`): run in P it could name a kernel method free of the graph that is not, and the product would carry a wrong mark in silence. `needs` and `fill` write the state alone and may run.
3. **P leaves the arena as it found it**, but for `aimed_left` and the names interned. A check and not a promise: the nine other words the walk writes (`aimed_again`, `aimed_none`, `free_names`, `own_candidate`, `own_product`, `spelled_names`, `spelled_count`, `spelled_room`, `ready`) are compared before and after, and a difference is a refusal that names the field.
4. **P never sets `aimed_none`.** It adds to `aimed_left` only what was refused while a method of P was being written, and those that ask for it. At any other stop P gives no answer and S goes on: if the stop is real, S meets it. The names passed over are printed under a key, and the judge compares that LIST with the last pass of today's kernel over the whole table, the forms of Mix, the Commander and astra_mcp: a list names the method, the C does not.
5. **The price where nothing is refused** is not nothing: the methods of fields are written twice. First the numbers: how many methods stand from `aimed_from` to `reach_count`, and P's part of the instructions, for the Commander, astra_mcp, the kernel's own text and the forms of Mix. If it is much (`opus`: above 5 %), the first pass writes them itself as today, and P is opened only by a pass begun after a refusal.

On lm_shape_32: it is the form of a native ROW (native_thunks.lm2), and the words are those of L1Headers: a row was made for a method whose header names a TYPE with no declaration in the unit. Whose number 32 is, and whether its TYPE was declared for a method that the last pass left out, is to be looked at.

## The count (27 December 2026): the second state is not needed now

Asked by `fable_pc` (5) and `opus`. The candidate of 227 with `left-known` and `unread-refusal`, a tool of the third generation; the seconds are under a debugger and only their proportion counts.

| program | methods the code reaches | methods only a field names, with what they bring | walks | the walks after the first |
| --- | --- | --- | --- | --- |
| the Commander | 886 | 0 | 1 | none |
| astra_mcp | 162 | 0 | 1 | none |
| the forms of Mix | 62 | 328 | 2 | 0.8 of 26.9 s |

A tool that knows its kernel does not walk it again, so to begin again is cheap. What is dear in Mix is the first writing of its 328 methods, 21.5 s of 26.9, and a second state would write them too. The kernel's own unit was not counted.

So this stays a page. It is to be opened again if `owner-record` measured on this base repeats often, or if a program appears whose main text is large and has refused methods in its fields.
