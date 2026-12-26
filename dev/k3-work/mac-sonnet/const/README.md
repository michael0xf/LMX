# const (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over 218 (05ae3c39d2) **after** `../book-finds`, `../bigint-view`, `../books-bc`. Files: walk.lm2,
interpreter.lm2, layout.lm2, l1_emit_fn.lm2, door.lm2. Rows and tests: `ACCEPTANCE-ROWS.tsv`, `kernel-3/tests/`. **Not proven yet.**

- A write by the bare name of a binding declared in a `const:` block is refused, in both roads, with one question
  (`Walk\state_name_to_int_const\bound`). A path `\` and a write through a pointer are not (:1648, :2420).
- A method inside `const:`/`immutable:` is written into the C (l1_emit_fn pushes the block's members).
- `door.lm2` was the one place of the kernel that wrote a `const:` binding (its input `words`): it writes a local now.
- Not here: the interpreter does not run a `const:` block in a method's BODY at all («a call of what is not one method…»); the translator does.
