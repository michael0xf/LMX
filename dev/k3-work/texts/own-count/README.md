# The second count: a program that interprets its own entry (24 December 2026)

haiku's count READS a case while the counting program works. For such a text no row of a C call is written and no method has machine code, so the interpreter refuses both, rightly. A real program that interprets its own methods has both. This count is for the programs that stop there.

- `own_count.py OUTFOLDER CASE...` makes `own_CASE.lm2` for each case: the case compiled with the program, its entry run by the interpreter from the program's own graph. Put the files among the tests of the sources; the entry is `OwnCase\run`, the case's own packages stay as they are. It prints `RESULT CASE ...` in the words of the usual wrapper, and how many methods were left to the interpreter; a count of 0 there means the case has none beside its entry.
- The case's own methods are not to be called by their machine code. No flag in the kernel says so: the arena holds the row of each method, and the harness, which prepares the run, renames it from `row` to `address`. `apply.py KERNELFOLDER` teaches the one place that gives a method's ADDRESS to take that name too (interpreter.lm2); the place that CALLS by a row takes `row` alone, as before.
- The harness refuses to count where the entry itself still has a row (NOT-RUN).
- Give the run the surroundings of the acceptance (LMX_KERNEL_TEST_ROOT and the others), or the case answers as the compiled one does without them.
- Two columns, never summed: this one and the usual count measure different things.
