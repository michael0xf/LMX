# group-assign (mac-sonnet, 26 December 2026): for opus, 223 (books g0710/01a)

`python3 apply.py KERNELFOLDER` over 222 (80b4601155). walk.lm2, interpreter.lm2.

`(a b c) := (1 2 3)` was «the local is read before anything gives it a value b»: the check took only the first name of the left group as given; the
interpreter stored the values and left the mark of «no value» on the places. Both roads now.

Checked over 222: the patched tool translates the whole kernel, both rows of `ACCEPTANCE-ROWS.tsv` exit 0 (plain, triple wrappers, swap; a right
side that reads no value is still refused). No full proof (generations, table) yet.
Not in this share: a copied Structure or a returned Array on the right (`copy(@Pair)`, `producer()`, :1162, :2813).
