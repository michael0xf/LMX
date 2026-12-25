# The input left out that makes a method read the graph is named (mac, 25 December 2026, for opus)

The server of the author did not translate by 212: «the address of a method that reads the program graph is taken», in `ai_server\request\handle`. The cause (found by Astra): a kernel method had grown by one input and a call left it out; an input left out is read from the graph, so the caller became a method that reads the graph. The sentence did not say so.

`apply.py KERNELFOLDER` (layout, walk, unit; laid over the commit in `BASE`): the refusal goes on with «; it reads the graph for the input NAME that a call of GROUP\METHOD leaves out», for the method itself or for one that it calls. Nothing else changes: the C and text of the kernel are the same.

`apply_docs.py ROOT`: two more calls of `docs/` that leave an input out (found by mac-finder among 2107 calls of `docs/` and `lmx-dev/libraries`): `docs/runtime_server/sljit/check/check.lm2` (`run`, 6 given of 9) and `docs/com.mtk.map/validation/temporary/engine.lm2` (`told`, `shown`). They are not built by any check that I ran.

Test: `kernel-3/tests/refused_left_out.lm2`, row in `ACCEPTANCE-ROWS.tsv`. The server itself has no row in the table: it takes the packages `ai` and `sqlite`, and `docs/runtime_server/native/check.sh` needs Node; the row is the smallest cut that shows the fault.

PROOF (macOS, 25 December): generations equal; the C and text of main by the two tools the same; the server builds by the new tool; 126 cases asked (every refusal row and those of callbacks, contexts and left out inputs), 126 passed.
