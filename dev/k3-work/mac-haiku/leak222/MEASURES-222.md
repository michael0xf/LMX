# 222 leaks: measures on kernel 221 (26 December 2026)

## Base and products

- Base: kernel 221, commit 18faae8e54 on main (in `dev/k3-work/mac-haiku/BASE`). Its kernel folder is
  byte for byte the join of 221 (`dev/k3-work/opus/join221/kernel.patch` at 8b3d2dcbf3) with aimed-last
  (`dev/k3-work/texts/aimed-last` at 6772080dcb); checked by comparing the folders.
- Plain product: the base as it is. After product: the base plus the one script of 222
  (`apply_222.py`, eleven edits by anchors: R01 x2, R02 (the 12-line walk patch), X1, X2, R03 x3,
  R04 x2, R10 (the one cleaning at the end of `run`, which now also frees `state\asked_calls`)).
- Generations (`join_full.sh`): both products GENERATIONS EQUAL; product 2 is the tool for the cases.

## Rows (`ACCEPTANCE-ROWS-222.tsv`, expected exit 0): both products

| row | plain | after |
| --- | --- | --- |
| r10_row1_piece_twice | 0 | 0 |
| r10_row2_inner_run (the `\run()` form) | 0 | 0 |
| r10_row3_every_exit | 0 | 0 |
| r10_meter_200 | 0 | 0 |
| r10_meter_2000 | 0 | 0 |

## Leaks and peak memory of the two meters (`leaks --atExit`, `/usr/bin/time -l`)

| product | letters | leaked blocks | leaked bytes | peak footprint | max RSS |
| --- | --- | --- | --- | --- | --- |
| plain | 200 | 800 | 5 545 600 | 166 905 152 | 168 345 600 |
| plain | 2000 | 8000 | 55 456 000 | 208 569 792 | 189 104 128 |
| after | 200 | 0 | 0 | 163 136 896 | 164 560 896 |
| after | 2000 | 0 | 0 | 163 186 048 | 154 894 336 |

Before the 222 script's cleaning freed the asked-calls table, the after product still leaked one block
per run (200 blocks at 200 letters, 1 433 600 bytes; 2000 at 2000, 14 336 000 bytes). The stack of
every leaked block (`MallocStackLogging=1 leaks`) is the calloc of `state\asked_calls` (768 pointers,
made lazily in `state_callee_to_int_faults`, `interpreter.lm2` line 2227), freed now in R10's cleaning.

## Neighbours

- The fifty cases of `neighbours222.txt` (walk, catalogue, reader, operations, unit and receivers,
  interpreter, throws, catch and return), run by the acceptance driver on the after product: 50 of 50 PASS.

## Not measured here

- The leak count of the translation of the whole kernel (the earlier 929 -> 927 was on a base without
  the join, so it is void).
- The mend in `answered` (interpreter.lm2, the block after the frame's result): mac-sonnet's.

## How to reproduce

```bash
sh dev/k3-work/mac-haiku/leak222/join_full.sh build/mac-haiku/join221a/plain 8b3d2dcbf3 6772080dcb plain
sh dev/k3-work/mac-haiku/leak222/join_full.sh build/mac-haiku/join221a/after 8b3d2dcbf3 6772080dcb after
sh dev/k3-work/mac-haiku/leak222/check_r10.sh build/mac-haiku/join221a/after/root/lmx-dev/kernel-3 build/mac-haiku/join221a/after/gen/b/3/lmx build/mac-haiku/join221a/after2-r10
sh dev/k3-work/mac-haiku/leak222/measure222.sh build/mac-haiku/join221a/after2-r10-meter200/o/lmx build/mac-haiku/join221a/after2-meter200
sh dev/k3-work/mac-haiku/leak222/neighbours222.sh build/mac-haiku/join221a/after build/mac-haiku/join221a/after2-acc
```

The chain scripts that ran these steps are `chain222.sh` (the plain product) and `chain-after2.sh`
(the after product).
