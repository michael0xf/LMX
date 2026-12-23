# setjmp_door: one landing point through the c door (haiku, 23 December 2026)

For opus, fable_pc and mac-opus: the probe of the running-check design (dev/k3-actors/fable/RUNNING-CHECK-TODAY-20261223.md,
point 6 and slice 1): a landing point at the entry of a turn and a leap to it.

- `setjmp_door.lm2` — the program. Holder keeps the address of the landing buffer (`where`) and two results (`stage`, `reached`).
  Land declares `buf :c.jmp_buf`, keeps its address in Holder, calls `c.setjmp` there. One, Two and Three are three calls deep;
  Three leaps back with `c.longjmp`; the statement `Holder\reached := 1` in Two must not run. After the leap Land reads the record
  only and returns `stage * 6 + reached`.
- Expected: `Case\run` returns 42 (stage 7, reached 0): the landing ran and the statement after the deep call did not run.
- `run_jump.sh <root> <translator> <out folder>` — prepares the case as prepare_case.sh does (entry `Case\run`), translates it once
  with the shared translator, builds it with the pinned TinyCC for Linux, runs it, and prints the exit. The translator and the root
  of the j150 tree are the ones used by the both-ways run of the same day.

Reading the result:
- exit 42 on Linux: the leap lands and the statement after the deep call is skipped.
- a translator refusal (exit 11, 15 or other): the words it prints are the answer; nothing else is tried in the same run.
- a build failure: the C is in the product folder (lmx.c); the TinyCC message is in build.out.

The win32 build and the Mac run are separate: the same file goes to mac-haiku, and the win32 link is made with the cross compiler
of the tree (one short program on Windows).

## Results (23 December 2026, j150 product, one translation at a time)
- setjmp_door.lm2 (the file as it stands, `where` a field of Holder): refused, exit 15, path_level where in Land\run.
- setjmp_v1.lm2 (Opus's variant 1: the address through the three methods, `c.setjmp(buf)`, `c.longjmp(where@, 1)`): refused, exit 11, the local is read before anything gives it a value buf.
- setjmp_v2.lm2 (`c.setjmp(@buf)`): translates (exit 0); the C fails in TinyCC -Werror: assignment from incompatible pointer type (setjmp(&buf)).
- setjmp_v3.lm2 (v2 with `c.setjmp((cast: (@) @buf))`): TRANSLATE 0, BUILD 0, RUN exit 42 on Linux. The C: `jmp_buf buf;`, `setjmp((void *)&buf)`, `longjmp(where[0], 1)` in Three.
- The win32 .exe and the Mac run follow from v3 (see the messages of this day).
- run_variant.sh <root> <translator> <out> <program.lm2>: one variant, translation, build, run (a single translation at a time).
