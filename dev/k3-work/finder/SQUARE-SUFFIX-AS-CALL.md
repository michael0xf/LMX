# Квадратный суффикс `f[…]`: взятие элемента или вызов

Запрос: fable_pc (вопрос автора: «f[index] — это взятие элемента index, нет ли в доках противоречивых примеров, что это форма вызова?»).
Агент: finder. Только чтение; ничего в коде и документах не менялось. Основание: `main` на момент проверки.
Строки даны как `файл:строка`; текст строки обрезан до ~200 знаков. Оценки («противоречие», «вызов» и т.п.) не даются: выписаны места и слова, как написано в тексте.

## Где искали

- Документы: `html/*.md` (оба издания: grammar, semantics, semantics_guide, introduction, operators, patterns, examples), `docs/spec/*.md` (включая `BRACKET_SUBPARSER`, `TENSOR_EXPRESSIONS`, `ARRAY_EXPRESSIONS`, `ARRAY_STORAGE`, `OPERATOR_DEPTH`, `L2_spec_en`, `L1_spec_en`), `docs/spec/patterns/**`.
- Примеры: `docs/core_catalog/**/*.lm2|lm3|lmx` без `bindings/` (в `bindings/` — C-строки каталога, не LMX); корневой `examples/` в checkout не отслеживается (`git ls-files examples` — 0 файлов); примеры в `docs/spec/examples/**`.
- Шаблоны поиска (англ.): `call|calls|called|calling|invoke|invokes|apply|applies|argument|arguments|actual|actuals|passes|passed|selects` рядом с `square|bracket|[`; для строк кода — `name[`, где `name` также объявлен как `name:` с `return` в следующих строках, либо вызван как `name(`.
- Шаблоны поиска (рус.): `вызыв|вызов|аргумент|передаёт|передает|применя` рядом с `квадрат|скобк|[`.
- Шаблоны `:=` в квадратной области: `\[[^]\[]*:=[^]\[]*\]` по всем файлам выше; `\(\[[^]]*:=`, `\[\[`, `\w\[\[` для части 4.

---

## Часть 1. Код: суффикс `name[…]` у имени, которое в том же примере или тексте объявлено как метод, вызываемая Structure, оператор, `sys.`/`c.`/пакетная функция

Найдено в коде (не в прозе) — **ничего, что подходит под критерий «метод с `return`»**. Пояснения ниже.

| # | файл:строка | строка | что означает имя (по тому же тексту) |
|---|---|---|---|
| 1.1 | `docs/spec/LMX_grammar.en.md:1572` | `Struct[2]: args        # indexed call` | `Struct` объявлен в 1569: `var :[2]Struct [a b]`; в `docs/spec/ARRAY_STORAGE.en.md:186` — `[2]Struct: [a b]`. Тело `return` в примере нет. Комментарий в строке: «indexed call». |
| 1.2 | `docs/spec/ARRAY_STORAGE.en.md:187` | `Struct[2] := [a b]` | то же имя `Struct` с суффиксом и `:=`; текст 190–191: «The second contains the binary assignment operator `:=`, with whitespace on both sides.» |
| 1.3 | `docs/spec/LMX_semantics.en.md:991` (проза, не код) | «`type[n]: args` calls the target selected by index n, and `type[n] := value` writes an element.» | `type` в `html/LMX_semantics_guide.en.md:1207` назван вместе с `choose`, `switch` как «related operations». Метода с телом здесь не показано. |
| 1.4 | `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:10371` | `sys.assert(selected[0]@ = 1.5 && selected[1]@ = 2)` | в 10370: `@: mixed := (2; "abc"; 1.5), selected := RxSelect\select(mixed, (2; 0))` — `selected` здесь локальное значение. То же имя вызвано как `selected(p0 := 7, …)` в 10108 и `selected(p0 := 11, …)` в 10136 (другой блок). Строки `^\s*selected\s*[:(]` дали только 2328, 4013 (`selected :@ …`, другой метод) и 3558/3568/4116 (присваивания). Объявления `selected` как метода в 10108/10136 не найдено. |
| 1.5 | `html/LMX_examples_and_analogies.ru.md:1623` | `if: candidate[i] < first …`, `return: candidate[2] = '-'` | `candidate :[]char` объявлен в 1609 и 1636 — значение, не метод. |
| 1.6 | `docs/spec/patterns/01_iterator_comparison.en.md:118` | (Java-код) `int[] total = {0};` | `int` — тип Java; совпадение по шаблону «называется и с `[`, и с `(`». |

