# Slices (opus, 26 December; astra g1004, g0771)

By the book (LMX_semantics :752-758, :2736; TERNARY_AND_SLICES, slice values) a slice read as a value is a new Array of the same element TYPE; start inclusive, stop exclusive, in the order of traversal; an omitted bound leaves that side unrestricted; a negative bound counts from the last element; step 0 is invalid; stop = length is legal, length + 1 is refused when the program runs.

`apply.py KERNELFOLDER` over 80b4601155: the refusal alone. Before it `part :[]int values[-1:4]` and `values[flag ? 1 : 2:6]` were read as a written list and the C did not build; now both are refused by words (15). The other places were words already: `values[1:4][0]`, `length(values[1:4])`, `part := values[1:3]`, `part :[]int m[1]` (11). Probes in `programs/`, rows in `ACCEPTANCE-ROWS.tsv`. Over 222: generations 2 and 3 equal; 83 of 86 rows with the neighbours, the three: two rows of words corrected here after the run, `sys_array_fixed` abort = 134 of the runner.

Not written yet: the copy itself (next); a slice at the left of `:=` is a form of its own.
