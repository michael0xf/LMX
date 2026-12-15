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

## The machine-cast chain read to its last line (the same session, continued)

The P0 route of the ordinary translation: the cast frame -> lm_compiler_primary_role (resolve,
head-based, role 1) -> lm_compiler_check_primary_value (emit :8970-ish; the refusal text
lives at emit :8975) -> lm_compiler_primary_cast_value (resolve :4637-4649) -- THE DEFECT
SITE. It takes the type as ONE value span (cast_resolve(span_node(values, 0), ...)) and
requires values\count = 1: the prefix forms (@T = the atoms @ and T, [N]T, @@T) give
several spans -> return 1 -> the refusal. The reader itself, lm_compiler_cast_resolve
(selfbuild copy l2_frontend_types.lm2:1461; the s5 effective source = the resolve module),
is NODE-based: contract_type/contract_leaf give the leaf, depth and qualified of one
written form; a cursor walk over the spans is the missing piece.

The diff shape for the next session: (1) a span cursor helper naming how many spans the
type form takes (1 word/door; 2 @T, []T; 3 @@T, [N]T; the group of one unwraps), shared
by primary_cast_value, the graph_expr rewrite and the walk helpers
(graph.lm2 :597/:625/:704/:792 -- their cast field-1 assumption breaks for the prefix
forms, as the review said); (2) the graph_expr branch :984-1007 replaced by the cursor
reading on the graph records; (3) the machine-cast chain keeps its role dispatch
(head-based) and gains the span walk in primary_cast_value. The pair rows and today's
verbatim answers (l2_check_fe on s5-23): row1 cast: int 1 = ok; row3 cast: @T x =
unsupported cast contract; row4 cast: [2]int a = unsupported cast contract; row5
cast: (@int) p = a reference where a number is asked; row6 cast: (@) x = a reference
where a number is asked; row2 cast: c.Lmx p and row7 cast: int (a + b) = a machine
function reads a name of its unit (the library context -- the probes need the machine
context fix, next session). The probe units: dev/pointer_forms/coder/p2911/d97-pair/
row1..row7.lm2.

## The phase A delivery state (the fixes after the review)

B fixed per the review: the branch fires for a first field that is NOT a Structure (the
one-word type included); the type prints in the source spelling probed from the graph
dumps: [] = the empty group prints [], [2] = the group of one numeric word prints [2],
@@ = one atom, c.Lmx = one atom; the join is without spaces. The four walk helpers take
the shared lm_compiler_graph_cast_type_end (the value index; the print walk with f = 0).
C fixed per the review: the base word prints by c.l1_emit_type_token (the group branch
's first token emitter), not write_type_spelling. The pair gained the machine rows
(mrow2/mrow7 ok, mrow3 = the site refusal) and the L1 rows (l1_old_text/l1_new_text:
today the old emits (((int *)p)), the new emits (((@)int p)) garbage; after edit C the
new emits the old C byte-equal) and the call-valued rows per type shape (the observable
= the callee resolution: the walk seeing the call takes the callee; unseen = the unit
translates as if the call did not exist).

The delivery = one report when the scratch frontend finishes: the touched files =
l2_frontend_graph.lm2 (s5), l2_frontend_resolve.lm2 (sonnet src), l1_backend_emit.lm2
(tree1c, its inputs.sha256 line to refresh), the patches d97a/d97b-fixed/d97c-fixed/
d97e (the helpers + the fixed B), the l2_checks ok for all three modules, the scratch
frontend (wsl-scratch-fe97.sh, the s5-25 stage copy + the three files), on it: the
twins byte-equal, the L1 rows, the self-checks, one untouched unit byte-equal.