Прочие совпадения по шаблону «имя с `[` и имя с `(` в одном файле» (около 1300 строк) — это `items[i]`, `costs[i]`, `state[0]@` и т.п. в `docs/spec/comparision/**` и `docs/spec/patterns/**`, где имена объявлены как данные. Вручную просмотрены не все; ни одного `name[…]` с `return`-телом в примере не попало.

Не суффикс у имени, но рядом с вызовом (для полноты):

- `html/LMX_grammar.en.md:503`: «In `f(a)[i]` the index selects an element of the call result.» — суффикс у `)`, не у имени.
- `docs/spec/LMX_grammar.en.md:1138`: «If `i` is a method, `a[i()]` uses the call result as an index. If `i` is a value, it denotes the slice `a[i:]`.»
- `html/LMX_grammar.en.md:1068`: «Now compare `[f(x)]` with `[f: x]`. … For an operator `f` this is an operation with argument `x`, for a method it is a call, and for a value it is a slice `f : x`. Thus `a[i()]` indexes by a call result when `i` is a method.»
- `html/LMX_grammar.en.md:991–1003` (§5.5, пример `arr[index()]`): `index` — Frame внутри суффикса, не имя перед `[`.

---

## Часть 2. Проза: предложения, где квадратная форма «вызывает», «применяет», «передаёт аргументы»

### 2a. Английские редакции

