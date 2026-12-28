# `finally:` in the root of a file, on the compiled road (mac-sonnet, 28 December 2026; asked by opus), for 230

`python3 -I apply.py KERNELFOLDER` (kernel-3/kernel), **over 229** (96304a03b). walk.lm2 and layout.lm2. It refused: "a `finally:` in the root of a
file is not written yet"; the interpreter gave 85 there already.

**Written.** The value of the root is computed and kept, then the actions of the scopes run, then it is returned; the action does not take its place
(a last expression, a last call, the value an `if:` block hands up, and an explicit `return:`). The search for `until:` in such a method looks at
the root's statements from the `finally:` on, since the root holds the definitions of the whole file.

**Rows** ACCEPTANCE-ROWS.tsv (5 new). The interpreter is not changed and was not compared by me beyond opus's case.

**Proven over the released 229** (96304a03b), yield-each and root-finally laid together: generations equal, interpreter check failed 0, MAIN
SAME, 48 prototypes with the graph; 347 rows of yield, finally, each, for, until, loop, catch, redo and root programs: all new ones as expected;
10 others are not as expected the same way on plain 229 (my way of matching refusal words and of compiling C). Both also lay over 229 with
texts' seven parts of 230 (anchors only, not built).
