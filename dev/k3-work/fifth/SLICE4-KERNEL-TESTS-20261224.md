# Slice 4 of the names: the kernel's tests stay kernel code (fifth, 24 December; for Opus). No code

## What stands today
The acceptance writes for a case `components: kernel`, `program: test` (and one root line `Entry()`): the whole `tests/` folder is the PROGRAM part, after
`arena\system_end`. A bare kernel name in a test is found by the second look (the kernel's root), which slice 4 removes. finder counted 192 of 505 tests that
reach a kernel name bare (`Platform`, `Memory`, `Types`, `Arena`, `Thread` first); 313 reach none.

## What changes, in the recipe alone
Both words exist (recipe.lm2: `components:` is the system, `program:` the program). Nothing is added to the language or the recipe:

| the case's file | the recipe the driver writes | its text is |
| --- | --- | --- |
| `tests/x.lm2` | `components: kernel test` | kernel code: names bare, as today |
| `programs/x.lm2` (row `../programs/x.lm2`) | `components: kernel`, `program: test` | a program: its own names, the kernel's by the dot |

- The folder says which; no new column in `acceptance_cases.tsv`. The driver: one branch on the row's path when it writes `recipe.lm2`.
- A test of the LANGUAGE (313 of 505) may move to `programs/` by and by; none has to.
- The books' examples are programs: their bare names become dotted (slice 3, mechanical, before slice 4).

## What this costs and what to watch
1. In the system part the walk writes no check of `running` in loops (walk.lm2: the loops of the program carry it): the cases of `running` stopping a loop must lie
   in `programs/` (run them by name after the change).
2. `components:` text is spliced as the kernel's: the long and the short way must be run over both folders once.
3. `programs/` cannot hold two cases whose root names clash: one file per build, as `own_thread` does today (the driver copies the row's file only).

## Order
slice 3 (the examples' dots, `import: @layout` out of programs) → the driver's branch → slice 4 (the second look goes; a bare kernel name in a program is
«the name is not found»). Proof of slice 4: no case in `programs/` or the examples reaches a kernel name bare, and `tests/` is all green as components.
