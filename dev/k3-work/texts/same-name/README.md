# An own name and an imported one on one level (for 231, over 230)

The rule and the way: DESIGN.md. Lies over the released 230 with immutable-build and copy-from-outside; `import:` within a block (mac-sonnet) is in 230 already.
Draft of Astra: none; mac-finder looked in the library of operations, docs/tasks, docs/spec/examples, docs/com.mtk.map, docs/runtime_server, docs/core_catalog (DRAFTS-FOR-232-20261228.tsv).

- `apply.py KERNEL`: walk.lm2 (the climb of a name asks the imports of each level it passes; `(i)name` counts own declarations and `import:` lines in the order written; the same for a called method), interpreter.lm2 (asks the walk, and only where an `import:` line stands near), layout.lm2, names.lm2.
- ACCEPTANCE-ROWS.tsv: twenty-one rows: the four cases bare and by both numbers, an own or an imported name of a nested block, of an outer group, one source named twice.
- commander.patch: laid already, a24715a10.

A change beside the rule: an imported name of a method is nearer than an own one of an outer group; before, the outer own name won.

**A step of a path is no such look-up.** `NcDatabase\panel` reads what is written in the Structure (LMX_semantics 17.3.11); what an `import:` line gives is of a frame. The first form of this part (7c1fc6ee3, C 88d87abd20ae9f92) counted the imports for a step too: every row and Mix were right by it, and the Commander was refused. Do not lay that one. Now the imports are asked only where a name is looked up from within: a bare name, a called bare name, the first name of a path. Four rows hold it: import_own_path_method, import_own_path_group, import_own_group_bare, import_own_group_inside.

State: the mended form is being built; its generations, rows, neighbours, Mix and the Commander are to be asked anew.
