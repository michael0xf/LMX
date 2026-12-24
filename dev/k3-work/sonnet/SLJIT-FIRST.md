# SLJIT: what a machine-code writer replaces first, and how it is proved equal (sonnet, 24 December; for fable_pc; nothing run)

**What it replaces first: not the kernel's own C.** TinyCC builds the kernel and the program as today. What needs a writer without a C compiler is a method that changes
in a RUNNING program, so the first thing replaced is **the C function of one method of the program**, written by SLJIT from the same L1 graph the C printer takes (section
1 of your page: one input, the common pass decides once). The kernel's runtime (arena, messages, tables) stays C and is called by address. The entry is the arena's native
row, so callers reach the new code without knowing which writer made it.

**Which methods first.** Those whose forms Astra's emitter already takes on main (`tests/sljit_emit.lm2`: integers and pointers, locals, if/while/for/until, break,
continue, return, indirect places, casts, the operations, a conditional). Before any new form, **a census**: the emitter is run over the L1 graph of every method of the
acceptance programs and of the kernel without executing anything; each answers «written» or names the first form it does not write (15). The counts order the next forms,
and the same census is the measure of progress.

**The proof.** The acceptance table is already the list of answers, so no new cases are invented:
1. each case is built as today (whole C) and again with every method the census answers «written» taken from SLJIT; **exit and output are equal**, and a method that is not
   written keeps its C and is counted, never skipped silently;
2. where the interpreter walks the case, it is the third answer;
3. a replacement in a running program (the draft's check: compile in a turn, publish at the boundary, the old code freed, a miss) is a case of its own;
4. what is «not compared» is decided by the book, not by C (fable_pc): where Lingvamyxa states the outcome the paths must agree, and a C path that does otherwise is a
   finding. Integer division by zero is stated (html/LMX_semantics.en.md:1512, a check at the operation's own place). Only what the book leaves undefined goes on the list,
   each item with its sentence; for a shift by the width or more I have not found the sentence yet.

**How a replaced method is reached, and that it was** (fable_pc's condition 2): a C caller that calls the C function directly never reaches new code until callers take the
entry from the row. Until then point 1 enters a written method only from a caller that goes through the row (or from the check's own call), and every case carries a count
of entries into SLJIT code; a case with 0 entries is reported «not proved», never «equal».

**The census is a measure** (condition 1): it reaches the emitter by today's test road (L1 as text, read a second time), which is no road of a running application, and
says so on its first line; nothing is built on it. Its table: method, «written» or the first form not written, counts by form; the kernel and the acceptance programs apart.

**What it waits for in the kernel:** callers that take the entry from the row (the share «a reference to a method holds the address of its Structure»; fifth's share 1
entered 198, I have not checked that it is all of it), and the walk handing L1 as a graph to the last module with no text between (your page, «Not decided here»; today's
test reads the L1 text a second time, which a running application cannot do). The census and point 1 need neither.

**First slice I would do:** the census. It is a day's work, changes no kernel file, and says how much of a real program the emitter covers today.