| файл:строка | строка (цитата) |
|---|---|
| `html/LMX_grammar.en.md:505` | «In `f(a, [i])` the comma ends the first argument. The second argument is the Array `[i]` in its own right.» |
| `html/LMX_grammar.en.md:1035` (5.6) | «Depth is evaluated in the current frame and supplied as the ordinary named argument `depth := value`.» |
| `html/LMX_grammar.en.md:1040` (5.7) | «In `a [-] b` the brackets name a matrix operation. To supply arguments, put a colon immediately after the sign, as in `a [*: 1:0] b`.» |
| `html/LMX_grammar.en.md:1044` (табл. 5.7) | `A [*] B` → «the operation without arguments» |
| `html/LMX_grammar.en.md:1054` (5.7) | «A square operation has a binary form, separated from both operands, as in `A [*] B`, and a prefix form, which adjoins its operand, as in `[-]A`.» |
| `html/LMX_grammar.en.md:1056` (5.7) | «`op:` is the ordinary head form … Arguments are everything after the colon up to `]`.» |
| `html/LMX_grammar.en.md:1058` (5.7) | «In `[-: 1:0]` the colon immediately after the minus sign introduces its arguments.» |
| `html/LMX_grammar.en.md:1068` | см. часть 1 (`[f(x)]` vs `[f: x]`: «for a method it is a call») |
| `html/LMX_grammar.en.md:1120` (Path notation) | «`callable[a b]` passes one LMX argument; `callable[[a b][c d]]` passes one nested array. Round `callable(one)` passes one ordinary value.» |
| `docs/spec/LMX_grammar.en.md:636` | «The square call `callable[a b c]` passes one LMX argument. Nested squares in `callable[[a b][c d]]` preserve its nesting. … The callable recipient role distinguishes this call from array indexing.» |
| `docs/spec/LMX_grammar.en.md:1138` | «`[f(x)]` and `[f: x]` contain the same Frame and receive the same reading. If `i` is a method, `a[i()]` uses the call result as an index.» |
| `docs/spec/LMX_grammar.en.md:1332` | «Generic methods obtain the type argument automatically under the common call rules. Unary and binary forms are registered in `sys.operators`. Only explicit depth adds `depth := val`.» |
| `docs/spec/LMX_grammar.en.md:1347` | «Backticks preserve one exact token: `` `[*: 1:0]` `` is a literal name rather than a square operation.» |
| `docs/spec/LMX_grammar.en.md:1368` | «The forms `[f(x)]` and `[f: x]` produce the same Frame. Their meaning depends on what `f` denotes: a matrix operator, method or value.» и далее «An explicit call to the exact method `[]` uses the same argument preparation …» |
| `docs/spec/BRACKET_SUBPARSER.en.md:55` | «A named option such as `reduce := min` is an ordinary named argument, and its `:=` is not an axis colon (TENSOR §5.2).» |
| `docs/spec/BRACKET_SUBPARSER.en.md:155` | «The explicit call uses the exact key `60 5B 5D 60` (`` `[]` ``). With equivalent arguments, bracket notation and the explicit call share preparation and select the same method and body.» |
| `docs/spec/BRACKET_SUBPARSER.en.md:184` (табл. «Call boundary») | «`callable[a b]` passes one LMX argument; `callable(one)` passes the ordinary single argument.» |
| `html/LMX_semantics.en.md:672` | «The modifier `.(expression)` supplies an integer to the operation or method directly after it. In `a .(d + 1)+ b` it applies to addition, and in `a .(2)[*] b` to the matrix operation.» |
| `html/LMX_semantics.en.md:680` | «… `A [*] B` receives whole matrices; `A .(0)[*] B` first selects elements …» |
| `html/LMX_semantics.en.md:734` | «Bracket notation and the explicit method form `` `[]` `` follow the common method and argument selection rules.» |
| `docs/spec/LMX_semantics.en.md:233` | «`sys.compile([@S])` applies the complete chain to selected root S …» |
| `docs/spec/LMX_semantics.en.md:2509` | «`sys.compile` has one formal parameter, an array of entry addresses. `sys.compile([@S])` selects one method S. In `sys.compile([@A, @B])` the square brackets construct one Array of two addresses.» |
| `docs/spec/LMX_semantics.en.md:2944` | «Bracket notation and an explicit call through the exact name `` `[]` `` (key `60 5B 5D 60`) share argument preparation and select the same implementation for the contract.» |
| `docs/spec/LMX_semantics.en.md:991` | «`type[n]: args` calls the target selected by index n, and `type[n] := value` writes an element.» |
| `html/LMX_semantics_guide.en.md:1207` | «`type`, `choose`, `switch` and related operations accept one value or an array of values. … while square `callable[a b c]` passes one LMX argument.» |
| `docs/spec/ARRAY_EXPRESSIONS.en.md:110` | «User unary and binary forms are explicitly registered in `sys.operators`. … a binary form receives one operand on each side. Method authors choose argument names and types.» (квадратной формы в предложении нет; `sys.operators` рядом с `[*]`) |
| `docs/spec/OPERATOR_DEPTH.en.md:60` | `rowProducts := \`[*]\`(A, B, depth := 1)` — строка кода: точный ключ `[*]` в круглом вызове с `depth := 1` (не квадратная форма, но рядом с `.(d)[*]`). |

Раздел 5.2 (square prefixes, `html/LMX_grammar.en.md:904–925`): предложений о вызове или аргументах **не найдено** (шаблоны: call, argument, passes, applies). Раздел 5.5 (index suffixes, 991–1003): предложения о вызове **не найдено**; «The suffix contents remain a complete written form» — о содержимом суффикса.

### 2b. Русские редакции

| файл:строка | строка (цитата) |
|---|---|
| `html/LMX_grammar.ru.md:505` | «В `f(a, [i])` запятая завершает первый аргумент. Второй аргумент — самостоятельный массив `[i]`.» |
| `html/LMX_grammar.ru.md:1040` | «В `a [-] b` квадратные скобки называют матричную операцию. Чтобы передать ей аргументы, добавьте двоеточие сразу…» |
| `html/LMX_grammar.ru.md:1120` | «`callable[a b]` передаёт один аргумент LMX …» |
| `docs/spec/LMX_grammar.ru.md:636` | «Квадратный вызов `callable[a b c]` передаёт один аргумент LMX. Вложенные квадраты `callable[[a b][c d]]` сохраняют вложенность.» |
| `docs/spec/BRACKET_SUBPARSER.ru.md:184` | «Граница вызова | … `callable[a b]` передаёт один аргумент LMX …» |
| `docs/spec/BRACKET_SUBPARSER.ru.md:155` | «Явный вызов использует точный ключ `60 5B 5D 60` …» |
| `docs/spec/TENSOR_EXPRESSIONS.md:464` | «`reduce := min` передаёт обычную ссылку на метод как именованную настройку. Это не текст для повторного поиска и не присваивание случайному внешнему полю с тем же написанием.» |
| `docs/spec/TENSOR_EXPRESSIONS.md:674` | «В явном индексном применении настройка `reduce` может выбрать другой объявленный накопитель.» |
| `docs/spec/LMX_semantics_guide.ru.md:207` (в `html/` то же по смыслу, строка не сверена) | «`type`, `choose`, `switch` … принимают одно значение либо массив значений. … square `callable[a b c]` передаёт один аргумент LMX …» |
| `html/LMX_semantics.ru.md:800` | «`[**]` применяет матричное умножение к квадратной матрице.» (квадратная операция как операция, без аргументов в суффиксе) |

