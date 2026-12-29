# The builder's version (233), 29 December

Base: `refs/opus/232K` (232H with coder's nested step, mac-numbers' axes, no-poison in the arena, root-exit in the stub).

## The order

`TREE` is `git archive refs/opus/232K lmx-dev tools third_party docs` unpacked into an empty folder. One command:

```sh
python3 -I dev/k3-work/fifth/s1-texts/apply_all.py TREE
```

It runs, in this order, and stops at the first that does not lie:

1. `dev/k3-work/sonnet/emit/apply_s1.py TREE` — the builder's arena and the Emit (S1).
2. `dev/k3-work/fifth/texts/apply_texts.py TREE` — the start reads one text at a time; the waiting cells are looked at once, after the last piece.
3. `dev/k3-work/fifth/emit-storage/apply_emit_storage.py TREE` — Astra's mend of Emit (the bytes of an Array at offset 1 of a chunk), with its row `emit_storage`.
4. `dev/k3-work/mac-sonnet/chunks/apply.py TREE/lmx-dev/kernel-3/kernel` — only where the base has no chunks of its own (232K has them: not run).
5. `dev/k3-work/fifth/name-table/apply_cachefix.py TREE/lmx-dev/kernel-3/kernel` — only where the base caches the table behind (232K does not: not run).
6. `dev/k3-work/sonnet/apply_native_rows.py TREE` — a cell's name is looked up once at the bind of the native rows.
7. `dev/k3-work/fifth/steady-chunk/apply_steady.py TREE` — one row of the tests (below); the kernel is untouched.

The table is opus's `dev/k3-work/opus/base232/acceptance_cases-232.tsv`, copied over `TREE/tools/lmx_dev/acceptance_cases.tsv`. Generations: `tools/lmx_dev/generations_wsl.sh TREE OUT` from the tool of 231.

`--t1` adds `fifth/t1/apply_t1form.py` and `helper/t1-climbs/apply_q1.py` (T1, a program's graph in an arena of its own). It is **not** in 233: it is under its judges.

## The row of `interpreter_records`

The row read `a\first\capacity` of the very arena the interpreter runs in, computed before the run; a large chunk taken during the run stands at the head of that arena's chunks, so `first` changes (6095 → 32807).
The mend is in the row only: the path through a pointer is read in an arena of its own. The kernel is unchanged.
