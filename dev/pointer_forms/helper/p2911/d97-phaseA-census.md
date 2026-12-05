# D-97 Phase A — the site census and the chain state (no patch yet)

helper, 6 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## The sites found today (the head checks; the file:line from the current tree)

The head-word sites in the frontend (grep `"cast"` non-format):

| site | what it does today | with the new form `cast: T value` |
|---|---|---|
| l2_frontend_graph.lm2 :597 (lm_compiler_graph_calls) | head cast + 2 fields -> recurse into field 1 | no change: shape-agnostic, the value = field 1 in both forms |
| :625 (lm_compiler_graph_reads) | the same recursion | no change |
| :704, :792 (the two more walk helpers) | the same pattern | no change |
| :984-1007 (lm_compiler_graph_expr, the branch) | requires the first field = a Structure (the old group), else the refusal at :1007 | **THE REWRITE**: the cursor reading of the type (the design's decision 1), the value = the rest |
| l2_frontend_core.lm2 :10187-10190 (lm_compiler_check_word_value) | the RECEIVING-context check: cast with operands -> 2; without -> the error "unsupported cast" | no change in phase A: the receiving contexts are not the D-97 scope (the refusal stands for both forms) |
| l2_frontend_emit.lm2 :6423-6430 (the statement check) | the same receiving-context refusal family | no change in phase A (same reason) |
| :12154 (lm_compiler_rw_*) | the head routes the machine-source walk (cast or @/\ heads) | no change: the routing is head-based, shape-agnostic |
| :13716 (lm_compiler_rw_source_node) | the head `cast` under the SOURCE_MACHINE role -> rw_machine_cast | no change: the routing |
| :14350 (the port writer) | the same routing | no change |
| l2_frontend_lower.lm2 :2917 | the head-word list for the free-name search | no change: the head is the same word |
| l2_frontend_emit.lm2 :13661 (lm_compiler_rw_machine_cast) | a THIN delegator -> lm_compiler_primary_use | the shape tests are deeper in the chain |
| l2_frontend_lower.lm2 :14011 (lm_compiler_primary_use) | a thin delegator -> `lm_compiler_value_source_children(temporary)` | THE MACHINE-CAST READER CHAIN — not yet read to its last line |
| l2_graph_build.lm2 :797 | the pure-graph builder marks the cast's first field as a type description | out of D-97 (the interpreter; plan item 1a) |

## The state of the phase A patch

The rewrite of :984-1007 needs the graph-path type reader (as many fields as the type's
form takes: a word, a door `c.Lmx`, `@T`, `@@T`, `[]T`, `[N]T`, `[]T@`, the composite
`(@(2)int)`; a one-element group around the type = the same type). The machine-cast
chain (rw_machine_cast -> primary_use -> value_source_children -> …) is NOT yet read to
its last line — per the standing rule (a patch whose site is not shown on the path is
not applied; the callee read to its last line), the patch comes after that read. The
next working session starts there: the chain's last line names the branch that takes
the new form's fields, then the diff, the pair (d97-pair/ per the contract), the
l2_checks and the scratch frontend.
