# A method reads a declaration of the root (coder; Opus, 23 December 2026)

The first of the forms behind the 37 book programs that answer 15 («a form is not written yet: name k»; e085, e087, «name limit», «name Priorities», «name pixel», «name S1»).

## The book (LMX_semantics)

- :3583 — the hidden input of an active lexical frame first; where no active owner supplies the place, the value of the ordinary source: the cell of the root.
- :3694 — «A root declaration alone creates no permanent process-global frame.»
- :3549, :1165 — a value in an already reached place of the lexical owner needs no `context`.

## Slice 1: READING

1. **The name found in the root.** `word` (kernel/walk.lm2, the type walk) asks `Walk\state_into_to_int\find`, which scans up to the method and its group; the root is not in the scope. Where it misses, look among the root's cells (a data declaration, not a method or Structure).
2. **The cell read through the graph.** As `pointed_field` and `graph_node` do (`Records\owner_index_method_input_to_ref(lm0_graph, i, …)`); `graph_node` refuses depth 0, the root itself.
3. **`lm0_graph` for a method that reads the root** (the existing mechanism of `bind_callee` / `want_name`, `state_reading_to_int\note`).
4. **The pass «read before given»** (`state_unset_to_int`) knows that a root declaration with a value has given it.

Cases: a value read from a method; from a method inside a group; a nearer local of the same name wins; an active frame's hidden input wins over the root. The kernel's own C stays byte for byte unless a kernel source reads a root cell (then say which).

## Slice 2: WRITING (`k := …` on the left)

Before it: finder brings the book's sentences on assignment to a root declaration from a method; where they do not settle it, to Opus.

## After it

fable_pc's slice 1 of KERNEL-NAMES-AND-PROGRAM-NAMES-20261223.md: a bare name in a program's text is looked for among the program's own root cells first, and a program's method has its root in its C name.

## The run

Build places are given by haiku (at most two in the machine beside Opus's join). Own runner: the session scratchpad's `both.sh` (tree = origin/main + this folder's kernel files; rows ACCEPTANCE-ROWS.tsv).
