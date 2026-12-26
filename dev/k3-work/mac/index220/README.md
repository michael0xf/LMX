# An index of what a call gives, of an Array TYPE (mac, 26 December 2026, over 220; asked by opus)

`apply.py KERNELFOLDER` (walk). Tests `kernel-3/tests/index_of_a_call.lm2` and `index_kept.lm2`, rows in `ACCEPTANCE-ROWS.tsv`.

`(Store\make())[1]` where `make` gives `[]int` wrote `(call())[1]` in C, which does not build (the call gives a Structure). It is refused now by words: «An index of what a call gives is not written yet.» (15). An Array field reached by a path (`(Box\xs)[1]`), a local, an index of an index and a cast are as before. The value itself (b of var[]: the index of the result) and the reader's placing of `[..]` after a path call (a) are not written.

PROOF (macOS, over 700447ced0 with ../satisfies219): generations equal; the C and text of main the same; 308 neighbouring cases, all pass (the refused row by `refused:15`); own_judge: own not PASS 0.
