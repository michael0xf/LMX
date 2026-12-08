# Проверка переработанного черновика ядра

Дата: 6 декабря 2026 года. База Git: `74a9cd6c880d872e2c3d12a605a213e89b4c9995`.
Проверяется полное замыкание [bootstrap-check.json](bootstrap-check.json): **53 LM2**, из них
39 модулей ядра и 14 файлов проверок, включая общий dispatcher. Все исходники находятся
в `lmx-dev/kernel-draft/`; `src/` и seed этим прогоном не изменяются.

<a id="part-b-native-runs"></a>
## Прогоны после правок части Б

Полные native-прогоны на WSL Ubuntu, клон `/opt/apps/LMX`, после `git pull --ff-only`:
`python3 -B lmx-dev/bootstrap/check_kernel_draft.py --config build2/lmx_dev/acceptance-source-config.json --timeout 900`. Сборка — GCC 11 с AddressSanitizer и UndefinedBehaviorSanitizer. Раздел
[«Source/native результат на базе 74a9cd6c8»](#current-result) описывает исторический прогон на базе `74a9cd6c8`.
Последний подходящий прогон — `verification-20261207-121723-2a1a6c342dbe` (база `ce8d44455`, PASS 14/14); его строка
есть в таблице выше.

| Коммит | Что вошло | Результат | Время, с | Предупреждения C |
| --- | --- | --- | ---: | --- |
| `fa9353eca` | Б1 (затвор убран), Б3, четыре дескриптора, Б4 шаг 1 | PASS 14/14 | 1136 | 819 |
| `df225b536` | блокировки вне почты убраны, Б4 шаги 2–3, переделка (a) и (b) | FAIL 12/14: `memory` — UBSAN, чтение типа через адрес, который не является записью (`Collection\state_value_ref_byte_to_int\scan`); `ownership` — код 602, утверждение об отказе чужой обычной записи | 1110 | — |
| `2343638fa` | исправление сборщика: одна проверка членства до любого чтения; тест `fa3c4932b` | PASS 14/14 | 1119 | 815: 814 `-Wtype-limits` от цепочки выбора типа литерала (решение E [затравки](../../design/plan-first-item/GENERAL-FORM-BOOTSTRAP.md)), 1 `-Wint-to-pointer-cast` в намеренной отрицательной проверке `PhysicalCheck` |
| `30bc8d3e8` | Б2: ветви `os` платформы, цель и модель данных — явный вход перевода; правки затравки E, D2, A1, A2, B1–B2, C1–C3 | PASS 14/14 (цель `linux`, `lp64`) | 1210 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck`; `-Wtype-limits` — 0 |
| `1e6b6004e` | сверка Г: решения R1, R3, R6–R8 по местам, приложение — все строки решены ([решения](../../design/plan-first-item/RECONCILIATION-RULINGS.md)) | PASS 14/14 (цель `linux`, `lp64`) | 1274 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `aaf1ff92e` | S39: резерв первым изменением в публикации и усыновлении, сброс подготовленного списка после отказа publish | PASS 14/14 (цель `linux`, `lp64`) | 2358 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `e3a3a431d` | имена групп по таблице v2 ([GROUP-NAMES](../../design/plan-first-item/GROUP-NAMES.md)), 451 → 424 группы | PASS 14/14 (цель `linux`, `lp64`) | 1855 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `a03355441` | задание автора: типы LMX без `c.`, `c.*` только в методах-обёртках (`Memory`, `Platform`), операторы `sizeof` и `offsetof`, `f(a b c)`, закрытия `---` по таблице прежнего P0; запоминание исходов вызова в затравке (H12) | PASS 14/14 (цель `linux`, `lp64`) | 708 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `ce8d44455` | П2 и П7 проекта исправлений: один шаг Thread, у каждого Thread свой менеджер и реестр своих детей; проверка описания вне пути записи, монитор почты уступает процессор | PASS 14/14 (цель `linux`, `lp64`) | 823 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `bb0b52d17` | операторы `sys\alignof` и `sys\offsetof`, `sys\alignof` во всех местах (82 приёма и 7 записей ушли); косвенный вызов только по взятой ссылке (H16) | PASS 14/14 (цель `linux`, `lp64`) | 1208 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `b995ab85f` | П1 проекта исправлений (`efecf7341`): затравка без блокировки — описания типов и строки при старте, после старта таблицы только читаются; в C нет `lm_gate`, `pthread_mutex`, `CRITICAL_SECTION` | PASS 14/14 (цель `linux`, `lp64`) | 888 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `8c5001769` | П4 проекта исправлений: один результат анализа на узел выражения (тип, место, допуск, цель вызова, сопоставление фактических, статическое значение), одна таблица операторов, присваивание привязано к месту слева, `sizeof`/`sys\alignof`/`sys\offsetof` — узлы-операторы; C замыкания `038db18f…` тот же у `b307f944e` (запись или дерево) | PASS 14/14 (цель `linux`, `lp64`) | 557 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `0c5fad2de` | вложенные помощники по каталогу (59 групп, 224 вызова путём от вызывающего, правило 8 для трёх имён); строковый литерал в месте-указателе остаётся деревом (`cff36c1ca`) | PASS 14/14 (цель `linux`, `lp64`) | 563 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `28ce8a3f8` | основная часть П3: контекст активаций на арене Thread, прямой вход хода, вызов по типизированной ссылке через хеш (П5.4) | **FAIL 13/14**: `running` вышел с кодом 42 (`tests/running.lm2:226`); повтор случая: 2 из 20 запусков с кодом 42, на `0c5fad2de` — 0 из 20; плавающая ошибка, внесённая П3, исправляется в П3б | 554 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `972f4dd13` | исправление плавающего `running`: возраст отметки, до которой показание часов ещё не дошло, равен 0 (одно правило `Clock\stamp_now\read` для опроса детей, ожидания расписания и предела сирот); тест с фиксированными показаниями | PASS 14/14 (цель `linux`, `lp64`); `running` повторён 100 раз — 100 из 100 с кодом 0 | 569 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `263738e09` | П3б: одна черновая арена сборщика на арену, сбрасывается при каждой сборке; очередь, посещённые, чанки и типы — хеши по адресу; утечка арены почтового ящика при разборе исправлена | PASS 14/14 (цель `linux`, `lp64`); `thread` под LeakSanitizer (`detect_leaks=1`) — без утечек; `running` повторён 50 раз — 50 из 50 | 536 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `ef22b55bb` | индекс страниц чанков у арены для её пользователя: сборщик и проверки владения на ходу находят чанк по странице, а не обходом списка; обходы чужих арен считаются в `c.lmx_searches()`; на ходу — 0 поисков | PASS 14/14 (цель `linux`, `lp64`) | 577 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `6e5f81145` | П5, шаг 1: владелец DATA — статик C, заполняется один раз после построения графа; исправлено обращение по нулевому владельцу при слиянии свободной арены (тест `run_free`) | PASS 14/14 (цель `linux`, `lp64`); `measure_c.py`: проходов от корня 33 927 → 4 364, в телах, обёртках, кадрах и геттерах — 0 (все в построении графа и заполнении статиков); C 26,9 → 25,7 МБ | 491 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `1e092dfda` (голова `d14c1e640`) | П5, шаг 2: одна ячейка на владельца DATA в контексте активаций; кадр ставится только в пустую ячейку и восстанавливается тем, кто его поставил | PASS 14/14 (цель `linux`, `lp64`) | 501 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `a3a725900` | П5, шаги 3–5: тело берёт на входе по указателю C на лексического владельца; значения по умолчанию заполняют функции поля по лексической цепочке владельца; принимающий кадр 6.1.3 заполняется цепочкой своего владельца; `e->bindings`, `lm_bound`, `frame_*` и `get_*` убраны | PASS 14/14 (цель `linux`, `lp64`) | 473 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `151a0e04f` | проход операторов: 214 чтений `length` и 29 чтений `parent` — запросы `length(S)` и `parent(S)`, 23 записи заголовка — `sys\changeParent(S P)`; места найдены анализом самой затравки; 27 чтений остались там, где видимое объявление `parent` затеняет запрос; `parent` и `length` — обычные имена, `node` не переопределяется (семантика 13.2) | PASS 14/14 (цель `linux`, `lp64`) | 499 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `8b6ca84f7` | цикл исполнителя `Executor\item_entry\run` ждёт слот между ходами R0, а не крутится; отказ хода R0 даёт `invalid`; случаи `driven`, `refused`, `renewed` в `tests/executor.lm2` | PASS 14/14 (цель `linux`, `lp64`); `executor` повторён 50 раз — 50 из 50 | 495 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `2bc1817ed` | пункты журнала приёмки: `sizeof`, `c.sizeof`, `sys\alignof`, `sys\offsetof` распознаёт анализ по цели вызова, а не парсер по имени (`3449e7904`); проверки модели выхода в `executor_mail`, которую пишет только ядро, сняты по R1 (`2bc1817ed`); копия внешней подготовки — в очереди (`HANDOFF.md#external-copy`) | PASS 14/14 (цель `linux`, `lp64`) | 526 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `c1637eca7` (голова `60b0df1a1`) | А2: пять `@c.` в методах ядра (`process_deadline` arm и disarm, `running_work` launch, join и prepare) убраны за обёртки `Platform`; `@c.` остались только в шести строках `platform.lm2` | PASS 14/14 (цель `linux`, `lp64`); `measure_c.py`: 395 606 строк, 23 151 209 байт C; `lm_find`, `lm_bound`, `get_` — 0; 251 поиск TYPE по имени, все при старте | 532 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `dfd7cee8f` (голова `e608c4629`) | этап 0: ворота форм `lmx-dev/gate/`; `Platform` получил чтение каталога (`path\open_directory`, `directory\close`, `directory_to_ref_char\next_name`) и отчёт строки; затравка выдаёт runtime обратного вызова для объявленного TYPE | PASS 14/14 (цель `linux`, `lp64`); тесты ворот `tests.test_gate` на WSL на `1673b853f` — 6 из 6 | 536 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `ebe182531` (с `1673b853f`) | затравка: `(` и `[` относятся к элементу перед ними, только когда касаются его; через пробел — своя группа (грамматика: «`[]Model: arr [Model Model]` — The first body's two fields are the name `arr` and a square group»); C черновика и ворот побайтно тот же на обеих целях | PASS 14/14 (цель `linux`, `lp64`); полный набор затравки на WSL на `a0224843c` — 332 из 332 | 489 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `dddbf472c` (с `a922010ca`) | затравка: `const:` на объявлениях, входах, результатах и приведениях; `;` закрывает только текущую короткую форму (грамматика :1296) | полный набор затравки: FAIL — 341 тест, 1 провал и 8 ошибок с одной причиной: `a922010ca` дал `_side_refusal` аргумент `role`, а вызов для `?:` в `semantic.py:516` остался прежним; черновик не прогонялся | 66 | — |
| `047737061` | исправление вызова `_side_refusal` для `?:`; сигнатуры между `a922010ca~1` и головой сверены | полный набор затравки: 341 из 341 | 69 | — |
| `c4d452db4` | одно правило `;` для анализа и графа (`syntax.region_segments`); одна проекция для любой записи объявления (`tests/test_projection.py`) | полный набор затравки: 343 из 343 | 67 | — |
| `8c89d2fc8` (с `c4d452db4`) | этап 1: порядок первичных описаний (`physical.lm2`, коды 90–99), владелец арены (`memory.lm2`, коды 5 и 7); `[][]int` и `[](2)int`, резерв (`arrays.lm2`, `aa2e65934`) | PASS 14/14 (цель `linux`, `lp64`), `verification-20261208-000242-464bf431b747` | 508 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` (сначала записано 0 — ошибка подсчёта Opus) |
| `11e8beefc` (с `e699c1c43`) | затравка: хвост после `;` на строке и в скобках, пустая строка заканчивает деление | полный набор затравки: 343 из 343 | 62 | — |
| `a24215c32` | ворота, строка 7: объявление `KernelArena` на корневом уровне; COVERAGE и EVIDENCE этапа 1 | полный набор затравки, `test_gate` включительно: 343 из 343 | 61 | — |
| `74fef8435` | приёмка этапа 1 на голове: черновик без изменений с `8c89d2fc8`; затравка — хвост после `;` (`e699c1c43`); ворота, строка 7 обобщена (`6957e5ed4`) | PASS 14/14 (цель `linux`, `lp64`), `verification-20261208-002138-9cc265bfe3cb`; полный набор затравки на `6957e5ed4` — 343 из 343 | 482 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `3cfd88c48` | этап 2, шаг 1 — лексер: `kernel/text.lm2`, `kernel/scan.lm2` (24 определения прежнего P0); случай `lexer` сверяет каждый ответ во всех позициях 728 файлов `tests/parser/current` с прежними функциями (`tests/lexer-reference.txt`) | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-010010-f94a46c0bf36`; полный набор затравки на `c295539aa` — 343 из 343 | 511 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `4bcd2320b` | неиспользуемая таблица комментариев убрана из ядра (комментарии — поля `#`, PORT, шаг 2, решение 5) | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-014045-dfc3b0d951aa` | 534 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `12c9072fe` (с `0f82fc908`) | этап 2, шаг 2: строка имени держит запись — привязка записи, перенос делит канонические строки и копирует Structure частей, удержание читает тип | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-015629-ec0c20acb4a2` | 534 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `be73464bd` (с `1b09ee6e2`) | этап 2, шаг 2: контекст типов — одна namespace-Structure системных TYPE; первичные `name`, `decimal`, `hex`, `octal`, `quoted`; сборщик спрашивает описание, без списков | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-021333-6a6a8ee09072` | 565 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `98a2e3096` (с `1f35cd9ab`) | этап 2, шаг 2: поле `numeric` описания типа (четыре первичные метки) и одно точное преобразование литерала в значение TYPE; `@int: p 0` — дерево (PORT, решения 6–7) | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-022833-907e0ea5b610` | 562 | 3: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck`; два `-Wsign-compare` в `Types\arena_type_record_negate` (unsigned long long против int) — передано Sonnet на исправление |
| `8dfb4f4e8` (с `9fcb73503`) | затравка по решению 7 PORT: число, отданное указателю, — дерево; в замыкании черновика 65 объявлений из записи стали вычисляемыми полями, C ворот побайтно тот же | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-025956-1322a9b89320`; полный набор затравки — 344 из 344 | 617 | 3: намеренный `-Wint-to-pointer-cast` и два `-Wsign-compare` из `1f35cd9ab`, ещё не исправленные |
| `52eb0fe2b` (с `576afc3fb`) | решение 7 исправлено: числовой литерал, отданный указателю, — снова запись; имя и `@имя` — деревья | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-034309-392beed2ee98`; полный набор затравки — 345 из 345 | 593 | 3: намеренный `-Wint-to-pointer-cast` и два `-Wsign-compare` из `1f35cd9ab` |
| `3732fcb88` (с `b9d8463ec`) | этап 2, шаг 2 — выходной слой: `kernel/parser.lm2` (открытые тела во временной арене, закрытые — Structures с именами и строками объявлений; записи по решениям 6–7), `kernel/literal.lm2`; случай `parser_output` сверяет граф с деревом прежнего P0 по строкам STEP2-PLAN; оба `-Wsign-compare` исправлены | PASS 16/16 (цель `linux`, `lp64`), `verification-20261208-035939-1bedc784ee4e`; полный набор затравки — 347 из 347 | 996 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `18294f790` (с `34e0e58ef`, `18469de7a`) | затравка: строка, отданная указателю, — запись-указатель на массив `[n]char` в арене; Array-литерал из допустимых литералов — запись (правило «запись, если компилируется», автор, 8 декабря) | PASS 16/16 (цель `linux`, `lp64`), `verification-20261208-051408-41b12fd92c2b`; полный набор затравки — 360 из 360 | 896 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `ecd52b297` | этап 2, шаг 3: уровни, ограды, пустая строка, комментарии как поля `#`, чтение по частям; случай `parser_stream` — 88 исходников целиком, побайтно, по семь и с разрывом в каждом месте против деревьев прежнего P0 (где он расходится с грамматикой — по грамматике) | PASS 17/17 (цель `linux`, `lp64`), `verification-20261208-053948-f5b60651a61b`; полный набор затравки — 366 из 366 | 1047 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `0fcc88cb3` | этап 2: правило записи в ядре — модуль `Admission` (одна функция допуска литерала на семейство, для построителя и этапа 3), строка-указатель с описанием «строка из n символов», списки `[...]` — записи, NUL за протяжённостью для двери C | PASS 17/17 (цель `linux`, `lp64`), `verification-20261208-061913-46fcb95783ce`; полный набор затравки на `328372503` — 367 из 367 | 1207 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `e3c634874` | этап 2, шаг 4: чтение полей P0 — выражения, квадратная скобка как Structure `[`, разделители с правилом запятой автора, `.(E)` отдельным полем (решение автора 8 декабря); случай `parser_set` — все 392 записи шага 4 набора автора | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-091751-38b094840fc1`; полный набор затравки — 367 из 367 | 1746 (машина была на пределе памяти) | 2: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` и новое сравнение `size_t` со знаковым числом (`translated.c:565600`), к устранению |
| `3384e1d75` (с `3018d9930`) | затравка проверяет и переводит только дерево вызовов от входа: метод, ссылка на который берётся в достижимом коде, тоже достижим; ошибка в недостижимом коде отказа не даёт (семантика, #explicit-compilation) | Windows/MinGW 13.1, `llp64`, без санитайзеров (короткая проверка Haiku): PASS 18/18; MemoryCheck: тел методов 806 → 259, C 31,6 → 26,9 МБ | 1054 (перевод) + 98 (gcc) | 2: `-Wint-to-pointer-cast` и сравнение `size_t` со знаковым числом в печати графа теста (исправление — в 4b) |
| `ff60f99d0` | этап 2: квадратные скобки и головы читает общий парсер (решение автора 8 декабря): подпарсера нет, двоеточие без головы — атом, число не бывает головой; `parser_set` — 385 записей набора автора, 9 ждут переписывания | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-112047-cbca928a6def`; полный набор затравки — 367 из 367; в том же прогоне проверен переход затравки на дерево вызовов | 1610 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `e66c9abfa` (с `48832f2a7`, `22a636421`, `5bb7581d3`, `bd770fde1`) | приёмка по случаям (автор, 8 декабря: «приёмку черновика переводить по случаям, а не одной программой на все 18; -- всегда так делайте»): каждый случай переводится от своего входа, компилируется и исполняется отдельно; граф выводится таблицей данных; проверка потоков затравки — общий мемо; каталог SQLite — индексы внешних ключей; `#` отключает структуру | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-140039-cb0721d737db`; перевод случая 21–42 с, `ownership` 79 с, `executor` 76 с, `parser_stream` 225 с, `parser_set` 352 с | 1478 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `2decd75ea` (с `5852ad2ad`, `4a39c810f`) | этап 2, шаг 5: многострочные скобки и Mix своими потоками, метки Mix внутри строк — поле `{N` за атомом строки (автор, 11 ноября и 8 декабря), `#` отключает структуру, записи набора автора переписаны по правилам 8 декабря | `parser_set` PASS (526 записей), `verification-20261208-153401-492267ee37ef`, 479 с; остальные 17 случаев — PASS на `4a39c810f` (`verification-20261208-150300-efc1b65f83d8`), где `parser_set` падал на трёх записях из-за ошибки генератора эталона («1.» → «1»), исправленной в `2decd75ea` | — | 0 |
| `1deaafd95` | проверка потоков затравки переиспользует регион без вызовов по следу (`ParserStreamCheck`: 217 → 47 с, пик 805 → 269 МБ) | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-155806-bb7020954d8c`; набор тестов затравки — 369 из 369 | 832 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `d1eb577bb` | таблицы имён ядра — один индекс по корзинам для написаний, имён слотов и объявлений; строки остаются данными графа (разбор 80 000 строк разных имён — 0,78 с вместо больше 120 с на 40 000) | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-162351-1434b6cff14c` | 790 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `1f1ba30cb` (с `36fd7bc14`, P1 Haiku `28af134aa`) | первые шаги построителя: `sys\fromLmx`, разрешение квадратных скобок при построении графа — отменено автором в тот же день (смысл скобок — семантика компиляции и интерпретации, [журнал](../../LMX_blog/2026-12-08-square-meaning-at-compile.md)); прогон фиксирует состояние до отмены | PASS 20/20 (цель `linux`, `lp64`), `verification-20261208-171339-8b08e578168b` | 1015 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `b56e1ed67` (P1 Haiku `659b729d3`) | этап 3, P1: таблица преобразований на канонических дескрипторах, строки по адресам дескрипторов через общий индекс; опись прежнего ядра и аудит общности парсера | PASS 20/20 (цель `linux`, `lp64`), `verification-20261208-175329-15e1c8a8a0b4` | 1102 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |

Отчёты в клоне WSL: `build2/kernel-draft/verification-20261206-234420-e5408d704333/` (FAIL),
`build2/kernel-draft/verification-20261207-004708-864059e0cef9/` (PASS),
`build2/kernel-draft/verification-20261207-021624-cf0be94084c0/` (PASS, Б2) и
`build2/kernel-draft/verification-20261207-083133-177ddcae1dde/` (PASS, сверка Г),
`build2/kernel-draft/verification-20261207-092901-adf7c94d1e86/` (PASS, S39) и
`build2/kernel-draft/verification-20261207-101547-77a0e998fbb6/` (PASS, имена групп),
`build2/kernel-draft/verification-20261207-111958-eae9dedaccb3/` (PASS, задание автора о `c.*`),
`build2/kernel-draft/verification-20261207-121723-2a1a6c342dbe/` (PASS, П2 и П7),
`build2/kernel-draft/verification-20261207-123425-a5e6b785f548/` (PASS, `sys\alignof` и H16),
`build2/kernel-draft/verification-20261207-125511-d5a350480420/` (PASS, П1),
`build2/kernel-draft/verification-20261207-152739-d0e4b8cf0ff4/` (PASS, П4),
`build2/kernel-draft/verification-20261207-154915-4256b899644a/` (PASS, вложения),
`build2/kernel-draft/verification-20261207-173211-2ac42dc6bf0b/` (PASS, П3 с исправлением часов),
`build2/kernel-draft/verification-20261207-174738-58ca948c776d/` (PASS, П3б),
`build2/kernel-draft/verification-20261207-181927-6374d133bc6a/` (PASS, индекс страниц),
`build2/kernel-draft/verification-20261207-182922-6f82f9b697df/` (PASS, П5 шаг 1),
`build2/kernel-draft/verification-20261207-183921-3f66f7d658e0/` (PASS, П5 шаг 2),
`build2/kernel-draft/verification-20261207-184809-dd58eb5b1c87/` (PASS, П5 шаги 3–5),
`build2/kernel-draft/verification-20261207-190352-f78e1311bbda/` (PASS, проход операторов),
`build2/kernel-draft/verification-20261207-192413-06182e5bc0be/` (PASS, цикл исполнителя),
`build2/kernel-draft/verification-20261207-195344-559224e1c889/` (PASS, пункты журнала приёмки),
`build2/kernel-draft/verification-20261207-201606-56936227faff/` (PASS, А2),
`build2/kernel-draft/verification-20261207-210224-af2326a51e00/` (PASS, ворота форм),
`build2/kernel-draft/verification-20261207-211347-94f0945e8550/` (PASS, группы через пробел). Время 2358 и 1855 с
получено при параллельной нагрузке на машину. Во всех прогонах PASS входы
до и после совпали, `stale=false`.

ThreadSanitizer по П1 (WSL, gcc 11.4, тот же C прогона `verification-20261207-125511-d5a350480420`, сборка
`-O1 -g -fsanitize=thread`): случаи `running`, `thread`, `executor`, `executor_mail`, `mail` завершились с кодом 0,
предупреждений ThreadSanitizer нет; тест затравки `CallbackContexts.test_forks_share_canonical_records_and_keep_private_allocations`
под ThreadSanitizer проходит. Среда исполнения TSan из gcc 11 не размещает теневую память при случайном размещении
адресов ядра WSL2 («FATAL: ThreadSanitizer: unexpected memory mapping»), поэтому программы запускаются через
`setarch $(uname -m) -R`.

<a id="part-b2-windows-build"></a>
### Короткая проверка Б2 на цели Windows

Те же исходники, цель `win` с моделью данных `llp64`, переведённая на хосте Windows и собранная MinGW GCC 13.1.0
(`x86_64-posix-seh`) на `-O0` **без санитайзеров**. Полная проверка с ASAN/UBSAN остаётся на WSL. Исходники совпадают
побайтно с коммитом `60d85eda0` (части Б2: `f4db5fa52` затравка, `a7faad81e` служба и драйвер, `e353b61ad` документы).

```text
python -B lmx-dev/bootstrap/check_kernel_draft.py --target-os win --data-model llp64 --no-sanitizers --cc C:/Qt/Tools/mingw1310_64/bin/gcc.exe
```

| Показатель | Значение |
| --- | --- |
| Результат | **PASS 14/14**, `stale=false`, входы до и после совпали (SHA-256 снимка `013f29c6bd11d1745f3b5656006ca7754540e99fdf073af4bac1e4d3c61f1f1f`) |
| Перевод службой (цель `win`, `llp64`) | 823,2 с, `execution=completed`, `result=passed` |
| Сборка C | 54,0 с, `-std=c99 -O0 -Wall -Wextra`, без санитайзеров |
| Предупреждения C | **1**, `-Wint-to-pointer-cast` в намеренной отрицательной проверке `PhysicalCheck`; `-Wtype-limits`: **0** (на WSL до правки E было 814) |
| Тринадцать обычных случаев | exit 0 (0,10–0,22 с каждый) |
| `deadline_expiry` | ожидаемый exit **3** (`EXPECTED_EXIT` для `win`: `abort()` под MinGW), диагностика дедлайна в stderr; вместе с `Platform\carrier_callback` ветви `win:` это единственный случай, где её сторож действительно срабатывает |

Отчёт: `build2/kernel-draft/verification-20261207-014522-ad5c757f1eb5/report.json`. Два замечания об этом прогоне.
Первая попытка (`…013403…`) дала `indeterminate`: проверка устаревания в службе сравнивала явную цель с целью манифеста;
исправлено до коммита `a7faad81e`, регрессия `test_a_check_with_an_explicit_target_is_not_reported_stale`. Две вещи,
найденные именно сборкой под Windows: члены `stdout`/`stderr` записи `ExecutorExitFields` — макросы C (переименованы
в `standard_output`/`standard_error`), а `c._getcwd` и `CreateThread(0, 0, …)` требуют описанного ABI и аргументов NULL.

<a id="review-fix-counters"></a>
### Счётчики `measure_c.py` по пакетам проекта исправлений

[Проект исправлений](../../design/plan-first-item/REVIEW-FIXES.md); цель `linux`, `lp64`, всё замыкание вместе с
проверками. Это статические места в C, а не число исполнений.

| Счётчик | П2: до (`f6065a512`) | П2: после | П1: до (`bb0b52d17`) | П1: после |
| --- | ---: | ---: | ---: | ---: |
| строк C | 386 226 | 393 990 | 393 203 | 396 112 |
| байт C | | | 27 984 485 | 25 176 653 |
| `lm_find(` | 18 987 | 19 593 | 19 469 | 19 469 |
| `lm_bound(` | 398 | 403 | 403 | 403 |
| `lm_gate_enter(` | 10 | 10 | 10 | 0 |
| `lm_callback_create(` | 5 | 5 | 5 | 5 |
| поиск TYPE по имени `lm_type*(e, "…")` | 70 110 | 71 336 | 71 307 | 231 |
| строки таблицы native | 149 | 154 | 154 | 154 |

Рост П2 — новые методы общего шага и новые случаи проверки; вход в контекст меняет П3. После П1 все 231 оставшихся
поиска по имени стоят в стартовом коде (`lm_types_init`, `lm_register_methods`); новых строк C — объявления 1 495
статиков и их заполнение.

Счётчики П5 (тот же `measure_c.py`, цель `linux`, `lp64`): до — `ef22b55bb`, после шага 1 — `6e5f81145`, после шага 2 — `d14c1e640`, после шагов 3–5 — `a3a725900`.

| Счётчик | до П5 | шаг 1 | шаг 2 | шаги 3–5 |
| --- | ---: | ---: | ---: | ---: |
| строк C | 418 298 | 421 146 | 409 007 | 391 612 |
| байт C | 26 939 400 | 25 741 071 | 24 075 308 | 22 923 313 |
| `lm_find(` | 21 134 | 21 169 | 0 | 0 |
| `lm_bound(` | 423 | 423 | 423 | 0 |
| `get_*` | 3 363 | 3 365 | 3 365 | 0 |
| проход от корня `e->root->storage[` | 33 927 | 4 364 | 4 364 | 4 364 |
| из них в телах, обёртках вызова, кадрах и геттерах | 28 442 | 0 | 0 | 0 |

После П5 проходы от корня стоят только в построении графа (`lm_build_graph`, 3 274) и в заполнении статиков владельцев; `lm_outer` берёт кадр за одно обращение (элемент массива внешних кадров вызывающего или ячейка), обхода нет.

П2 с П7 прошли прогон на WSL (строка `ce8d44455`). П2 меняет поведение в двух местах, по общему механизму и R2:
- отказ границы хода R0 заглушка сообщает как `invalid`, а не как `done`;
- закрывающийся Thread снимает отметки сирот со своих детей на любом уровне (раньше это делал только выход для R0, и сироты
  были только у R0).

<a id="current-result"></a>
## Source/native результат на базе 74a9cd6c8 (исторический)

Последний подходящий прогон: `verification-20261207-121723-2a1a6c342dbe` (база `ce8d44455`, WSL, PASS 14/14,
`stale=false`). Ниже — прогон на базе `74a9cd6c8` с его собственной базой и расписками.

**Source PASS:** полное замыкание `DraftAcceptance\run` переведено действующей службой
за **544,490 с**; `execution=completed`, `result=passed`, `exitCode=0`, `stale=false`.
Расписка: `build2/lmx_dev/runs/20261206-154229-2feb7ff02ac9/receipt.json`.

Общий native-прогон находится в
`build2/kernel-draft/verification-20261206-184228-6313fbe88276/report.json`.
**Native PASS: 14/14**, `stale=false`, `cancelled=false`. Один C99 executable собран GCC
с pthread, AddressSanitizer и UndefinedBehaviorSanitizer за **437,300 с**. Все тринадцать
обычных случаев вернули 0; watchdog завершился ожидаемым SIGABRT с требуемой диагностикой.
Успех прежнего черновика из шести программ к этой переработке не переносится: приведённый
результат получен заново на текущих исходниках.

| Case | Native exit | Исполнение, с | Результат |
| --- | ---: | ---: | --- |
| `base` | 0 | 0.402 | PASS |
| `physical` | 0 | 0.302 | PASS |
| `names` | 0 | 0.415 | PASS |
| `graph_tables` | 0 | 0.301 | PASS |
| `arrays` | 0 | 0.201 | PASS |
| `places` | 0 | 0.207 | PASS |
| `mail` | 0 | 0.302 | PASS |
| `memory` | 0 | 0.201 | PASS |
| `ownership` | 0 | 0.506 | PASS |
| `thread` | 0 | 0.401 | PASS |
| `running` | 0 | 0.301 | PASS |
| `executor` | 0 | 0.403 | PASS |
| `executor_mail` | 0 | 0.301 | PASS |
| `deadline_expiry` | −6 (ожидаемый SIGABRT) | 0.201 | PASS |

В журналах native cases нет сообщений AddressSanitizer или UndefinedBehaviorSanitizer
о нарушениях. Единственное предупреждение C-компилятора — `-Wint-to-pointer-cast` при
намеренном преобразовании малого integer в pointer в отрицательной проверке `PhysicalCheck`.
Оно сохранено в журнале и не выдаётся за отказ либо доказательство общих pointer conversions.

Зафиксированы 89 входов: LM2, Python producers, manifest и выбранная конфигурация.
Снимки до и после побайтно совпали. SHA-256 обоих снимков:

```text
a4edaf30431d625e4d184af10704dec6c8c8ca48effd272c92f14636e1e5fd30
```

Выданный C содержит 28 932 352 байта; его SHA-256:

```text
8fe163edcce2a4352cf6cfd1ec6c7265d0311d8a6c5d91f9ec3f79f52bd94793
```

SHA-256 executable:

```text
275ced3ff818a833470bba23df24e03f516b28382160b297dfcdd2c1b89578da
```

SHA-256 окончательного `report.json`:

```text
5daf01361e027a8a5e3d6510fb6704898b3f240151d2d3c2f6f1bed535508ef0
```

## Что именно проверяет драйвер

[check_kernel_draft.py](../bootstrap/check_kernel_draft.py) использует настоящий Runner службы
`lmx-dev`. Он переводит один entry `DraftAcceptance\run` с полным manifest, проверяет расписку
службы и побайтное совпадение C с её closure manifest, затем один раз компилирует выданный C.
Четырнадцать логических случаев выполняются отдельными процессами. Выбор
`LMX_KERNEL_TEST_CASE` читает обычный LMX dispatcher; исходный entry каждого case сохраняется
в отчёте. Служебная фаза `translate` сама не исполняет LMX или C-компилятор.

Драйвер фиксирует все LM2, manifest, Python producers затравки и службы, конфигурацию,
команду и версию C-компилятора, C и executable hashes. После выполнения он снова читает
входы. Изменённый снимок, отказ, timeout или неожиданный выход исключают PASS.
Исходники и generated C не подменяются между source и native проверками.

Перевод и native работа используют общий machine lock. Окно прежнего компилятора не
открывается. Все результаты находятся в уникальном `build2/kernel-draft/verification-*/`.
`--case` ограничивает исполнение, но сохраняет проверку полного source closure.

## Проверяемые договоры

| Case / исходный entry | Различающее наблюдение |
| --- | --- |
| `base` / `DraftChecks\run` | Конечное начальное связывание, настоящий `lmx`, единый writer, непосредственный TypeRef и каноническое имя. |
| `physical` / `PhysicalCheck\run` | Выравнивание prefix/value, смешанный поток, TypeRef-only uninit, рост без перемещения живых адресов, raw backing без дополнительного TYPE и отказ неверной физической формы. |
| `names` / `NamesCheck\run` | Канонизация имён, имя слота, обратная ссылка объявления Structure, сохранение parent и отдельные локальные состояния при общем canonical context. |
| `graph_tables` / `GraphTablesCheck\run` | Перекрывающиеся slots, физические адреса, внешние native/comment associations и запрос без выделения памяти. |
| `arrays` / `ArrayCheck\run` | Канонический TYPE по осям, fixed/dynamic/zero extent, capacity, resize и assignment с сохранением существующего места. |
| `places` / `PlacesCheck\run` | Общий активный DATA, обновление actual, лексически связанный uninit, отдельные CODE locals, рекурсия и настоящие read/write/address места. |
| `mail` / `MailCheck\run` | Неразделимая donor/target пара, отказ без потери владения, cursor/snapshot, staged publication, selective receive, stable registry и доставка через обычный промежуточный Thread. |
| `memory` / `MemoryCheck\run` | Конструкторный checkpoint, raw storage, живые имена и weak metadata, непрозрачная для GC retained-ветвь, явные execution roots и partial до sweep для неподдержанной формы; страничный индекс арены после отката, сборки и присоединения держит ровно её блоки. |
| `ownership` / `OwnershipCheck\run` | Единый relocation map, циклы/алиасы, lexical parent, сохранение immutable адреса, preflight/reparent, явная внешняя подготовка Thread и plain Message, orphan retention и многоуровневое присоединение неуспешных арен. |
| `thread` / `ThreadCheck\run` | Все сочетания независимых флагов, общий parent heartbeat, нулевая отметка часов, сохранение первого stop/deadline, самостоятельная остановка, каскад ребёнок/внук, Host/Body outcome и failed-arena handoff. |
| `running` / `RunningCheck\run` | Настоящие pthread lanes, собственные активации и TLS, восстановление вложенного stepped контекста, общий защищённый TYPE/name context, join и disarm deadline; DATA группы родителя не меняется шагом ребёнка через менеджер; после первого хода ни один ход вместе со сбором не берёт память из кучи и не ищет ни в таблицах, ни по цепочкам блоков, рост рабочей арены сбора считается отдельно. |
| `executor` / `ExecutorCheck\R0` | R0 как обычный ребёнок структурной OS-заглушки, prepared publication, result, success release, failed-child attach и общее закрытие. |
| `executor_mail` / `ExecutorMailCheck\run` | Host settings через inbox R0, typed exit, отказ неверного sender/type, точные байты stdout/stderr, включая NUL, receipt и fallback. |
| `deadline_expiry` / `RunningCheck\expired` | Отдельный процесс получает ожидаемый SIGABRT и точную диагностику истёкшего общего deadline. |

У Message поля `running`, `success`, `handoff_ready` проверяются как независимые relaxed
атомики. Протокол публикации, mailbox monitor, join и parent heartbeat имеют собственные
обязанности; порядок чтения этих трёх флагов не является синхронизацией между ними.
Родство задаётся `Thread.parent` и единственным Array `Thread.children`, включая связь R0
с OS-заглушкой. Ни особого heartbeat R0, ни счётчика детей в арене не вводится.

Каскад проверяет общий унаследованный deadline, закрытие почты и lane, удаление членства,
присоединение `success=0` арен через два уровня и сохранение физических адресов данных.
После присоединения прежний Thread остаётся terminal Message snapshot: его `slot.arena=0`
и `state=done` не позволяют повторно обратиться к освобождённому дескриптору арены.

Для `independent: immutable` используется допуск с заранее сохранённой физической описью.
Ветвь остаётся read-only в исходной арене до смерти владельца. GC сохраняет её интервалы,
не обходя и не проверяя повторно содержимое. Поиск чужого владельца опирается на эту опись,
не на изменяемый список чужих чанков. Внутренние mutation guards и physical retention
не объявляются полным source qualifier или физической изоляцией памяти.

## Исправления, обнаруженные при выполнении

Первый общий native diagnostic выполнял backend lowering без полного flow verdict.
Он нужен был для локализации ошибок и не принимал исходники. В снимке
`build2/kernel-draft/native-diagnostic-20261206-173434-f4789de6/` C99-компиляция с ASAN/UBSAN
прошла, 11 из 14 случаев дали ожидаемые исходы. Три отказа исправлены до окончательного прогона:

- `MailCheck` выявил захват изменяемого registry в граф почтового ребёнка. Теперь Deliver
  создаёт собственный пустой graph и получает свой Thread из current context; клиентская
  связка registry/API остаётся в арене вызывающего. Проверка чужих mutable DATA сохранена.
- `MemoryCheck` ошибочно требовал Structure declaration backreference для Array. Контроль
  теперь отдельно проверяет имя слота Array, отказ неверной регистрации и обратную ссылку
  настоящей Structure; затем проверяет сохранение всех этих данных при GC.
- `OwnershipCheck` дал `FAIL605`: до публикации членства новый ребёнок не видел разрешённую
  immutable-ветвь будущего родителя. Preflight теперь учитывает предложенную цепочку родителей
  через существующие retained proofs. Временное изменение parent и допуск чужих mutable DATA
  не требуются.

Ранее source checker также обнаружил использование DATA уже завершившегося соседнего
вызова в проверочных программах. Общие setup/run/cleanup сгруппированы внутри действующего
`owned\all` или `suite\all`. Свойства лексического связывания не менялись ради проверок.

## Затравка и служба

Полный набор временной затравки: **193/193 PASS**, 21,316 с, без пропусков. Он включает
native callback с новым активным состоянием, TLS, атомики правильной ширины, типизированные
API и отрицательные проверки неинициализированных actual после кешированного доказательства.
Отдельно проверены сохранение всех исходных позиций при удалении повторных фактов
разрешения и побайтно одинаковый C при включённой и выключенной диагностике анализа.
Повторное доказательство ацикличного поддерева нативных helpers допускается только при
готовых входах без отслеживаемого алиаса, проверенных свободных lexical полях и отсутствии
уже активного вложенного DATA. Четыре различающие пробы проверяют пропущенный actual,
неинициализированную цель известного алиаса, обновление активного общего DATA и отсутствие
лексического значения в новом входе. Это кеш проверки; вызовы в выдаваемом C сохраняются.
Точные ожидания и границы — в [отчёте затравки](../bootstrap/VERIFICATION.md).

Полный набор Python-службы: **73 теста — 72 PASS и один существующий Windows-only skip**,
34.071 с, exit 0. Настоящий MCP stdio проверяет объявленные девять tools, live status,
source route и точный Markdown/sectionHash правил. Фактические source-only расписки,
документационный аудит и ограничения находятся в
[отчёте службы](../../tools/lmx_dev/VERIFICATION.md).

После последней правки producer адресно повторены `test_new_sources` и `test_graph_tools`:
**18/18 PASS**, 6,266 с. На том же принятом export каталог содержит 53 файла, 122 855 узлов,
4196 деклараций, 17 103 references и 2502 C symbols. Полные множества деклараций с учётом
кратности и C symbols совпали с Program/Backend; producer совпал, `staleFiles=0`.
Это read-only сравнение сохранённого экспорта, нового перевода для него не запускали.
Расписка: `catalogue-acceptance.json` рядом с общим report.

<a id="reproduce"></a>
## Воспроизведение

Полный source closure этого черновика требует увеличенного бюджета проверки. В текущем
прогоне задано 1800 секунд для source phase и 900 секунд для C-компиляции. Обычный source
timeout службы равен 300 секундам. Из корня репозитория в Linux/WSL создайте отдельную
конфигурацию проверки, сохранив существующие lock, busy markers и ограничения памяти:

```sh
python -B - <<'PY'
from pathlib import Path
import json

root = Path.cwd()
base = root / "build2/lmx_dev/config.json"
config = json.loads(base.read_text(encoding="utf-8")) if base.exists() else {
    "version": 1,
    "runs": str(root / "build2/lmx_dev/runs"),
    "lock": str(root / "build2/lmx_dev/machine.lock.d"),
    "busy_markers": [],
    "memory_start_mb": 0,
    "memory_floor_mb": 0,
}
config.setdefault("bootstrapSourceChecks", {})["timeout"] = 1800
target = root / "build2/lmx_dev/acceptance-source-config.json"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
PY
python -B lmx-dev/bootstrap/check_kernel_draft.py --config build2/lmx_dev/acceptance-source-config.json --timeout 900
```

Существующее отключение source checks, если оно записано в исходной конфигурации, сохраняется.
Permit/window этим действием не изменяются. Драйвер включает выбранную конфигурацию в хеши
входов. Для адресного повторения к той же команде добавляются, например,
`--case thread --case ownership`; source closure при этом остаётся полным.

## Платформа и пределы

Проверяемая среда: Linux, Python 3.12.16, GCC/cc 14.2.0 (Debian 14.2.0-19), LP64.
Драйвер использует C99, `-O0 -g0`, pthread, AddressSanitizer и UndefinedBehaviorSanitizer
с остановкой на нарушении. LeakSanitizer включён только для случая `thread`; утечки остальных случаев и отсутствие
всех конкурентных гонок этой конфигурацией не доказываются. Windows/MSVC и другие машинные модели не проверены.

Нативные component cases не являются переносом всего прежнего ядра. В точной описи 78
поддерживаемых runtime-модулей: 28 PARTIAL, 50 OPEN; отображение 31 MAPPED и 47 NEEDS_MAP.
Реализованные механизмы и оставшиеся обязанности сопоставлены с donor в
[PORTING.md](PORTING.md) и [module-ledger.json](module-ledger.json).

Открыты полный TYPE admission и source qualifier, by-value composites, source parser/codec,
общий binding, interpreter, собственный translator/build consumer, полный semantic merge,
wire encoding и восстановление canonical TYPE другого процесса. GraphTransfer предоставляет
физическое конструирование, а не замену языкового copy. Физическая защита памяти акторов
записана отдельным следующим этапом и пока не реализована.

**B1, B2, B3, fixed point, новый seed и восстановление самосборки в чистом клоне — NOT_RUN.**
Эти проверки и дальнейший перенос выполняются по [HANDOFF.md](HANDOFF.md) и общему плану.
