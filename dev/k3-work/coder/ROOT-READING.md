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

## The program names slice, where it stands (23 December, 22:15)

- Seen with a print: the walk of R0 reaches the program's own first cell (`Service`, the cell at system_end) and types it as a call; the name lookup finds that same cell.
- The definition skip is by name: `kernel/walk.lm2`, group `statement`, `declared_cell := level(state\method name)` / `state\named = 1 && declared_cell = body`.
- `names-attempt.patch`: (a) the text's own root name first in `structure()`; (b) the cell itself asked for among the name's occurrences after that skip. Generations equal, but the refusal «frame_nogroup Service» stays: another pass types the same cell (not yet found) or the occurrence walk does not see it.
- Next step: a print at the entry of that skip and at the call() caller, to tell which pass reaches it. Cases: own_service, own_thread (kernel-3/tests here).

## Where the book programs stand (23 December, 23:35)

- e086: `priority_fn :PrioritySignature @(Priorities\lookup)` in the root read from the program: a pointer-to-method declaration of the root (not a plain data cell).
- r075_use: `S1` used as part of an expression (`got :int 1 + 2 + S1 S2 + 4`), a structure inclusion, not a name read.
- e112, e114: `copy(@Original)`, `merge(…)` produce the Structures; their paths wait for those forms.
- e067, g023 (`path_level int`): a step through a block `int:` needs (a) the step into the block's lmx (a match of a frame headed by a TYPE word; tried, passes), (b) its `count := 1` cells known as declarations of that TYPE, with their places in the graph. (b) is not a small step.
- g001: `\place` where `place` is a local of the method itself: to read against :2179.

## A pointer to a method declared at the root (24 December)

Done, slice (a): a method that calls (or reads) a pointer of the root writes that declaration at its head as a local, from the written initializer; `\sumPtr := …` is 15.

What (b) becomes (Opus): the graph's cell holds the reference to the method's Structure, and the entry of a ready method is found by its row (mac's table bound at the start, mac-sonnet's NativeRows). When `takes` and that binding are in main, the read of the cell goes through the row, and the write is allowed with it. No second table.

## A method of the Structure that holds the pointer (24 December, open)

`Holder` with `read: return: Holder\model\a` answers 15; every other method reads it. Seen with marked exits: inside `Holder`, the name `Holder` leads to what the method declares, where `model` is no record of a pointer; taking the Structure from the root of the graph, and the field by its cell, did not yet change the answer. Case: root_through_own (refused:15). Not broken C in any tried form.

### Cause found (24 December, 03:50)

`Holder\model\a` is 15 when `Holder` holds a method because the builder's `aimed` (builder.lm2) does not turn `model :@Model @Model` into a record inside a level that `is_method` answers for, so the field stays a declaration. Skipping the exclusion for a level that holds methods of its own makes the record (generations equal, root_through still passes), and then both cases stop at the next layer: «a cast TYPE that is not one system TYPE name … at the name cast», where the method reads the field as its own input and its TYPE is spelled from the record. So the mend is the two together. Cases: path_through_root, root_through_own.

### The layers, with the builder's record on (24 December, 04:05)

1. builder.lm2 `aimed`: skip its exclusion for a level that holds methods of its own — the record is made, generations equal.
2. Then a path into `model` from ANOTHER group is written as plain C (`Holder->model->a`, the method takes no `lm0_graph`): the unit is no longer seen as one whose path goes through the graph (`state\flat`), so the pointer walk is not asked. TinyCC refuses.
3. A call `Holder\own()` where `own` reads `model\a`: «a cast TYPE that is not one system TYPE name … at the name cast» (the input's default written from the record).
Probes: scratchpad var.sh (variants: own without model, own reading model, with the call).

- Tried (2), 24 December 04:17: the guard and the walk taking the Structure from the graph's root does not change variant (a) with the builder's record on — the path is still plain C, so it does not reach the guard (walk.lm2:13446, `state\flat != 0 && length(holder) > 2U && …\pointer`) or the guard answers 0 for another reason; not yet seen which. finder: `state\flat` is set only at unit.lm2:39; who needs the graph is noted by `state_reading_to_int\note`. Use only accepted tools `/tmp/k3-coder-fast-j*` for generation 1.
