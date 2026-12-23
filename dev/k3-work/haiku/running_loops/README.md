# The cost of the check of running in loops (haiku, 23 December 2026, for opus)

Five programs, each returns 0 (the answer is checked by the run's exit code):

| file | entry | what the loop does |
|---|---|---|
| `loop_start.lm2` | `LoopStart\run` | no loop: the empty start that the measure subtracts |
| `loop_empty.lm2` | `LoopEmpty\run` | 10^9 turns of the count that ends the loop, nothing else |
| `loop_three_ops.lm2` | `LoopThreeOps\run` | 10^9 turns with three operations on int (`a := a + 2`, `a := a - 1`, `n := n + 1`) |
| `loop_call.lm2` | `LoopCall\run` | 10^9 turns, each calling `LoopCallStep\run` |
| `loop_nested.lm2` | `LoopNested\run` | 1000 outer turns of 10^6 inner turns |

All five pass the native syntax check (`check:syntax`, producer `kernel-3 reader`).

**Work with the product.** The variant with `work 1000` and `work 100000` (for `loop_three_ops`) is a different product, built from a tree whose
`poll` constant is changed; the programs are the same.

**Recipe.** The programs are prepared as `program: test`, so the check of running applies. The preparation is the texts copy of
`prepare_case.sh` (`dev/k3-work/texts/tools/lmx_dev/prepare_case.sh`), with `LMX_DEV_TOOLS` pointing at the tree's `tools/lmx_dev` (for
`case_closure.py`). The main copy writes `components: kernel test` and gets no check.

**Run.** `run_loops.sh <tree> <product tool> <out folder, not there yet> [rounds]`, in WSL, in a quiet window only. It writes
`<out>/times.tsv` (program, round, exit, user seconds, elapsed seconds, max RSS KB). Five rounds per program; the start program is subtracted
by the reader of the table.
