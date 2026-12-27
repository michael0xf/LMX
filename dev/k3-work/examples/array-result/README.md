# `return: a@` for `[]T` where `a :@[]T` (mac-opus, 26 December; the last line of the library's RxTypesInto)

The dereference of a pointer to an Array is that Array. `return: a` was taken on both roads; `return: a@` answered «an Array result from a value that is no Array». `apply.py` over 224 (a705e6c4e): the translator reads and writes `a@` as `a` where the declaration of `a` is a pointer to an Array; the interpreter takes the Array the pointer holds. `x@` of an Array held by its place stays refused.

Verified: generations 2 and 3 equal; probes on both roads 7 and 1, and the plain Array refused; 61 array, return and result rows (two expect `refused:11` without words, which this runner compares with the words; both gave 11). Rows: `ACCEPTANCE-ROWS.tsv`.

Seen on the way, not mended: `a@[1]` (an element through a written dereference) is refused by the translator («a suffix operator applied to a whole Array») and by the interpreter.
