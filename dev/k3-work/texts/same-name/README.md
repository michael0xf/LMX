# An own name and an imported one on one level (for 231, over 230)

The rule and the way: DESIGN.md. Lies over the released 230 with immutable-build and copy-from-outside; `import:` within a block (mac-sonnet) is in 230 already.
Draft of Astra: none; mac-finder looked in the library of operations, docs/tasks, docs/spec/examples, docs/com.mtk.map, docs/runtime_server, docs/core_catalog (DRAFTS-FOR-232-20261228.tsv).

- `apply.py KERNEL`: walk.lm2 (the climb of a name asks the imports of each level it passes; `(i)name` counts own declarations and `import:` lines in the order written; the same for a called method), interpreter.lm2 (asks the walk, and only where an `import:` line stands near), layout.lm2, names.lm2.
- ACCEPTANCE-ROWS.tsv: twenty-two rows: the four cases bare and by both numbers, an own or an imported name of a nested block, of an outer group, one source named twice.
- commander.patch: laid already, a24715a10.

A change beside the rule: an imported name of a method is nearer than an own one of an outer group; before, the outer own name won.

**A step of a path is no such look-up.** `NcDatabase\panel` reads what is written in the Structure (LMX_semantics 17.3.11); what an `import:` line gives is of a frame. The first form of this part (7c1fc6ee3, C 88d87abd20ae9f92) counted the imports for a step too: every row and Mix were right by it, and the Commander was refused. Do not lay that one. Now the imports are asked only where a name is looked up from within: a bare name, a called bare name, the first name of a path. Four rows hold it: import_own_path_method, import_own_path_group, import_own_group_bare, import_own_group_inside.

**3892495d3 is not to be laid either** (opus, 28 December): five rows are red with it, post_several, post_timeout, post_undelivered, post_values and import_slot_replaced. Two causes, both mine.
- The interpreter asked for a doubled name wherever an `import:` line stands near, also for a name that no line gives; a handler of a post declares its names in blocks of its own (`time` in two of them), and that is lawful. Now a name that no line gives is left to the search of before.
- The search read the cell of an `import:` line by the place in the index and did not ask what the cell holds now; a program may have stored another thing there through a pointer. Now it is asked first.
And the words for a doubled first name of a path stand only where the refusal is already decided.
The five rows are green with the mended form; every row with a post, a Thread, an import, a store into the graph or the interpreter, and the 363 below, are being asked. What follows was measured on 3892495d3.

**Proven** over be5e0b91d with immutable-build (b6465ee19) and copy-from-outside (bbccc91af): generations 2 and 3 equal, C 2b871afb973c7169, 48 prototypes with the graph, pointers clean; 363 of 363 rows (its own, the changed ones by their new expectations, 342 neighbours), and import_own_path_value beside them; the interpreter answers the 22 programs alike and refuses by the same words. Mix: no refusal, 132 methods of the program, none different; instructions 26.33-26.41 G by 230, 26.52-26.57 G by this tool (+0.6 %, inside the spread of the measure, 1-1.6 %).

**The Commander** (main of 13:40, 28 December): translated by the new tool. It has one doubled name, lmx-dev/libraries/install/install.lm2:723, `session\doWork(req)`: `loader` has its own `session` and the one of `import: @crypto.sodium`; by the word of fable_pc it is written `loader\session\doWork(req)`. That edit changes no method of C (682, by 230). Between 230 and the new tool one method of 682 differs, NcScript\program\execute, by a number of a group inside the kernel's own Interpreter (328, now 330: two groups are new there).

Not run with it: the whole table.
