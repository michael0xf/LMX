# ROOT-DOORS, kernel-3 kernel (finder, main 9ba881550; read only, nothing run)

Table: `dev/k3-work/finder/ROOT-DOORS-20261225.tsv` (183 rows: kind, file:line, enclosing labels, the line, a note).

Which value is "the root". Two Structures are called root in the kernel:
- the ROOT of the running graph: `ThreadFields.graph` of a Thread, read by `Thread\item_to_ref_lmx\graph` (thread.lm2:106-111);
- the ROOT RECORD of an arena: `arena\root`, a KernelRootFields record (layout.lm2:43), not a Structure of the program. It is the parent of most new records (27 rows handed on as a parent, 99 read as storage, 31 compared with 0). It is listed apart (kind 1d).

Kinds (as asked):
1. Readers: 1a the getter's 9 callers (door 164, exchange 939 and 1001, interpreter 8019, interpreter_numbers 82, interpreter_post 107 and 334, tool 694, translator 485); 1b the direct readers of `fields\graph` (deliver 93, thread 917, thread 248, thread_mail 85); 1c the graphs of letters (`message\graph`, `letter\graph`: exchange 841, executor_mail 259, interpreter 8364, parser_service 89, 314, reparent 305, thread_mail 116 and 133), which may carry the root view (message.lm2:109 writes the Thread's graph view into a message); 1d the arena root record uses (see above).
2. Climbs by parent: 2a 64 loops that climb to the top with no known level (`while x\parent != 0`, module level, `parent(...)`); 2b one loop bounded by a count; 2c single parent steps (a Thread item or a header). The table marks which climbs can reach the root; a climb of a Thread item stops at the Thread, not the graph.
3. Handed on: 3a the root as an argument (13 rows, e.g. `Exchange\arena_root_path(arena graph ...)` and `Door\arena_root_source_count\answer(arena graph ...)`: a path or a count resolved from the root); 3b the parent of the root taken (thread 942, `entry_lexical invoke(entry parent(graph))`); 3c the root stored as the parent of a Structure (translator 485); 3d the root kept in a state field (interpreter 8019); 3e `sys.thread` named in a path (interpreter 4564, walk 4329): this names the Thread, and the root is reached only through 1a. No `sys.thread` call hands the root itself on in the kernel.
4. Scope sign as a value: LMX_grammar.en.md:1085 says a standalone `\` denotes the lexical scope and `@\` takes its address, so the language admits it. The kernel has no standalone `\` value in any .lm2 (grep), and l1_emit_expr.lm2:61 refuses a leading `\`. Not verified by running.

Limits: found by line search and the enclosing labels (indentation), not by data flow. A method that receives the root under another name (an input not called graph, or a letter field) is not in the table unless the line itself names the root. The 2a/2c climbs are listed by form, not by proof that they reach the root.
