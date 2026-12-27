# finally over 4a: the records of the owners at a landing (mac-sonnet, 27 December 2026): for opus, 228

`python3 -I apply.py KERNELFOLDER`, after finally4a, in a kernel that has mac-opus's `owner-record`. walk.lm2 only.

A landing of a scope with `finally:` takes the top of the owners' records before `setjmp` and gives it back before the action, by the same two methods
as the guard of `catch:` (`Thread\owners_to_ref\top`, `Thread\owners_to_int\back`). Without it a method that left past a record it linked leaves the
record pointing at a dead frame, and a call by a stranger in the action reads it.

**Row** ACCEPTANCE-ROWS.tsv: finally_records 0.

PROOF RUNNING (27 December, the night): not yet asked.
