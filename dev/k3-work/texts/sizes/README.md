# `sizeof(Record)` in the interpreter (24 December 2026)

Over ../bare: `apply.py KERNELFOLDER`, interpreter.lm2; `kernel-3/kernel/interpreter.lm2` is the whole file over f9373e0f9, with ../records, ../signatures and ../bare in it.

The size of a record of `layout:` is computed from its declaration, by the sizes and the alignments of its fields, with the end taken up to the widest alignment, as C lays a struct out. The test compares 22 records with what C says.

**Not done**: a record of C itself (`c.pthread_mutex_t`), a record with a field that is a record or an Array: refused by words, as before.
