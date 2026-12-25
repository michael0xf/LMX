# The interpreted count of all 675 rows of f15eab394 (haiku, 24 December 2026)

**Superseded, faults of the harness:** pass 1 (this page) had faults of the count's harness (LMX_LIBRARIES not set: 51 of its 63 not-run rows;
the arena's platforms, the turns after sys.endturn, the marks of the tool's read, and the pages of the tree were not as the product's main sets
them). Pass 2 is written in its own page (see `count/RESULT-f15eab394-pass2.md` once it exists). The numbers below are kept as pass 1 gave them.

Run: one process per row (`pop-all`), the shared tool at COMMIT f15eab394 (generation 1), the kernel of f15eab394 (102 files), the mended
wrapper (`count/wrapper/acceptance_run.lm2`), two lanes of 17 batches of 40 rows through the WSL room. The work folder is outside the repository
(`/tmp/k3-haiku-count-f15eab394`); the classification is in `classified-f15eab394.tsv` and `.md` beside this file.

Kinds, each row judged by the EXPECTED exit of its row of the table of f15eab394 (`classify_expected.py`):

| kind | rows |
| --- | --- |
| value same | 252 |
| ended (flow 8, Interpreter\flows\ended) | 20 |
| note (refused by the interpreter, with its words) | 290 |
| different | 30 |
| hang (no end in the time limit) | 20 |
| not run (the wrapper or the preparer did not take the case) | 63 |
| crash | 0 |
| **all** | **675** |

## Beside the old run 83709d1c1

The old run reached 487 of the 675 rows. Its rows, judged by the same table (f15eab394), are: value same 193, note 276, different 3, hang 8,
not run 7 (its classification has no `ended` kind). The 188 rows it did not reach are now: value same 23, note 108, different 26, hang 2,
ended 5, not run 24.

Rows in both runs (487), old kind -> new kind:

- value same -> value same: 181
- value same -> ended: 9 (post_bare_number, post_ends_native, post_ends_turn, post_main, post_main_fails, post_native_made, endturn_deep,
  endturn_past_catch, success_write)
- value same -> not run: 3 (catch_break, catch_break_control, type_of_value)
- note -> value same: 47
- note -> note: 181
- note -> not run: 29
- note -> hang: 11
- note -> ended: 6
- note -> different: 2
- hang -> hang: 7; hang -> different: 1
- different -> value same: 1; different -> different: 1; different -> note: 1
- not run -> not run: 7

The 12 rows that were value same and are not now are the first thing to look at: 9 end with flow 8 and 3 are not run. Both the tree (83709d1c1
-> f15eab394) and the wrapper changed between the two runs, so the cause is not yet known.

## Most frequent refusal words (note)

- 39 x `a call of what is not one method of the program is not interpreted yet`
- 21 x `a place of this TYPE is not interpreted yet: @KernelLmx`
- 14 x `a call of what is not one method of the program is not interpreted yet: Platform.text_code\line`
- 13 x `a read of a place that holds no value`
- 11 x `a value that is no number is not interpreted yet`

The full list is in `classified-f15eab394.md`.

## Files

- `classified-f15eab394.tsv` (case, entry, expected, run outcome, value, kind, words), one row each.
- `classified-f15eab394.md` (the counts and the note words).
- `compare-f15.py` (the transitions above; `python -I -B compare-f15.py OLD.tsv NEW.tsv`, the old file being `old-83709d1c1-by-f15-table.tsv`).
