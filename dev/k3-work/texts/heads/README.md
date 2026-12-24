# Heads of any level, and a text with braces, in the interpreter (24 December 2026)

Over ../index: `apply.py KERNELFOLDER`, interpreter.lm2.

- A block of declarations under a pointer TYPE of more than one level: `@@: first := x`, `@@int: q := y`. `@@:` comes as one word, `@@int:` as `@` over `@` over the Frame of the TYPE.
- `list :@char "[]{}"`: the reader sets its mark of the braces behind the text, as a cell of the declaration; it is no part of it.

Found by mac-haiku's print (dev/k3-work/mac-haiku/forms). **Not done**: `@(2)int:`, the level as a number.

**kernel-3/kernel/interpreter.lm2** is c81693b3d with steps, index, heads and mac-haiku's `sizeof` of an expression (dev/k3-work/mac-haiku/forms, 278168e38) in it. interpreter_check.lm2 has mac-haiku's one line changed: `sizeof(x)` is 4 now, no refusal.
