# The checks of a build are held before the interpreter's lane starts (24 December 2026)

`apply.py KERNELFOLDER`, interpreter.lm2, `arena_tests_to_int checked`; it lies on f9373e0f9, on 25c751969 and over ../reach. The lane was started before the letter with the checks was sent; where its first turn ended before the letter came, the collection at the end of that turn swept them, for nothing in the arena named them. The graph of the interpreter's Thread names them now.

**The place of the cell matters.** It is filled after the Thread has its parent and before the lane starts. The first cut (21b0222cc, withdrawn) filled it at the creation: taking a child (Reparent) walks the whole graph of the child with a list searched from its start, the checks lead to the whole program, and a build with `tests:` by the long way did not end in 14 minutes.

Seen as interpreter_check, 3 runs of 120, 18 of 76 under load: «the check of the build ? did not run: more arguments than the method has inputs», verdict 17. Proof of the fault and the mend, 20 ms between the start and the letter: `apply.py FOLDER only pause` fails 20 of 20, `apply.py FOLDER pause` 0 of 20.

**The cost**, refused_test_returns_two by `LMX_CASE_WAY=long`, macOS, TinyCC, side by side: 35 s before, 35 s with the mend, stopped at 80 s with the first cut. The table of Linux takes the short way, which does not come here: these two rows are worth running by the long way too.
