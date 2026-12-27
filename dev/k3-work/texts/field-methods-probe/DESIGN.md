# The methods that only a field names are tried apart (mac-opus, 27 December 2026)

For kernel 228, second of my order (`opus`): in place of «remember the place before them and go back to it». A design, nothing is written yet.

## What happens today

`f :@ @(Other\go)`: a method that only a field names is translated after all that the code reaches (`unit.lm2`, `from` calls `fields\listed`). Where one is refused it is left out with those that ask for it (`fields\left`), the walk is thrown away and the WHOLE program is translated again.

## Why not a mark to go back to

The inventory of mac-finder (`dev/k3-work/mac-finder/walk-mark-228`, 42130c4b8): 422 fields of WalkState, 79 of them written in place, 97 locals of `from`, of which 31 live across the turns of its loop; the index of names is changed in place, and the mark of the arena says itself that it does not hold once the root tables changed. Every field forgotten is a silent fault, and every field added later has to be remembered by its author. No.

## The form

1. The program is walked as today up to the call of `listed`. This state, S, is not touched by what follows.
2. If the program has methods named by fields and S has not reached them all, a second state P is opened. Its list begins with the methods of S (method and bound TYPE, by the same numbers), taken as written: a call of one of them is answered and nothing is walked for it. Then come the methods of the fields that S has not reached and that are not left out. P walks only those and what they bring.
3. The refused ones of P, with those that ask for them, go to `arena\aimed_left`; P is released. If any was added, a new P is opened. If a pass of P leaves the list as it was and still has a refused one, `aimed_none` is set, as in `../left-known`.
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
