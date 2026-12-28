# slicerow: a row and a column of an Array of two axes

`r :[]int a[i][:]`, `c :[]int a[:][j]`, `a[i][s:e:k]`, `a[s:e][j]`: a scalar removes its axis, a slice keeps what it selects. The result has one axis and its own elements (a copy).
Only the row-major index of an element is checked, as for a chain of scalars; a negative scalar is refused. Both roads.
Not yet: two slices in one chain (a result of two axes), a store into a chain (`a[i][:] := row`), more than two axes, a slice of an Array of Structures.

    python3 -B slicerow/apply.py TREE      (arrays.lm2, walk.lm2, interpreter.lm2; after slicefixed and sliceflat)

черновик: docs/spec/TERNARY_AND_SLICES.en.md:99-109 (правило книги); в черновиках форма ядра не записана (dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md:208 называет её ненаписанной; DRAFTS-SLICES.md mac-finder).
си-библиотека: не нужна (форма языка).

**Состояние (28 декабря, остановка):** над 230 проверено (check232c, 176 из 176, поколения 2=3); над 231 не проверялось.
