# repeated: `(i)name` of a local in the translator (item 28, part 2; examples, 25 December 2026; over db1799ad2)

A local declared more than once is read and written by its number, `(1)a := 9`, `(0)a * 10 + (1)a`; the interpreter did so already. In C the first occurrence keeps its word, the k-th later one is `lm_<k>_<name>`. A bare `a` where two declarations stand is refused 11 in the words that existed, and so is a number that is not there («the occurrence selects no field of that name»).

- `apply.py KERNELFOLDER`: `walk.lm2` and `layout.lm2`. One lookup answers the occurrence asked (`NameHit asked`); a word `(i)name` gets its TYPE and its text from it; the three writers of a local's name (a record, a declaration cell, a member of a block) put the mark before a later occurrence.
- `lmx-dev/kernel-3/tests/`: six translator programs and `interpreter_repeated_names.lm2` with the same six texts.
- `ACCEPTANCE-ROWS.tsv`: their rows.

Checked on macOS over 216: the C of the unpatched kernel is the same byte for byte except the translator's mark on line 2; generations 2 and 3 are equal. By that tool: the seven new rows, 47 neighbours and the 23 rows of the nine parts (forms of the interpreter, already in 216) pass; `type_from_actual` and `decimal_type_array` with `LMX_LIBRARIES=third_party/lmx_c99_compact/vendor`. Linux not run.

Not written yet: a repeated name of the DATA of a group or of the inputs of a method (part 3, with `(i)name := v`); a repeated local Array, which `array_local` writes (not covered and not tried).
