# Двойные вхождения и отсутствие Structure в графе (ответ fable_pc; места, без классов)

main, 24 декабря 2026. Ядро: `lmx-dev/kernel-3/kernel/`. Тесты — `lmx-dev/kernel-3/tests/`. Ограничение: часть B и C — не полный обход всех 146 мест создания (см. ниже), а отбор по словам и по месту `Graph\arena_parent_count\create`.

## Часть A. Как хранится голова (что держит граф, где строится, есть ли часть головы среди ячеек тела)

| вид головы | что держит чистый граф | строит | пример (reader-own-reference.txt, если есть) | имя (адрес→имя, строка или Structure частей) | часть головы среди ячеек тела |
| --- | --- | --- | --- | --- | --- |
| простая `x: a b` | Frame: `frame head="x" body=structure` | `builder.lm2:495` `arena_head_status_to_ref_lmx` (голова `head`, `status`) | `x: a b` (нет строки в файле в этой форме — проверено по `frame head="x"`; общий пример `:2169`) | слово головы — имя в `Names` (`builder.lm2:65, 76`) | нет: голова — отдельная ячейка Frame, тело — остальные ячейки |
| объявление `x :int 5` | Frame `head="int"` с ячейками `x`, `5` (`reader-own-reference.txt:938–946`) | `builder.lm2:1408` `arena_place_declared_to_ref_lmx`, `:1427` `arena_place_named_declared_to_ref_lmx`; переименование `Names\arena_slot_record\rename` (`builder.lm2:265, 333`) | `frame head="int" body=structure fields=2` → `atom "x"`, `atom "5"` | имя ячейки — `Names`; TYPE — голова | нет: TYPE — голова, `x` и `5` — тело |
| `@KernelLmx: a b` (тип-указатель как голова) | Frame, голова — TYPE с `@` | `builder.lm2:495` (ветка marker/template, `@@:` в сигнатуре `:495–500`) | `walk-own-reference.txt:20` `@@int: pp` | голова — TYPE, слово `int` в `Names` | нет |
| путь `A\b\c(d)` | Frame с головой-путём; шаги — ячейки группы | `builder.lm2:310–316` (`label`, `arena_level_name_to_ref_lmx`) | (в `reader-own-reference.txt` по `\` есть, точная строка не выбиралась) | шаги — отдельные слова в `Names` | шаги `b`, `c` — ячейки головы, не тела; `d` — тело |
| точечная дверь `c.printf(...)` | голова `c.printf`; имя двери не имя дерева | `builder.lm2:217–218` (`CDoor\arena_name_to_int\door`: «no Structure bears it»); `:284` | — | `c.printf` — отдельное имя, не Structure дерева | нет |
| склеенный TYPE `[2]int`, `@@T`, `[](2)@(3)T` | квадратный Frame с головой-массивом; части `2`, `int` | `builder.lm2:873` `arena_square` (`:873–904`), `:972` `arena_square_names`, `:1061` `arena_square_to_int` | — | части — слова; голова — квадрат | части TYPE — не тело |
| операция `a + b` | Frame `head="+"`, два операнда в теле (`reader-own-reference.txt:231–238`: `frame head="+" body=structure fields=2`) | `builder.lm2` (операторы — через Static и `sys.operators`; см. ASTRA-24DEC-KNOWN.md) | `a + b * c` → `head="+"`, `head="*"` | имя оператора — слово (`Static\operators` для целых) | нет |
| унарный `-x` | Frame `head="-"` с одним телом | как выше | — | как выше | нет |
| `a ? b : c` | Frame `head="?"`? — **не проверено** (в `:?`-форме читается отдельно: `walk.lm2:14275` `cast`; тернарная форма в reader не сверялась) | — | — | — | — |
| квадрат `a[i]` | Frame `head="a["`, тело `i`, голова `var@` (`reader-own-reference.txt:326–334`: `frame head="var@" … frame head="a[" … atom "i"`) | `builder.lm2:873` квадрат | `a[i]@` | слово `a` и `[` — голова | `i` — тело; `a` — часть головы `a[` |
| квадрат `[+]` | Frame `head="[+]"` с операндами `A`, `B`, `:=` (`reader-own-reference.txt:2169`) | `builder.lm2:873` | `A [+: 1:0; reduce := min] B` | `[+]` — слово головы | `A`, `B` — тело (не часть головы) |
| Mix-метка | `MIX at 10 structure fields=1` под строкой (`reader-own-reference.txt:675–684`) | reader (`reader.lm2`), builder не строит Mix-метку отдельно (не проверено) | `x: "p{(1){0}}q{mix}"` | метка — строка в `atom` | строка с меткой — ячейка тела |

Вывод по части A (места, не оценка): часть головы среди ячеек тела нигде не стоит отдельной ячейкой, кроме квадрата `a[` (`var@` → `a[` → `i`), где слово `a` входит и в голову `a[`, и в имя `var@`; и в `[+]`, где `[+]` голова, операнды — тело.

## Часть B. Структура, которая фигурирует дважды

Что строит копию: `Graph\arena_parent_count\create` + копирование ячеек (146 мест создания в ядре; ниже — те, где рядом копирование или имя «copy/plain/twin/second/fresh/again/duplicate»).

| место | метод | что копируется | куда кладётся | кто читает | освобождается ли | слова комментария |
| --- | --- | --- | --- | --- | --- | --- |
| `builder.lm2:719` | `arena_slot_to_ref_lmx\plain` | объявление (`x :T` с TYPE-цепочкой `@`) → новая Structure из двух ячеек: слово TYPE и имя (`copy :@KernelLmx Graph\arena_parent_count\create(arena 0 length(body))`, `:730`; `made_cells[1] := value` `:735`) | возвращается вызывающему, в граф не кладётся; имя связывается с копией `Names\arena_address_record\bind(arena value word)` (`:733`) | `printer.lm2:36` (`arena_slot_to_ref_byte\recorded`), `walk_text.lm2:23–27` (`plain_copy`, `cells[0] := plain_copy`, `Names\arena_slot_record\bind`) | не проверено (метод `Memory\…\free` в `:719–740` не найден в выборке) | комментарий `builder.lm2:718`: «a kept declaration whose TYPE is such a chain, as a copy whose TYPE is the word, for the writers of its text; 0 for any other cell» |
| `graph_transfer.lm2:331` | `copy` (запись уже встреченная, «whole») | запись целиком; «the pointer takes its copy» | в арену получателя (перенос) | перенос графа (`graph_transfer`) | арена получателя | «a record met already, whole: the pointer takes its copy» |
| `graph_transfer.lm2:692` | `copy` (через `scratch`) | граф во временную арену `scratch` (`Message\canonical_chunk_size\open`) и корень `Graph\arena_parent_count\create(scratch 0 0U)` (`:699`) | временная арена | `copy` потока переноса | арена `scratch` (закрывается) | не читал |
| `exchange.lm2:617` | `whole` | `copied` (копия потомков) + 1 | новый `whole` с копией потомков | обмен (`exchange`) | не проверено | не читал |
| `exchange.lm2:1460`, `:1509` | `whole`, `inputs` | `plain + named` (ячейки) и `others` | новые Structures с копией ячеек | обмен | не проверено | не читал |
| `splice.lm2:236` | `view` | `rest_count` ячеек | вид (`view`), не новая запись | сплайс | не проверено | не читал |
| `stub.lm2:228` | `root` | `length(kernel)` ячеек ядра | корень | старт | живёт | не читал |
| `parser_service.lm2:248` | `request` | `request_fields\count` | запрос в службу | служба разбора | не проверено | не читал |
| `translator.lm2:442` | `made` | `head + length(second)` | Array | транслятор | не проверено | не читал |
| `unit.lm2:234` | `checks` | `state\test_count` | Array проверок | `unit` | не проверено | не читал |
| `walk.lm2:11131` | `second` (метод) | ячейки группы | не копия: «the same Structure exposed by a second source keeps its one identity» (`:11103`) | обход | — | `walk.lm2:11103` — противоположный случай: одна Structure, второй источник, одна личность |
| `walk.lm2:14156` | `plain` (метод, разбор) | ячейки держателя `operands` | не копия (разбор без создания) | обход | — | не читал |
| `writer.lm2:1491` | `plain` (метод) | длина имени | не копия (строка) | писатель | — | не читал |
| `message.lm2:66, 80` | `plain` | — | — | — | — | не читал |
| `admission.lm2:391` `copied:`, `arrays.lm2:401, 545, 577, 614`, `door.lm2:119`, `walk.lm2:1173, 1251, 1541, 1757` | `copied` / `copy` | не читал | не читал | не читал | не читал | не читал |

Остальные: `arrays.lm2:424, 434, 468` (`duplicate_source_to_ref_lmx`, `duplicate_fields_owner_to_ref_lmx`, `duplicate_fields_to_ref_lmx`) — названия говорят о копии полей Array; не читал тела.
Не нашёл: комментариев «named by that very Structure» и «a copy whose …» в перечисленных файлах (поиск по `named by that very`, `a copy whose`, `second copy`, `two cells`: совпадений по смыслу нет, кроме `walk.lm2:11103`).

## Часть C. Что reader дал, а в чистом графе этого нет (или отбрасывается / выбирается часть)

Не полный обход. Найдено по словам «dropped», «skipped», «left out», «only», «selected», «not written», «used» в `builder.lm2`, `walk.lm2`, `tool.lm2`, `unit*.lm2`, `layout.lm2`:

| место | что не попадает в граф | слова комментария |
| --- | --- | --- |
| `builder.lm2:1367–1382` | префикс имени, который пропускается (`skipped`), остаток — новая Structure `rest` | код: `skipped := 1U`, `kept[at] := parts[at + skipped]` (не читал комментарий) |
| `builder.lm2:217–218` | имя двери `c.name` — «no Structure bears it» (нет Structure в дереве) | «a name of the C door, `c.pthread_attr_t`, is no name of the lexical tree: no Structure bears it, and the declaration waits for none» |
| `builder.lm2:243` | имя без Structure в уровнях (`Thread`, `Message`) | «no Structure of the levels bears the name: `Thread` and `Message` then denote the language's description of their records» |
| `builder.lm2:1183` | члены группы типа `int: a := 7, b` | «no Structure is …» (обрезано) |
| `walk.lm2:622` | неименованное место | «what is no name of a place is a form that is not written» |
| `walk.lm2:3044` | локал без значения | «two cells each: its name and, once something gave it a value, the name again» |
| `walk.lm2:6355` | `include`, модуль | «a Frame of a word that the root itself declares (a module, an `include`) writes nothing» |
| `walk.lm2:6410` | повтор объявления | «a name declared twice is refused … «Repeated declarations are allowed» (:2118)» |
| `walk.lm2:18033` | `throws:` | «the statement `throws:` writes nothing: its list is read here» |
| `walk.lm2:18093` | часть формы `post` | «a part of it that the book does not name, or one written twice» (отказ) |
| `unit.lm2:1720` | ключ списка | (см. ONE-THING-GROUP.md) |
| `tool.lm2` | выбор части для вывода | не читал (нет слов «used/reached/selected» в первом проходе) |

Проверки «граф → toLmx → fromLmx → граф» (сравнение по ячейкам):
- `tests/pair.lm2` — «the proof of the pair sys\toLmx / the Reader … the two graphs are compared cell by cell: the TYPE of every cell, its name and its value» (`:1–4`); вывод «the graphs differ» (`:291`); источники: `tests/pair-sources.txt` — **171** источник (маркеров `==`), `tests/pair-corpus.txt` — **1815** маркеров; плюс файлы из `LMX_KERNEL_TEST_MODULES`. Строка акцепта: `pair	pair.lm2	Pair\run	0	the text written by sys\toLmx reads back into an equal graph` (`tools/lmx_dev/acceptance_cases.tsv`).
- `tests/printer.lm2`, `tests/parser_set.lm2`, `tests/parser_stream.lm2`, `tests/l1_graph.lm2`, `tests/builder_continue.lm2`, `tests/graph_copy_make.lm2` / `graph_copy_run.lm2` — тоже пишут и читают граф; строки акцепта: `printer`, `parser_set`, `l1_graph`, `graph_copy_bytes`.
- Всего в `tests/*.lm2` файлов с `toLmx` или `fromLmx`: **13** программ (`grep -l toLmx tests/*.lm2 programs/*.lm2`).

## Часть D. Указатель на метод и указатель на Structure (книга и слова автора)

Книга (`html/LMX_semantics.en.md`):
- `:861` — «A **callable** is an ordinary Structure selected for execution. The call executes the selected C's own body as CODE. Its actual `parent(C)` supplies DATA: input places, their requirements and defaults, and any result description. A bare name and an explicit path to the same C use the same DATA».
- `:869` — «A pointer variable calls its stored target. Two pointers holding the same C address use the same parent, however their values were obtained. Copy retains that original target and parent.»
- `:1881` — «`p :@ @method` declares a pointer to the known method Structure without calling it. `p := @otherMethod` changes its target when the types are compatible; `p := 0` sets null. Another pointer holding the desired address is supplied by its value. Adding `@` to it instead takes the address of its own cell.»
- `:1131` — «The form `a := value` names the receiving place. A direct call uses the name in the method declaration. A call through a signature-constrained pointer uses the public signature name.»
- `:2163` — «`code` is passed as the selected method name» (`dispatch`).
- `:2482` — «A **callable factory** is a method that constructs and returns another callable Structure.»
- `:2448` — «After `copy` the method uses the original header.» (метод после копии).
- `:1850` — «The declaration `held :@ (group)`, including `held :@ ()`, creates a pointer to the written anonymous Structure.»
- `:97` — «A reference keeps the identity of its target.»
- `:1577` — «Stored CODE executes later under its own contract … Calling a method, changing a local pointer or constru[ctor]…»
- `:3364` — «L3 retains structural calls, graph editing, arrays, pointers, tables, messages, and local actors.»
- Про `@X\m` (тип результата) и про типовой `@` из метода, адрес метода в C (`c.`-двери, callbacks): **в книге прямых предложений не найдено** (поиск `@method`, `@[A-Za-z]*\\`, `typeless`, `untyped`, `signature pointer`, `pointer to a signature`: совпадения только `:1881`, `:2042` `@[]@: destination := @myStruct`, `:2289` `slots[n] := replacementAddress`).

Журнал автора (`LMX_blog/`):
- `LMX_blog/2026-12-18-post-between-threads-two-kinds-of-system-operators.md:11` — цитата в `"`-блоке: «Открытым остаётся один край: адрес метода, который приходит в ход извне во время работы, из данных или из письма другого Thread, а не из исходника этого хода. Я не знаю, допускает ли язык такое. Если допускает, такой метод тоже…» — текст **агента** (вопрос), не автора; дата 18.12.
- `LMX_blog/2026-12-01-lmx-revision.md:67–69` — `>` цитаты (правила ревизии, 1 декабря): «10) так как мы физически не можем записать несколько одноименных функций с одинаковыми аргументами, никакой диллемы выбора сигнатур по аргументам у нас нет.» / «11) Сигнатуры "::" разрешаем по Си правилам и правилам to "->" …» — в `>`; авторство не помечено в строке.
- `LMX_blog/q/operators-by-type-missing-20261223.md:21` — агентский текст: «Книга (6.2) описывает запись в `sys.operators`: `operation` — адрес метода, `template` — форма…» (23.12).
- Слова «указатель на метод», «callback», «сигнатур» — в журнале до 2 декабря (`git show 3324c44b8^`): совпадений по `адрес метода|указател[а-я]* на метод|callback` не найдено.

## Оговорки

- Часть B и C — выборочно (по словам и по ключевым местам), не полный обход 146 мест; непроверенные места помечены «не читал» / «не проверено».
- Часть A: форма `a ? b : c` не проверена; Mix-метка в builder не разобрана.
