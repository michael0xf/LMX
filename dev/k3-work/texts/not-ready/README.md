# A place that has no value and is read (25 December 2026, over 207 d68226d63, own-initial and ../called-reads)

0 was read in silence, compiled, in three cases; the interpreter stops by words in each:
1. a place of a group whose declared value is a call, and the method called reads that very place (`r :int P\read()`, `P\read: return: r`);
2. the same with a place declared AFTER it, which the call of the method leaves out;
3. an input with no value that a call leaves out, where the method called reads it through another method called by a path (`R\text()`, `text: return: line\write()`, `line\write: return: holder`). Read by the method itself it was refused already.

opus, by LMX_semantics 17.3.4, «a missing source fails when its use is reached»: a right program is not to be refused for a read that its run never reaches. So one question is asked, state_slot_to_int_surely: does EVERY run read the place? It looks at the row of statements that every run goes through, up to the first that branches, repeats or leaves, at the parts of an expression that are always computed (not the right part of `&&` and `||`), and into the methods called on that way. Where the answer is yes:
- cases 1 and 3 are refused by words when the program is translated;
- case 2 stops the program where the value is computed, if the call has left the later place out: «a declared value is named before it is computed at the call: r», exit 16, as `context:` with no source does.

`apply.py KERNELFOLDER`, walk.lm2, three places. The kernel itself has no such place: it is translated by it whole.

Tests: translate_not_ready (four refusals), not_ready_later (exit 16), not_ready (four right programs that name such a place and do not read it). called_reads has the ninth: a read under a condition that does not hold.

LEFT, known and not right (opus, 25 December: to be left so for now): a read under a condition that DOES hold still gives 0 in silence, in all three cases. The interpreter stops by words.
The way for the day it is wanted: such a call, and no other, gets a second C function of the method, in which each statement that names the missing place stops by words (as two TYPEs of an automatic input give two functions of one method); it goes on through every method that the place is handed to. A sign beside the value would cost an argument on every call of every group with such an input.

THE TWO CALLS OF THE KERNEL that a first, coarser look refused are right, read by eye: L1Receivers\include_text never reads `unit`; L1Receivers\scalar_unit_text calls scalar_check\write, which has a `holder` of its own and is given it.

PROOF (RP11, macOS, 25 December, over d68226d63 with own-initial and called-reads laid): generations equal, C 21ad099dd6a75487; the C of main by the two tools the same byte for byte; 149 cases asked, 149 passed.
