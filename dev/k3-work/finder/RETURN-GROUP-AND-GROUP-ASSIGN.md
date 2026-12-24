# `return: (x y z)` и `(a b c) := …` в книге семантики и грамматике

Запрос coder для страницы fable_pc. «Обе книги» понято как две редакции книги семантики (`docs/spec/LMX_semantics.ru.md` и `.en.md`) и их html-копии (`html/LMX_semantics.ru.md`, `html/LMX_semantics.en.md`), плюс грамматика той же пары (`docs/spec/LMX_grammar.*.md`). Если coder имел в виду другие две книги — скажите. Строки — дословно.

## 1. Группа как результат (`return: (x y z)`)

| файл:строка | текст (дословно) |
| --- | --- |
| `docs/spec/LMX_semantics.ru.md:2027` (structural-result) | «Вызов может описывать структурный результат вложенным блоком return своего parent, например с int-полями x, y и z. Это описание не является общей изменяемой ячейкой результата.» |
| `docs/spec/LMX_semantics.en.md:2068` | «A call can describe a structural result in its parent's nested return block, for example with int fields x, y and z. This description is not a shared mutable result cell.» |
| `docs/spec/LMX_semantics.en.md:2068` (продолжение) | «an lmx result, an ordinary Array and an anonymous group retain their occurrence and boundary; their contents are grouped within their own region under the consuming contract.» |
| `docs/spec/LMX_semantics.ru.md:2029` / `.en.md:2070` | «Сокращённая запись, в которой слева от `:=` стоит имя вызываемого, например `square := x * x` внутри `square`, не является возвратом» / «…is not a return: `square` names a Structure, not a result cell…» |
| `docs/spec/LMX_semantics.en.md:1313` (таблица) | «A producer returns data lmx | Run the producer once and retain the result as its own group» |
| `docs/spec/LMX_semantics.en.md:1245` | «Inner Expressions are grouped within their own region.» |
| `html/LMX_semantics.en.md:1267` | «A value is returned with `return: value`.» |
| `html/LMX_semantics.en.md:784` и `html/LMX_semantics.ru.md:784` | `return: (a [*] b, a .(1)[*] b, a * b)` — пример: «`FlatDepth\run()` returns a group of three results.» (в ru — та же строка кода, текст пояснения см. ru:784) |
| `html/LMX_semantics.en.md:808` и `html/LMX_semantics.ru.md:808` | `return: (a [**] 0, a [**] 1, a [**] 2, a [**] 3, a [**] 5)` — «`MatrixPowerValues\run()` returns five matrices of shape 2 × 2» |
| `html/LMX_semantics.en.md:1871` и `html/LMX_semantics.ru.md:1871` | `return: (destination[0] source[0] reference[0])` — «`ArrayCopyProbe\run()` returns the group **`(8 99 99)`**.» |
| `docs/spec/LMX_semantics.en.md:4543` / `ru:4230` | «An array result remains one value, but its receiving operation may access the elements. For example, `(a b c) := producer()` lets `:=` assign the corresponding elements of the returned Array…» |

Пример `return: (x y z)` в явном виде с тремя полями `x y z`: в книге нет; ближайшие — `(a [*] b, …)`, `(a [**] 0, …)` и `(destination[0] source[0] reference[0])`.

## 2. Присваивание группе `(a b c) := …`

| файл:строка | текст (дословно) |
| --- | --- |
| `docs/spec/LMX_semantics.ru.md:1387` | «`(a b c) := (c d a)` передаёт инфиксному присваиванию **одну левую и одну правую группу**. Группировщик их не раскрывает и не собирает заново.» |
| `docs/spec/LMX_semantics.en.md:1430` | «`(a b c) := (c d a)` supplies **one left group and one right group** to the infix assignment operation. The grouper does not open and reconstruct either side.» |
| `docs/spec/LMX_semantics.ru.md:1388–1392` (пример) | «все востребованные правые значения получаются и сохраняются до первой записи… Соответствие позиционное, независимо от и[мён полей]» / en `:1431–1432`: «All demanded right values are obtained and retained before the first store… Matching is positional, regardless of field names.» |
| `docs/spec/LMX_semantics.ru.md:1396` (пример) | `(c b a) := (a b c)` с `int: a := 1, b := 2, c := 3`. Итог: «c=1, b=2, a=3». |
| `docs/spec/LMX_semantics.en.md:1439` (пример) | `(c b a) := (a b c)` — «The specified final values are c=1, b=2, a=3.» |
| `docs/spec/LMX_semantics.ru.md:1384` (заголовок) | «#### Групповое позиционное присваивание» / en `:1427` «#### Group positional assignment» |
| `docs/spec/LMX_semantics.ru.md:185` (таблица) | «Голое имя объявленной структуры; группа или имя другой структуры в RHS | Групповое присваивание: значения в существующие места по позиции.» |
| `docs/spec/LMX_semantics.en.md:185` | «Declared Structure name; group or another Structure name RHS | The group assignment: values into the existing places, by position.» |
| `docs/spec/LMX_semantics.en.md:1020` | «`Struct1 := Struct2` does not assign the name: it assigns the fields of `Struct2` to the fields of `Struct1` by position» |
| `docs/spec/LMX_semantics.en.md:848` | «On the left of `:=`, an unnamed Structure is a sequence of places for elementwise group assignment.» |
| `docs/spec/LMX_semantics.en.md:879` | `int: a b c := 1` (объявление, не присваивание группе; только `c` получает 1). |
| `docs/spec/LMX_grammar.ru.md:1339` / `docs/spec/LMX_grammar.en.md:1337` | `(a b c) := (b c a)` в примере грамматики. |
| `docs/spec/LMX_grammar.ru.md:118` / `docs/spec/LMX_grammar.en.md:118` | «Группы и Frame … а `(a b) := (b a)` — присваивание группе мест» / «`(a b) := (b a)` assigns to a group of places.» |
| `docs/spec/LMX_grammar.en.md:1044` (пояснение) | «A binary operator receives one left and one right operand, each possibly an entire group: `(a b c) op (d e f)`.» |
| `docs/spec/LMX_semantics.en.md:1310` | `(a b c) op (d e f)` after inner operations — «One group per side; the consumer determines element use» |

## Оговорки

- Явного примера `return: (x y z)` с тремя именами полей в книгах нет; есть `return:` с группой выражений (html:784, 808, 1871).
- В html-копии книги (`html/LMX_semantics.*.md`) те же примеры `return: (…)`; русская строка-пояснение `html/LMX_semantics.ru.md:784` не сверялась дословно.
- Строки `docs/spec/LMX_semantics.ru.md:1388–1392` и `en:1431–1432` сверены по выводу, полный текст абзацев не переписан.