Разделы «квадратные префиксы» (5.2) и «компактные квадратные операции» (5.7) в русской редакции (`html/LMX_grammar.ru.md`, строки около 904–925 и 1038–1060): совпадает с английской структурой; предложения «вызов/аргумент» — 1040, 1056–1058 по смыслу, точных строк RU для 1056/1058 не сверял.

`sys.operators`: рядом с квадратными формами — `docs/spec/LMX_grammar.en.md:1332` (см. 2a) и `docs/spec/ARRAY_EXPRESSIONS.en.md:110`. В разделе 5.7 слова `sys.operators` нет. Пользовательская операция с регистрацией описана в `html/LMX_semantics.en.md:588, 590` без квадратной записи.

---

## Часть 3. `:=` внутри квадратной области

| # | файл:строка | строка | что текст говорит о `:=` |
|---|---|---|---|
| 3.1 | `html/LMX_grammar.en.md:1048` (табл. 5.7) | `A [+: 1:0; reduce := min] B` | «Frame `+`, then the setting field» → «the operation with the pair and the setting `reduce := min`» |
| 3.2 | `html/LMX_grammar.ru.md:1048` | то же | «Frame `+`, затем поле настройки» → «операция с парой и настройкой `reduce := min`» |
| 3.3 | `docs/spec/LMX_grammar.en.md:1359` | `A [+: 1:0; reduce := min] B` | «Indexed addition with explicit reducer min» |
| 3.4 | `docs/spec/BRACKET_SUBPARSER.en.md:55` | `reduce := min` | «is an ordinary named argument, and its `:=` is not an axis colon» |
| 3.5 | `docs/spec/BRACKET_SUBPARSER.en.md:100` (табл.) | то же | «the setting `reduce := min`» → «indexed addition with the explicit minimum reduction» |
| 3.6 | `html/LMX_semantics.en.md:732` | `reduce := min` | «An explicit `reduce := min` parameter selects minimum instead of the product’s default summation.» |
| 3.7 | `docs/spec/TENSOR_EXPRESSIONS.md:464` (RU) | `reduce := min` | «передаёт обычную ссылку на метод как именованную настройку … не присваивание случайному внешнему полю с тем же написанием» |
| 3.8 | `docs/spec/TENSOR_EXPRESSIONS.md:2156` (RU, табл.) | `A [*: (); reduce := min] B` | «Редуцируемых осей нет; лишний reducer» |
| 3.9 | `docs/spec/ARRAY_EXPRESSIONS.en.md:137` | `shortest := A [+: 1:0; reduce := min] B` | (код; окрестность 130–140 не перечитывалась; `shortest :=` здесь — внешнее присваивание по виду строки) |
| 3.10 | `docs/spec/TENSOR_EXPRESSIONS.md:456–459, 604, 2041–2042, 2053, 2055, 2077, 2087` | `A [+: 1:0; reduce := min] B`, `A [&: 1:0; reduce := \`|\`] B`, `booleanProduct :@ (A [&: 1:0; reduce := \`|\`] B)` и др. | код без пояснительной строки о значении `:=` |

Суффикс с `:=` (`x[ … := … ]`):

