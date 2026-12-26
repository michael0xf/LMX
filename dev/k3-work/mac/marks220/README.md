# A string with braces where values are counted (mac, 25 December 2026; asked by opus)

`apply.py KERNELFOLDER` (walk), over a kernel that has ../words218 and ../shape219. Test `kernel-3/tests/return_string_braces.lm2`, row in `ACCEPTANCE-ROWS.tsv`.

The Reader lays the Mix mark of a string as a cell of its own behind the value. Checked by programs, compiled and by the interpreter, with "{}" in: assignment, comparison, arguments of a C function and of a method (one and two), a condition, `?:`, `+`, a declaration from a call, a branch — these pass, or refuse the same way with a plain string. Two counted the mark: the cast (mended in ../shape219) and `return: "{}"` («return: takes one value»); the whole return branch now counts operands without marks and comments (`Walk\arena_list_to_size_t\operands`).

Not marks, seen on the way (each fails with a plain string too): the interpreter refuses a C call inside arithmetic with a cast («does not call this way») and an index of an Array of strings; `sizeof("ab")` does not build.

PROOF (macOS): generations equal; the C and text of main by the two tools the same; 193 neighbouring cases, all pass; own_judge: own not PASS 0.
