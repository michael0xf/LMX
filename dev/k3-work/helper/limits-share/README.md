# limits-share: the limits, the dead, the new rows and the platform marks, in one share (helper, 23 December 2026)

Tree: main as of 66d05e2b5 (kernel cd3ae8d89), the shared tool 339f893a. The apply script checks the table it is given.

## Kernel (the lead applies; both patches are against current main)
- walk_limits_on_main.patch: array_local in walk.lm2, +31 lines: the limits refused at translation (axes, product of the written extents). The base of the change is the coder's walk.lm2 of 0a0c9346a; on current main it applies with offset 166 lines and no fuzz.
- types_limits.patch: arena_element_axes:intern in types.lm2, +30 lines: the same limits at run time. The copy in helper/limits/kernel-3 is an older base (73 differences, mostly the decimal work of main), so only this block is taken.

## Tests (copy tests/*.lm2 into lmx-dev/kernel-3/tests/)
- nine files of the limits: at_limit_declared, axes_63_declared, axes_64_declared, over_limit_declared, overflow_declared, zero_first_declared, zero_first_value, zero_last_declared, zero_last_value.

## Table (apply_limits_dead_rows.py)
- adds the nine limits rows (limits_rows.tsv) and the seven rows of the files without a row (new_rows.tsv); none of the names is in the table.
- marks four existing rows for one platform with `only: default mac;` at the start of the note: float_midpoint, zeroed_object, prototype_result, layout_scalar.

## Validation
- Fast check of the tree (main + both patches + the nine rows + the 35 regression rows that the table already has): generations EQUAL, the tree's own third generation; acceptance 41 of 44 with the first expectations. The three that differed ran with exits 0, 0 and 134; their rows now carry those exits (at_limit_declared: translation accepted, the declaration needs 16 EB at run time, a named failure). Log: /tmp/k3-coder-fast-limits9/log.
- The seven rows: six exit 0 on current main; immutable_frame_copy runs and exits 83 (the driver's own format reads a bare 83 as a translation exit; the table's bare number is the run exit).

## Dead (dead_remove.txt: the lead removes these two files from tests/)
- l1_unit_file: no use anywhere in tests, tools or seed, by its group L1UnitFile or by its name.
- reader_probe: no use by its group ReaderProbe or by its name in tests, tools or seed. It is named once in a migration table, lmx-dev/redesign/astra/kernel_draft_alignment.json:655 (activeSource): removing the file leaves that row pointing at nothing; the lead decides.
- list_rows stays: pair.lm2 uses its group ListRows (case_closure takes the file by its group names).
- not-compared and pair-refused stay: data read by path (reader_check.lm2 and pair.lm2 read them).
- test_file stays: platform_file.lm2 reads it by path.

## Not in this share
- the macro-word mend (reserved words, kernel; needs its own validation);
- layout_scalar_wrong and implicit_declaration (a better case instead of a mark: pending);
- the coder's 43ddb5d84 cases (generations running);
- float-mend/float_printer.lm2 is a separate file (see float-mend/README.md).