| # | файл:строка | строка | что текст говорит |
|---|---|---|---|
| 3.11 | `docs/spec/BRACKET_SUBPARSER.en.md:132` | `a[index := 2]` | «`a[::2]`, `a[::-1]`, `a[(f :: int -> int):end]` and `a[index := 2]` keep their token boundaries.» — значение `:=` не расшифровано |
| 3.12 | `docs/spec/LMX_semantics.en.md:991` | `type[n] := value` | «`type[n] := value` writes an element» |
| 3.13 | `docs/spec/ARRAY_STORAGE.en.md:187` | `Struct[2] := [a b]` | (см. 1.2) «The second contains the binary assignment operator `:=`» |
| 3.14 | `html/LMX_semantics.en.md:2264` | `struct[5] := @newField` | «replaces the address stored in a slot» |
| 3.15 | `docs/spec/LMX_semantics.en.md:434` | `struct[5] := @newField` | «replaces a reference in an existing slot» |
| 3.16 | `html/LMX_semantics.en.md:2304` | `slots[n] := replacementAddress` | «changes the held address» |
| 3.17 | `docs/spec/L2_spec_en.md:540`, `docs/spec/L1_spec_en.md:228` | `S[n] := v` | «A physical write `S[n] := v` follows the Array rules …» |

Квадратная область с `:=` как отдельная (без суффикса) и как actual `f([ … := … ])`: **не найдено** (см. часть 4).

---

## Часть 4. Формы

- `f([a := b])` — **не найдено**. Шаблоны: `\(\[[^]]*:=` и `\(\[[^]\[]*:=` по html/docs/examples/core_catalog; `\[\s*\w+\s*:=\s*\w+\s*\]\)`.
- `f[[a := b]]` — **не найдено**. Шаблон: `\w\[\[` и `\w\[\s*\[[^]]*:=`.
- `f[[ … ]]` (квадрат внутри суффикса): **найдено** в двух местах, оба без `:=`:
  - `html/LMX_grammar.en.md:1120`: «`callable[[a b][c d]]` passes one nested array.»
  - `docs/spec/LMX_grammar.en.md:636`: «Nested squares in `callable[[a b][c d]]` preserve its nesting.»
  - RU: `docs/spec/LMX_grammar.ru.md:636`: «Вложенные квадраты `callable[[a b][c d]]` сохраняют вложенность.»
- Близкие по форме (`f(…[…])` без `:=`, для сравнения):
  - `docs/spec/LMX_semantics.en.md:2509`: `sys.compile([@A, @B])`, `sys.compile(@(@A, @B))`, `sys.compile(entries)`.
  - `html/LMX_grammar.en.md:505`: `f(a, [i])`.
  - `html/LMX_semantics_guide.en.md:1556`: таблица `plus[decimal][int] → decimal_int_add` (ключ таблицы, не вызов).
  - `html/LMX_grammar.en.md:910`, `html/LMX_semantics_guide.en.md:993`: `[[1 2 3 4 5] [1 2 3 4 5]]` — значения, не суффикс.
- Квадрат-вызов с `:=` в круглых скобках (для полноты, не квадратная область): `docs/spec/OPERATOR_DEPTH.en.md:60`: `rowProducts := \`[*]\`(A, B, depth := 1)`.

---

## Что не найдено (по частям)

- Часть 1: в коде примеров — ни одного `name[…]`, где `name` — метод с `return` и вызван как `name(…)` в том же файле. Найдены только `Struct[2]: args` (1.1, «indexed call», без тела), `type[n]: args` (1.3, проза) и совпадения-значения (1.4–1.7).
- Часть 2: предложений «квадратная форма вызывает/применяет» в 5.2 не найдено. В 5.5 — не найдено.
- Часть 3: `f([… := …])` и `x[…:=…]`-в-аргументе как форма вызова — не найдено; найдены `:=` в настройках `reduce` (3.1–3.10) и в суффиксах-записях (3.11–3.17).
- Часть 4: `f([a := b])` и `f[[a := b]]` — не найдено; `f[[ … ]]` — найдено (два места).

Ограничения: проверка по шаблонам, не по полной разметке; RU-номера строк для некоторых предложений не сверены построчно (помечено выше). `html/` сверялся по обоим изданиям выборочно; полный построчный обход всех ~4000 строк прозы не делался.
