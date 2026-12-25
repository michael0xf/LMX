# interpreter_check under load: the cause and the mend (24 December 2026)

**Cause.** Not a memory order. `checked` makes the interpreter's Thread on the arena that holds the program's graph, gives it an EMPTY graph, and starts its lane before the letter is sent. A turn of a Thread ends in `Collection\arena_thread\collect` of its arena. Where the lane takes an empty turn before the letter comes (the asker preempted under load), the collection finds nothing of the program held: the graph and its rows of names are swept, `name` is `?`, the method has no inputs, verdict 17. Barriers are in place (box monitor `ldaxr`/`stlr`, `pthread_create`), nothing is written to the arena after the send, and the arena has one Thread.

**Mend.** The program's root stands in a cell of the Thread's graph, the list of tests in a second: `Interpreter\arena_root_tests_asker_to_ref_lmx\started`. The collector finds them by the ordinary road; no flag, no pause. A cell, not the root as the graph itself: the graph takes the Thread's body (`Calls\arena_graph_body\put`), which is not to be put on the program's root, and the root's `parent` header stays 0, so a frame of the program is still not «owned» by this Thread's graph. `checked` takes the root now: five callers (`tool.lm2`, four tests). The names survive with it, so there is no second fault in the collector's roots.

`checked` is cut in three for the case: `started` (made, lane running), `asked` (as before), `service_to_int\ended`.

**The cells are filled after the Thread is registered** and before its lane runs. `Thread\arena_parent_child\add` walks all that a new child holds. In the kernel 205 that walk follows a `parent` that says «the arena's own» into the arena's bookkeeping: with the root already in the graph it did not end within a case's time (the seven `refused_test_*` hung; the stack stood in `Reparent child_proposed_preflight` → `arena_items_value_append`). Measured twice and judged by fable_pc (25 December): with speed's change (one test in `scan` of `reparent.lm2` and a table in place of the list, kernel 207) the walk answers ok on the graph of a whole program. So the order hides NO refusal; what remains is the cost, about 4 s for a program that carries the whole kernel, at every build's checks. opus decided: the order stays until a program's graph holds only its own cells (share 3 of the start), and turns back then.

**Checked.** Generations equal; 75 of 75 neighbours PASS (interpreter, mail, Thread, every check of a build).

**Case.** `interpreter_check`, `argument_expected_to_int\idled`: it waits for the mark of the walk (`own\collected`) before the first request and again before the second, so no clock decides. 5 of 5 green; with the two cells left 0, 5 of 5 red, both requests.

**After the mend** (2b1527bec, six lanes): 0 of 234 red.

**Before the mend**, for the record: six lanes, 13 of 186 and 30 of 156 red; a 50 ms pause before the letter, 5 of 5 red.

**Not taken.** Raising `arena\interpreted` from `checked` (my first mend): it is also the depth of a run (`= 1` is the outer one), so every check would have run as nested.
