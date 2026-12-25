# A view of the slots of a Structure in the interpreter (25 December 2026, over 206, c9e72137e)

`slots :@[]@ @S` (LMX_semantics 12.1.5, 14.1.1) was refused, «a place of this TYPE is not interpreted yet»: `@[]@` took an Array of addresses alone.

`apply.py KERNELFOLDER`, interpreter.lm2, three places: `@[]@` takes the address of a Structure; its elements are the slots; an index outside is the failure `interpreter`, as of any Array.

Tests:
- interpreter_slot_view, thirteen cases; five of them ask the paths AFTER a store, by the graph as it stands: `S\a` and `S\b` are refused by words once S has two `b` and no `a`, `S\(0)b` and `S\(1)b` reach the record.
- view_slots, rewritten to what is specified: the slots, the records, pointers taken before the store; no path that the store could have moved.
- view_slots_translated: a text is translated by sys.translate without a refusal; its slot of `a` is given the record of `b`; the same graph translated again is refused at `S\a`. So the compiled half after an explicit translation agrees with the interpreter. That new code is put into the running program at `endturn` is not written yet.

THE WINDOW (LMX_semantics, «Editing the graph leaves native entries in place … Before that boundary the time at which an executable edit takes effect is unspecified»). The program compiled BEFORE the store keeps its targets; measured of 206, S {a 1, b 2}, D {x 5, y 8, In {z 4}}:
- `slots[0] := @(S\b)`: S\a, S\b are 2, 2, in the running method and in one called after the store; `S\a := 9` makes S\b 9;
- `slots[0] := @(D\y)`, `S\a := 3`: D\y is 3, D\x stays 5;
- `slots[1] := @(D\x)` besides: 2, 5;
- a middle step, `others[2] := @Other` {z 6}: D\In\z is 6.
The interpreter answers by the graph and refuses the first. Neither is at fault (the author, 25 December: LMX_blog/2026-12-25-frame-and-graph-only.md); the binding once planned for the interpreter is cancelled.

FOUND beside it, old (205 too), not of this part: sys.translate falls by the stack on the text
```
S:
    a :int 1
Peeker:
    return: int
    read:
        return: S\a
r :int Peeker\read()
```
A line of the top level declared by a call, the called method reads a field of the top: the call is written into its own hidden input without end (Walk hidden, bind, emit, call_text). `Peeker\read()` alone goes.

PROOF (RP7, macOS, 25 December, over c9e72137e): generations equal, the C of main by the two tools the same byte for byte; 129 cases asked, 129 passed. That run holds the kernel's change and the first eight cases of interpreter_slot_view; the tests were written on after it: interpreter_slot_view with thirteen cases, view_slots and view_slots_translated give 0 over 206 with interp-method, no-value, context-type, top-rows and mac-sonnet's root-field laid, and view_slots_translated is asked once more in the proof of ../own-initial.
