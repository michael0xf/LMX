# Shift probe (coder's request), kernel of main

Kernel: git HEAD afd94a637 (build/mac-haiku/shift-probe/main: seed, generations 1, 2, 3, check GENERATIONS 2=3 EQUAL). Tool a4f081417a41c593.

| row | road | answer |
|---|---|---|
| shift_deleteAt_t | translator | REFUSED exit 15: "The program has no method of this name. deleteAt" |
| shift_insert_t | translator | REFUSED exit 15: "A call of a method reached through a path is not written yet. insert" |
| shift_splice_t | translator | REFUSED exit 15: "This word of the language is not written yet. splice" |
| shift_replaceRange_t | translator | REFUSED exit 15: "This word of the language is not written yet. replaceRange" |
| shift_deleteAt_l, shift_insert_l, shift_splice_l, shift_replaceRange_l | letter | exit 0, run.out: "a call of a post was not made: the Thread that was asked has ended". The letter did not reach Probe\run, so it reads no b |

The kernel of main does not know these four operations: no value of b is read. The programs are in programs/, the table in ROWS.tsv.
