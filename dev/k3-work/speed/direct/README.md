# direct (speed, 24 December): a path's step that is a direct field is not searched for

Over main 72a6c2f31 with `rooted/` (bdfd0a08c): `on-rooted.patch`; the file here is that walk.lm2 with the patch.

**Found:** `Walk_state_step_modified_to_int_passed_over` asked 9.75 M names of slots: at every step of a path it reads
the holder's cells to learn that the field stands there directly.
**Mend:** the holder's index of names (kind 1, the level's own, in the walk's state) is asked first: where it holds a
Frame of the step's name that stands directly in the holder, the answer is 0 and there is no scan. Otherwise the scan is
as before. No new cache.
**Proof** (with and without): generations equal; translation of f15eab394's kernel: lmx.lmx the same, lmx.c differs in
the hash line only; asks in passed_over 9.75 M -> 0.52 M, all asks 95.2 M -> 86.3 M; user s, five pairs in turn on a
loaded machine (load 6-9): 72.9/56.5, 59.9/66.9, 57.0/56.0, 72.4/54.4, 53.3/44.5; 171 cases by the mended tool pass, and
refused_rows_b, c, e (the refusal that passed_over gives).
