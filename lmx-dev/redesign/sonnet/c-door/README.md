# The c.* door pass of 7 December 2026: the tools

Temporary Python tools (they go away with the bootstrap) that moved the kernel draft and its tests off the `c.` door, with
their proofs. They were written for the pass S40, S42 and S44 of the author's order; the results are in the commits
6732a1ef1 … a03355441. Every tool works on exact (line, column) of tokens read by the bootstrap lexer, never on text patterns,
and takes `ROOT` = a folder that holds `kernel/` and `tests/`. Without `--apply` nothing is written.

| Tool | One line |
| --- | --- |
| `cnames.py ROOT [--apply]` | `c.<record of layout.lm2>` → `<record>`, `c.sizeof` → `sizeof`, `c.offsetof` → `offsetof`, on name tokens only. |
| `wrappers.py ROOT [--apply]` | Rewrites every C library, atomic and stdio call to the call of its `Memory` or `Platform` method, nested calls first, actuals in the order of the method's DATA; the atomic family (flag, counter, cell) comes from the layout type of the place. |
| `platform_restructure.py PLATFORM.lm2 [--apply]` | Rebuilds platform.lm2: portable groups once in the package, the OS groups under an inner `os:`. |
| `separators.py ROOT [--apply]` | `f(a; b; c)` → `f(a b c)`; a call with an operator in an actual gets commas; each edit is refused unless the old and the new text parse to the same actuals. |
| `apply_closers.py REPO TABLE [--apply]` | Inserts the `---` closers of Haiku's closers table (`old_p0_closers.py table`) and proves that the parse tree without fences is unchanged. |
| `c_compare.py OLD.c NEW.c RECORDS` | Whole-file comparison of two translated closures after mapping the old graph words `"c.Name"` to `"Name"`; separates the differences that are only source byte offsets of comments. |
| `c_bodies.py OLD.c NEW.c` | Compares the executable functions of two translated closures (the source graph is left out, the position numbering of locals is removed): 0 differences means the code is the same. |

Order of the pass: `cnames` → commit → `wrappers` + `platform_restructure` + the new `kernel/memory.lm2` → commit → `separators`
→ commit → regenerate the table on that commit with `old_p0_closers.py table`, `apply_closers` → commit. The closure was
translated after every step; the memo of H12 makes that 40 seconds.
