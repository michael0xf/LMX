# Примеры автора как исполняемые программы

examples, 23 декабря 2026. Порция 1: 23 строки (24 блока; 93 и 94 — одна программа), блоки `LMX_semantics.en.md`, для которых
книга называет значение или отказ. Порция 2: 20 блоков семантики от 64 до 90. Порция 3: остальные 17 блоков семантики (92–122). Порция 4: грамматика, блоки 1–63. Разобраны все 124 блока.

Номер блока — порядковый номер блока ```` ```lmx ```` по обеим книгам (сначала грамматика, потом семантика), как читает
`tests/doc_examples.lm2`. Строка — первая строка текста блока. «Целая» — в блоке есть и объявления, и вызов; «фрагмент» — одни
объявления или операторы.

Прогон 23 декабря 2026 на инструменте build/examples/gen61/2 (инструмент и его файлы удалены examples; строки не перепрогонялись на другом инструменте): 114 из 114 программ прогнаны. Программы со значением прогнаны батчами по 15 (драйвер печатает код каждой программы); программы, которые батч не дал значением, прогнаны поодиночке тем же runner. Перепрогон на `build/examples/gen70/2` (ядро `88cadc805`) — когда examples сообщат, что инструмент готов.

## Как прогнано

Строки получены прогоном gen61/2 (инструмент удалён, см. строку выше): 94 программы из прогона ab11 (`dev/k3-work/mac-haiku/examples-batch/outcomes.tsv`) и 20 программ, прогнанных поодиночке (`build/examples/rerun/logs/chunk1..4.txt`). Оба источника сведены в `dev/k3-work/examples/outcomes-gen61-2.tsv` (`merge_outcomes.py`), из него считает `count_table.py`. Программы — в `programs/`; строки примера взяты из книги как есть. Где это не так (части `p_*`), сказано в строке таблицы и в первом комментарии программы. Прежний прогон на инструменте агента `mac` (BASE `9cea97ad8`) в эту таблицу не входит.

## Счёт порции 1

<!-- counts:1 -->
| исход | строк | блоки |
|---|---|---|
| дают названное книгой значение | 10 | 65, 91, 96, 100, 110, 111, 117, 118, 119, 123 |
| часть примера даёт значение, другая форма отказана | 6 | 67, 76, 79, 80, 99, 124 |
| отказ переводчика, значения нет | 7 | 85, 87, 93+94, 109, 113, 120, 121 |
| переводчик прошёл, C не собирается | 0 |  |
| другое значение | 0 |  |
<!-- /counts:1 -->

## Таблица

Отказы даны словами инструмента: `15` — «a form is not written yet: …», `11` — отказ правилом или именем (инструмент не говорит,
что из двух).

| блок, строка | раздел | вид | что говорит книга | программа → исход | итог |
|---|---|---|---|---|---|
| 65, :366 | 5.4.2 An anonymous block | фрагмент | «`Holder\anon()` returns 4: the nested block updates r in the same call» | `e065` → значение | дают названное книгой значение |
| 67, :391 | 5.5 Single declarations and type groups | фрагмент | «Its explicit element path is `Object\int\count`» (значение `remaining` книга не называет; 11 — мой вывод из `count := 1`, `limit := 12`) | `e067` → 15 `path_level int`; `p_e067_remaining` (без пути) → значение | часть примера даёт значение, другая форма отказана |
| 76, :649 | 6.2.2 `linear` | фрагмент | «The values are 14 and 20 respectively» | `e076` → 15 `call_method linear`; `p_e076_normal` (строка без `linear`) → значение | часть примера даёт значение, другая форма отказана |
| 79, :877 | 7.2.1 Stored fields and the DATA of a call | фрагмент | «`Model\read(5,8)` … return 8»; «`Model\read((0)x := 5, (1)x := 8)`» → 8; «`Model\(1)int\x` \| Read 8»; «`return: x` would be ambiguous», «`Model\read(x := 5)`, the receiving name is ambiguous» | `e079` → 15 `operand_field read`; `p_e079_position` (только по порядку) → 15 «an input of the group has no TYPE text for the header of its functions at the name x»; `e079_path` (`Model\(1)int\x`) → 11 «the occurrence selects no field of that name int» — так и должно быть по :272 «there is no intermediate `int` field»; `p_e079_path` (`Model\(1)x`) → значение; `r079_body` → 15 `name x` (не довод: отказ не про неоднозначность) | часть примера даёт значение, другая форма отказана |
| 80, :913 | 7.2.2 Call forms | целая | «These three independent calls leave Counter's steps equal to 12: they use 5, 2 and 5» | `e080` (`Counter`, `Step` внутри класса программы) → 15 `frame_nogroup Step`; `p_e080_nocall` (в корне, без строки `call`) → значение (вариант в корне файла с вызовом `call(@(Step\add))` не прогонялся) | часть примера даёт значение, другая форма отказана |
| 85, :1015 (и объявление из блока 82) | 7.4 Named positional signatures | фрагмент | «`sumPtr(a := 2, b := 3)` calls SumContext\sum and yields 5» | `e085` → 11 «the TYPE of the place names nothing SumSignature» (так же, когда объявления внутри класса) | отказ переводчика, значения нет |
| 87, :1061 | 7.5.1 Public labels map to positions | фрагмент | «`chosen(text := "x", count := 3)` … yielding 3»; «Direct `First\select(s := "x", n := 3)` uses the implementation labels» | `e087` → 11 «the TYPE of the place names nothing SelectSignature» (так же внутри класса) | отказ переводчика, значения нет |
| 91, :1285 | 8 `return` inside a branch | фрагмент | «Four successive calls to `stream\next()` … return `5`, `10`, `15`, `-1`»; «`stream\reads = 4`» | `e091` → значение | дают названное книгой значение |
| 93+94, :1354, :1388 | 9 Example T01 | целая (94 — вызов) | «it returns **4797**» | `e093` → 15 «a pointer place takes a target of its Model's own layout: this one is not told to be one view» | отказ переводчика, значения нет |
| 96, :1644 | 10 Evaluating the selected branch | фрагмент | «`LazyConditional\run()` returns **42**» | `e096` → значение | дают названное книгой значение |
| 99, :1857 | 11.2 Copying elements and passing a pointer | фрагмент | «returns the group **`(8 99 99)`**» | `e099` → 11 «the two sides of a group assignment have different numbers of places»; `p_e099_inside` → 15 «throws list (what is copied is no list and no method of the program) copy»; `p_e099_nothrows` → 15 `group_of_many 1` (групповой `return:`); `p_e099_elements` (без `throws:`, `return: @` и `return:`) → значение | часть примера даёт значение, другая форма отказана |
| 100, :1885 | 11.4 References, copying and local places | фрагмент | «If `right` addressed 8, the caller reads 4» | `e100` → значение | дают названное книгой значение |
| 109, :2164 | 13.1.1 Counting named occurrences | фрагмент | «`S\(0)field` gives 10; `S\(i)field` gives 20 at i = 1» | `e109`, `p_e109_alone` (одни строки примера) → 15 «a counted step of a value S» | отказ переводчика, значения нет |
| 110, :2318 | 14.2 Updates and group assignment | фрагмент | «The final values are c = 1, b = 2 and a = 3» | `e110` → значение | дают названное книгой значение |
| 111, :2330 | 14.2 | фрагмент | «The final values are `A\x` = 7 and `A\y` = 8; `B` is unchanged» | `e111` → значение | дают названное книгой значение |
| 113, :2384 | 14.3.1 Two references to one target after `copy` | фрагмент | «`SharingProbe\run()` returns **2121**» | `e113` → 15 `call_method copy` | отказ переводчика, значения нет |
| 117, :3434 | 17.2 Common headers and call-owned places | фрагмент | «In all three cases `change` writes 10 to its own place and returns 10. Method `outer` returns **5**. The graph holds **1**» | `e117` → значение | дают названное книгой значение |
| 118, :3451 | 17.2 | фрагмент | «The result of `outer` is **10** and `Example\x` in the graph is still **1**» | `e118` → значение | дают названное книгой значение |
| 119, :3527 | 17.3.2 Filling an own place | фрагмент | «`work` receives 5 in its own input place, then changes that place to 9. The caller's local remains 5» | `e119` → значение | дают названное книгой значение |
| 120, :3550 | 17.3.3 Referring to the caller's actual place | фрагмент | «the assignment changes that place to 9» | `e120` → 15 `context_chain 1` | отказ переводчика, значения нет |
| 121, :3593 | 17.3.5 Computed types and execution modes | фрагмент | «The sum is 31» | `e121` → 15 `context_chain x` | отказ переводчика, значения нет |
| 123, :3674 | 17.3.9 Two bodies with a common header | фрагмент | «The explicit write to `\seen` stores 9 in the graph. Using `C(x := 12)` would store 12»; «the graph still holds 5 in `x`» | `e123` → значение | дают названное книгой значение |
| 124, :3703 | 17.3.10 `required` | фрагмент | по строкам таблицы книги: `F\f(7)` — «Returns 7: the actual is explicit», `F\f(0)` — «Returns 0: explicit supply is not a truthiness check», `F\f()` — «Refuses before CODE; default 5 does not replace the actual», `G\g(7)` — «Returns 7; reached `required` observes explicit supply», `G\g()` — «Refuses at `required`, although its own value is 5», новый `F\f()` после `F\f(7)` — «Refuses: this call supplied no actual» | `e124` → 15 `call_method required` в `G\g`; `p_e124_f` (без `G`) → значение; `r124_f`, `r124_again` → 11 «the call does not supply a required input a», как книга; `r124_g` → тот же 15 (не довод) | часть примера даёт значение, другая форма отказана |

## Что заметил в тексте книги

- Блоки 24 (:448) и 60 (:1185) пишут о `int`-уровне у одиночных объявлений («one `int` Structure», `Plain\\int\\value`) —
  то же расхождение с :272, что и в 79. Вывод мой.
- Блок 79: таблица называет путь `Model\(1)int\x`. `opus`: решает :272, «there is no intermediate `int` field», путь — остаток
  старого написания; замена `Model\(1)x` подготовлена и ждёт автора.

## Порция 2: блоки 64–90 семантики

Прогон gen61/2. «Переводится» значит: перевод, сборка и прогон прошли. Тело метода, который никто не
вызывает, переводчик, по всему судя, не разбирает (`\reads += 1` в невызванном методе проходит, в вызванном — отказ), так что
для объявлений без вызова это слабое свидетельство.

<!-- counts:2 -->
| исход | строк | блоки |
|---|---|---|
| названное книгой значение или отказ совпали | 4 | 64, 66, 68, 81 |
| книга значения не называет; переводится | 8 | 69, 70, 71, 73, 82, 83, 84, 88 |
| объявления переводятся, обращение к ним отказано | 1 | 72 |
| часть примера даёт значение, другая форма отказана | 1 | 75 |
| сам пример переводится, чтение по пути даёт неверный C | 0 |  |
| отказ переводчика | 6 | 74, 77, 78, 86, 89, 90 |
<!-- /counts:2 -->

| блок, строка | раздел | вид | что говорит книга | программа → исход | итог |
|---|---|---|---|---|---|
| 64, :164 | 2.5 Floating-point values | фрагмент | «The variable `x` receives the value `1.5`, while `pending` has only its declared type» | `e064` → значение (`x`, `margin`; `pending` не читается) | названное книгой значение или отказ совпали |
| 66, :384 | 5.5 | фрагмент | «`Object\count` has no intermediate type step» | `e066` → значение | названное книгой значение или отказ совпали |
| 68, :403 | 5.5 | фрагмент | «the value `1` belongs only to c» | `e068` → значение | названное книгой значение или отказ совпали |
| 69, :414 | 5.5 Computed declaration types | фрагмент | «T's value describes the type of arg and the result» (значения нет) | `e069` → значение (вариант без вызова не прогонялся) | книга значения не называет; переводится |
| 70, :425 | 5.5 | фрагмент | «`T:` is a `[3]T` declaration group» (значения нет) | `e070` → значение | книга значения не называет; переводится |
| 71, :439 | 5.5 | фрагмент | «A computed description preserves its source expressions and lexical bindings» (значения нет) | `e071` (`identity(0.0, 2.5)`: первый вход — `sample`) → значение | книга значения не называет; переводится |
| 72, :455 | 5.5.1 Structures and variables | фрагмент | «`Holder\model` is a pointer variable with the `Model` requirement» | `p_e072_alone` → значение; `e072` (читает `Holder\model\a`) → 15 «a path through a pointer field of the graph a» | объявления переводятся, обращение к ним отказано |
| 73, :483 | 5.5.2 Names and retained bodies | фрагмент | «Batch retains `put: 7`; this form calls put when Batch runs as CODE» (значения нет) | `e073` → значение | книга значения не называет; переводится |
| 74, :593 | 6.2 User operations and grouping | фрагмент | «`` `acceleration`8 `` yields 4, `` 8`acceleration` `` yields 16» — после регистрации, которой в блоке нет | `e074` (обычный вызов `acceleration(8, 3)`; 16 — мой вывод) → 11 «the name is not declared nil» | отказ переводчика |
| 75, :633 | 6.2.1 Expression and array boundaries | фрагмент | «The graph itself is valid»; при вычислении `1 + 2 + S1 S2 + 4` — «The error belongs to that numeric use» | `e075` → значение; `r075_use` → 15 `name S1` (не довод: отказ «не написано», не ошибка числа) | часть примера даёт значение, другая форма отказана |
| 77, :779 | Whole matrices, rows and elements | фрагмент | «`FlatDepth\run()` returns a group of three results»: `[19 22 43 50]`, `[17 53]`, `[5 12 21 32]` | `e077` → 15 «throws list (what is copied is no list and no method of the program) copy» | отказ переводчика |
| 78, :803 | Integer matrix powers | фрагмент | «`MatrixPowerValues\run()` returns five matrices of shape 2 × 2» | `e078` → 15 «throws list (what is copied is no list and no method of the program) copy» | отказ переводчика |
| 81, :938 | 7.2.3 Declarations under modifiers | фрагмент | «it cannot obtain a result from `Inner()`»; «Without const … `D\Call()` can obtain 7» | `r081` → 11 «return: value in a method whose group describes no result»; `p_e081_alone` → значение; `p_e081_noconst` → значение. Совпадает | названное книгой значение или отказ совпали |
| 82, :979 | 7.4 Named positional signatures | фрагмент | «SumSignature and SameSignature have the same signature type» (значения нет) | `e082` → значение | книга значения не называет; переводится |
| 83, :991 | 7.4 | фрагмент | «two int inputs and an int result» (значения нет) | `e083` → значение | книга значения не называет; переводится |
| 84, :1005 | 7.4 | фрагмент | «Both f and g have two int inputs and an int result» (значения нет) | `e084` → значение | книга значения не называет; переводится |
| 86, :1038 | 7.5 Matching a signature | фрагмент | «PrioritySignature compares the callable's ordered input and result types» (значения нет) | `e086` → 15 `name Priorities` | отказ переводчика |
| 88, :1097 | 7.5.2 | фрагмент | «These independent declarations describe two int inputs for f and fFlat, three for f3…» (значения нет) | `e088` → значение | книга значения не называет; переводится |
| 89, :1199 | 7.7.1 An iterator | фрагмент | «demo returns 12, with four next calls, three body executions and final position 3» | `e089` → 15 `declaration iterate` в `numbers\demo` | отказ переводчика |
| 90, :1244 | 7.7.1 (вместо позиционной записи в 89) | фрагмент | «The named equivalent supplies the same two arguments» | `e090` → 15 `declaration iteration` | отказ переводчика |

## Порция 3: блоки 92–122 семантики

Прогон gen61/2.

<!-- counts:3 -->
| исход | строк | блоки |
|---|---|---|
| названное книгой значение совпало | 1 | 92 |
| книга значения не называет; переводится | 2 | 95, 97 |
| объявления переводятся, обращение к ним отказано | 2 | 112, 115 |
| часть примера даёт значение, другая форма отказана | 1 | 106 |
| отказ переводчика | 9 | 98, 101, 102, 103, 104, 105, 107, 114, 116 |
| принято то, что книга отвергает | 1 | 122 |
| программы нет | 1 | 108 |
<!-- /counts:3 -->

| блок, строка | раздел | вид | что говорит книга | программа → исход | итог |
|---|---|---|---|---|---|
| 92, :1305 | 8.2 Block levels, return and end | фрагмент тела метода | «When `place = 0`, `result@` receives the length of the item»; «Both branches reach the same `return: 0`» | `e092` → значение; `p_e092_checked` → значение (имена фрагмента объявлены в программе; ветвь `place = 0`) | названное книгой значение совпало |
| 95, :1461 | 9.1.5 Analytical checking: `test` | фрагмент | «A stored `test:` form remains data» (значения нет) | `e095` → значение | книга значения не называет; переводится |
| 97, :1681 | 10.3.1 Sharing a failure description | фрагмент | «A consumer writes `throws: copy(@SharedFailures)`» (значения нет) | `e097` → значение | книга значения не называет; переводится |
| 98, :1726 | 10.3.3 Shared DATA and calls to handlers | фрагмент | «Each zero-valued call reaches its block's RetryGreeting handler» | `e098` → 15 «throws payload (a place of a catch for the values of a failure) badValue» | отказ переводчика |
| 101, :1927 | 12.1.2 Axis requirements | четыре отдельных примера | «These separate examples have the same ordered payload» | `e101`, `p_e101_alone` (одно объявление `:[][3]int`) → 15 `array_element 0` | отказ переводчика |
| 102, :2035 | 12.1.5 Indexing and addresses | фрагмент | «This replaces the address stored in destination slot 0» | `e102` → 15 `square 0` | отказ переводчика |
| 103, :2064 | 12.1.6 Inspecting a type | фрагмент | «Both queried descriptions are the same `[]int` type» | `e103` → 15 `call_method type` | отказ переводчика |
| 104, :2082 | 12.2 The shared description of a type | фрагмент | «`savedType`, `typeInfo`, and `currentTypeInfo` refer to the same immutable type description» | `e104` → 15 `call_method type` | отказ переводчика |
| 105, :2105 | 13.1 Following a path | фрагмент (объявления — блок 58) | «A computed slot receives the current path Structure as its selection context» (255 — мой вывод из блока 58) | `e105` → 15 `name pixel` | отказ переводчика |
| 106, :2126 | `case` branches | фрагмент | «`choose` considers only `case` branches in order» (значения нет) | `p_e106_alone` → значение; `e106` (`math\double\sqrt(4.0)` — мой вызов) → значение; `r106_short` → 11 «a step of a path takes a physical field» | часть примера даёт значение, другая форма отказана |
| 107, :2143 | `case` branches | фрагмент | «`choose` returns a pointer for the next transition» (значения нет) | `e107` → 15 `call_method type` | отказ переводчика |
| 108, :2153 | `case` branches | один вызов без объявлений | «`dispatch` selects a variant using the supplied data, invokes it and returns the call result» (значения нет) | программы нет: `methods`, `code`, `args` в книге не объявлены | программы нет |
| 112, :2366 | 14.3.1 Shallow copying | фрагмент | «Copied receives new slots that initially hold Original's addresses» (5 и 8 — мой вывод) | `p_e112_alone` → значение; `e112` (читает `Copied\x`) → 15 `path_level x` | объявления переводятся, обращение к ним отказано |
| 114, :2407 | 14.3.2 A merge's model and result order | фрагмент (с `Original` из 112) | «This replaces the model's y within one composition» (9 и 5 — мой вывод) | `e114` → 15 `path_level x` | отказ переводчика |
| 115, :2782 | 15.3.2 `import` | фрагмент | «Use exposes `limit`, `Settings`, and `Tool`» (15 = 10+2+3 — мой вывод) | `p_e115_alone` → значение; `e115` (метод в `Use` читает `limit`) → 15 `name limit` | объявления переводятся, обращение к ним отказано |
| 116, :2804 | 15.3.2 | фрагмент | «The three imported root names are `PrioritiesTemplate`, `PrioritySignature`, and `Priorities`» (значения нет) | `e116` → 15 `name Priorities` | отказ переводчика |
| 122, :3637 | 17.3.7 Declaration scope | фрагмент | «ordinary int admission rejects consumption when initializing seen»; «`missing :int 9` permits the use» | `r122` → **значение** (должен быть отказ); `p_e122_given` → значение | принято то, что книга отвергает |

## Порция 4: грамматика, блоки 1–63

Прогон gen61/2. Программы — `g*.lm2`. Блоков с значением или исходом книги 26; у блока 58 своей программы нет (его объявления входят в программу блока 105):

<!-- counts:4 -->
| исход | блоков | блоки |
|---|---|---|
| значение книги (или правил C, на которые она ссылается) совпало | 17 | 7, 8, 9, 11, 12, 13, 14, 15, 16, 24, 30, 31, 32, 60, 61, 62, 63 |
| книга значения не называет; переводится | 1 | 34 |
| часть примера даёт значение, другая форма отказана | 3 | 42, 44, 47 |
| отказ переводчика | 4 | 1, 23, 43, 49 |
| программы нет | 1 | 58 |
<!-- /counts:4 -->

| блок, строка | что говорит книга | программа → исход | итог |
|---|---|---|---|
| 1, :20 | «After either branch, `return: 0` returns from the enclosing method» | `g001` (имена фрагмента объявлены в программе) → 15 `path_level place` | отказ переводчика |
| 7, :200 | «Numeric literals use the ANSI C/C99 model» | `g007`, по объявлению на каждое из 17 написаний → значения C | значение книги (или правил C, на которые она ссылается) совпало |
| 8, :222 | литералы «follow C99» | `g008` (пять строк), `p_g008_char` → значения C (`L"wide text"` не проверялся) | значение книги (или правил C, на которые она ссылается) совпало |
| 9, :236 | «A backslash immediately followed by a physical line ending splices that ending out of the value» | `g009` → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 11, :258 | «the value is `hello`» | `g011` → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 12, :264 | «The values are `a""""b` and `a''''''b`» | `g012` → значения | значение книги (или правил C, на которые она ссылается) совпало |
| 13, :273 | «To begin the text with quotes of the same kind, choose a different delimiter» | `g013` → значения | значение книги (или правил C, на которые она ссылается) совпало |
| 14, :280 | пример «with N = 3 spanning several lines» | `g014` → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 15, :291 | «The value is `line one`, a line break and `line two`» | `g015` → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 16, :302 | «The value contains the lines `===` and `====`» | `g016` → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 23, :436 | «Both forms give `Point` one `int` Structure with two fields» | `g023` (`Point\int\x`) → 15 `path_level int` | отказ переводчика |
| 24, :443 | то же | `g024` (`Point\x`, `Point\y`) → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 30, :565 | «`D` has three sibling fields headed by `Point`, `end` and `int`» | `g030` → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 31, :582 | «`return: x * x` … returns the product» | `g031` → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 32, :601 | «`Root` and `Next` are separate root fields» | `g032` → значения 1 и 2 | значение книги (или правил C, на которые она ссылается) совпало |
| 34, :637 | «`Published` begins at the same level as `Draft`, outside the disabled fragment» | `g034` → значение | книга значения не называет; переводится |
| 42, :791 | «first yields `210`, and multiplication then gives **420**» (после регистрации, которой в блоке нет) | `g042` → 11 «return: takes one value; several are written as a group 10»; `p_g042_call` (`addPercent(200 5)`) → значение | часть примера даёт значение, другая форма отказана |
| 43, :815 | «yields **85**» | `g043` → 15 `name Area` | отказ переводчика |
| 44, :839 | «The first declaration creates the direct field `value` of type `int`; the second creates `p` of type `@int`» | `g044` → 11 «a head that is no word»; `p_g044_value` → значение | часть примера даёт значение, другая форма отказана |
| 47, :878 | «In the named Array, `arr` is followed by `:=` and a square group» | `g047` → 15 «a copy into an element of an Array of Structures held by value»; `p_g047_values` → значение | часть примера даёт значение, другая форма отказана |
| 49, :909 | «each row has three elements along the second axis» | `g049` → 15 `array_element` | отказ переводчика |
| 58, :1100 | «`choose` … returns a pointer to the first match» | объявления этого блока входят в программу блока 105 (см. там); своей программы нет | программы нет |
| 60, :1178 | «In `Plain\int\value` the value is known» | `g060` (`Plain\value`, см. замечание) → значение | значение книги (или правил C, на которые она ссылается) совпало |
| 61, :1195 | «`c.*` provides access to C» | `g061` → значение; без него перевод и прогон идут, а получается 9 (TinyCC: «implicit declaration of function 'sqrt'»). `py.math.sqrt` не проверялся | значение книги (или правил C, на которые она ссылается) совпало |
| 62, :1210 | «a four-quote run contributes three quotes without closing the literal» | `g062` → значения | значение книги (или правил C, на которые она ссылается) совпало |
| 63, :1222 | «All text between the fences forms one field of `doc`» | `g063` → значение | значение книги (или правил C, на которые она ссылается) совпало |

Литералы блоков 7–16, 62, 63 стоят не сами по себе, а значениями объявлений `s :@char …` программы; их байты взяты из
книги. Блочный текст даётся значению так: `s :@char`, затем строки ограды с нулевой колонки (проверено и отрицательным
контролем).

**Блоки, где книга говорит только о форме дерева или о написании (значения нет, программ нет), 37:** 2, 3, 4, 5, 6, 10, 17,
18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 33, 35, 36, 37, 38, 39, 40, 41, 45, 46, 48, 50, 51, 52, 53, 54, 55, 56, 57, 59. Их
чтение проверяет `tests/doc_examples.lm2`; здесь он не запускался.

## Записано мной в `kernel-3/` (ещё не в ядре на main)

`\` (ведущая обратная косая черта, :2179): `walk.lm2` от `154b0aa34`, поколения на M1 равны (продукты 2 и 3), случай
`kernel-3/tests/lexical_path.lm2`. С этим ядром: 91 и 123 дают значения книги; 89 и 90 отказаны уже следующей формой
(89: `declaration iterate`, 90: `declaration iteration` — объявление фактическим аргументом); блок 1 — `path_level place` (его `\place` называет локал метода,
которого в области над методом нет). Отказаны по имени: вызов после `\`, метод или Structure после `\`, `\\x`.

`::` (несколько объявлений в корне файла): повторное имя стоит (:2118), отказывает только его выбор без номера; поколения
на M1 равны, случай `kernel-3/tests/signature_aliases.lm2`. С этим ядром переводятся 82, 84 и 88; 86 по-прежнему отказан
(`name Priorities`), 85 и 87 — «the TYPE of the place names nothing …» (сигнатура корня файла как TYPE не записана).

`type(name)` (блок 71, срез 1 страницы `call_result`): поколения равны; `e071` (`identity(0.0, 2.5)`) даёт 2.5. Отказаны по
имени: `type` имени, которого нет или чей TYPE — Structure (`an input of the group has no TYPE text …`), и `x :type(n)` у локала
метода (`array_of_structure x`).

## Отказы по словам (все порции): порядок для Sonnet

Число — сколько блоков книги первым отказом получают эти слова. Слово после `group_of_many` — по всему
судя, не имя отказанного, а соседняя лексема (`group_of_many 1`).

<!-- words -->
| слова отказа | блоков | какие | наименьший отклоняемый кусок |
|---|---|---|---|
| `call_method …` | 6 | 76, 113, 124, 103, 104, 107 | по второму слову: `type` — `t :lmx type(x)`; `copy` — `copied :@ (copy(@SharedValue))`; `catch` — `catch:`; `throws` — строка `throws: E` в вызываемом методе; `required` — строка `required: a` в вызываемом методе; `linear` — `linear(2 + 3 * 4)` |
| `name …` | 6 | 75, 86, 105, 115, 116, 43 | `A := B` для двух объявленных Structure; `d :@T @P` для Structure `P`; имя, пришедшее по `import:` |
| `path_level …` | 5 | 67, 112, 114, 1, 23 | чтение поля с путём сквозь группу `int:` или сквозь `copy`: `Object\int\count`, `C\x` при `C: copy(@O)` |
| `throws …` | 3 | 77, 78, 98 | строка `throws: E` в вызываемом методе (блоки 77, 78; блок 98 — `throws payload` в `catch:`) |
| `11 the TYPE of the place` | 2 | 85, 87 | `S :: (int: a b; return: int)`, затем `p :@S` |
| `array_element …` | 2 | 101, 49 | `values :[][3]int [1 2 3 4 5 6]` в методе |
| `context_chain …` | 2 | 120, 121 | вызов `Context\Worker\work()`, `Library\Reader\fromCaller()`; свой `context:` со своим значением переводится |
| `declaration …` | 2 | 89, 90 | объявление фактическим аргументом (блоки 89 и 90: `declaration iterate` и `declaration iteration`) |
| `11 a head that is no` | 1 | 44 | `arrayPtr :@[]int` |
| `11 a step of a path` | 1 | 106 | не проверено отдельной пробой (блок 106: поле под модификатором) |
| `11 return: takes one value; several` | 1 | 42 | `return: 200 Percent\addPercent 5 * 2` без регистрации |
| `11 return: value` | 1 | 81 | не проверено отдельной пробой (блок 81) |
| `11 the name is not declared` | 1 | 74 | не проверено отдельной пробой (блок 74: `acceleration(8, 3)`) |
| `11 the two sides of a` | 1 | 99 | не проверено отдельной пробой (в прежней таблице — для `group_of_many`) |
| `a copy into an` | 1 | 47 | `arr :[]Model [@Model @Model]` |
| `a counted step of` | 1 | 109 | не проверено отдельной пробой (в прежней таблице — блок 109: группа `S :@ (…)`) |
| `a path through a` | 1 | 72 | не проверено отдельной пробой; в блоке 72 — чтение `Holder\model\a` из другого метода |
| `a pointer place takes` | 1 | 93+94 | `v :@M @S`, где `S` — другая Structure, даже с тем же одним полем `x :int` |
| `frame_nogroup …` | 1 | 80 | `Step\add()`, когда `Step` вложен в класс программы (в корне файла проходит) |
| `operand_field …` | 1 | 79 | два `x :int` в DATA, метод читает `(1)x`, вызов `read(5, 8)` |
| `square …` | 1 | 102 | `m :[2][3]int`, затем `m[1][0]` |
<!-- /words -->

**Молчаливо неверное (перевод 0, прогон 0):** 122 — `int: missing seen := missing` в вызываемом методе исполняется, `seen`
печатается мусором (79403472; внутри `if:` книги — 1). То же `a :int`, затем `b :int a`.

**Неверный C в прежнем прогоне (BASE `9cea97ad8`):** 119 — вход `context: x :int`, метод объявлен `(void)`, вызов передаёт `x`; 72 — чтение
`Holder\model\a` из другого метода при `model :@Model @Model`: «'Holder' undeclared». В gen61/2 исходы другие: 119 — значение (`e119`), 72 — отказ 15 (`e072`).

## Где мои программы отличаются от блока

- Проверяющий класс `E…` дописан после примера; сам пример стоит в корне файла. В 76, 109, 110 и 123 блок стоит внутри класса
  (это операторы CODE или DATA самой программы); в 111 объявления `A` и `B` — в DATA класса, `A := B` — в `run`.
- 119 и 120: значение — это локал вызывающего, поэтому проверочные строки дописаны в конец его `run`; строки примера не менялись.
- 74, 81, 89/90: 90 — это строки блока 90 на месте `cycles\iterate:` блока 89. 81 «без const» — изменённый пример, как его называет книга.
- 85: добавлено объявление `SumSignature` из блока 82, на которое блок ссылается.
