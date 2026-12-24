# Facts for ROOT-FRAME-VALUE (fifth's request; main cf0ab859d; read only)

A pointer declaration with a written initializer in DATA, e.g. `link :@Model 0` or `p :@T @(path)`.

1. Interpreter: how a place still standing as written is read.
- interpreter.lm2:793 — a path that begins at a place holding a pointer to a record of the C registry; the place of its last field goes to state\target. The interpreter reads the place's value and its TYPE (`state\aimed_type`), not the written text.
- interpreter.lm2:390–402 — the record a pointer TYPE points to (`pointer\target`, then `of_aimed\target`); again from the graph's record, not from the written initializer.
- interpreter.lm2:3360–3366 and 3420–3426 — refusals "a declaration of this form is not interpreted yet" for a declaration of another form (parts != 2 or 3; empty holder). Not a read of the initializer.
- interpreter.lm2:360–363 — a place declared with no value: a read before a write is refused. That is the only place where a missing initializer is named.
- No line of interpreter.lm2 evaluates a written `@(…)` initializer; the written form is read only through the graph record that the builder made.

2. Copier: what graph_transfer does with such a cell.
- graph_transfer.lm2:528–537 (`filled:`) — copies cells by index; a record cell is copied as its value (the cell's bytes), not as the written declaration.
- graph_transfer.lm2:432–436 — a cell whose description has no bytes becomes a fresh `absent` record.
- No line in graph_transfer.lm2 mentions `owed`, `aimed` or a path re-aim; the copier does not re-look up the path of a declaration. The re-aim happens in the builder before the copy.

3. Who asks for a record in a cell where the declaration still stands (and fails or refuses).
- builder.lm2:203–240 `owed` (in `arena_structure_at_to_int`, :195) — for `name :@Model 0`: refuses (returns 0, the declaration stays as written) when the Model is not a Structure of the graph (:213–221 `target = 0`, :224–232 search through the lexical levels), when the name is the C door `c.…` (:216–219), when the value is not the literal `0` (:208–211). Otherwise it makes the record `{@Model 0}` (:236–240, `slot@ := record`).
- builder.lm2:271–… `aimed` — the same for `name :@T @path`: the path must reach the Structure T of this graph; otherwise the declaration stays the expression it is (comment at :258–260).
- builder.lm2:105–116 — the loop that calls `owed` then `aimed` for each declared cell (`Builder\arena_structure_at_to_int\owed` at :111, `\aimed` at :113); failure of either is the failure of the build (`failed := …`).
- builder.lm2:28–34 — comment: a declaration that waits for its Model can change when a name arrives; `owed` is the step for that.
- walk.lm2:2085–… `pointer:` — a step through a field of a Structure that is a pointer declared in the graph; it reads the declared pointer as a field, the walk does not write the record.

Caveat: this is the reading of the branches; no run.
