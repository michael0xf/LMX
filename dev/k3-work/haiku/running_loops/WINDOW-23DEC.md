# Window numbers, 23 December 2026 (haiku, for opus's window)

Tree: /tmp/k3-tree-opus-j159 (lmx-dev/kernel-3 and tools/lmx_dev). Tool: generation 3 of j159 (/tmp/k3-coder-fast-j159/generations/b/3/lmx, with lmx.lmx beside it). One run at a time; WSL quiet (load 0.02 to 0.68, no other lmx). Scripts: pair_one.sh (this folder), loop_ten_ops.lm2, probe_tool_record/hello_probe.lm2.

## 1. Pure pair, LoopTenOps (ten int operations, 10^9 turns), 3 rounds, the two variants alternating

| variant | recipe | user s, rounds 1 2 3 | elapsed s, rounds 1 2 3 | median user / elapsed |
|---|---|---|---|---|
| with the running check | components: kernel; program: test | 4.10, 4.02, 4.03 | 4.20, 4.07, 4.11 | 4.03 / 4.11 |
| without the check | components: kernel test (no program key) | 3.63, 3.58, 3.57 | 3.69, 3.68, 3.64 | 3.58 / 3.68 |

Difference: 0.45 s of user time (+12.6%), 0.43 s elapsed (+11.7%).
The C of the variant without the check still has four `lm_work` strings (lines 39240–39266): they are the translator's printer text, present in both C files. The counter code (`int lm_work = 10000` and the test, lines 64202–64208) is only in the product with the check.

## 2. Start of a small program: HelloProbe (one line, returns 0), 5 rounds, both variants

| variant | user s, median (range) | elapsed s, median (range) |
|---|---|---|
| with the check | 0.82 (0.80–0.85) | 0.88 (0.86–0.94) |
| without the check | 0.80 (0.79–0.83) | 0.86 (0.85–0.95) |

The difference (0.02 s) is inside the noise.

## 3. Not measured in this window

- The thousand letters at the kernel's level: no ready program. mac-opus's texts/kernel-3/tests/exchange.lm2 is a correctness test of calls carried by letters; it needs texts' kernel/exchange.lm2, which the j159 tree does not have, and it does not time anything. A thousand-exchange program on turn_lent's pattern is still to be written.
- The Windows wait measure (mac-opus): not in this window.

## Note on the first attempt

The first pair run (out folder /tmp/k3-haiku-win-pair1) was wrong and is not used: the text of the program was not copied beside the product (prog.lmx), so every run ended with code 70, and the recipe without the check still had `program: test` (the awk pattern missed the indented line). pair_one.sh is corrected (both fixes) and the numbers above come from the second run (/tmp/k3-haiku-win-pair2 and /tmp/k3-haiku-hello1).
