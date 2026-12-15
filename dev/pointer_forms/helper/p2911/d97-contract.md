# D-97 — the contract report (no code)

helper, 6 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## 1. What the design asks (its terms)

`cast` = an ordinary receiver with two arguments, TYPE and value: `cast: T value`. The
role chooses the consumer and the written boundary, not the head Frame and not a place
list: `@type` is written the same in the TYPE role and the VALUE role. The brackets
around an argument are not part of the form — they appear only by the general grouping
rule. There is NO separate `cast` branch in the parse or the consumers: the first
operand is read by the type reader from the operand cursor, the value starts where the
type ends. The writers print one form (`cast: T value`; `@: T` and `T@` are not
printed). The sources are migrated by a rule-table script; the readers of the old
spellings are then unneeded.

## 2. The translator's files and functions (the current tree, line numbers verified today)

- **The parse**: no `cast` branch — `cast: int x` is a Frame with the head `cast` and
  two atoms (the active `p0_parser.lm2` has no `lm_p0_lower_types_slot`; that stayed in
  the older selfbuild copy). Nothing to change here.
- **The branch that requires the group**: `lm_compiler_graph_expr`
  (dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_graph.lm2) — the fn at **:934**,
  the cast test at **:983-1007**: the head `cast` + exactly two fields + the first a
  Structure, else `lm_compiler_graph_refuse_word(..., "is no function of the module and
  no function of the C door: ...")` at **:1007**; inside, the second test "a cast of a
  machine function names one type" (:986) and the reference spelling accepted only as
  `(@: T)` (:994-ish). This = the separate head-word branch with the group requirement
  the design removes.
- **The writers**: the design's inventory said 458 format lines in nine files for the
  older layer. THE CURRENT s5 TREE IS AN ORDER BIGGER: the fixed-string
  `(cast: (` matches 6221 lines in l2_frontend_emit.lm2 alone (7267 occurrences),
  6058 in l2_frontend_lower.lm2, 5840 in l2_frontend_core.lm2, plus lmx_implements 748,
  lmx_graph 685, l2_graph_emit 359, l2_graph_tool 261, lmx_types 226, l2_graph_build
  179, lmx_arena 141 — the count and the replacement script's scale must be planned
  against the s5 numbers, not the design's 458. 52 text builders and 2 places in
  l1src/port_parser.py carry the forms too.
- **What exists already**: the type reader from a cursor (`lm_compiler_type_read` and
  the graph path's equivalent); the L1 writer `l1_emit_cast` (l1_backend_emit.lm2); the
  old spellings' acceptance in the consumers (the branch above + the 27 head checks in
  frontend core/emit/lower/graph/resolve/useplan/values/views).
- **Out of scope**: the pure-graph interpreter's `cast:` execution (answer 3 today;
  comes with the kernel's own graph translation, plan item 1a).

## 3. The probe pair

- The site probes (the answer must change): a unit whose machine-function graph path
  writes `cast: T value` in the new spelling — today refused by :983-1007 («is no
  function of the module…» / «a cast of a machine function names one type» for the old
  `(@: T)`-less forms); after the patch = translated, the emitted C identical to the
  old-spelling twin's (the byte-equal control as in Step 1). The writer probes: the
  emitted text of a translated unit shows `cast: T value` (no group around a simple
  type; `@: T` and `T@` gone).
- The controls (must not change): the ordinary L2 units whose casts are the writers'
  own output — the translated C of an untouched unit stays byte-equal until its own
  replacement (the mass replacement is a SEPARATE commit after the readers accept the
  new form); the plain-cast programs of the interpreter route (cast: in CODE = the
  answer-3 behaviour, out of D-97).

## 4. The check route

1. The module l2_check of every touched file (l2_check_fe.sh, the s5-23 or s5-25
   frontend).
2. A scratch frontend: the tool's build-frontend-host as in Step 1 — the stage copy
   with src, headers, tests, tools and rt01 (dev/pointer_forms/coder/p2911/step1/
   wsl-scratch-fe.sh is the model); on it: the twin controls (the emitted C of the
   probe units byte-equal to the old-spelling twins where the design keeps the
   semantics), the translator's self-checks, and THEN the mass replacement commit with
   its own byte-equal sweep (the emitted C of the whole corpus before/after — the
   replacement must not change the emitted text beyond the new spelling's own
   normalisation, which the design defines).
