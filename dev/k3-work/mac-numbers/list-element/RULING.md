# An Array by its name inside a typed list: WITHDRAWN by the author's word, 29 December 2026

The author: «за счёт чего элемент из одного массива "а" станет заявленным типом? Если a -- структура lmx, то группировщик и вычислитель выражений что-то вернут
и станет понятно. Почему было не написать `xs :[1][3][2]int a` ???»

So there is no form of its own for `xs :[1][3][2]int [a]`. `[a]` is a group of one item, the item is an Array and not an `int`: the general rules of the grouper,
of the evaluator and of admission answer it, and they refuse. The whole Array is given as the value: `xs :[1][3][2]int a`.
Variant Б (one item is one row, its elements copied) is not built. The words of the refusal name the way: «write `xs :[1][3][2]int a`».

`xs :[1][3][2]int a` takes an `a` of the same shape, of an open shape that turns out the same when the program runs, and a flat `[6]int`. An `a :[3][2]int` is refused,
and rightly (the author, the same day): «по одному совпадению числа элементов нельзя судить о размерности. Если заявленные типы точно не совпадают, то как можно принять?»
Only the words of that refusal are to be mended: they name the two shapes, not the count.
