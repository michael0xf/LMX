# empty-value (mac-sonnet, 26 December 2026): for opus, 224 (LMX_semantics :2631; books s2113/01a)

Over 222 with the Array shares of texts (front-observer, signature-call, array-places, array-pointers):

    python3 apply.py KERNELFOLDER
    python3 assigned.py KERNELFOLDER

- apply.py: a written `""` and `[]` is a value and is written back; an Array never filled is none. Both have length 0; the written one has storage of
  its own. arrays.lm2, admission.lm2, interpreter.lm2, printer.lm2. Also the reader: `[]@[]char` is one head (it was «missing separator»).
- assigned.py: an empty Array assigned is a value too, both roads; a local declared written empty has storage from its declaration on. arrays.lm2,
  walk.lm2, interpreter.lm2.

Not here: `copy(@S)` of an S with `models :[]Model []` gives a Structure that sys.toLmx refuses (the same on 222 without these files; mine by opus,
after the pointer faults), so the rows ask the copy of a Structure without it.

Rows: ACCEPTANCE-ROWS.tsv, tests in kernel-3/tests/.

Checked on the Mac over 222 with the Array shares, the three scripts together: generations 2 and 3 equal, interpreter check failed 0, main's kernel
translated to the same C; 95 rows around Arrays through the interpreter: what differs is, but for `empty_value`, what differs without these files
(array_dynamic_fits, array_dynamic_refused, arrays_control, block_strings, interpreter_sys_array_fixed, root_arrays differ, printer and
reader_check pass 20 s). `empty_value` differed because the interpreter's assignment left no mark; that line of assigned.py was added after, and
with it the five rows of the two folders are right in compiled code; the generations were not run again after it.
