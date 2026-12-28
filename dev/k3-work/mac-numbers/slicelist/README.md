# slicelist: a written list into a slice is refused by a letter

On release 230 `a[0:2] := [7 8]` by a letter wrote 200 200 in silence (the translator refuses it). The interpreter refuses it now in the translator's words, both `:=` and `.:`.
The form itself is `slicestore/` (for 232); when slicestore lands, its letter rows turn these two.

    python3 -B slicelist/apply.py TREE      (interpreter.lm2; over release 230)

черновик: нет, это отказ; си-библиотека: не нужна.
