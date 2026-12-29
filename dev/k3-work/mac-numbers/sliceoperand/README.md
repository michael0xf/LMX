# sliceoperand: a slice as an operand of the signs over Arrays and of `[*]`, the translator

The interpreter computed these already; the translator refused them. Now it writes `a[0:2] * b[2:4]`, a slice with a number or an Array, a row `m[0][:]` and a column
`m[:][0]`, `a[0:2] [*] m`, `m [*] a[0:2]`, `c[0:2] := (a * b)`, `q := q[::-1] * 1`. A slice VALUE is a new Array (LMX_semantics :759), so a sliced operand is first
copied into a temporary Array by the code that already makes one (`slicestore`), and its count is compared as the program runs, with the words of a written list.
An operation stored into a slice is computed into a plain temporary of the written shape of its operands.

    python3 -B sliceoperand/apply.py TREE      (walk.lm2, layout.lm2; over 231, the slice parts, sliceops, examples' array-deref-operand and array-product-depth)

черновик: нет; искали ARRAY-OPERATORS-20261228.md (:204-220), TERNARY_AND_SLICES, ARRAY_EXPRESSIONS, patterns/LMX_Fn_Receivers/src (mac-finder, 28 декабря):
правило о VALUE-срезе есть (копия), о том, как переводчик получает операнд, не сказано. си-библиотека: не нужна.

Как раньше, отказ словами: открытый `[]T` по имени операндом (`a * a`, так и без срезов), операция над одними срезами, записанная в срез (число элементов не написано),
`[*]`, записанный в срез, и больше восьми срезов в одной операции. Начало среза именем пишется в скобках: `a[(k):k + 2]`, потому что `k:` читается как вызов.

**Проверено** (`../check233a.sh`): поколения 2=3, строки `ACCEPTANCE-ROWS.tsv` и перевёрнутая `ACCEPTANCE-CHANGED.tsv` проходят, см. `../slices232/README.md`.
