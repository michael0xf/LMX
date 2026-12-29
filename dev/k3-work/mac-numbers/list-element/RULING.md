# An Array by its name inside a typed list: WITHDRAWN by the author's word, 29 December 2026

The author: «за счёт чего элемент из одного массива "а" станет заявленным типом? Если a -- структура lmx, то группировщик и вычислитель выражений что-то вернут
и станет понятно. Почему было не написать `xs :[1][3][2]int a` ???»

So there is no form of its own for `xs :[1][3][2]int [a]`. `[a]` is a group of one item, the item is an Array and not an `int`: the general rules of the grouper,
of the evaluator and of admission answer it, and they refuse. The whole Array is given as the value: `xs :[1][3][2]int a`.
Variant Б (one item is one row, its elements copied) is not built. The words of the refusal name the way: «write `xs :[1][3][2]int a`».

What is left to settle (fable_pc): `xs :[1][3][2]int a` with `a :[3][2]int` is refused today, in 231 as well, by words that speak of the count though both have six
elements; from `a :[6]int` it is taken. By ARRAY-SHAPE-ALGORITHM-20261223, steps 3: 1 and 3, both written, differ. By its general sentence («the source's own
grouping does not contradict the receiver's written extents») an axis of length 1 contradicts nothing.
