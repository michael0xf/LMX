# sliceops: the interpreter's signs and `[*]` over an Array whose extent is not written

The interpreter compared the extents written in the TYPEs of the two operands. A slice `a[0:2]` and an `[]T` write none, so beside an Array of a written shape
(`a[0:2] + b`, `m [*] a[0:2]`) it refused "the sizes of the axes ... do not agree", release 231 too. It compares the extents the Arrays have.

    python3 -B sliceops/apply.py TREE      (interpreter.lm2; over 231, which holds examples' array-operators; before or after the slice parts)

черновик: dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md, раздел 1 («Размеры перебираемых осей у массивов должны совпадать»). си-библиотека: не нужна.
examples кладёт `.(d)[*]` поверх этой части (тот же метод `state_array_sign_left_right_to_int`).

**Состояние:** доказано `check232f.sh`, строка `slice_operand_letter` (`ACCEPTANCE-ROWS.tsv`).
