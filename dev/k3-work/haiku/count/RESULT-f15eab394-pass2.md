# The interpreted count of all 675 rows of f15eab394, pass 2 (haiku, 24 December 2026)

Base: f15eab394 (unchanged). Harness: the wrapper v4 (`count/wrapper/acceptance_run_v4.lm2`) with the pass-2 setup (`count/run/pass2-full-setup.sh`):
LMX_LIBRARIES set (run/case_one.sh), the arena's platforms set, the loop of turns by Stub\again\turn, the success exit, the marks of the tool's read
cleared (system_end, kernel_end), html/ in the tree. 20 s per row as in pass 1, so the hang rows stay comparable; their 300 s rerun is below.
Run: two lanes (`run/lane.sh`), 17 batches of 40 rows each, through the WSL room, 20:16–20:50 on 24 December. Tables: `full/tables/table-I.md` (one per row).

## Counts (classifier `count/classify_expected.py`, kinds of pass 2)

| kind | pass 1 (f15eab394) | pass 2 |
| --- | ---: | ---: |
| value same | 252 | 266 |
| ended | 20 | 5 |
| note (the interpreter refused, with its words) | 290 | 332 |
| different | 30 | 1 |
| refused by the build | (in `different`) | 24 |
| not a value row | — | 1 |
| hang (no outcome in 20 s) | 20 | 28 |
| not run | 63 | 18 |
| crash | 0 | 0 |

The ten control rows (0, 100, 101, 103–108, 121) keep value 0. The one row left `different`: `interpreter_bare` (value 3, expected 0), the
true error that Opus placed on 202.

## Pass 1 → pass 2, by Opus's five points

1. The 20 rows that ended in pass 1 (`compare-f15.py`, transitions): 9 are now value same (endturn_deep, endturn_past_catch, success_write,
   post_native_made among them: the turn loop and the success exit of the harness); 6 are now `hang` at 20 s (post_main, post_bare_number and
   others; the 300 s rerun decides them); 5 stay `ended`. The 63 not-run rows: 42 are now note, 3 value same, 18 still not run (the
   LMX_LIBRARIES harness fault of pass 1 accounts for the 45 that left not-run).
   One regression: `collect_waits` (CollectWaits\run) was value same in pass 1 and is `hang` at 20 s in pass 2; it is in the 300 s rerun.
2. platforms_asked: now a refusal, `a read of a place that holds no value` (an interpreter gap at sys.translate), not a wrong value.
3. Refused by the build, not asked of the interpreter: 24 rows (a separate kind now, `classify_expected.py`); not a value row: 1; numeric
   wrong values: 1 (interpreter_bare).
4. The 28 hang rows: rerun alone at 300 s, two at a time, each row through the room (`run/hang300.sh`, list `hang-idx.txt`). Result: see the
   section below when it is written.
5. The 332 note rows by the cause of their first refusal (`causes-f15eab394-pass2.md`; a row stops at its first refusal, so `frees` is the most
   that fixing that cause alone could free):
   - a call of what is not one method (other or no name): 39
   - a call of a C library function (c.*): 22
   - a place of TYPE @KernelLmx (a pointer to a graph item): 21
   - a place of a C type (c.decContext, c.pthread_mutex_t): 19
   - a place of a TYPE not named in the message: 18
   - a read of a place that holds no value: 16
   - a call of a Platform function (Platform.*): 15
   - a value that is no number (a string, a record, a pointer): 12

## Files

- `classified-f15eab394-pass2.tsv` and `.md`: the 675 rows, kinds and words.
- `causes-f15eab394-pass2.tsv` and `.md`: the 332 note rows by first cause.
- `RESULT-f15eab394.md`: pass 1, superseded (its harness faults are listed there).

## The 300 s rerun of the hang rows

Pending: `run/hang300.sh` started in WSL on 24 December (about 20:53), 28 rows, two lanes, through the room. It writes its tables over
`full/tables/table-I.md`; the numbers will be added here when it ends.
