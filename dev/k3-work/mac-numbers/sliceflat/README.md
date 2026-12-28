# sliceflat: one suffix of an Array of several axes

`p :[]int a[1:4]` with `a :[2][3]int` is the flat sequence over the whole length (one axis); the source keeps its axes. With `slicefixed/`, `f :[2]int a[4:6]`.
Not yet: a chain with a slice (`a[1][1:3]`, a row), a slice of an Array of Structures, a written list or a slice as the source of a store into a slice.

    python3 -B sliceflat/apply.py TREE      (walk.lm2; over release 230)

черновик: docs/spec/TERNARY_AND_SLICES.en.md:99-109 (правило книги); в черновиках библиотеки форма ядра не нужна (искал mac-finder, DRAFTS-SLICES.md).
си-библиотека: не нужна (форма языка).

**Состояние (28 декабря, остановка):** над 230 проверено (check232c, 176 из 176, поколения 2=3); над 231 не проверялось.
