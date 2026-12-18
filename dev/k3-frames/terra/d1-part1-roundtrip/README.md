# D1 part 1 roundtrip: receipts and outputs

The files here that were not tracked on main are the untracked outputs of the D1 part 1 roundtrip run of 15 December 2026, from the haiku-terra-p1 worktree (head 87f2815475f44298419f0dbbeaf0b27133e3068e). They are committed as data: the receipt `roundtrip.receipt.json`, the measurement files, the stdout and stderr of the steps (compile_emitter, compile_generated, run_emitter, run_generated, native, static, translate), and `shape_generated.c`.

The run directory named in the receipt, `build/lmx_dev/coordinated-windows-runs/20261215-231125-26792e3e925b`, is gone: it is not in build/lmx_dev on 18 December 2026. build/ is disposable, so the receipts are kept here instead.
