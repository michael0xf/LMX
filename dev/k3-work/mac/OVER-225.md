# The parts of mac for the join over 225 (677f60eed), 27 December 2026

Order: `imported-signature/apply.py KERNELFOLDER/kernel`, then `model-refuse/apply.py KERNELFOLDER`. Rows: the `rows.tsv` of each, programs in its `tests/`.
Proven over 677f60eed on macOS arm64: generations equal; 501 rows of 501 (the two rows files and 495 neighbours); the kernel's own translation 122.78 G instructions against 122.29 G of 225 alone (+0.4 %).

## Slice 1a (plan 29), over the two parts above

Order: `model-candidate/apply.py KERNELFOLDER/kernel`, then `model-place/apply.py KERNELFOLDER/kernel`. Rows: the `rows.tsv` of each. `model-candidate` also takes `pointer_other` out of `tests/refused_rows_a.lm2`: it is admitted now and stands as a row.
Proven on macOS arm64: generations equal; 513 rows of 513, with the interpreter refusing a field the Model of a view does not name, read or written, as the compiled program does. `bigint_into_pointer` gave exit 15 once in an earlier run of 512; it did not come back in 48 repeats or at 20 output paths of 56 to 75 characters with MallocScribble, on the slice and on plain 225. The kernel's own translation 123.15 G against 122.78 G with the two parts alone (+0.3 %).
s1430 by both roads: 01a-04a as expected; 01b and 04b refused by the field's name. 05a and 05b are not written by the translator, also for the Model's own layout (a nested group behind a pointer).
A later assignment of another Structure to a bound view is refused 11 by the conversion table, not 15 by words as the design says.
