# Примеры автора как исполняемые программы

examples, 23 декабря 2026. Порция 1: 23 строки (24 блока; 93 и 94 — одна программа). Только блоки `LMX_semantics.en.md`, для
которых книга называет значение или отказ. Остальные 100 блоков из 124 ещё не разобраны.

Номер блока — порядковый номер блока ```` ```lmx ```` по обеим книгам (сначала грамматика, потом семантика), как читает
`tests/doc_examples.lm2`. Строка — первая строка текста блока. «Целая» — в блоке есть и объявления, и вызов; «фрагмент» — одни
объявления или операторы.

## Как прогнано

Mac M1, инструмент агента `mac` `~/.local/opt/lmx-mac-tool` (BASE `9cea97ad8`, с его файлами ядра шага A), TinyCC агента `mac`,
по одной программе: `python3 -I dev/k3-work/examples/gen_examples.py`, затем
`sh dev/k3-work/examples/run_examples.sh <папка> <имя> …`. Это **не** сегодняшнее ядро `ad7049901`: на нём и на WSL не прогонялось.
Программы — в `programs/`; строки примера взяты из книги как есть. Где это не так (части `p_*`), сказано в строке таблицы и в
первом комментарии программы.

## Счёт

| исход | строк | блоки |
|---|---|---|
| дают названное книгой значение | 4 | 65, 100, 117, 118 |
| часть примера даёт значение, другая форма отказана | 5 | 67, 76, 80, 99, 124 |
| отказ переводчика, значения нет | 13 | 79, 85, 87, 91, 93+94, 96, 109, 110, 111, 113, 120, 121, 123 |
| переводчик прошёл, C не собирается | 1 | 119 |
| другое значение | 0 | |

## Таблица

Отказы даны словами инструмента: `15` — «a form is not written yet: …», `11` — отказ правилом или именем (инструмент не говорит,
что из двух).

| блок, строка | раздел | вид | что говорит книга | программа → исход |
|---|---|---|---|---|
| 65, :366 | 5.4.2 An anonymous block | фрагмент | «`Holder\anon()` returns 4: the nested block updates r in the same call» | `e065` → значение |
| 67, :391 | 5.5 Single declarations and type groups | фрагмент | «Its explicit element path is `Object\int\count`» (значение `remaining` книга не называет; 11 — мой вывод из `count := 1`, `limit := 12`) | `e067` → 15 `path_level int`; `p_e067_remaining` (без пути) → 11 |
| 76, :649 | 6.2.2 `linear` | фрагмент | «The values are 14 and 20 respectively» | `e076` → 15 `call_method linear`; `p_e076_normal` (строка без `linear`) → 14 |
| 79, :877 | 7.2.1 Stored fields and the DATA of a call | фрагмент | «`Model\read(5,8)` … return 8»; «`Model\read((0)x := 5, (1)x := 8)`» → 8; «`Model\(1)int\x` \| Read 8»; «`return: x` would be ambiguous», «`Model\read(x := 5)`, the receiving name is ambiguous» | `e079` → 15 `operand_field read`; `p_e079_position` (только по порядку) → 15 «an input of the group has no TYPE text for the header of its functions at the name x»; `e079_path` → 11 «the occurrence selects no field of that name int»; `r079_body` → 15 `name x` (не довод: отказ не про неоднозначность) |
| 80, :913 | 7.2.2 Call forms | целая | «These three independent calls leave Counter's steps equal to 12: they use 5, 2 and 5» | `e080` (`Counter`, `Step` внутри класса программы) → 15 `frame_nogroup Step`; в корне файла с `call(@(Step\add))` → 15 `call_method call`; `p_e080_nocall` (в корне, без строки `call`) → 7, то есть 5 и 2 верны |
| 85, :1015 (и объявление из блока 82) | 7.4 Named positional signatures | фрагмент | «`sumPtr(a := 2, b := 3)` calls SumContext\sum and yields 5» | `e085` → 11 «the TYPE of the place names nothing SumSignature» (так же, когда объявления внутри класса) |
| 87, :1061 | 7.5.1 Public labels map to positions | фрагмент | «`chosen(text := "x", count := 3)` … yielding 3»; «Direct `First\select(s := "x", n := 3)` uses the implementation labels» | `e087` → 11 «the TYPE of the place names nothing SelectSignature» (так же внутри класса) |
| 91, :1285 | 8 `return` inside a branch | фрагмент | «Four successive calls to `stream\next()` … return `5`, `10`, `15`, `-1`»; «`stream\reads = 4`» | `e091` → 15 `dereference -1` в `stream\next` |
| 93+94, :1354, :1388 | 9 Example T01 | целая (94 — вызов) | «it returns **4797**» | `e093` → 15 «a pointer place takes a target of its Model's own layout: this one is not told to be one view» |
| 96, :1644 | 10 Evaluating the selected branch | фрагмент | «`LazyConditional\run()` returns **42**» | `e096` → 15 `call_method throws` |
| 99, :1857 | 11.2 Copying elements and passing a pointer | фрагмент | «returns the group **`(8 99 99)`**» | `e099` → 15 `group_of_many` (в моей строке `(a b c) := …`, не довод о примере); `p_e099_inside` → 15 `call_method throws`; `p_e099_nothrows` → 15 `group_of_many 1` (групповой `return:`); `p_e099_elements` (без `throws:`, `return: @` и `return:`) → элементы 8, 99, 99 верны |
| 100, :1885 | 11.4 References, copying and local places | фрагмент | «If `right` addressed 8, the caller reads 4» | `e100` → значение |
| 109, :2164 | 13.1.1 Counting named occurrences | фрагмент | «`S\(0)field` gives 10; `S\(i)field` gives 20 at i = 1» | `e109`, `p_e109_alone` (одни строки примера) → 15 `group_of_many` |
| 110, :2318 | 14.2 Updates and group assignment | фрагмент | «The final values are c = 1, b = 2 and a = 3» | `e110` → 15 `group_of_many 3` |
| 111, :2330 | 14.2 | фрагмент | «The final values are `A\x` = 7 and `A\y` = 8; `B` is unchanged» | `e111` → 15 `name A` (`A := B`) |
| 113, :2384 | 14.3.1 Two references to one target after `copy` | фрагмент | «`SharingProbe\run()` returns **2121**» | `e113` → 15 `call_method copy` |
| 117, :3434 | 17.2 Common headers and call-owned places | фрагмент | «In all three cases `change` writes 10 to its own place and returns 10. Method `outer` returns **5**. The graph holds **1**» | `e117` → значение |
| 118, :3451 | 17.2 | фрагмент | «The result of `outer` is **10** and `Example\x` in the graph is still **1**» | `e118` → значение |
| 119, :3527 | 17.3.2 Filling an own place | фрагмент | «`work` receives 5 in its own input place, then changes that place to 9. The caller's local remains 5» | `e119` → **C не собирается**: `…Callee_work…(void)`, а вызов передаёт `x`; TinyCC: «too many arguments to function». То же без моих проверочных строк |
| 120, :3550 | 17.3.3 Referring to the caller's actual place | фрагмент | «the assignment changes that place to 9» | `e120` → 15 `context_chain` |
| 121, :3593 | 17.3.5 Computed types and execution modes | фрагмент | «The sum is 31» | `e121` → 15 `context_chain x` |
| 123, :3674 | 17.3.9 Two bodies with a common header | фрагмент | «The explicit write to `\seen` stores 9 in the graph. Using `C(x := 12)` would store 12»; «the graph still holds 5 in `x`» | `e123` → 15 `dereference x` в `C` |
| 124, :3703 | 17.3.10 `required` | фрагмент | по строкам таблицы книги: `F\f(7)` — «Returns 7: the actual is explicit», `F\f(0)` — «Returns 0: explicit supply is not a truthiness check», `F\f()` — «Refuses before CODE; default 5 does not replace the actual», `G\g(7)` — «Returns 7; reached `required` observes explicit supply», `G\g()` — «Refuses at `required`, although its own value is 5», новый `F\f()` после `F\f(7)` — «Refuses: this call supplied no actual» | `e124` → 15 `call_method required` в `G\g`; `p_e124_f` (без `G`) → 7, 7, 0; `r124_f`, `r124_again` → 11 «the call does not supply a required input a», как книга; `r124_g` → тот же 15 (не довод) |

## Что заметил в тексте книги (не проверено прогоном)

- Блок 79: таблица называет путь `Model\(1)int\x`, а в блоке два одиночных объявления `x :int`; раздел 5.5 говорит «a single
  declaration inserts no `int` level». По второму пути был бы `Model\(1)x`. Вывод мой, решать `opus` и автору.

## Где мои программы отличаются от блока

- Проверяющий класс `E…` дописан после примера; сам пример стоит в корне файла. В 76, 109, 110 и 123 блок стоит внутри класса
  (это операторы CODE или DATA самой программы); в 111 объявления `A` и `B` — в DATA класса, `A := B` — в `run`.
- 119 и 120: значение — это локал вызывающего, поэтому проверочные строки дописаны в конец его `run`; строки примера не менялись.
- 85: добавлено объявление `SumSignature` из блока 82, на которое блок ссылается.
