# Операторы между массивами: фразы книг и программы (для mac-numbers / opus). Только чтение.

Вопрос: форма языка это или пакет `math`? Ниже — что книги говорят об операторах над Array, и какие программы их используют.

## 1. Фразы книг

| # | файл:строка | фраза (дословно) |
|---|---|---|
| 1 | docs/spec/ARRAY_EXPRESSIONS.en.md:29 | «## 2. Ordinary operations are elementwise» |
| 2 | docs/spec/ARRAY_STORAGE.en.md:839 | «Ordinary `A * B` multiplies elements. `A [*] B` uses matrix/tensor multiplication. For rank-two inputs, `A .(2)* B` explicitly reaches elements and `A .(1)[*] B` passes row pairs to vector multiplication. After selecting cells, the mechanism invokes the base handler without repeating automatic Map.» |
| 3 | docs/spec/OPERATOR_DEPTH.en.md:10-14 | таблица: «`A + B` — Ordinary arithmetic default: maximum elementwise traversal»; «`A .(0)+ B` — Explicit maximum depth»; «`A .(1)op B` — Traverse one outer axis, pass the remaining cells to op's base handler» |
| 4 | docs/spec/OPERATOR_DEPTH.en.md:19 | «There are no general `.op`, `..op` or `...op` abbreviations. … A dot immediately followed by `(` starts this modifier rather than a decimal fraction.» |
| 5 | docs/spec/OPERATOR_DEPTH.en.md:96 | «Here `A .(1)* B` does not secretly perform row dots or another automatic scalar Map: the scalar base `*` needs an explicit admission for Array cells, otherwise it diagnoses them.» |
| 6 | docs/spec/ARRAY_EXPRESSIONS.en.md:183 | «Automatic `[*]` contracts the last axis of A with the penultimate axis of B. Earlier batch shapes match exactly; absent or singleton batch axes do not broadcast.» |
| 7 | docs/spec/FUSION.en.md:9 | «Ordinary Array operations are elementwise. `.(d)op` specifies one outer traversal; explicit depth 0 means maximum depth and scalar cells. `[op ...]` retains its selected indexed/whole-object contract inside fuse. General `.op` abbreviations and depth-based callable aliases are not used.» |
| 8 | html/LMX_semantics.en.md:2288 (и docs/spec/LMX_semantics.en.md:944) | «Here `math` is an ordinary Structure declared in the same text. The path `math\case\double` selects one of its branches. To access the kernel package of the same name, put a dot after `math`» |
| 9 | html/operators.en.md:929 | «In `math.sdl\sqrt`, `math` comes from the file name [math.lm2](../docs/core_catalog/bindings/math.lm2).» |

Что видно: `[*]` и `.(d)` записаны как формы языка (таблица оператора, раздел «Ordinary operations are elementwise»), а не как функции пакета. Пакет `math` в книге — отдельная вещь (имя файла в bindings/ и ветвь `math\case\double`), и `[*]` в `math` не назван.

## 2. Программы книг с оператором между массивами

(dev/k3-work/astra-web/books/, ожидаемый ответ — CHECKS-225-all.tsv, expected_221)

| программа | строка | выражение | ожидаемый ответ |
|---|---|---|---|
| s0710/01a.lm2 | 6 | `p :[2][2]int (a [*] b)` | 19 |
| s0710/01b.lm2 | 6 | `p :[2][2]int (a .(0)[*] b)` | отказ: двусторонняя операция [*] не принимает скаляры |
| s0710/02a.lm2 | 7 | `p :[2][2]int (a .(0)* b)` | 32 |
| s0710/02b.lm2 | 7 | `p :[2][2]int (a .(0)* b)` | отказ: размеры осей обхода не совпадают |
| s0785/01a.lm2 | 7 | `p :[2][1][1]int (a [*] b)` | 12 |
| s0785/01b.lm2 | 7 | `p :[2][1][1]int (a [*] b)` | отказ: размеры осей пакета матриц не совпадают |
| s0785/04a.lm2 | 6 | `return: (a [*] b, a .(1)[*] b, a * b)` | 41 |
| s0785/04b.lm2 | 6 | `return: (a [*] b, a .(1)[*] b, a * b)` | 87 |

В программах `s0785/01a`, `s0785/01b`, `s0710/01a`, `s0710/01b` — `throws: copy(@`[*]`\throws)`: оператор `[*]` объявляется как метод с обратными кавычками, то есть имя оператора идёт через `throws:` в обычной записи.

## 3. Что не найдено

- Прямой фразы «`a + b` над Array — пакет `math`, а не язык» в книгах нет. Есть противоположное: «Ordinary Array operations are elementwise» (ARRAY_EXPRESSIONS.en.md:29; FUSION.en.md:9).
- Фраза, что `[*]` определён в пакете `math`, в книгах не найдена; упоминания `[*]` есть только в ARRAY_EXPRESSIONS и ARRAY_STORAGE.
