# group-assign (mac-sonnet, 26 December 2026): for opus, 224 (books g0710/01a; LMX_grammar :1162)

    python3 apply.py KERNELFOLDER
    python3 copy.py KERNELFOLDER

both over 222 (80b4601155), in this order. walk.lm2, interpreter.lm2.

- apply.py: `(a b c) := (1 2 3)` was «the local is read before anything gives it a value b»: the check took only the first name of the left group as
  given; the interpreter stored the values and left the mark of «no value» on the places.
- copy.py: `(a b) := (copy(@Pair))`: the copied Structure gives its fields by their positions, the count is that of the Model. The interpreter takes a
  single call left for several places in the same way; before, that was «different numbers of places».

Checked over 222 on the Mac with both: generations 2 and 3 equal, interpreter check failed 0, main's kernel translated to the same C; 47 rows (43 of
the table around groups and the interpreter and the four here): different 0, crash 0, hang 0, not-run 0, same 39, note 8 (the
interpreter refuses these eight programs with its own words; they were not set against a table of the base).

Rows: ACCEPTANCE-ROWS.tsv (4), tests in kernel-3/tests/. Not here: a returned Array on the right (`producer()`, :2813).
