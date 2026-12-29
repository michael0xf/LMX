# openoperand: an open `[]T` by name as an operand of the signs over Arrays and of `[*]`, the translator

An input or a local `xs :[]double` of one axis is read in place and its length is compared as the program runs, with the words the interpreter says: «the sizes of the
axes of the traversal do not agree» between operands, «the Array does not take that shape» against the receiving Array, «… of the matrix product do not agree» for
`[*]`. The slice operands of `sliceoperand` compare with the same words now. The receiving Array still has a written shape.

    python3 -B openoperand/apply.py TREE      (walk.lm2, arrays.lm2; after sliceoperand)

черновик: dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md, срез 2 («The same over computed axes: the one comparison at run and the failure»). си-библиотека: не нужна.

Тесты и строки написал mac-haiku (`tests/`, `ACCEPTANCE-ROWS.tsv`). Одна строка переворачивается (`ACCEPTANCE-CHANGED.tsv`): `array_group_operation` считает 56, как
интерпретатор (раньше отказ «whole Array»).

**Проверено** (`../check234.sh`, основа opus/base231 с частями `slices232/assemble.sh`): поколения 2=3, 207 из 213; шесть непрошедших так же не проходят и без этой
части (`pair`, `parser_set`, `parser_random` и три строки `examples`). На окончательное 231 (`build/mac/final5`) вся цепочка ложится, там не прогонялась.
