# An own name and an imported one on one level (for 231, over 230)

The rule and the way: DESIGN.md. Lies over the released 230 with immutable-build and copy-from-outside; `import:` within a block (mac-sonnet) is in 230 already.
Draft of Astra: none; mac-finder looked in the library of operations, docs/tasks, docs/spec/examples, docs/com.mtk.map, docs/runtime_server, docs/core_catalog (DRAFTS-FOR-232-20261228.tsv).

- `apply.py KERNEL`: walk.lm2 (the climb of a name asks the imports of each level it passes; `(i)name` counts own declarations and `import:` lines in the order written; the same for a called method), interpreter.lm2 (asks the walk, and only where an `import:` line stands near), layout.lm2, names.lm2.
- ACCEPTANCE-ROWS.tsv: seventeen rows: the four cases bare and by both numbers, an own or an imported name of a nested block, of an outer group, one source named twice.
- commander.patch: laid already, a24715a10.

A change beside the rule: an imported name of a method is nearer than an own one of an outer group; before, the outer own name won.

Proven over be5e0b91d with immutable-build and copy-from-outside: generations 2 and 3 equal, C 88d87abd20ae9f92, 48 prototypes with the graph, pointers clean; the sixteen first rows right, the interpreter the same on all sixteen; 329 neighbours, all right but the three whose expectation changes: merge_held_mutable and merge_held_mutable_path (immutable-build/ACCEPTANCE-CHANGED.tsv) and numbered_const_own_first (ACCEPTANCE-CHANGED.tsv here). Mix by the new tool: no refusal, its 132 methods the same C (twin/program_methods.py); the price lies within the spread of the measure (230 26.33 to 26.47 thousand million, with the parts 26.39 to 26.70).

To come: the Commander by the new tool (mac-haiku).
