# READ-COST-72: the instructions of one read on the path step (helper, 29 December 2026)

Asked by speed for fable_pc's condition 4 of 72.2: the instructions of ONE read, measured on the shapes of the generated C of the 232 kernel, for four ways to reach a value.

## Measure

- callgrind instructions (the `summary:` line of each run), not time.
- Per iteration = (Ir(400000) − Ir(200000)) / 200000, so the start-up cancels.
- Read only = the variant's per iteration minus the baseline loop (variant 0), for the same compiler. The baseline holds the loop, the barrier and the sink update, so it is subtracted from every read.
- Compilers: gcc 11.4.0 with -O1 -pthread; TinyCC 0.9.27 of the project's WSL build (`$HOME/.local/opt/lmx-tcc-jammy`), with -pthread.
- Valgrind 3.18.1. Harness: `dev/k3-work/helper/readcost/readcost.c` (variants 0 to 4), runner `dev/k3-work/helper/readcost/run_readcost.sh`; raw counts in `/tmp/k3-helper-readcost/raw.tsv` (WSL, not shared).

## The four ways (one read per iteration)

- **(a) today's climb.** Two `owner_above_to_ref_up` steps (`lmx.c:15034`: `return owner->parent`) and two `owner_index_to_ref_read` steps (`lmx.c:15023`: `fields[index]` from `owner->storage`), each with its null check. The start is a grandchild of a three-level tree (the climb goes up two levels, then reads two fields).
- **(b) a plain file-scope base pointer and an offset.** `plain_base[k & 15]`, the pointer reloaded every iteration.
- **(c) a `__thread` base pointer and an offset.** `tls_base[k & 15]`. gcc only: TinyCC 0.9.27 rejects `__thread` in every spelling tested (`dev/k3-work/helper/readcost/tls_test.sh`).
- **(d) `Thread\ref_lmx\current()` as the 232 kernel has it.** `l_Thread_ref_lmx_current` (`lmx.c:15868`) reads the thread-state block through `l_Platform_tls_block_current` (`lmx.c:20331`), which calls `pthread_getspecific`; the block's `lmx_thread_current` is the current Thread (`LMX_TLS_PLACE`, `lmx.c:3560`); the Thread's storage is the arena; the arena's base table gives the value: thread -> arena -> base -> offset. The 232 C has no `__thread` at all (one `pthread_getspecific`), so (d) is the production mechanism, and (c) is not.

## Results: instructions per read

| variant | gcc -O1 per iteration | gcc read only | TinyCC per iteration | TinyCC read only |
|---|---|---|---|---|
| 0 baseline (loop, barrier, sink) | 6 | 0 | 22 | 0 |
| (a) today's climb | 26 | **20** | 115 | **93** |
| (b) file-scope base + offset | 9 | **3** | 29 | **7** |
| (c) `__thread` base + offset | 9 | **3** | n/a (TinyCC rejects `__thread`) | n/a |
| (d) thread -> arena -> base, pthread | 34 | **28** | 76 | **54** |

## Notes

- The per-iteration column includes the baseline; the read-only column is the cost of the read itself.
- (d) is the production shape: the current Thread costs a `pthread_getspecific` call (23 of its 28 instructions on gcc in this harness, against 5 for the same arena lookup with a plain file-scope block, which is not the production cost and is not in the table).
- Under gcc (d) costs more than today's climb (a): 28 against 20. Under TinyCC (a) costs 93 and (d) 54: the climb has the most calls and checks, and TinyCC does not inline.
- (c) cannot be measured with the project's TinyCC; under gcc it is the cheapest thread-local form (3), but the kernel does not use it.
- Instructions only. Times are not measured here.
