# slicestore: a written list or another slice as the source of a store into a slice

`a[0:2] := [7 k]`, `a[0:4] .: [9]`, `a[3:5] := b[1:3]`, `a[0:3] := m[1][:]`. The source is made a new Array first, so an overlap reads what was there before the store.
The translator refused these. The interpreter wrote a written list as garbage with no word, release 230 too: `a[0:2] := [7 8]` left 200 200.

    python3 -B slicestore/apply.py TREE      (walk.lm2, interpreter.lm2; after slicefixed, sliceflat and slicerow)

черновик: docs/spec/TERNARY_AND_SLICES.en.md, раздел 4 (правило книги); форма ядра названа ненаписанной в dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md:208.
си-библиотека: не нужна (форма языка).

**Состояние (28 декабря, дерево 232):** доказано `check232f.sh` и `check232e.sh`, см. `slices232/README.md`. Запись операции над массивами в срез теперь отказ словами.
