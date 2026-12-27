# The parts of mac for the join over 225 (677f60eed), 27 December 2026

Order: `imported-signature/apply.py KERNELFOLDER/kernel`, then `model-refuse/apply.py KERNELFOLDER`. Rows: the `rows.tsv` of each, programs in its `tests/`.
Proven over 677f60eed on macOS arm64: generations equal; 501 rows of 501 (the two rows files and 495 neighbours); the kernel's own translation 122.78 G instructions against 122.29 G of 225 alone (+0.4 %).

## Slice 1a (plan 29), over the two parts above

Order: `model-candidate/apply.py KERNELFOLDER/kernel`, then `model-place/apply.py KERNELFOLDER/kernel`. Rows: the `rows.tsv` of each. `model-candidate` also takes `pointer_other` out of `tests/refused_rows_a.lm2`: it is admitted now and stands as a row.
Proven on macOS arm64: generations equal; 512 rows, 511 PASS and `bigint_into_pointer` once exit 15 in that run, then 48 passes of 48 repeats (24 on slice 1a, 24 on plain 225): one flake under load, its cause not found. The kernel's own translation 123.18 G against 122.78 G with the two parts alone (+0.3 %).
s1430 by both roads: 01a-04a as expected; 01b and 04b refused by the field's name. 05a and 05b are not written by the translator, also for the Model's own layout (a nested group behind a pointer). The interpreter does not refuse `view\extra` (a field the Model lacks): it reads the candidate's field.
A later assignment of another Structure to a bound view is refused 11 by the conversion table, not 15 by words as the design says.
