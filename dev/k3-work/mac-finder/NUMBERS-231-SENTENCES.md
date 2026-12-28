# Фразы книг для трёх форм массивов (231). Только чтение; для mac-numbers.

Прим.: программа `s0710/02a` (в запросе как пример формы 1) — это не `s :[]int <выражение>`, а умножение матриц: `p :[2][2]int (a .(0)* b)`, ожидаемый ответ 32. Для формы 1 ниже даны программы, которые действительно имеют `[]int` с выражением справа.

## (1) Массив из значения-выражения: `NAME :[]int <выражение>` (без записанного списка)

Программы (dev/k3-work/astra-web/books/, CHECKS-225-all.tsv, expected_221):
| программа | строка | выражение | ожидаемый ответ |
|---|---|---|---|
| s2772/02a.lm2 | 7 | `b :[]int splice(a 1 2 v)` | 4 |
| s2772/02b.lm2 | 7 | `b :[]int splice(a 1 2 v)` | 8 |
| s2772/03a.lm2 | 7 | `b :[]int splice(a 1 1 v)` | 0 |
| s2772/03b.lm2 | 7 | `b :[]int splice(a 1 2 v)` | 1 |
| s2790/03a.lm2 | 7 | `b :[]int replaceRange(a 1 2 v)` | 3 |
| s2790/03b.lm2 | 7 | `b :[]int splice(a 1 2 v)` | 4 |
| s2772/01a.lm2 | 7 | `b :[]int replaceRange(a 1 2 v)` | 7 |
| s2772/01b.lm2 | 7 | `b :[]int replaceRange(a 1 2 v)` | 9 |
| g0771/01a.lm2 | 6 | `part :[]int values[flag ? 1 : 2:6]` | 5 |
| g1004/01a.lm2 | 5 | `part :[]int values[-1:4]` | 8 |

Фраза книги (docs/spec/ARRAY_STORAGE.en.md, раздел «Lengths and axes», ~строка 750): «The grouping of a typed Array is its axes. A flat source has no grouping, so the receiver's extents part its elements. An extent that the source leaves open contradicts nothing; the number of elements is checked.»
Фраза (ARRAY_STORAGE.en.md:228): «At least one unspecified axis, for example `[]int` … Dynamic. Constructing the value creates the descriptor.»

## (2) Массив Structure: `[]Model`, `[2]Model [a b]`

Группа D3 в dev/k3-work/finder/RUN-229-GROUPS.tsv (строка 4): «An Array of Structures is not written in this declaration form.» walk.lm2:12593, state_slot_indent_text_to_int\declaration. Программы: g0941/01a, s2046/03a, s2046/03b, s2092/01a. Отказ при записи, но kind b: g0941/01a `p :@(1)int @(row[0])` (адрес элемента Array).

Фразы книги:
- docs/spec/LMX_semantics.en.md:3010 (раздел «An Array of Structures», помечено как чтение fable_pc, не слова автора): «An element of `[]Model` is a Structure of the TYPE Model, and the written list says which one stands there.» Ссылка на книгу: «References to Model retain the same target» (html/LMX_semantics_guide.en.md#sized-array-declarations).
- docs/spec/LMX_semantics.en.md:3111 (авторское уточнение от 2026-12-01): «an Array of `Model` is written `[]Model`, and `[](R)Model` is `R` axes with the `Model` requirement.»

## (3) `[](sizes)T` с записанным списком размеров

Программы: s2046/03a.lm2 (`sizes :[]int [2 2 3 3]`, `a :[](sizes)int [...]`, ожидаемый ответ 33), s2046/03b.lm2 (то же, ответ 30), s2092/01a.lm2 (`a :[]([2 3]) [1 2 3 4 5 6]`, ответ 6).

Фразы книги:
- docs/spec/ARRAY_STORAGE.en.md:70-73: «In `[](sizes)T`, the expression may yield a nonempty one-dimensional Array of exact axis sizes, ordered from outermost to innermost. Given `sizes :[]int [2 2 3 3]`, the place `[](sizes)T: customTypeArray` has the same type as `customTypeArray :[2][2][3][3]T`. The TYPE consumer obtains `sizes` once per frame activation and stores its values in that frame's local type description.»
- docs/spec/ARRAY_STORAGE.en.md:161-173 (то же правило для `[]` с размером из значения): «The TYPE consumer obtains each written size expression once, in written prefix order and in its original context, before admitting that declaration's initializer.» и «The obtained sizes belong to the resolved type requirement of that activation. The source expressions retain their lexical bindings and are evaluated again for a new frame; the concrete description is created in the local type descriptor each time.»

Что сказано, если `sizes` меняется ПОСЛЕ объявления: в книге явного предложения нет. Есть два правила, из которых следует ответ: размеры получаются один раз на активацию кадра (ARRAY_STORAGE.en.md:73, «once per frame activation»), и тип описывается в локальном дескрипторе этого кадра (ARRAY_STORAGE.en.md:173). Значит, изменение `sizes` после объявления не меняет размеры уже созданного массива в этом кадре. Прямого предложения «do not change» я в книге не нашёл; проверить по программе — если нужно, назовите программу-пару.
