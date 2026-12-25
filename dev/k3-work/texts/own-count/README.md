# The second count: a program that interprets its own entry (24 December 2026)

haiku's count READS a case while the counting program works. For such a text no row of a C call is written and no method has machine code, so the interpreter refuses both, rightly. A real program that interprets its own methods has both. This count is for the programs that stop there.

- `own_count.py OUTFOLDER CASE...` makes `own_CASE.lm2` for each case: the case compiled with the program, its entry run by the interpreter from the program's own graph. Put the files among the tests of the sources; the entry is `OwnCase\run`, the case's own packages stay as they are. It prints `RESULT CASE ...` in the words of the usual wrapper, and how many methods were left to the interpreter; a count of 0 there means the case has none beside its entry.
- The case's own methods are not to be called by their machine code. No flag in the kernel says so: the arena holds the row of each method, and the harness, which prepares the run, renames it from `row` to `address`. `apply.py KERNELFOLDER` teaches the one place that gives a method's ADDRESS to take that name too (interpreter.lm2); the place that CALLS by a row takes `row` alone, as before.
- The entry itself is left to the interpreter in the same way.
- A program that ends itself (`c.exit`, turn_lent, exchange_loop) prints no RESULT: its own words and the exit code are the answer.
- Give the run the surroundings of the acceptance (LMX_KERNEL_TEST_ROOT and the others), or the case answers as the compiled one does without them.
- Two columns, never summed: this one and the usual count measure different things.

First run, 24 December, macOS, the tool of the files of 203 with lent/ (43 programs that the usual count refused for a call of C or for the address of a method): 34 give 0, three end themselves with their own PASS or measure and exit 0, no wrong value. Left: parser_service and running (the address of a method whose machine code takes the graph), turn_lent_root (`ended`, to be compared with the compiled one), include_inside (the harness does not build), executor_close_deferred (the entry had a row, mended here), hex_reader (over 120 s).

## Two things to know before a run (25 December 2026)

- **A tool of the second step.** A tool built in one step by another kernel's tool walks the whole program and writes the table of the calls of C empty (`lm_program_c_rows[1]`): the interpreter then refuses places of a TYPE of C and calls that it can do. Build the kernel by itself once more (or take generation 3) before this count.
- **Cases of a library.** A case whose file lies in `libraries/NAME/tests` is laid beside `own_CASE.lm2` with the files it leans on, and its `CASE.sources`, if it has one, as `own_CASE.sources`. Before, decimal_ops, decimal_values, decimal_compare and operator_branches did not build («name is not declared Numbers…»). Over mac's 8c2f08756: decimal_values and decimal_compare give 0; decimal_ops, operator_branches and decimal_add ask for the library's methods, which the program does not hold.

**A new file is not known to the wrapper** (25 December): it reads the modules of a case from lmx-dev/kernel-3/tests, so the methods of a test that lies in a part alone keep their rows and run by machine code, and the count says «methods left to the interpreter: 0». Such an answer says nothing of the interpreter. Give it the folder where the file lies (`tests=`), and look at that number.
