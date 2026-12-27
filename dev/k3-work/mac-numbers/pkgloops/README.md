# A loop of a package is checked for `running` and runs in pieces (opus, 27 December)

`apply.py TREE` over release 225 (`walk`).

- The check of `running` and the pieces asked «is the method on the system's side» (`system_end`: components and packages), so a loop of a PACKAGE had neither: a program calling a loop of a library could not be stopped. Both now ask «is it the kernel's» (`state_to_int\kernel_method`, by `KernelArena kernel_end`, what `components` alone gave). The kernel's own methods are written as before; with no system told (`sys.translate`) nothing changes.
- The interpreter reads `running` between operations for any code (`interpreter.lm2`, the statement walk): nothing to change there.
- Rows `pkg_running_endless` and `pkg_running_retry` (in `tests/`, so built by `packages:`): on the released 225 tool both hang (ended by a timer), with this they end 0.
- The kernel's C: translating the unchanged kernel with the built tool gives the released `lmx.c` byte for byte but line 2, the stamp of the text of the sources. Generations 2 and 3 equal.
- Cost, a loop of 200 000 000 steps of one multiplication and one remainder (not foldable), instructions retired on the Mac: clang -O2 3.63 G before, 4.66 G with the check; TinyCC 4.04 G, 5.91 G; wall time the same (the division rules it). A program's loop already pays this. NOT measured: Commander and `astra_mcp` (speed's bench is in WSL; not set up here).
