# sys operations: book names, kernel refusals, lowering (fifth's request; finder reads, changes nothing)

Base: origin/main after 0cb1bfd28 (the author's patch of 24 December, 2), read at 2026-12-24. Read only.

## Which books
I read four files: `html/LMX_semantics.en.md` and `docs/spec/LMX_semantics.en.md` (the semantics), and `html/LMX_grammar.en.md` and `docs/spec/LMX_grammar.en.md` (the grammar). The request said "the other book"; I took it to mean the grammar book and read both of its copies. If it meant something else, say so and I will redo it.

## Files
- `book_sys_names.tsv` — each `sys.` name with its lines in the four books, and one line of what the book says.
- `kernel_sys_places.tsv` — for each name: the kernel's place (file:line) and its status for the «section 7l» message.
- `sys_lowering_places.tsv` — where sys operations are lowered (L1 writer, interpreter, walk, builder) for join203.

## The refusal, and which names it catches
The message «the sys operations are not written in this slice (section 7l)» is the text of rule `sys_path` at `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:76`. It is returned at :1119 for a slash path `sys\X` whose last step is not one of `alignof`, `zero`, `callback`, and for `sys\changeParent` with a count other than 2 (:1113–1119), and at :934 for a step after `sys`.

By this reading, the slash spellings of these book names are refused with that text: `check`, `checkL3`, `translate`, `compile`, `toLmx`, `fromLmx`, `endturn`, `native`, `storage`, `descriptor`, `capacity`, `resize`, `reserve`, `indexof`, `operators`, `name`, `priority`, `eval`, `assert`, `changeParent` (other than 2 operands), and bare `c`.

Not refused by that text:
- `sys\alignof` and `sys\c\zero` (accepted, :1118, sys_write :1472).
- `sys\c\callback` — refused by its own rule `native_callback` (:99–100, :1492–1493), with another text.
- `sys\changeParent` with 2 operands (accepted, :1113–1116).

## Gap found (for fifth to check)
The books write the operations dotted: `sys.toLmx`, `sys.compile`, `sys.check`. The writer's sys test at :1109–1110 looks for the first cell `sys` or `sys.c`, and the dotted forms are one cell with that name. sys_form (:1419–1450) recognizes only `sys.alignof` and `sys.c\zero` / `sys.c\callback`. So a dotted `sys.check(...)` or `sys.toLmx(...)` in a method body is not, by this reading, refused with the «section 7l» text; it goes on as an ordinary call. I did not run it, so the actual output is unknown.

## Book names the kernel does not spell
`sys.native`, `sys.storage`, `sys.descriptor`, `sys.capacity`, `sys.resize`, `sys.reserve`, `sys.indexof`, `sys.eval`, `sys.assert`, `sys.operators`, `sys.check`, `sys.checkL3` — not spelled as `sys.X` or `sys\X` in kernel-3/kernel. Several words match other methods (e.g. `storage:` graph_tool.lm2:2263, `resize:` arrays.lm2:234, `reserve:` arrays.lm2:198), which are not the sys operations.

## Kernel-only names (not in the books)
`sys.alignof`, `sys.thread` — the kernel implements and spells them (sys.lm2:34, interpreter.lm2:3065–3073, walk.lm2:3792, l1_emit_expr.lm2:1427). The books in these four files do not name them.

## Where lowering happens (short)
The L1 writer for slash and dotted forms: l1_emit_expr.lm2:1109–1120, 1419–1493, 1553–1556. The interpreter: interpreter.lm2:3065–3078. The walk's lowering to text: walk.lm2:16484–16490, 17571–17575, 18277–18290. The kernel's own operations: sys.lm2:17–54.
