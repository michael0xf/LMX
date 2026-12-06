# Построчная сверка 25 модулей черновика ядра (OPUS-PLAN-FIRST-G-20261206-H2), версия 2

- Request ID: OPUS-PLAN-FIRST-G-20261206-H2 (пункт Г плана, [work_plan.md#first-item-draft-final](../../../work_plan.md#first-item-draft-final)). Версия 2 заменяет версию 1 (коммит 74eeb1852).
- Объект: `lmx-dev/kernel-draft/kernel/` на HEAD `511a1e550`. В рабочей копии 14 файлов `kernel-draft` изменены вне этой работы (см. «Пределы»); цитаты и сверка — по HEAD.
- Только чтение: модули, `PORTING.md`, `module-ledger.json` не изменялись.
- Каталог: статическая публикация в этой версии не получена. Два запуска `catalogue_build(phase=static)` — `20261206-174626-40d95d9a8cc5` и `20261206-180155-10897671d9f2` — закончились `indeterminate`: входы менялись во время операции, каталог не опубликован. Счёты ссылок в X1 и X2 — из снимка каталога 17:08 (4186 объявлений, 11329 ссылок; служба сообщала ревизии `a1fa9bdb2` и `511a1e550`), помечены предварительными. Строки групп — из текста HEAD `b7cd545d1`. Счёт ссылок пересчитать с каталогом при фиксе, на устоявшемся дереве.

## Что изменилось относительно версии 1

1. **Находка S1 (`settle.lm2:41`) снята — она ложная.** `closing:one_level` объявляет локали `subject`, `owner_arena`, `inherited` в начале своего тела (`settle.lm2:20–22`). Каталог записывает их ролью `CODE` (`Settle\closing\one_level\subject`). Каждый вызов получает свои локали (правило 0.4). Общими местами группы являются только места роли `DATA` (`Settle\closing\item`, `arena`, `deadline`). Рекурсивный вызов ничего из них не перезаписывает. Остальные выводы по 0.4 пересмотрены тем же чтением — см. раздел «Пересмотр 0.4».
2. **Q2 решён.** `payload\parent := graph` (`executor_mail.lm2:57`) и `environment\parent := payload` (`:89`) — явные записи поля `parent` (`envelope:create` строит запись и сразу задаёт родителя). `ARRAY_STORAGE.en.md#direct-storage` называет смену родителя явной системной операцией; запись конформна. Замечание (nit): `envelope:create` (строки 42–60) не проверяет, что `payload` принадлежит `arena` (`arguments:create` проверяет `environment` через `Arena\value\owns`, строка 69).
3. **Пункт 3 (X1) заполнен:** по всем группам 25 модулей, нарушающим правило 0.2, — 264 группы; отдельно 15 наборов констант. Таблица — в разделе 3.
4. **Пункт 4 (X2) заполнен:** все 80 кандидатов из `helpers.json` с полными путями и вердиктами; вердикты предварительные: ссылки взяты из снимка каталога 17:08, пересчёт — при фиксе (см. «Пределы»). Таблица — в разделе 4.
5. **Пункт Г-1 (сверка с прежними файлами) выполнен:** 11 субагентов с доступом к `lmx-dev` сверили все прежние файлы из `module-ledger.json` (эффективный blob, `overlay_chain[-1]`) с новыми модулями по карте переноса. Таблицы — в разделе 5. Предложения строк реестра для `deliver` и `clock` — в разделе 5.3.

## Правила, на которые даны ссылки

| Правило | ruleId (get_spec_rule) | sectionHash |
| --- | --- | --- |
| 0.2 Группы по одинаковым аргументам | `coding.groups` ([L2_L3 #uniform-argument-groups](../../../docs/spec/L2_L3_CODING_INSTRUCTION.md#uniform-argument-groups)) | `790c7a439db7b166f2540d5619984a69c44a56b69f2706018817f6238d6d92d2` |
| 0.3 Внутренние методы — вложенные подгруппы | `coding.nested` ([#nested-subgroups](../../../docs/spec/L2_L3_CODING_INSTRUCTION.md#nested-subgroups)) | `b56b20817348717ee2e6e4e10e31a72052a82ebd51d7e804a0e0d6ab4c834a76` |
| 0.4 Места: общий кадр и локали | `docs/spec/L2_L3_CODING_INSTRUCTION.md#04-places-the-shared-frame-and-the-locals-of-a-body` | `cf04b69e32f11b45a306fd37e79fc9e07f5a556cd093783e508cd2b5738895c7` |
| CORE §7 Message, Thread, mail, ownership | `docs/spec/CORE.md#7-message-thread-mail-and-ownership` | `e9d25a5b34a0f53a0a5eb908b32959961f63744745fc920dc8f6e08a3207ce26` |
| Массивы: прямое хранение, смена родителя | `docs/spec/ARRAY_STORAGE.en.md#direct-storage` | `a04ea7b31933f8d01eae110675e9fd605d1e4a05b798318907eeab3f10a4d4c0` |

Хэши взяты из версии 1 (там же проверены службой). Если рабочая правка Sonnet по `L2_L3_CODING_INSTRUCTION.md` изменила раздел, хэш нужно сверить заново.

## Метод

1. **Группы и входы — из текста HEAD `b7cd545d1`** (заголовки групп по отступам; все 279 групп X1 найдены). Роли `DATA` (общие места группы), `CODE` (локали тела), `group`, `method` — из снимка каталога 17:08. Число вызовов группы — из того же снимка (предварительно, см. «Пределы»).
2. **X1 (правило 0.2).** Группа нарушает правило, если её имя не совпадает ни с именем входа, ни с простым именем типа входа, ни с именем владельца. Группы, все входы которых — целочисленные константы без методов и подгрупп, выделены как «наборы констант» (15 групп). Предлагаемое имя: при одном входе — имя этого входа; при нескольких — первый вход (решение за Опусом); без входов — «решить».
3. **X2 (правило 0.3).** Кандидаты — 80 групп из `helpers.json`; имена разрешены в полные пути внутри своего модуля. Для каждой: внешние ссылки (вызовы извне группы). Если все внешние ссылки идут из одной соседней группы и из того же модуля, вердикт «вложить в S»; иначе «оставить верхним» с указанием второго вызывающего или внешней ссылки. Входы объемлющего фрейма, которые читает тело группы, проверены по ссылкам (см. раздел 4).
4. **Пересмотр 0.4.** Все вызовы «метод → соседний метод своей группы» (14 шт.) проверены по строкам. Для шести, после которых вызывающий читает место своей группы, проверено, пишет ли вызванный метод это место (прямые записи в его теле по тексту HEAD).
5. **Г-1.** Одиннадцать субагентов, у каждого свой набор прежних файлов, с полным брифом и доступом к `lmx-dev` (`query_catalogue`, карта переноса, реестр). Каждый перечислил объявления прежних файлов и сопоставил их с новыми местами: `carried` (поведение то же), `changed` (с перечнем отличий), `moved`, `merged`, `not carried` (с причиной). Вердикты сведены по таблицам субагентов; ни один субагент не проверял код на правила 0.2–0.4 (это сделано в пунктах 3–4).

## Пределы

- **Рабочая копия.** 14 файлов `lmx-dev/kernel-draft/` изменены и не закоммичены (например `collection.lm2`, `executor_mail.lm2`, `ownership.lm2`, `types.lm2`, `thread_mail.lm2`); это не мои правки. По `executor_mail.lm2` (строки 177, 189, 209: `Types\owner\...` вместо `Types\family\...`) и по `thread_mail.lm2` (строка 115) субагенты отметили расхождения; сверка идёт по HEAD. Вопрос, какая форма верна, — к автору рабочей копии.
- **Каталог не опубликован.** Статическая сборка не прошла дважды, потому что входы менялись во время операции (запуски `20261206-174626-40d95d9a8cc5` и `20261206-180155-10897671d9f2`; во втором изменились 15 из 91 входа в `kernel-draft` и `bootstrap`). Счёты ссылок в X1 и X2 — из снимка 17:08, предварительные; при фиксе их пересчитать на устоявшемся дереве.
- **X2 и счёт кандидатов.** `helpers.json` содержит 80 записей с короткими именами групп; все 80 разрешены в полные пути. Мой независимый подсчёт по каталогу (группы любой глубины, один соседний вызывающий, без внешних вызовов) дал 65 другой выборки, поэтому X2 построен по `helpers.json`, как просил Опус.
- **Пересмотр 0.4.** Проверены только прямые записи в теле вызванного метода. Записи через его собственные вызовы не прослеживались.
- **Прежние файлы.** Сверка выполнена по эффективным blob из реестра; строки прежних файлов в тексте субагентов даны по этим blob (4900 и 1296 строк у двух крупнейших, в брифе было 4901 и 1297).
- **Субагенты.** Пункт Г-1 выполнен субагентами по решению Опуса (сверка, не проверка); пункты 3–4 выполнены мной.

## Пересмотр 0.4

Все 14 вызовов «метод → соседний метод своей группы» (по каталогу `Method` в той же группе):

| Вызывающий | Вызов (строка) | Читает после вызова место группы | Вызванный пишет это место |
| --- | --- | --- | --- |
| `Collection\record\scan` | `shallow` (206) | `state`, `value` (208–217) | нет |
| `Deliver\path\next` | `child` (42) | `destination`, `postman` (43–50) | нет |
| `Ownership\pair\attach` | `preflight` (43) | `destination`, `source` (47–69) | нет |
| `Ownership\arena\release` | `valid_chain` (182) | `arena` (184) | нет |
| `Reparent\staged\publish` | `build` (372) | `arena`, `context` (374–376) | нет |
| `Retention\descriptor\read` | `read_local` (16) | `owner`, `value` (17–25) | нет |

Остальные 8 вызовов (`GraphTransfer\record\copy` ×2, `RunningLane\value\reap` ×2, `RunningWork\value\launch`, `RunningWork\creation\start`, `Service\key\find`, `Settle\closing\one_level`) после себя не читают DATA своей группы. Итог: нарушений правила 0.4 по этим 14 вызовам нет; S1 — ложная находка.

## 3. X1 — группы, нарушающие правило 0.2 («названы по данным, которые они хранят»)

**Статус таблицы: предварительная.** Строки групп (`module:line`) — из текста HEAD `b7cd545d1` по отступам заголовков; все 279 записей найдены. Состав групп и входов — из снимка каталога 17:08. Счётчики в колонках `refs` и `by module` — тоже из снимка 17:08 и предварительны. **Счёт ссылок пересчитать с каталогом при фиксе, на устоявшемся дереве** (публикация каталога в этой версии не получена, см. «Пределы»).

Таблица покрывает группы 25 модулей, нарушающие правило (264), и наборы констант (15). Колонки: `module:line` — строка заголовка группы в HEAD; `inputs` — места роли `DATA` группы; `proposed name` — предложение (решение за Опусом); `refs` — ссылки снимка 17:08, чей разрешённый объект лежит внутри группы (число мест, которые надо обновить при переименовании); `by module` — распределение по модулям вызывающих (снимок 17:08).

**Соглашение для предложений.** Одно место → его имя (оно и есть «данные»). Несколько мест → первое место с числом мест (решает Опус). Нет мест → «решить».

**Часы (`clock`), по просьбе Опуса.** Группы `wide`, `ticks`, `word` не имеют входов; возвращают значение `Platform\clock\read()` (`clock.lm2:2–13`). Владелец данных — `Platform\clock`. Предлагаемые имена по владельцу и тому, что возвращается:
- `wide` (возвращает `uint64_t`) → `reading64`: 64-битное отсчёт часов платформы, без преобразования.
- `ticks` (возвращает `ulong`) → `reading_ulong`: отсчёт платформы, приведённый к `ulong`.
- `word` (возвращает `size_t`, метод `half`) → `reading_word`: отсчёт платформы, приведённый к `size_t`; `half` — половина диапазона этого отсчёта.

В снимке 17:08 у `wide` ссылок нет; но `since:read` (`clock.lm2:29`) вызывает `wide\now()` — это вызов, который каталог не разрешил. Проверить при фиксе.

| module:line (HEAD) | group | inputs (name: type) | proposed name | how | refs (snapshot 17:08, provisional) | by module (snapshot) |
| --- | --- | --- | --- | --- | --- | --- |
| checkpoint:3 | `Checkpoint` | — | (decide) | no inputs: name after the owner data (decide) | 146 | checkpoint 134, memory.lm2 8, child 2, graph_transfer 2 |
| checkpoint:4 | `Checkpoint\pair` | scratch: KernelArena, arena: KernelArena | scratch (first input; 2 inputs) | first input; several inputs | 71 | checkpoint 65, memory.lm2 4, child 1, graph_transfer 1 |
| child:1 | `Child` | — | (decide) | no inputs: name after the owner data (decide) | 193 | child 186, executor 3, turn 2, ownership.lm2 1 |
| child:168 | `Child\handoff` | parent_arena: KernelArena, child_arena: KernelArena, message: lmx | parent_arena (first input; 3 inputs) | first input; several inputs | 9 | child 8, settle 1 |
| child:146 | `Child\owner` | parent: lmx | parent | the one input the group holds | 20 | child 18, executor 1, turn 1 |
| child:77 | `Child\prepared` | parent: lmx, child: lmx | parent (first input; 2 inputs) | first input; several inputs | 0 | — |
| child:81 | `Child\prepared\bind` | fields: ThreadFields, child_fields: ThreadFields, row: lmx | fields (first input; 3 inputs) | first input; several inputs | 0 | — |
| child:96 | `Child\publication` | parent: lmx, arena: KernelArena | parent (first input; 2 inputs) | first input; several inputs | 67 | child 65, executor 1, turn 1 |
| child:30 | `Child\reservation` | parent: lmx, source_arena: KernelArena, child_arena: KernelArena, result: void, graph: lmx, profile: lmx, registry: lmx, limit: ulong | parent (first input; 8 inputs) | first input; several inputs | 59 | child 58, executor 1 |
| child:5 | `Child\source` | source_arena: KernelArena, child_arena: KernelArena, graph: lmx, profile: lmx, limit: ulong | source_arena (first input; 5 inputs) | first input; several inputs | 28 | child 27, ownership.lm2 1 |
| child:2 | `Child\status` | ok: int, invalid: int | status | constant set: name kept; the set is named for its kind | — | — |
| clock:1 | `Clock` | — | (decide) | no inputs: name after the owner data (decide) | 26 | clock 13, settle 3, executor 2, running.lm2 2 |
| clock:17 | `Clock\elapsed` | start: uint64_t, now: uint64_t | start (first input; 2 inputs) | first input; several inputs | 0 | — |
| clock:21 | `Clock\elapsed\between` | — | (decide) | no inputs: name after the owner data (decide) | 0 | — |
| clock:25 | `Clock\since` | start: uint64_t | start | the one input the group holds | 0 | — |
| clock:28 | `Clock\since\read` | — | (decide) | no inputs: name after the owner data (decide) | 0 | — |
| clock:30 | `Clock\stamp_age` | stamp: ulong, now: ulong | stamp (first input; 2 inputs) | first input; several inputs | 7 | clock 4, thread.lm2 2, turn 1 |
| clock:6 | `Clock\ticks` | — | reading_ulong | clock: platform value as ulong | 7 | settle 3, running.lm2 2, executor 1, running_lane 1 |
| clock:44 | `Clock\waiting` | deadline: size_t, now: size_t | deadline (first input; 2 inputs) | first input; several inputs | 5 | clock 4, process_deadline 1 |
| clock:2 | `Clock\wide` | — | reading64 | clock: wide reading, 64-bit platform value | 0 | — |
| clock:4 | `Clock\wide\now` | — | (decide) | no inputs: name after the owner data (decide) | 0 | — |
| clock:10 | `Clock\word` | — | reading_word | clock: platform value as size_t, with half | 4 | clock 2, executor 1, process_deadline 1 |
| collection:5 | `Collection` | — | (decide) | no inputs: name after the owner data (decide) | 762 | collection 757, memory.lm2 4, turn 1 |
| collection:82 | `Collection\append` | arena: KernelArena, values: lmx, value: void | arena (first input; 3 inputs) | first input; several inputs | 16 | collection 16 |
| collection:37 | `Collection\creation` | scratch: KernelArena, arena: KernelArena | scratch (first input; 2 inputs) | first input; several inputs | 45 | collection 45 |
| collection:138 | `Collection\description` | arena: KernelArena, item: lmx | arena (first input; 2 inputs) | first input; several inputs | 46 | collection 46 |
| collection:309 | `Collection\mail` | state: lmx, box: lmx | state (first input; 2 inputs) | first input; several inputs | 34 | collection 34 |
| collection:126 | `Collection\membership` | state: lmx, address: void | state (first input; 2 inputs) | first input; several inputs | 16 | collection 16 |
| collection:114 | `Collection\memory` | state: lmx, address: byte, count: size_t | state (first input; 3 inputs) | first input; several inputs | 20 | collection 20 |
| collection:380 | `Collection\metadata` | state: lmx, item: lmx, width: size_t | state (first input; 3 inputs) | first input; several inputs | 12 | collection 12 |
| collection:6 | `Collection\owner` | arena: KernelArena, thread: lmx | arena (first input; 2 inputs) | first input; several inputs | 34 | collection 29, memory.lm2 4, turn 1 |
| collection:486 | `Collection\pruning` | state: lmx, head: void | state (first input; 2 inputs) | first input; several inputs | 41 | collection 41 |
| collection:161 | `Collection\queue` | state: lmx, value: void | state (first input; 2 inputs) | first input; several inputs | 29 | collection 29 |
| collection:176 | `Collection\record` | state: lmx, value: byte | state (first input; 2 inputs) | first input; several inputs | 79 | collection 79 |
| collection:332 | `Collection\retained` | state: lmx, head: void | state (first input; 2 inputs) | first input; several inputs | 54 | collection 54 |
| collection:265 | `Collection\roots` | state: lmx, thread: lmx | state (first input; 2 inputs) | first input; several inputs | 53 | collection 53 |
| collection:405 | `Collection\row` | state: lmx, item: lmx, width: size_t | state (first input; 3 inputs) | first input; several inputs | 20 | collection 20 |
| collection:68 | `Collection\set` | values: lmx, value: void | values (first input; 2 inputs) | first input; several inputs | 12 | collection 12 |
| collection:96 | `Collection\span` | arena: KernelArena, address: byte, count: size_t | arena (first input; 3 inputs) | first input; several inputs | 34 | collection 34 |
| collection:221 | `Collection\structure` | state: lmx, item: lmx, family: lmx | state (first input; 3 inputs) | first input; several inputs | 46 | collection 46 |
| collection:422 | `Collection\weak` | state: lmx, head: void | state (first input; 2 inputs) | first input; several inputs | 92 | collection 92 |
| collection:389 | `Collection\work` | state: lmx | state | the one input the group holds | 19 | collection 19 |
| deliver:1 | `Deliver` | Send: signature, Find: signature, Turn: signature | Send (first input; 3 inputs) | first input; several inputs | 249 | deliver 220, mail.lm2 29 |
| deliver:16 | `Deliver\API` | send: @Deliver\transport, find: @Deliver\service_query, turn: @Deliver\service_call | send (first input; 3 inputs) | first input; several inputs | 1 | deliver 1 |
| deliver:102 | `Deliver\address` | letter: lmx | letter | the one input the group holds | 23 | deliver 23 |
| deliver:244 | `Deliver\body` | arena: KernelArena, lexical: lmx, result: int | arena (first input; 3 inputs) | first input; several inputs | 8 | deliver 8 |
| deliver:81 | `Deliver\envelope` | arena: KernelArena, destination: lmx, payload: lmx | arena (first input; 3 inputs) | first input; several inputs | 22 | deliver 20, mail.lm2 2 |
| deliver:9 | `Deliver\envelope_fields` | address: size_t, payload: size_t, count: size_t | envelope_fields | constant set: name kept; the set is named for its kind | — | — |
| deliver:63 | `Deliver\hop` | arena: KernelArena, postman: lmx, letter: lmx, destination: lmx, donor: KernelArena | arena (first input; 5 inputs) | first input; several inputs | 0 | — |
| deliver:70 | `Deliver\hop\send` | next: lmx | next | the one input the group holds | 0 | — |
| deliver:20 | `Deliver\path` | postman: lmx, destination: lmx | postman (first input; 2 inputs) | first input; several inputs | 44 | deliver 42, mail.lm2 2 |
| deliver:189 | `Deliver\postman_call` | postman: lmx | postman | the one input the group holds | 39 | deliver 39 |
| deliver:227 | `Deliver\program` | arena: KernelArena, limit: ulong | arena (first input; 2 inputs) | first input; several inputs | 13 | deliver 12, mail.lm2 1 |
| deliver:127 | `Deliver\reference` | service: lmx | service | the one input the group holds | 8 | deliver 7, mail.lm2 1 |
| deliver:51 | `Deliver\route` | postman: lmx, destination: lmx | postman (first input; 2 inputs) | first input; several inputs | 9 | deliver 6, mail.lm2 3 |
| deliver:134 | `Deliver\service` | arena: KernelArena, postman: lmx, registry: lmx | arena (first input; 3 inputs) | first input; several inputs | 23 | deliver 20, mail.lm2 3 |
| deliver:181 | `Deliver\service_call` | service: lmx | service | the one input the group holds | 7 | deliver 4, mail.lm2 3 |
| deliver:156 | `Deliver\service_query` | service: lmx, address: void | service (first input; 2 inputs) | first input; several inputs | 6 | deliver 5, mail.lm2 1 |
| deliver:2 | `Deliver\status` | ok: int, here: int, up: int, down: int, refused: int, invalid: int | status | constant set: name kept; the set is named for its kind | — | — |
| deliver:165 | `Deliver\transport` | service: lmx, letter: lmx, donor: KernelArena | service (first input; 3 inputs) | first input; several inputs | 14 | deliver 11, mail.lm2 3 |
| execution_roots:1 | `ExecutionRoots` | — | (decide) | no inputs: name after the owner data (decide) | 47 | execution_roots 40, memory.lm2 5, executor 2 |
| execution_roots:2 | `ExecutionRoots\record` | arena: KernelArena, value: byte | arena (first input; 2 inputs) | first input; several inputs | 23 | execution_roots 20, memory.lm2 2, executor 1 |
| executor:1 | `Executor` | — | (decide) | no inputs: name after the owner data (decide) | 215 | executor 211, executor_mail 4 |
| executor:91 | `Executor\cleanup` | canonical: KernelArena, parent_arena: KernelArena, arena: KernelArena | canonical (first input; 3 inputs) | first input; several inputs | 43 | executor 43 |
| executor:13 | `Executor\configuration` | chunk_size: size_t, turn_limit: ulong, close_limit: size_t | chunk_size (first input; 3 inputs) | first input; several inputs | 124 | executor 124 |
| executor:119 | `Executor\cycle` | item: lmx, entry: @Calls\host_data, now: ulong | item (first input; 3 inputs) | first input; several inputs | 0 | — |
| executor:124 | `Executor\cycle\step` | fields: ExecutorFields, thread: lmx, parent: lmx, arena: KernelArena, outcome: int, schedule: lmx, world: size_t, manager: lmx | fields (first input; 8 inputs) | first input; several inputs | 0 | — |
| executor:163 | `Executor\keepalive` | item: lmx, now: ulong | item (first input; 2 inputs) | first input; several inputs | 0 | — |
| executor:167 | `Executor\keepalive\renew` | fields: ExecutorFields | fields | the one input the group holds | 0 | — |
| executor:172 | `Executor\launch` | item: lmx, entry: @Calls\host_data | item (first input; 2 inputs) | first input; several inputs | 0 | — |
| executor:176 | `Executor\launch\run` | fields: ExecutorFields, thread: lmx, thread_fields: ThreadFields | fields (first input; 3 inputs) | first input; several inputs | 0 | — |
| executor:186 | `Executor\owner` | item: lmx | item | the one input the group holds | 0 | — |
| executor:189 | `Executor\owner\close` | fields: ExecutorFields, arena: KernelArena, parent_arena: KernelArena, canonical: KernelArena, thread: lmx, parent: lmx, thread_fields: ThreadFields, deadline: size_t, watchdog: lmx, outcome: int, disarmed: int, roots: KernelRootFields, parent_roots: KernelRootFields, context_roots: KernelRootFields | fields (first input; 14 inputs) | first input; several inputs | 0 | — |
| executor:2 | `Executor\state` | preparing: int, opened: int, closed: int | state | constant set: name kept; the set is named for its kind | — | — |
| executor:153 | `Executor\supervision` | item: lmx, world: size_t | item (first input; 2 inputs) | first input; several inputs | 0 | — |
| executor:157 | `Executor\supervision\bind` | fields: ExecutorFields | fields | the one input the group holds | 0 | — |
| executor:225 | `Executor\terminal` | item: lmx, deadline: size_t | item (first input; 2 inputs) | first input; several inputs | 37 | executor 37 |
| executor:6 | `Executor\value` | item: lmx | item | the one input the group holds | 7 | executor 5, executor_mail 2 |
| executor_mail:6 | `ExecutorMail` | — | (decide) | no inputs: name after the owner data (decide) | 164 | executor_mail 162, executor_mail.lm2 2 |
| executor_mail:194 | `ExecutorMail\admission` | arena: KernelArena, model: lmx, graph: lmx, sender: lmx | arena (first input; 4 inputs) | first input; several inputs | 0 | — |
| executor_mail:200 | `ExecutorMail\admission\exit` | count: size_t, envelope: ExecutorEnvelopeFields, sender_type: lmx, sender_shape: KernelTypeFields, payload: lmx, actual: ExecutorExitFields, expected: ExecutorExitFields | count (first input; 7 inputs) | first input; several inputs | 0 | — |
| executor_mail:61 | `ExecutorMail\arguments` | arena: KernelArena, sender: lmx, argc: int, argv: char, environment: lmx | arena (first input; 5 inputs) | first input; several inputs | 37 | executor_mail 37 |
| executor_mail:180 | `ExecutorMail\characters` | arena: KernelArena, item: lmx | arena (first input; 2 inputs) | first input; several inputs | 0 | — |
| executor_mail:184 | `ExecutorMail\characters\valid` | description: lmx, fields: KernelTypeFields | description (first input; 2 inputs) | first input; several inputs | 0 | — |
| executor_mail:42 | `ExecutorMail\envelope` | arena: KernelArena, sender: lmx, payload: lmx | arena (first input; 3 inputs) | first input; several inputs | 22 | executor_mail 21, executor_mail.lm2 1 |
| executor_mail:22 | `ExecutorMail\environment` | arena: KernelArena | arena | the one input the group holds | 16 | executor_mail 16 |
| executor_mail:118 | `ExecutorMail\exit` | arena: KernelArena, code: int, output: char, output_count: size_t, error: char, error_count: size_t | arena (first input; 6 inputs) | first input; several inputs | 21 | executor_mail 20, executor_mail.lm2 1 |
| executor_mail:237 | `ExecutorMail\host` | item: lmx, out: FILE, err: FILE, code: int | item (first input; 4 inputs) | first input; several inputs | 0 | — |
| executor_mail:243 | `ExecutorMail\host\take` | fields: ExecutorFields, arena: KernelArena, parent: lmx, thread: lmx, model: lmx, r0: MessageFields | fields (first input; 6 inputs) | first input; several inputs | 0 | — |
| executor_mail:137 | `ExecutorMail\model` | arena: KernelArena | arena | the one input the group holds | 1 | executor_mail 1 |
| executor_mail:221 | `ExecutorMail\output` | payload: lmx, out: FILE, err: FILE | payload (first input; 3 inputs) | first input; several inputs | 0 | — |
| executor_mail:226 | `ExecutorMail\output\write` | fields: ExecutorExitFields, normal: lmx, errors: lmx | fields (first input; 3 inputs) | first input; several inputs | 0 | — |
| executor_mail:142 | `ExecutorMail\reply` | item: lmx, code: int, output: char, output_count: size_t, error: char, error_count: size_t | item (first input; 6 inputs) | first input; several inputs | 24 | executor_mail 24 |
| executor_mail:91 | `ExecutorMail\settings` | item: lmx, argc: int, argv: char | item (first input; 3 inputs) | first input; several inputs | 26 | executor_mail 26 |
| executor_mail:167 | `ExecutorMail\shape` | arena: KernelArena, item: lmx, count: size_t | arena (first input; 3 inputs) | first input; several inputs | 0 | — |
| executor_mail:172 | `ExecutorMail\shape\structure` | description: lmx, fields: KernelTypeFields | description (first input; 2 inputs) | first input; several inputs | 0 | — |
| executor_mail:7 | `ExecutorMail\text` | arena: KernelArena, parent: lmx, bytes: char, count: size_t | arena (first input; 4 inputs) | first input; several inputs | 17 | executor_mail 17 |
| graph_transfer:3 | `GraphTransfer` | — | (decide) | no inputs: name after the owner data (decide) | 471 | graph_transfer 460, reparent 7, calls.lm2 1, message.lm2 1 |
| graph_transfer:82 | `GraphTransfer\entry` | context: lmx, source: byte, value: byte, description: lmx, bytes: size_t | context (first input; 5 inputs) | first input; several inputs | 34 | graph_transfer 34 |
| graph_transfer:224 | `GraphTransfer\implementation` | context: lmx, copied: lmx, body: void | context (first input; 3 inputs) | first input; several inputs | 16 | graph_transfer 16 |
| graph_transfer:64 | `GraphTransfer\mapping` | context: lmx, source: byte | context (first input; 2 inputs) | first input; several inputs | 27 | graph_transfer 25, reparent 2 |
| graph_transfer:4 | `GraphTransfer\ownership` | arena: KernelArena, address: byte | arena (first input; 2 inputs) | first input; several inputs | 39 | graph_transfer 35, reparent 2, calls.lm2 1, message.lm2 1 |
| graph_transfer:313 | `GraphTransfer\pointer_place` | context: lmx, source: void, destination: void | context (first input; 3 inputs) | first input; several inputs | 19 | graph_transfer 19 |
| graph_transfer:107 | `GraphTransfer\record` | context: lmx, value: byte | context (first input; 2 inputs) | first input; several inputs | 190 | graph_transfer 189, reparent 1 |
| graph_transfer:275 | `GraphTransfer\repair` | context: lmx | context | the one input the group holds | 51 | graph_transfer 50, reparent 1 |
| graph_transfer:336 | `GraphTransfer\request` | source: KernelArena, destination: KernelArena, graph: lmx, profile: lmx | source (first input; 4 inputs) | first input; several inputs | 34 | graph_transfer 32, child 1, ownership.lm2 1 |
| graph_transfer:261 | `GraphTransfer\selection` | profile: lmx, value: byte | profile (first input; 2 inputs) | first input; several inputs | 0 | — |
| graph_transfer:265 | `GraphTransfer\selection\contains` | values: void, index: size_t | values (first input; 2 inputs) | first input; several inputs | 0 | — |
| graph_transfer:37 | `GraphTransfer\session` | scratch: KernelArena, source: KernelArena, destination: KernelArena, profile: lmx | scratch (first input; 4 inputs) | first input; several inputs | 39 | graph_transfer 38, reparent 1 |
| graph_transfer:242 | `GraphTransfer\targets` | context: lmx, target: byte | context (first input; 2 inputs) | first input; several inputs | 18 | graph_transfer 18 |
| manager:1 | `Manager` | Init: signature, Pair: signature, Take: signature, Count: signature, Step: signature, Round: signature | Init (first input; 6 inputs) | first input; several inputs | 186 | manager 153, manager_running 19, running_lane 12, settle 1 |
| manager:8 | `Manager\API` | init: @Manager\control, add: @Manager\pair, remove: @Manager\pair, take: @Manager\reference, count: @Manager\members, step: @Manager\cycle, round: @Manager\round | init (first input; 7 inputs) | first input; several inputs | 2 | manager 2 |
| manager:53 | `Manager\binding` | item: lmx, owner: lmx | item (first input; 2 inputs) | first input; several inputs | 12 | manager 12 |
| manager:44 | `Manager\control` | item: lmx | item | the one input the group holds | 5 | manager 4, manager_running 1 |
| manager:27 | `Manager\creation` | arena: KernelArena, owner: lmx | arena (first input; 2 inputs) | first input; several inputs | 16 | manager 15, thread.lm2 1 |
| manager:116 | `Manager\cycle` | item: lmx, now: ulong | item (first input; 2 inputs) | first input; several inputs | 20 | manager 20 |
| manager:162 | `Manager\dispatch` | item: lmx, ticks: uint, now: ulong | item (first input; 3 inputs) | first input; several inputs | 8 | manager 7, settle 1 |
| manager:108 | `Manager\members` | item: lmx | item | the one input the group holds | 5 | manager 4, manager_running 1 |
| manager:67 | `Manager\pair` | item: lmx, schedule: lmx | item (first input; 2 inputs) | first input; several inputs | 26 | manager 24, manager_running 2 |
| manager:91 | `Manager\reference` | item: lmx | item | the one input the group holds | 16 | manager 15, manager_running 1 |
| manager:142 | `Manager\round` | item: lmx, ticks: uint, now: ulong | item (first input; 3 inputs) | first input; several inputs | 14 | manager 14 |
| manager:16 | `Manager\status` | ok: int, invalid: int, empty: int | status | constant set: name kept; the set is named for its kind | — | — |
| manager:20 | `Manager\value` | item: lmx | item | the one input the group holds | 14 | manager 12, manager_running 2 |
| manager_running:1 | `RunningManager` | — | (decide) | no inputs: name after the owner data (decide) | 46 | manager_running 46 |
| manager_running:2 | `RunningManager\API` | init: @Manager\control, add: @Manager\pair, remove: @Manager\pair, take: @Manager\reference, count: @Manager\members, step: @Manager\cycle, round: @Manager\round | init (first input; 7 inputs) | first input; several inputs | 1 | manager_running 1 |
| manager_running:10 | `RunningManager\control` | item: lmx | item | the one input the group holds | 5 | manager_running 5 |
| manager_running:19 | `RunningManager\control\close` | fields: ManagerFields, owner: lmx, index: size_t | fields (first input; 3 inputs) | first input; several inputs | 0 | — |
| manager_running:52 | `RunningManager\cycle` | item: lmx, now: ulong | item (first input; 2 inputs) | first input; several inputs | 20 | manager_running 20 |
| manager_running:47 | `RunningManager\members` | item: lmx | item | the one input the group holds | 2 | manager_running 2 |
| manager_running:34 | `RunningManager\pair` | item: lmx, schedule: lmx | item (first input; 2 inputs) | first input; several inputs | 6 | manager_running 6 |
| manager_running:42 | `RunningManager\reference` | item: lmx | item | the one input the group holds | 2 | manager_running 2 |
| manager_running:76 | `RunningManager\round` | item: lmx, ticks: uint, now: ulong | item (first input; 3 inputs) | first input; several inputs | 10 | manager_running 10 |
| orphan:1 | `Orphan` | — | (decide) | no inputs: name after the owner data (decide) | 38 | orphan 36, executor 2 |
| orphan:51 | `Orphan\adoption` | ledger: lmx, child: lmx, registry: lmx, now: ulong, limit: ulong | ledger (first input; 5 inputs) | first input; several inputs | 0 | — |
| orphan:58 | `Orphan\adoption\adopt` | fields: OrphanFields, thread: ThreadFields, owner: lmx, previous: lmx, arena: KernelArena, child_arena: KernelArena, registered: int, schedule: lmx, outcome: int, manager: lmx | fields (first input; 10 inputs) | first input; several inputs | 0 | — |
| orphan:29 | `Orphan\counters` | ledger: lmx | ledger | the one input the group holds | 0 | — |
| orphan:32 | `Orphan\counters\count` | fields: OrphanFields, owner: lmx, index: size_t, total: size_t | fields (first input; 4 inputs) | first input; several inputs | 0 | — |
| orphan:46 | `Orphan\counters\reclaimed` | fields: OrphanFields | fields | the one input the group holds | 0 | — |
| orphan:6 | `Orphan\creation` | arena: KernelArena, owner: lmx | arena (first input; 2 inputs) | first input; several inputs | 16 | orphan 15, executor 1 |
| orphan:130 | `Orphan\cycle` | ledger: lmx, now: ulong | ledger (first input; 2 inputs) | first input; several inputs | 0 | — |
| orphan:134 | `Orphan\cycle\maintain` | fields: OrphanFields, owner: lmx, index: size_t | fields (first input; 3 inputs) | first input; several inputs | 0 | — |
| orphan:161 | `Orphan\owner` | ledger: lmx | ledger | the one input the group holds | 14 | orphan 13, executor 1 |
| orphan:97 | `Orphan\reclamation` | ledger: lmx, child: lmx | ledger (first input; 2 inputs) | first input; several inputs | 0 | — |
| orphan:101 | `Orphan\reclamation\reclaim` | fields: OrphanFields, thread: ThreadFields, schedule: lmx, arena: KernelArena, registry: lmx, owner: lmx | fields (first input; 6 inputs) | first input; several inputs | 0 | — |
| orphan:2 | `Orphan\status` | ok: int, invalid: int, owner_refused: int | status | constant set: name kept; the set is named for its kind | — | — |
| orphan:22 | `Orphan\value` | ledger: lmx | ledger | the one input the group holds | 5 | orphan 5 |
| ownership:1 | `Ownership` | — | (decide) | no inputs: name after the owner data (decide) | 267 | ownership 209, mail.lm2 8, post 7, child 6 |
| ownership:125 | `Ownership\absents` | destination: void, source: void | destination (first input; 2 inputs) | first input; several inputs | 14 | ownership 14 |
| ownership:83 | `Ownership\chains` | destination: void, source: void | destination (first input; 2 inputs) | first input; several inputs | 17 | ownership 17 |
| ownership:6 | `Ownership\pair` | destination: KernelArena, source: KernelArena | destination (first input; 2 inputs) | first input; several inputs | 92 | ownership 86, post 2, mail.lm2 2, child 1 |
| ownership:111 | `Ownership\reserves` | destination: void, source: void | destination (first input; 2 inputs) | first input; several inputs | 14 | ownership 14 |
| ownership:97 | `Ownership\retained` | destination: void, source: void | destination (first input; 2 inputs) | first input; several inputs | 13 | ownership 13 |
| ownership:2 | `Ownership\status` | ok: int, invalid: int, refused: int | status | constant set: name kept; the set is named for its kind | — | — |
| post:4 | `Post` | Accept: signature, Take: signature, Count: signature, Close: signature | Accept (first input; 4 inputs) | first input; several inputs | 982 | post 849, mail.lm2 75, thread_mail 32, deliver 12 |
| post:18 | `Post\API` | accept: @Post\interface_accept, take: @Post\interface_take, count: @Post\interface_count, close: @Post\owned | accept (first input; 4 inputs) | first input; several inputs | 1 | post 1 |
| post:217 | `Post\admission` | arena: KernelArena, target: lmx | arena (first input; 2 inputs) | first input; several inputs | 7 | post 7 |
| post:348 | `Post\completion` | arena: KernelArena, target: lmx | arena (first input; 2 inputs) | first input; several inputs | 8 | post 8 |
| post:421 | `Post\counts` | box: lmx | box | the one input the group holds | 32 | mail.lm2 17, post 14, deliver 1 |
| post:469 | `Post\cursor` | arena: KernelArena, box: lmx | arena (first input; 2 inputs) | first input; several inputs | 19 | post 16, deliver 1, thread_mail 1, mail.lm2 1 |
| post:513 | `Post\cursor_owned` | arena: KernelArena, cursor: lmx | arena (first input; 2 inputs) | first input; several inputs | 76 | post 74, thread_mail 1, mail.lm2 1 |
| post:664 | `Post\cursor_relay` | source_arena: KernelArena, cursor: lmx, destination_arena: KernelArena, destination: lmx | source_arena (first input; 4 inputs) | first input; several inputs | 15 | post 14, deliver 1 |
| post:568 | `Post\cursor_state` | cursor: lmx | cursor | the one input the group holds | 16 | post 7, deliver 5, thread_mail 3, mail.lm2 1 |
| post:487 | `Post\cursor_value` | cursor: lmx | cursor | the one input the group holds | 35 | post 29, mail.lm2 4, deliver 1, thread_mail 1 |
| post:680 | `Post\interface_accept` | arena: KernelArena, box: lmx, target: lmx, queue: int | arena (first input; 4 inputs) | first input; several inputs | 9 | post 9 |
| post:702 | `Post\interface_count` | box: lmx, queue: int | box (first input; 2 inputs) | first input; several inputs | 8 | post 7, thread_mail 1 |
| post:692 | `Post\interface_take` | box: lmx, queue: int | box (first input; 2 inputs) | first input; several inputs | 5 | post 5 |
| post:10 | `Post\lane` | inbox: int, outbox: int, staged: int | lane | constant set: name kept; the set is named for its kind | — | — |
| post:143 | `Post\monitor` | box: lmx | box | the one input the group holds | 51 | post 51 |
| post:580 | `Post\monitor_pair` | source: lmx, destination: lmx | source (first input; 2 inputs) | first input; several inputs | 42 | post 42 |
| post:267 | `Post\nodes` | arena: KernelArena, box: lmx | arena (first input; 2 inputs) | first input; several inputs | 21 | post 21 |
| post:290 | `Post\outgoing` | arena: KernelArena, box: lmx, target: lmx | arena (first input; 3 inputs) | first input; several inputs | 28 | post 24, mail.lm2 3, thread_mail 1 |
| post:57 | `Post\owned` | arena: KernelArena, box: lmx | arena (first input; 2 inputs) | first input; several inputs | 72 | post 68, thread.lm2 3, thread_mail 1 |
| post:355 | `Post\raw` | box: lmx | box | the one input the group holds | 23 | post 21, mail.lm2 1, thread_mail 1 |
| post:377 | `Post\raw\api` | fields: PostFields | fields | the one input the group holds | 0 | — |
| post:318 | `Post\receive` | arena: KernelArena, box: lmx | arena (first input; 2 inputs) | first input; several inputs | 41 | post 34, mail.lm2 6, thread_mail 1 |
| post:23 | `Post\reference` | box: lmx | box | the one input the group holds | 26 | post 24, mail.lm2 2 |
| post:612 | `Post\relay` | source_arena: KernelArena, source: lmx, destination_arena: KernelArena, destination: lmx, index: size_t | source_arena (first input; 5 inputs) | first input; several inputs | 75 | post 75 |
| post:179 | `Post\ring` | box: lmx | box | the one input the group holds | 46 | post 46 |
| post:120 | `Post\ring_shape` | arena: KernelArena, parent: lmx, count: size_t | arena (first input; 3 inputs) | first input; several inputs | 23 | post 23 |
| post:441 | `Post\snapshot` | arena: KernelArena, box: lmx, parent: lmx | arena (first input; 3 inputs) | first input; several inputs | 30 | post 28, collection 1, mail.lm2 1 |
| post:5 | `Post\status` | ok: int, invalid: int, refused: int, full: int | status | constant set: name kept; the set is named for its kind | — | — |
| post:227 | `Post\transfer` | arena: KernelArena, box: lmx, target: lmx, donor: KernelArena | arena (first input; 4 inputs) | first input; several inputs | 52 | post 47, mail.lm2 3, service 1, thread_mail 1 |
| process_deadline:5 | `ProcessDeadline` | Entry: signature | Entry | the one input the group holds | 142 | process_deadline 142 |
| process_deadline:7 | `ProcessDeadline\bound` | arena: KernelArena, deadline: size_t | arena (first input; 2 inputs) | first input; several inputs | 86 | process_deadline 86 |
| process_deadline:136 | `ProcessDeadline\execution` | payload: void | payload | the one input the group holds | 24 | process_deadline 24 |
| process_deadline:129 | `ProcessDeadline\fatal` | — | (decide) | no inputs: name after the owner data (decide) | 2 | process_deadline 2 |
| process_deadline:93 | `ProcessDeadline\value` | item: lmx | item | the one input the group holds | 30 | process_deadline 30 |
| reparent:3 | `Reparent` | — | (decide) | no inputs: name after the owner data (decide) | 580 | reparent 579, thread.lm2 1 |
| reparent:34 | `Reparent\ancestry` | child: lmx, proposed: lmx | child (first input; 2 inputs) | first input; several inputs | 27 | reparent 27 |
| reparent:74 | `Reparent\context` | scratch: KernelArena, moved: lmx, proposed: lmx, home: KernelArena, view: KernelArena, external: int | scratch (first input; 6 inputs) | first input; several inputs | 46 | reparent 46 |
| reparent:204 | `Reparent\edge` | context: lmx, subject: lmx, todo: lmx, value: byte, place: void | context (first input; 5 inputs) | first input; several inputs | 46 | reparent 46 |
| reparent:167 | `Reparent\edit` | context: lmx, owner: KernelArena, place: void, before: byte | context (first input; 4 inputs) | first input; several inputs | 48 | reparent 48 |
| reparent:455 | `Reparent\external` | child: lmx | child | the one input the group holds | 0 | — |
| reparent:458 | `Reparent\external\preflight` | home: KernelArena | home | the one input the group holds | 0 | — |
| reparent:461 | `Reparent\external\prepare` | home: KernelArena | home | the one input the group holds | 0 | — |
| reparent:243 | `Reparent\graph` | context: lmx, subject: lmx | context (first input; 2 inputs) | first input; several inputs | 82 | reparent 82 |
| reparent:20 | `Reparent\list` | arena: KernelArena, items: lmx, value: void | arena (first input; 3 inputs) | first input; several inputs | 14 | reparent 14 |
| reparent:464 | `Reparent\message` | arena: KernelArena, item: lmx, view: KernelArena | arena (first input; 3 inputs) | first input; several inputs | 0 | — |
| reparent:469 | `Reparent\message\preflight` | — | (decide) | no inputs: name after the owner data (decide) | 0 | — |
| reparent:471 | `Reparent\message\prepare` | — | (decide) | no inputs: name after the owner data (decide) | 0 | — |
| reparent:413 | `Reparent\operation` | home: KernelArena, moved: lmx, view: KernelArena, proposed: lmx, external: int, prepare: int | home (first input; 6 inputs) | first input; several inputs | 37 | reparent 37 |
| reparent:115 | `Reparent\ownership` | context: lmx, item: lmx, value: byte | context (first input; 3 inputs) | first input; several inputs | 27 | reparent 27 |
| reparent:445 | `Reparent\pair` | child: lmx, proposed: lmx | child (first input; 2 inputs) | first input; several inputs | 6 | reparent 5, thread.lm2 1 |
| reparent:452 | `Reparent\pair\prepare` | home: KernelArena | home | the one input the group holds | 0 | — |
| reparent:388 | `Reparent\preparation` | context: lmx | context | the one input the group holds | 30 | reparent 30 |
| reparent:297 | `Reparent\scan` | context: lmx | context | the one input the group holds | 32 | reparent 32 |
| reparent:8 | `Reparent\search` | items: lmx, value: void | items (first input; 2 inputs) | first input; several inputs | 9 | reparent 9 |
| reparent:139 | `Reparent\selected` | context: lmx, owner: KernelArena, branch: lmx | context (first input; 3 inputs) | first input; several inputs | 34 | reparent 34 |
| reparent:326 | `Reparent\staged` | context: lmx, arena: KernelArena, transfer: lmx | context (first input; 3 inputs) | first input; several inputs | 64 | reparent 64 |
| reparent:4 | `Reparent\status` | ok: int, invalid: int, owner_refused: int | status | constant set: name kept; the set is named for its kind | — | — |
| reparent:104 | `Reparent\subject` | context: lmx, item: lmx | context (first input; 2 inputs) | first input; several inputs | 10 | reparent 10 |
| reparent:58 | `Reparent\visibility` | owner: KernelArena, subject: lmx, moved: lmx, proposed: lmx | owner (first input; 4 inputs) | first input; several inputs | 11 | reparent 11 |
| retention:4 | `Retention` | — | (decide) | no inputs: name after the owner data (decide) | 392 | retention 362, reparent 9, graph_transfer 6, names.lm2 3 |
| retention:5 | `Retention\bytes` | arena: KernelArena, address: byte, count: size_t | arena (first input; 3 inputs) | first input; several inputs | 9 | retention 6, reparent 3 |
| retention:49 | `Retention\canonical` | arena: KernelArena, value: byte | arena (first input; 2 inputs) | first input; several inputs | 11 | retention 8, graph_transfer 2, reparent 1 |
| retention:119 | `Retention\closure` | scratch: KernelArena, owner: KernelArena, branch: lmx | scratch (first input; 3 inputs) | first input; several inputs | 94 | retention 94 |
| retention:12 | `Retention\descriptor` | owner: KernelArena, value: byte | owner (first input; 2 inputs) | first input; several inputs | 45 | retention 40, reparent 2, graph_transfer 1, message.lm2 1 |
| retention:106 | `Retention\enqueue` | scratch: KernelArena, owner: KernelArena, records: lmx, value: byte | scratch (first input; 4 inputs) | first input; several inputs | 19 | retention 19 |
| retention:230 | `Retention\origin` | owner: KernelArena, value: byte | owner (first input; 2 inputs) | first input; several inputs | 14 | retention 13, reparent 1 |
| retention:181 | `Retention\pointer` | scratch: KernelArena, owner: KernelArena, records: lmx, pointers: lmx, target: byte | scratch (first input; 5 inputs) | first input; several inputs | 20 | retention 20 |
| retention:246 | `Retention\profile` | owner: KernelArena, selection: lmx, value: byte | owner (first input; 3 inputs) | first input; several inputs | 0 | — |
| retention:251 | `Retention\profile\contains` | roots: KernelRootFields, selected: void, index: size_t | roots (first input; 3 inputs) | first input; several inputs | 0 | — |
| retention:200 | `Retention\provenance` | owner: KernelArena, value: byte | owner (first input; 2 inputs) | first input; several inputs | 29 | retention 29 |
| retention:291 | `Retention\publication` | arena: KernelArena, branch: lmx, records: lmx | arena (first input; 3 inputs) | first input; several inputs | 45 | retention 45 |
| retention:267 | `Retention\qualified` | arena: KernelArena, branch: lmx | arena (first input; 2 inputs) | first input; several inputs | 31 | retention 28, memory.lm2 2, reparent 1 |
| retention:224 | `Retention\record` | owner: KernelArena, value: byte | owner (first input; 2 inputs) | first input; several inputs | 17 | graph_transfer 3, names.lm2 3, arrays.lm2 2, graph.lm2 2 |
| retention:76 | `Retention\visit` | scratch: KernelArena, records: lmx, value: byte, description: lmx, count: size_t | scratch (first input; 5 inputs) | first input; several inputs | 38 | retention 38 |
| running_lane:1 | `RunningLane` | — | (decide) | no inputs: name after the owner data (decide) | 46 | running_lane 41, manager_running 2, executor 1, settle 1 |
| running_lane:44 | `RunningLane\execution` | payload: void | payload | the one input the group holds | 13 | running_lane 13 |
| running_lane:23 | `RunningLane\owned` | arena: KernelArena, schedule: lmx | arena (first input; 2 inputs) | first input; several inputs | 17 | running_lane 16, manager_running 1 |
| running_lane:2 | `RunningLane\value` | schedule: lmx | schedule | the one input the group holds | 16 | running_lane 12, executor 1, settle 1, manager_running 1 |
| running_work:3 | `RunningWork` | Call: signature, Bridge: signature | Call (first input; 2 inputs) | first input; several inputs | 125 | running_work 121, running_lane 4 |
| running_work:6 | `RunningWork\arguments` | argument: void | argument | the one input the group holds | 0 | — |
| running_work:71 | `RunningWork\creation` | arena: KernelArena, entry: @RunningWork\arguments, argument: void | arena (first input; 3 inputs) | first input; several inputs | 51 | running_work 50, running_lane 1 |
| running_work:125 | `RunningWork\execution` | payload: void | payload | the one input the group holds | 19 | running_work 19 |
| running_work:9 | `RunningWork\value` | item: lmx | item | the one input the group holds | 53 | running_work 50, running_lane 3 |
| running_work:64 | `RunningWork\value\result` | fields: RunningWorkFields | fields | the one input the group holds | 0 | — |
| running_work:119 | `RunningWork\work` | arena: KernelArena, entry: @RunningWork\arguments | arena (first input; 2 inputs) | first input; several inputs | 2 | running_work 2 |
| schedule:1 | `Schedule` | — | (decide) | no inputs: name after the owner data (decide) | 74 | schedule 55, running_lane 7, thread.lm2 6, manager 4 |
| schedule:6 | `Schedule\creation` | arena: KernelArena, owner: lmx, limit: ulong | arena (first input; 3 inputs) | first input; several inputs | 28 | schedule 27, thread.lm2 1 |
| schedule:55 | `Schedule\current` | item: lmx | item | the one input the group holds | 4 | schedule 3, running_lane 1 |
| schedule:36 | `Schedule\cycle` | item: lmx, now: ulong | item (first input; 2 inputs) | first input; several inputs | 16 | schedule 14, manager 1, running_lane 1 |
| schedule:2 | `Schedule\state` | idle: int, waiting: int, overdue: int | state | constant set: name kept; the set is named for its kind | — | — |
| schedule:29 | `Schedule\value` | item: lmx | item | the one input the group holds | 20 | schedule 7, running_lane 4, thread.lm2 4, manager 3 |
| service:4 | `Service` | — | (decide) | no inputs: name after the owner data (decide) | 341 | service 274, mail.lm2 51, executor 6, settle 4 |
| service:236 | `Service\absent` | letter_arena: KernelArena | letter_arena | the one input the group holds | 5 | service 5 |
| service:46 | `Service\allocation` | arena: KernelArena, service: lmx, need: size_t | arena (first input; 3 inputs) | first input; several inputs | 26 | service 26 |
| service:36 | `Service\comparison` | left: void, right: void | left (first input; 2 inputs) | first input; several inputs | 5 | service 5 |
| service:243 | `Service\delivery` | service: lmx, address: void, letter: lmx, letter_arena: KernelArena | service (first input; 4 inputs) | first input; several inputs | 25 | service 22, mail.lm2 2, executor_mail 1 |
| service:140 | `Service\key` | service: lmx, address: void | service (first input; 2 inputs) | first input; several inputs | 27 | service 22, mail.lm2 4, deliver 1 |
| service:117 | `Service\point` | service: lmx, address: void | service (first input; 2 inputs) | first input; several inputs | 24 | service 24 |
| service:96 | `Service\population` | service: lmx | service | the one input the group holds | 9 | mail.lm2 6, service 3 |
| service:104 | `Service\position` | service: lmx, index: size_t | service (first input; 2 inputs) | first input; several inputs | 0 | — |
| service:108 | `Service\position\at` | fields: ServiceFields, entries: lmx, slots: void, row: lmx, entry: ServiceEntryFields | fields (first input; 5 inputs) | first input; several inputs | 0 | — |
| service:11 | `Service\reference` | service: lmx | service | the one input the group holds | 13 | service 12, deliver 1 |
| service:164 | `Service\registration` | arena: KernelArena, service: lmx, target: lmx, target_arena: KernelArena | arena (first input; 4 inputs) | first input; several inputs | 67 | service 56, mail.lm2 7, settle 3, child 1 |
| service:5 | `Service\status` | ok: int, invalid: int, full: int, duplicate: int, missing: int | status | constant set: name kept; the set is named for its kind | — | — |
| service:75 | `Service\value` | service: lmx | service | the one input the group holds | 21 | service 14, mail.lm2 5, executor 2 |
| settle:1 | `Settle` | — | (decide) | no inputs: name after the owner data (decide) | 175 | settle 167, thread.lm2 7, executor 1 |
| settle:14 | `Settle\closing` | item: lmx, arena: KernelArena, deadline: size_t | item (first input; 3 inputs) | first input; several inputs | 40 | settle 38, executor 1, thread.lm2 1 |
| settle:114 | `Settle\cycle` | item: lmx, arena: KernelArena, now: ulong | item (first input; 3 inputs) | first input; several inputs | 30 | settle 29, thread.lm2 1 |
| settle:58 | `Settle\pair` | parent: lmx, parent_arena: KernelArena, child: lmx, now: ulong | parent (first input; 4 inputs) | first input; several inputs | 69 | settle 69 |
| settle:2 | `Settle\status` | ok: int, invalid: int, deferred: int | status | constant set: name kept; the set is named for its kind | — | — |
| settle:6 | `Settle\value` | item: lmx | item | the one input the group holds | 10 | settle 5, thread.lm2 5 |
| thread_mail:1 | `ThreadMail` | Accept: signature, Take: signature, Count: signature, Close: signature, ReceiveAdmit: signature | Accept (first input; 5 inputs) | first input; several inputs | 132 | thread_mail 96, mail.lm2 19, executor 4, child 2 |
| thread_mail:7 | `ThreadMail\API` | accept: @ThreadMail\incoming, take: @ThreadMail\outgoing, count: @ThreadMail\population, close: @ThreadMail\owned | accept (first input; 4 inputs) | first input; several inputs | 0 | — |
| thread_mail:79 | `ThreadMail\admission` | arena: KernelArena, payload: lmx, model: lmx, answer: int | arena (first input; 4 inputs) | first input; several inputs | 0 | — |
| thread_mail:134 | `ThreadMail\decision` | no: int, yes: int, unknown: int | decision | constant set: name kept; the set is named for its kind | — | — |
| thread_mail:70 | `ThreadMail\graph` | item: lmx | item | the one input the group holds | 5 | thread_mail 4, mail.lm2 1 |
| thread_mail:12 | `ThreadMail\incoming` | arena: KernelArena, item: lmx, target: lmx, donor: KernelArena, queue: int | arena (first input; 5 inputs) | first input; several inputs | 22 | thread_mail 17, mail.lm2 2, deliver 1, executor_mail 1 |
| thread_mail:31 | `ThreadMail\outgoing` | item: lmx, queue: int | item (first input; 2 inputs) | first input; several inputs | 20 | thread_mail 13, mail.lm2 6, executor_mail.lm2 1 |
| thread_mail:57 | `ThreadMail\owned` | arena: KernelArena, item: lmx | arena (first input; 2 inputs) | first input; several inputs | 23 | thread_mail 8, executor 4, mail.lm2 3, child 2 |
| thread_mail:132 | `ThreadMail\payload` | position: size_t | payload | constant set: name kept; the set is named for its kind | — | — |
| thread_mail:48 | `ThreadMail\population` | item: lmx, queue: int | item (first input; 2 inputs) | first input; several inputs | 10 | thread_mail 6, mail.lm2 4 |
| thread_mail:85 | `ThreadMail\receiving` | arena: KernelArena, item: lmx, model: lmx, admit: @ThreadMail\admission, result: void | arena (first input; 5 inputs) | first input; several inputs | 45 | thread_mail 44, mail.lm2 1 |
| thread_tls:1 | `tls` | lmx_thread_current: void | lmx_thread_current | the one input the group holds | 0 | — |
| turn:1 | `Turn` | — | (decide) | no inputs: name after the owner data (decide) | 52 | turn 44, thread.lm2 8 |
| turn:12 | `Turn\boundary` | item: lmx, now: ulong, body_status: int | item (first input; 3 inputs) | first input; several inputs | 47 | turn 39, thread.lm2 8 |
| turn:2 | `Turn\outcome` | item: lmx | item | the one input the group holds | 5 | turn 5 |

## 4. X2 — вложенные помощники (правило 0.3)

**Статус раздела: предварительный.** Кандидаты — 80 групп из `helpers.json`. Вердикты и номера строк `ref` взяты из снимка каталога 17:08; номера `ref` — идентификаторы того снимка и при пересборке каталога изменятся. **Вердикты пересчитать с каталогом при фиксе, на устоявшемся дереве.**

Колонки: `only caller group` — соседняя группа, которую `helpers.json` называет единственным вызывающим; `outside refs` — число внешних ссылок снимка 17:08 (вызывающий вне группы); `refs cited` — номера строк `ref` снимка, на которые опирается вердикт; `own DATA read` — места группы, которые читает её тело (остаются объявленными в ней); `enclosing-frame reads` — места объемлющего фрейма, которые читает тело группы (во всех 80 строках — нет).

**Итог по вердиктам (снимок 17:08):** «вложить» — 39; «оставить верхним уровнем» — 32; «ссылок в снимке нет» — 8 (`Reparent\message`, `ExecutorMail\characters`, `ExecutorMail\admission`, `ExecutorMail\output`, `Orphan\reclamation`, `Orphan\cycle`, `Clock\wide`, `Clock\elapsed`); «нет внешнего вызывающего, только внутренние ссылки» — 1 (`Executor\terminal`, 37 внутренних ссылок, ни одной внешней). Для 8 кандидатов без ссылок `helpers.json` называет соседнюю группу, которую снимок не подтверждает: вердикт не выносится, это расхождение записано.

**Проверка «объемлющих входов».** Для каждого кандидата в снимке проверено, читает ли тело группы место объемлющей группы. Для всех 80 — нет. Вложение не требует передачи входов сверху.

**Вывод о вложении.** Вложение «в S» означает: группа становится подгруппой единственного вызывающего соседа. Кандидат с двумя вызывающими или внешней ссылкой остаётся верхним уровнем (колонка `verdict`).

| module | group | only caller group | outside refs | refs cited | verdict | own DATA read | enclosing-frame reads |
| --- | --- | --- | --- | --- | --- | --- | --- |
| post | `Post\nodes` | outgoing | 1 | 4515 | nest into Post\outgoing | arena, box | none |
| post | `Post\outgoing` | interface_accept | 5 | 5013 | keep top-level: callers in Post\interface_accept; outside caller ref 7957 | arena, box, target | none |
| post | `Post\receive` | raw | 8 | 4587 | keep top-level: callers in Post\raw; outside caller ref 7972 | arena, box | none |
| post | `Post\raw` | interface_take | 4 | 5020 | keep top-level: callers in Post\interface_take; outside caller ref 9228 | box | none |
| post | `Post\counts` | interface_count | 21 | 5028 | keep top-level: callers in Post\interface_count; outside caller ref 1919 | box | none |
| post | `Post\monitor_pair` | relay | 5 | 4902, 4915, 4931, 4942 | nest into Post\relay | destination, source | none |
| post | `Post\relay` | cursor_relay | 1 | 4995 | nest into Post\cursor_relay | destination, destination_arena, index, source, source_arena | none |
| post | `Post\interface_accept` | API | 1 | 5038 | keep top-level: outside caller; outside caller ref 5038 | arena, box, queue, target | none |
| post | `Post\interface_take` | API | 1 | 5039 | keep top-level: outside caller; outside caller ref 5039 | box, queue | none |
| post | `Post\interface_count` | API | 2 | 5040 | keep top-level: outside caller; outside caller ref 5040 | box, queue | none |
| collection | `Collection\creation` | owner | 1 | 941 | nest into Collection\owner | arena, scratch | none |
| collection | `Collection\structure` | record | 1 | 1194 | nest into Collection\record | family, item, state | none |
| collection | `Collection\mail` | roots | 1 | 1322 | nest into Collection\roots | box, state | none |
| collection | `Collection\retained` | roots | 1 | 1313 | nest into Collection\roots | head, state | none |
| collection | `Collection\work` | state | 1 | 1659 | nest into Collection\state | state | none |
| collection | `Collection\weak` | state | 5 | 1662, 1668, 1671, 1665 | nest into Collection\state | head, state | none |
| collection | `Collection\pruning` | state | 5 | 1688, 1691, 1694, 1697 | nest into Collection\state | head, state | none |
| reparent | `Reparent\ancestry` | operation | 1 | 6075 | nest into Reparent\operation | child, proposed | none |
| reparent | `Reparent\visibility` | edge | 1 | 5764 | nest into Reparent\edge | moved, owner, proposed, subject | none |
| reparent | `Reparent\ownership` | edge | 1 | 5729 | nest into Reparent\edge | context, item, value | none |
| reparent | `Reparent\selected` | edge | 1 | 5770 | nest into Reparent\edge | branch, context, owner | none |
| reparent | `Reparent\edit` | edge | 1 | 5775 | nest into Reparent\edge | before, context, owner, place | none |
| reparent | `Reparent\graph` | scan | 1 | 5901 | nest into Reparent\scan | context, subject | none |
| reparent | `Reparent\staged` | preparation | 1 | 6048 | nest into Reparent\preparation | arena, context, transfer | none |
| reparent | `Reparent\preparation` | operation | 1 | 6102 | nest into Reparent\operation | context | none |
| reparent | `Reparent\pair` | staged | 1 | 7701 | keep top-level: outside caller; outside caller ref 7701 | child, proposed | none |
| reparent | `Reparent\message` | graph | 0 | — | no catalogue reference rows (no resolved ref to the group) | — | none |
| graph_transfer | `GraphTransfer\implementation` | record | 1 | 2911 | nest into GraphTransfer\record | body, context, copied | none |
| graph_transfer | `GraphTransfer\targets` | record | 2 | 2900, 2936 | nest into GraphTransfer\record | context, target | none |
| graph_transfer | `GraphTransfer\repair` | request | 2 | 3087 | keep top-level: callers in GraphTransfer\request; outside caller ref 5947 | context | none |
| graph_transfer | `GraphTransfer\pointer_place` | repair | 2 | 2996, 3026 | nest into GraphTransfer\repair | context, destination, source | none |
| retention | `Retention\closure` | qualified | 1 | 6456 | nest into Retention\qualified | branch, owner, scratch | none |
| retention | `Retention\publication` | qualified | 1 | 6463 | nest into Retention\qualified | arena, branch, records | none |
| executor | `Executor\cleanup` | configuration | 11 | 2064, 2075, 2082, 2091 | nest into Executor\configuration | arena, canonical, parent_arena | none |
| executor | `Executor\terminal` | owner | 0 | — | no caller outside the group in the catalogue (only internal references) | deadline, item | none |
| executor_mail | `ExecutorMail\arguments` | settings | 1 | 2426 | nest into ExecutorMail\settings | arena, argc, argv, environment, sender | none |
| executor_mail | `ExecutorMail\characters` | admission | 0 | — | no catalogue reference rows (no resolved ref to the group) | — | none |
| executor_mail | `ExecutorMail\admission` | host | 0 | — | no catalogue reference rows (no resolved ref to the group) | — | none |
| executor_mail | `ExecutorMail\output` | host | 0 | — | no catalogue reference rows (no resolved ref to the group) | — | none |
| service | `Service\arena` | absent | 5 | 2086 | keep top-level: outside caller; outside caller ref 2086 | arena | none |
| service | `Service\comparison` | point | 1 | 6965 | nest into Service\point | left, right | none |
| service | `Service\allocation` | registration | 1 | 7049 | nest into Service\registration | arena, need, service | none |
| service | `Service\absent` | delivery | 3 | 7134, 7141, 7147 | nest into Service\delivery | letter_arena | none |
| deliver | `Deliver\route` | hop | 3 | 9714 | keep top-level: outside caller; outside caller ref 9714 | destination, postman | none |
| deliver | `Deliver\service` | reference | 3 | 9682 | keep top-level: outside caller; outside caller ref 9682 | arena, postman, registry | none |
| deliver | `Deliver\service_query` | API | 2 | 1999 | keep top-level: outside caller; outside caller ref 1999 | address, service | none |
| deliver | `Deliver\transport` | API | 4 | 1998 | keep top-level: outside caller; outside caller ref 1998 | donor, letter, service | none |
| deliver | `Deliver\service_call` | API | 4 | 2000 | keep top-level: outside caller; outside caller ref 2000 | service | none |
| ownership | `Ownership\chains` | pair | 4 | 3960, 3963, 3966, 3969 | nest into Ownership\pair | destination, source | none |
| ownership | `Ownership\retained` | pair | 1 | 3996 | nest into Ownership\pair | destination, source | none |
| ownership | `Ownership\reserves` | pair | 1 | 3972 | nest into Ownership\pair | destination, source | none |
| ownership | `Ownership\absents` | pair | 1 | 3975 | nest into Ownership\pair | destination, source | none |
| ownership | `Ownership\arena` | pair | 54 | 3942 | keep top-level: callers in Ownership\pair; outside caller ref 528 | arena | none |
| child | `Child\source` | reservation | 2 | 759 | keep top-level: callers in Child\reservation; outside caller ref 10394 | child_arena, graph, limit, profile, source_arena | none |
| orphan | `Orphan\reclamation` | cycle | 0 | — | no catalogue reference rows (no resolved ref to the group) | — | none |
| orphan | `Orphan\cycle` | adoption | 0 | — | no catalogue reference rows (no resolved ref to the group) | — | none |
| manager | `Manager\binding` | pair | 1 | 3158 | nest into Manager\pair | item, owner | none |
| manager | `Manager\pair` | API | 4 | 3270 | keep top-level: outside caller; outside caller ref 3270 | item, schedule | none |
| manager | `Manager\round` | API | 1 | 3275 | keep top-level: outside caller; outside caller ref 3275 | item, now, ticks | none |
| manager_running | `RunningManager\control` | API | 1 | 3341 | keep top-level: outside caller; outside caller ref 3341 | item | none |
| manager_running | `RunningManager\pair` | API | 2 | 3342 | keep top-level: outside caller; outside caller ref 3342 | item, schedule | none |
| manager_running | `RunningManager\reference` | API | 1 | 3344 | keep top-level: outside caller; outside caller ref 3344 | item | none |
| manager_running | `RunningManager\round` | API | 1 | 3347 | keep top-level: outside caller; outside caller ref 3347 | item, now, ticks | none |
| process_deadline | `ProcessDeadline\fatal` | execution | 2 | 5183, 5194 | nest into ProcessDeadline\execution | — | none |
| settle | `Settle\pair` | cycle | 1 | 7354 | nest into Settle\cycle | child, now, parent, parent_arena | none |
| running_work | `RunningWork\value` | creation | 4 | 6640 | keep top-level: callers in RunningWork\creation; outside caller ref 6523 | item | none |
| running_work | `RunningWork\creation` | work | 2 | 6699 | keep top-level: callers in RunningWork\work; outside caller ref 6553 | arena, argument, entry | none |
| thread_mail | `ThreadMail\incoming` | API | 6 | 1895 | keep top-level: outside caller; outside caller ref 1895 | arena, donor, item, queue, target | none |
| thread_mail | `ThreadMail\population` | API | 5 | 8076 | keep top-level: outside caller; outside caller ref 8076 | item, queue | none |
| thread_mail | `ThreadMail\owned` | API | 16 | 841 | keep top-level: outside caller; outside caller ref 841 | arena, item | none |
| thread_mail | `ThreadMail\graph` | receiving | 1 | 9476 | keep top-level: outside caller; outside caller ref 9476 | item | none |
| thread_mail | `ThreadMail\payload` | receiving | 2 | 8035, 8044 | nest into ThreadMail\receiving | — | none |
| thread_mail | `ThreadMail\decision` | receiving | 2 | 8046, 8058 | nest into ThreadMail\receiving | — | none |
| checkpoint | `Checkpoint\point` | pair | 6 | 705 | keep top-level: outside caller; outside caller ref 705 | arena, point | none |
| turn | `Turn\outcome` | boundary | 1 | 8090 | nest into Turn\boundary | item | none |
| clock | `Clock\wide` | since | 0 | — | no catalogue reference rows (no resolved ref to the group) | — | none |
| clock | `Clock\word` | deadline | 3 | 910 | keep top-level: callers in Clock\deadline; outside caller ref 5047 | — | none |
| clock | `Clock\elapsed` | since | 0 | — | no catalogue reference rows (no resolved ref to the group) | — | none |
| clock | `Clock\deadline` | waiting | 1 | 911 | nest into Clock\waiting | deadline, now | none |
| execution_roots | `ExecutionRoots\token` | record | 4 | 2307 | keep top-level: outside caller; outside caller ref 2307 | arena, token | none |

## 5. Г-1 — построчная сверка с прежними файлами

### 5.1 Сводка по модулям

Счёт — по объявлениям прежних файлов (`fn`, `sub`, `struct`, глобальные константы) и по их местам в новых модулях. `carried` — то же поведение, новое имя допустимо; `changed` — поведение различается (перечень отличий в подразделе); `moved` — перенесено в другой модуль; `merged` — объединено с другим элементом; `not carried` — не перенесено, с причиной в подразделе. Вердикт — по модулю.

| Субагент (подраздел) | Новые модули | Прежний файл (blob-строки) | Элементов | carried | changed | moved | merged | not carried | Вердикт | Отсутствующие части (кратко) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 (5.2.1) | post | `lmx_post.lm2` (824 строки) | 26 | 6 | 14 | 1 | 2 | 3 | changed | узел-пул и его освобождение при закрытии; отказ при открытии возвращает FULL вместо INVALID |
| A1 (5.2.1) | thread_mail (часть из `lmx_thread`) | `lmx_thread.lm2` | 7 | 2 | 4 | 1 | 0 | 0 | changed | см. расхождение с A9 ниже |
| A2 (5.2.2) | collection, execution_roots | `lmx_gc.lm2` (67), `lmx_gc_graph.lm2` (673) | 25 | 0 | 13 | 2 | 0 | 10 | changed | активационная цепочка, места вызова, пространства графа, обход и кадры графа, фиксированная точка impl и очистка; ограничение глубины стало бюджетом списка |
| A3 (5.2.3) | reparent | `lmx_reparent.lm2` (1296) | 34 | 1 | 12 | 2 | 2 | 17 | changed | зависимости закрытия, повтор профиля, семантический квалификатор (открыт в PORTING) |
| A4 (5.2.4) | graph_transfer, retention | `lmx_graph_copy_owned.lm2` (4900), `lmx_reparent.lm2` (retention-часть) | 36 + 14 | 0 | 22 + 13 | 11 | 14 + 1 | 79 | changed | проверки охвата пролётов и профиля, кадр, сигнатура, проверки обходимого значения |
| A5 (5.2.5) | executor, executor_mail | `lmx_root.lm2` (1449) | 48 | 3 | 12 | 1 | 4 | 28 | changed | семейство отчётов (7 функций), `hung`, восемь доступов, сеттеры сроков закрытия, обёртка `create`, тексты отказов запуска, `before_turn`, `body_status` |
| A6 (5.2.6) | service, manager, orphan | `lmx_service.lm2` (277), `lmx_manager.lm2` (135), `lmx_orphan.lm2` (186) | 36 | 12 | 13 | 0 | 7 | 4 | changed | нет утраченных операций; изменены все три модуля |
| A7 (5.2.7) | ownership, child, checkpoint | `lmx_arena.lm2` (1166), `lmx_child.lm2` (189) | 19 | 0 | 10 | 0 | 3 | 6 | changed | сверка ссылочных меток, откат, блокировка донора, таблицы реализаций и строк типа при присоединении |
| A8 (5.2.8) | manager_running, running_lane, running_work, schedule, turn | `lmx_manager_running.lm2` (243), `lmx_manager_running_lane.lm2` (124), `lmx_schedule.lm2` (36), `lmx_turn.lm2` (102) | 41 | 6 | 18 | 1 | 4 | 12 | changed | ветка win32 (нет ни в одном модуле черновика); флаги конца хода; тождество `lmx_turn_cycle_reading` |
| A9 (5.2.9) | thread_tls, thread_mail (локальная часть) | `lmx_thread.lm2` (1134) | 7 + 1 | 2 | 5 | 1 | 0 | 39 (по обоим модулям) | changed | ассортимент TLS-ячейки: `@void` вместо `LmxThread@`, пять записей в `thread.lm2` вместо двух |
| A10 (5.2.10) | settle, process_deadline, clock | `lmx_settle.lm2` (190), `lmx_process_deadline.lm2` (15), `lmx_platform.lm2` (225, нативные строки срока), `lmx_clock.lm2` (38) | 10 + 4 + 11 + 8 | 3 + 0 + 0 + 8 | 4 + 4 + 5 + 0 | 0 + 0 + 2 + 0 | 0 | 3 + 0 + 4 + 0 | changed (`clock` — carried полностью) | ветка Windows (`lmx_platform`, `lmx_process_deadline`), `CLOSED`/`LIVED` не используются прежним файлом |
| A11 (5.2.11) | deliver | `dev/l2src_sandbox/lmx_deliver.lm1` (72 строки; заголовок из `decl_deliver`) | 10 | 6 | 3 | 0 | 0 | 1 | partial (routing donor) | тестов и вызывающих `Deliver\` нет: 20 проверок self-test не перенесены |

**Расхождение A1 и A9 по `thread_mail`.** Оба субагента сравнивали одни и те же 7 элементов с разных сторон. A1 взял почтовые части `lmx_thread` и насчитал `moved` 1; A9 взял локальную часть и насчитал `changed` 5 при `moved` 0. Какой счёт верен, решает Опус; в таблицах каждого субагента его обоснование.

**Вердикты по модулям.** `carried` целиком — только `clock` (8 из 8). `deliver` — partial (прежний donor не был в реестре, см. 5.3). Остальные 23 модуля — `changed`, поэтому «перенос подтверждён» нигде не выполнен полностью: замены в основном изменяют поведение (условия, порядок шагов, коды ошибок, границы). Подробные отличия — в подразделах.

**Отсутствующие места, которые стоит назвать отдельно.** Нет новой обители для: активационной цепочки и мест вызова (`collection`, A2), ветки Windows во всех модулях запуска (A8, A10), семейства отчётов (`executor`, A5), `Deliver\` self-test (A11). Эти пункты — для решения Опуса, как и план В2 (платформа).

### 5.2 Таблицы субагентов

Ниже — полный текст сверки каждого субагента (таблица по каждому элементу прежнего файла, перечень отличий и вердикт по модулю). Заголовки перенесены на уровень ниже.

#### 5.2.1 A1 — post, thread_mail

#### A1: former lmx_post.lm2 against kernel-draft post.lm2 and thread_mail.lm2

Request OPUS-PLAN-FIRST-G-20261206-H2 v2, item 1. Read-only: inputs are read from HEAD with git show; no tracked file, index or branch was changed. The static catalogue was not queried; new locations are source line numbers of the files named.

##### Inputs

| role | path at HEAD | lines |
|---|---|---|
| former file (assigned) | selfbuild/src/l2src/lmx_post.lm2 | 824 |
| former constants and record types it uses | seed/base/src/l2src/lmx_post.h.lm1 | 221 |
| new module | lmx-dev/kernel-draft/kernel/post.lm2 | 713 |
| new module | lmx-dev/kernel-draft/kernel/thread_mail.lm2 | 137 |
| new record layouts (cited range 149-176) | lmx-dev/kernel-draft/kernel/layout.lm2 | cited only |
| porting map (cited rows 127-161) | lmx-dev/kernel-draft/PORTING.md | 328 |
| ledger row (source = lmx_post.lm2) | lmx-dev/kernel-draft/module-ledger.json | row read |

Other former files, read only where lmx_post.lm2 points to them:
- selfbuild/src/l2src/lmx_thread.lm2 (1133 lines): mail API 125-149 and 495-533; receive and mail prims 1041-1133. The former post header (lmx_post.lm2 lines 335-336) says the thread mail API delegates here.
- seed/base/src/l2src/lmx_implements.h.lm1 lines 100-105: values of LMX_IMPLEMENTS_NO/YES/UNKNOWN.

Porting map rows used: 151 (lmx_post_accept_transfer, take_owned, publish/discard, cursor to post.lm2), 152 (service), 153 (deliver hop to deliver.lm2), 161 (mailbox snapshot to collection.lm2), 129-131 (the three Message flags are relaxed atomics). No porting-map row names lmx_thread_mail_*; the ledger lists thread_mail as a proposed component of selfbuild/src/l2src/lmx_thread.lm2.

Notes:
- The assignment says 825 lines; the file has 824 (wc -l and cat -n agree).
- Former callers of the mailbox API (not compared): lmx_root.lm2 54-57, 188, 192, 558, 571, 973, 1008-1009; lmx_turn.lm2 50, 53; lmx_service.lm2 235; lmx_gc.lm2 31 (snapshot consumer, expects out/count); l2_driver.lm2 3012.
- Former file: 26 top-level callables (22 fn, 4 sub); no top-level globals. Lines 1-7 are includes and predefs.

##### Table 1: former lmx_post.lm2 items

| former item | kind | former line | new home (post.lm2) | status | note |
|---|---|---|---|---|---|
| lmx_post_inbox_data | fn | 57 | merged: `fields\inbox` + `inbox\storage` read in each method | merged | NULL test moved into callers |
| lmx_post_inbox_cap | fn | 68 | merged: `inbox\length` | merged | array length replaces cap word |
| lmx_post_inbox_set_data | sub | 77 | not carried: LMX field stores (79, 104, 213) | not carried | replaced by LMX field assignment |
| lmx_post_inbox_set_len | sub | 89 | not carried | not carried | no separate len word |
| lmx_post_inbox_set_cap | sub | 101 | not carried | not carried | capacity is the array length |
| lmx_post_monitor_enter | fn | 112 | monitor\enter 146-165 | changed | D1 |
| lmx_post_monitor_leave | fn | 135 | monitor\leave 166-178 | carried | same owner/depth/release order and codes |
| lmx_post_inbox_grow | fn | 156 | ring\grow 182-216 | changed | D2 |
| lmx_post_snapshot_inbox | fn | 209 | snapshot\inbox 441-468 | changed | D3 |
| lmx_post_admits | fn | 252 | admission\check 217-226 | changed | D4 |
| lmx_post_new_node | fn | 266 | nodes\take 271-289 | changed | D5 |
| lmx_post_init | fn | 280 | arena\create 33-56; owned\open 61-80; ring_shape 120-142 | changed | D6 |
| lmx_post_api | fn | 337 | raw\api 377-381; API table 18-22 | carried | returns the table pointer |
| lmx_post_accept | fn | 351 | interface_accept 686-691 to transfer\accept 233-266 (inbox), outgoing\stage 295-317 (outbox) | changed | D7 |
| lmx_post_accept_transfer | fn | 416 | transfer\accept 233-266 | carried | same checks, order, slot writes, counts (D8: none) |
| lmx_post_take_inbox | fn | 471 | receive\take 322-347 | changed | D9 |
| lmx_post_take_owned | fn | 528 | no mailbox-level counterpart; thread_mail outgoing\take 35-47 | moved | lane dispatch moved to the thread; arena now from the Thread (T3) |
| lmx_post_take | fn | 536 | raw\inbox 358-359 (via interface_take 692-701); raw\outbox 360-376 | carried | no difference found |
| lmx_post_count | fn | 564 | counts 421-440; interface_count 702-713 | carried | no difference found |
| lmx_post_publish | fn | 586 | box\publish 385-404 | changed | D11 |
| lmx_post_discard | fn | 610 | box\discard 405-420 | carried | no difference found |
| lmx_post_close | fn | 632 | owned\close 81-119 | changed | D12 |
| lmx_post_cursor_open | fn | 693 | cursor\open 473-486 | changed | D13 |
| lmx_post_cursor_next | fn | 705 | cursor_value\next 490-512 | changed | D14 (record guard only) |
| lmx_post_cursor_take | fn | 738 | cursor_owned\take 517-567 | changed | D15 |
| lmx_post_cursor_close | sub | 815 | cursor_state\close 571-579 | changed | D16 |
| predefs and includes | directive | 1-7 | include string.h, stdint.h (new 1-2) | not carried | no malloc/calloc/free left in post.lm2 |

##### Table 2: header declarations used by the former file (seed/base/src/l2src/lmx_post.h.lm1 and layout.lm2)

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| LMX_POST_OK, INVALID, REFUSED, FULL (0, 1, 2, 3) | define | 5-8 | Post\status 4-9 (ok 0, invalid 1, refused 2, full 3) | carried | same values |
| LMX_POST_INBOX, OUTBOX, STAGED (0, 1, 2) | define | by name | Post\lane 10-13 (inbox 0, outbox 1, staged 2) | carried | same values |
| LMX_POST_NODE_CHUNK (32) | define | 22 | none | not carried | no pool; node records are arena rows |
| LMX_POST_INBOX_MIN_CAPACITY (2) | define | 27 | literal 2U in owned\open 74 | carried | same starting ring |
| struct LmxPost | struct | by name | layout.lm2 149-165 PostFields | changed | `nodes` (LmxPool) dropped; `inbox_arena` added |
| struct LmxPostLink | struct | by name | layout.lm2 169-171 PostLinkFields | carried | target, next |
| struct LmxPostInboxSlot | struct | by name | layout.lm2 166-168 PostInboxSlotFields | carried | target, source_arena |
| struct LmxPostInboxSlotArray / DynamicArray | struct | by name | none (ring is a RuntimeRecords array) | not carried | replaced |
| struct LmxPostCursor | struct | by name | layout.lm2 172-176 PostCursorFields | carried | box, index, has_current, open |
| LmxPostApi (4 fn pointers) | struct | by name | Post API table 18-22 | carried | same four names and argument lists |
| prototype comment: init/close need quiescence | comment | by name | none | not carried | precondition text not stated in post.lm2 |

##### Table 3: thread_mail.lm2 items and their former counterparts (lmx_thread.lm2, outside the assigned file)

| former item | kind | former line | new home (thread_mail.lm2) | status | note |
|---|---|---|---|---|---|
| thread mail_api table, lmx_thread_mail_api | table, fn | lmx_thread.lm2 132-135, 145-149 | ThreadMail API 7-11 | changed | T1 (accept gains donor) |
| lmx_thread_mail_accept | fn | lmx_thread.lm2 498-502 | incoming.accept 19-30 | changed | T2 |
| lmx_thread_mail_take | fn | lmx_thread.lm2 504-511 | outgoing.take 35-47 | changed | T3 |
| lmx_thread_mail_count | fn | lmx_thread.lm2 513-517 | population.count 52-56 | carried | same |
| lmx_thread_mail_close | fn | lmx_thread.lm2 519-533 | owned.close 61-69 | carried | same guard and order |
| lmx_walk_mail_take | fn (walk prim) | lmx_thread.lm2 1045-1059 | graph.take 73-78 | moved | T4 |
| lmx_walk_receive_if | fn (walk prim) | lmx_thread.lm2 1065-1133 | receiving.select 92-131 | changed | T5 |
| call lmx_implements_admit_receiving_templates | call | lmx_thread.lm2 1115 | ReceiveAdmit type 79-84 (injected) | changed | T6 |
| literal 1U graph position | const | lmx_thread.lm2 1110 | payload 132-133 | carried | named constant |
| LMX_IMPLEMENTS_NO/YES/UNKNOWN (0, 1, 2) | define | lmx_implements.h.lm1 100-105 | decision 134-137 | carried | same values, new names |

##### Table 4: new items in post.lm2 with no former counterpart in lmx_post.lm2

| new item | kind | new line | former counterpart | status | note |
|---|---|---|---|---|---|
| monitor_pair enter/leave | group | 580-611 | none | new-only | locks two mailboxes, lower address first |
| relay send | group | 612-663 | none in lmx_post.lm2 | new-only | moves one inbox entry to another mailbox; porting map 153 names deliver.lm2 for the hop (not compared) |
| cursor_relay send | group | 664-679 | none | new-only | relay from a cursor; not compared |
| ring_shape create | group | 120-142 | calloc in lmx_post_init (former 289) | new-only | replaces the malloc'd ring |
| interface_accept / take / count | group | 680-713 | former API fn pointers (former 326-329) | new-only | lane dispatch as its own groups |
| completion received | group | 348-354 | inline code in former 520-522 and 807-809 | new-only | factors the success write out of take (D9) |

##### Behaviour differences: post.lm2

- D1 monitor enter: former 115-131 vs new 146-157. New refuses thread id 0 (150-152); former accepts it (117). The former comment (53-54) says the id is never 0, so this only matters if that promise breaks. New refuses depth overflow with FULL (153-155); former increments without a check (119). The id source changes from lmx_manager_running_thread_id (117) to Platform\thread\id (150).
- D2 inbox grow: former 156-203 (free of old ring at 196) vs new 182-216. New never releases the old ring; it stays in the private arena until the mailbox closes. Former MIN-capacity branch (172-173) is absent; new uses only the step rule (190-192), which gives 2 from length 1, and new refuses count above length (188). Length 0 is refused by accept first, so the MIN branch is not reachable.
- D3 snapshot: former 209-249 (malloc of size_t array 234; out/count arguments 215-218, 246-247) vs new 441-468 (LMX array in the given parent arena 454, returned as value). Allocation failure gives FULL in former (235-237) and 0 in new (455-457). A missing backing gives INVALID in former when count is nonzero (222-224) and OK when count is 0; new gives 0 in both cases (451-453).
- D4 admission: former 252-260 (domain_kind(arena, target) = MSG_RECORD, 256-258) vs new 221-226 (Arena\value\owns(arena, target) and Message\value\is_message, 222 and 224). New refuses arena = 0 explicitly (222); former passes it to lmx_domain_kind unchecked. Equivalence depends on Arena\value\owns and Message\value\is_message, which are outside this comparison.
- D5 new node: former 266-277 (free list 270-274; pool take 275) vs new 271-289 (free list 272-280; record at 281 created in the arena named by the caller, parent box). Failure is 0 in both; new reports it as FULL in outgoing.stage (304-305). The node's storage changes from the mailbox pool to an arena record.
- D6 init: former 280-331 (caller-owned box; pool open 321; ring calloc 289; INVALID on each failure, 307, 322-325) vs new arena\create 33-56 and owned\open 61-80 (private arena 66-68, graph/owner 69-73, ring 74-77; FULL on each failure at 68, 73, 77). Failure code changes INVALID to FULL. New refuses an already open box with INVALID (63); former has no such test. The pool-field clearing (315-320) has no counterpart.
- D7 accept: former 351-409 vs new interface_accept 686-691, transfer.accept 233-266 (inbox), outgoing.stage 295-317 (outbox). (a) inbox with target NULL: former REFUSED (admits, 254-255, reached at 360-361); new INVALID (transfer.accept 234). (b) inbox with arena NULL: former passes NULL into lmx_domain_kind (256) unchecked; new INVALID (234). (c) outbox: new refuses staged-count overflow with FULL (301-302); former has no such test.
- D8 accept_transfer: no behaviour difference found (former 416-461, new 233-266). Same argument checks, same donor/arena admission choice, same grow call and slot writes. Only the length test replaces the cap test (245 for former 436), which no path makes different.
- D9 take inbox: former 471-525 vs new receive.take 322-347 and completion 348-354. (a) donor: former calls lmx_graph_close on the donor's graph_metadata only (505-507); new calls Ownership\arena\release(donor) (339) and ignores its result. (b) success write: former tests MSG_RECORD kind and type (520) and stores plainly (522); new tests is_message and not is_thread (352) and stores with a relaxed atomic (354), as the porting map (129-131) says for the three flags. (c) attach renamed: lmx_arena_attach (500) to Ownership\pair\attach (336); the refusal test is the same.
- D11 publish: former 586-603 (count addition unchecked, 598) vs new 385-404 (FULL before any write when the outbox count would wrap, 391-392).
- D12 close: former 632-686 vs new owned.close 81-119. (a) arena NULL: new INVALID (83-84); former does not test it. (b) former checks each donor's blocks before release (lmx_arena_blocks_can_move, 655-658); new has no preflight, it releases directly (95). (c) former releases node chunks (lmx_pool_release, 668); new releases no nodes, so node records stay in the arena passed to stage until that arena closes. (d) former frees the ring with free (669); new releases the private arena (102), and a failure there returns INVALID after the entries are already cleared, with inbox still set.
- D13 cursor open: former 693-702 (caller storage; NULL gives INVALID, 694-695; OK, 701) vs new 473-486 (allocates a PostCursorFields record in arena, 476; returns the record or 0, 477-478 and 485). Failure is 0, not a status; the arena is not tested for NULL (474).
- D14 cursor next: former 705-735 vs new 490-512. New refuses a cursor record of the wrong length (491) and returns 0. The rest is in the same order (lock 495, index advance 499-500, bounds 501, read 505-509, has_current 510, unlock 511).
- D15 cursor take: former 738-812 vs new 517-567. Donor release differs as in D9 (former graph_close 775-777; new release 539). Success predicate and atomic store differ as in D9 (former 807-809; new completion 566). Compaction (782-791 vs 543-552) and tail clear (793-796 vs 553-557) are the same.
- D16 cursor close: former 815-824 is a sub with no status and a no-op on NULL (816-817); new 571-579 returns invalid for NULL or a wrong-length record (572-573) and OK otherwise.

##### Behaviour differences: thread_mail.lm2

- T1 API: former mail_api accept has (arena, t, target, lane) (lmx_thread.lm2 498); new ThreadMail API accept is incoming (arena, item, target, donor, queue) (thread_mail.lm2 13-17). The donor argument is new.
- T2 incoming.accept: former 498-501 (NULL thread or mailbox gives INVALID, 499-500; then lmx_post_accept, 501) vs new 19-30. (a) inbox: new calls Post transfer.accept with donor (24-25); former cannot pass a donor through the thread API. With donor NULL the result matches the former inbox path. (b) outbox: new refuses a foreign donor with REFUSED (27-28); the former outbox path has no donor and no such refusal.
- T3 outgoing.take: former 504-511 (slot NULL gives 0, 507-508; then take_owned with t->slot->arena, 510) vs new 35-47 (arena from Thread\storage\arena(item), 39; arena 0 gives 0 for both lanes, 40-41). (a) former lets a donor-less inbox letter through with arena 0, because lmx_post_take_inbox refuses only a nonzero donor (lmx_post.lm2 497-503); new returns 0. (b) outbox: former never uses the arena; new refuses outbox takes when the arena is 0.
- T4 graph.take (walk prim): former 1045-1059 (out NULL gives 1, 1047-1048; nargs nonzero gives 1, 1050-1051; thread from lmx_thread_current, 1053; empty gives 0, 1054-1055) vs new 70-78 (thread is the item argument, 74; no argument checks; NULL gives 0, 76-77). The walk-level argument checks are not in the new module.
- T5 receiving.select: former 1061-1133 vs new 92-131. (a) cursor: former is a stack cursor (1070-1071, 1094-1097); open failure gives 1 (1098-1099); new is an arena record (102) and open failure gives FULL (103-104). (b) filter: former lmx_range_classify(arena, graph) = STRUCT (1109); new is the type family of the graph's type = structure (113-115), plus graph length greater than position (112). (c) payload: former lmx_arena_ref_value(graph, 1U) nonzero (1110-1111); new Records\value\read(graph, position) nonzero (116-117). (d) admission: former calls lmx_implements_admit_receiving_templates directly (1115); new calls the caller-supplied ReceiveAdmit (119). (e) admission failure: former passes its status only when not LMX_WALK_OK (1116-1118); new returns any nonzero status (120-122). (f) take failure: former returns 1 (1122-1123); new returns invalid (126-127). (g) argument checks: former refs/nargs (1081-1082) and arena/model (1086-1087); new result, arena, model and admit (93-97); refs/nargs are not in the module. (h) no mailbox and end of letters both give OK in former (1090-1091, 1103-1105) and new (98-100, 107-109): same. Cursor closes on every exit in both.
- T6 admission type: ReceiveAdmit (79-84) has no body in thread_mail.lm2; the implementation is supplied by the caller. This is the source of the change in T5 (d).
- T7 values: LMX_IMPLEMENTS_NO/YES/UNKNOWN are 0/1/2 (lmx_implements.h.lm1 100-105); decision.no/yes/unknown are 0/1/2 (135-137). Unknown is taken in both (former 1119 tests != NO; new 123 tests != no).

##### Verdicts

- post.lm2: changed. Of 26 former callables: carried 6 (monitor_leave, api, accept_transfer, take, count, discard); changed 14 (monitor_enter, inbox_grow, snapshot_inbox, admits, new_node, init, accept, take_inbox, publish, close, cursor_open, cursor_next, cursor_take, cursor_close); merged 2 (inbox_data, inbox_cap); moved 1 (take_owned); not carried 3 (inbox_set_data, set_len, set_cap). Header-level: carried 7, changed 1 (LmxPost), not carried 3 (NODE_CHUNK, the slot array/dynamic array types, the quiescence comment). Missing parts: the node pool and its release at close (chunk registration, pool take and release); the blocks preflight in close (former 655-658); the quiescence precondition text. New-only groups are listed in Table 4.
- thread_mail.lm2: changed. Counterparts in lmx_thread.lm2 (outside the assigned file): 7 former items: carried 2 (count, close), changed 4 (mail_api table, accept, take, receive_if), moved 1 (walk mail take), not carried 0. Behaviour changes: donor on accept and a foreign-donor refusal on outbox (T1, T2); arena-0 refusal on take (T3); selective-receive predicate, injected admission and status mapping (T5). Missing parts: none of the former thread mail functions lacks a new home; the composition of the ThreadMail table into the Thread (former lmx_thread_init 126-135) is not in thread_mail.lm2.

##### Five most important differences

1. Node storage: the pool chunks and their release at close are gone; staged and outbox nodes are arena records freed only with that arena (post.lm2 281, 303; close 81-119 vs former 275, 668).
2. Donor release on take: new releases the whole donor arena with Ownership\arena\release (post.lm2 339, 539); former only closed the donor's graph metadata (lmx_post.lm2 505-507, 774-777).
3. Take with arena 0: thread_mail.lm2 39-41 returns nothing for either lane; former lmx_thread.lm2 507-510 passed the slot arena through and let donor-less inbox letters out (lmx_post.lm2 497-503).
4. Selective receive: admission is a caller-injected callback and the filter and payload predicates changed (thread_mail.lm2 79-84, 112-122 vs lmx_thread.lm2 1109-1118).
5. Inbox ring: growth no longer frees the old ring (post.lm2 198-216, no release; former 196), and open/create failures report FULL where the former reported INVALID (post.lm2 68, 73, 77 vs former 305-325).

#### 5.2.2 A2 — collection, execution_roots

#### A2: former lmx_gc.lm2 and lmx_gc_graph.lm2 against kernel-draft collection.lm2 and execution_roots.lm2

Task: OPUS-PLAN-FIRST-G-20261206-H2 v2, item 1, read-only comparison. All inputs read from git HEAD.
Coding rules (0.2 to 0.4, CORE 7, array storage) are not evaluated here.

##### Inputs

| role | path | lines (wc -l) |
|---|---|---|
| former | selfbuild/src/l2src/lmx_gc.lm2 | 67 |
| former | dev/pointer_forms/sonnet/s5/src/l2src/lmx_gc_graph.lm2 | 673 |
| new | lmx-dev/kernel-draft/kernel/collection.lm2 | 568 |
| new | lmx-dev/kernel-draft/kernel/execution_roots.lm2 | 44 |
| map | lmx-dev/kernel-draft/PORTING.md | 328 (row at 161; section "Checkpoint, collector и корни исполнения" at 191-232; removal rule at 327) |
| ledger | lmx-dev/kernel-draft/module-ledger.json | 3485 (rows for both former files) |
| context | lmx-dev/kernel-draft/kernel/layout.lm2 | KernelRootFields 15-41, KernelChunk 59-63, KernelArena 64-69, ThreadFields 114-137, PostFields 149-165, CollectionFields 227-234 |
| context | lmx-dev/kernel-draft/kernel/post.lm2 | owned open 61-80 (ring created in arena create, line 54), snapshot 441-468 |
| context | lmx-dev/kernel-draft/kernel/runtime_records.lm2 | array create 27-38 (element = Types\owner\pointer) |
| context | lmx-dev/kernel-draft/kernel/types.lm2 | type rows in the canonical root, lines 134 and 474 |
| context | lmx-dev/kernel-draft/HANDOFF.md | Collection row line 79; implements OPEN lines 74 and 78 |
| constants | seed/base/src/l2src/lmx_gc.h.lm1 | 58-66: OK 0, INVALID 1, PARTIAL 2, DEPTH 64 |
| catalogue | build2/lmx_dev/catalogue/catalogue.sqlite (read-only) | decl groups of files 166 and 168; spot-checked line numbers equal HEAD |

Notes on the inputs:
- The assignment says lmx_gc.lm2 has 68 lines. wc -l gives 67 and the last numbered line is 67 (end: lmx_gc_collect).
- Ledger rows: lmx_gc.lm2 proposes [collection], PARTIAL, MAPPED. lmx_gc_graph.lm2 proposes [collection, execution_roots], PARTIAL, MAPPED.
- PORTING line 327 states that pools, working graphs, binding side tables and procedural fn/sub are replaced at once. Several former rows below are "not carried" for that reason.

##### Module 1: lmx_gc.lm2 to collection.lm2

Rows marked "step" are parts of a former item that have a different home. Former line numbers refer to lmx_gc.lm2.

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_gc_mark | fn (arena, t) unsigned | 7-54 | Collection\roots\mark 269-308; Collection\owner\collect 31 | changed | returns 0 or 1, not the generation; root set re-split (rows below) |
| lmx_gc_collect | fn (arena, t) int | 56-67 | Collection\owner\collect 10-36 | changed | canonical no-op; scratch arena per pass; thread optional |
| step: arena or t zero | check | 8-9, 57-58 | owner\collect 11-12, 18-19 | changed | thread 0 accepted; a non-zero thread is validated (is_thread, owned) |
| step: gen = generation_next, 0 returns 0 | check | 10-12 | none | not carried | no generation in KernelArena (layout 64-69); liveness is per-pass sets (creation 41-67) |
| step: mark thread record t | mark | 13 | roots\mark 287 (queue thread) | moved | reached by structure\scan 226-264 |
| step: message = thread message, mark it | mark | 14-16 | none named | moved | Message prefix is storage of the thread record (layout 114-117); same scan |
| step: mark t\mail | mark | 17 | roots\mark 291-298 | changed | uses roots\thread (own thread), not argument t |
| step: mark t\slot | mark | 18 | none named | moved | ThreadFields.slot (layout 114-137); structure scan |
| step: mark t\children | mark | 19, 45-50 | none named | moved | children are a pointer Array (runtime_records 32-37, thread 160); each element queued at structure\scan 257-263 |
| step: mark message\graph | mark | 20-21 | none named | moved | graph is a Message prefix word; structure scan |
| step: mail nodes pool | pool | 23-26 | Collection\mail\mark 328-330 | changed | PostFields has no nodes pool (layout 149-165); outbox, outbox_tail, staged, staged_tail, free_nodes, api queued |
| step: inbox snapshot | snapshot | 29-31 | roots\mark 299-301 | changed | Post\snapshot\inbox into scratch; of the own thread's mailbox |
| step: inbox INVALID note | status | 32-33 | roots\mark 300-301 | changed | returns 1 |
| step: inbox values mark | mark | 35-38 | roots\mark 302-307 | carried | each letter queued and drained |
| step: free snapshot | free | 40 | owner\collect 34-35 | moved | snapshot lives in scratch, released with it |
| step: status not OK, return 0 | return | 51-53 | roots\mark 274-290 (return 1); owner\collect 32-33 | changed | early return at first failure |
| step: arena simple, return OK | check | 59-60 | none | not carried | no simple flag in KernelArena (layout 64-69); canonical arena returns 0 instead (owner\collect 13-17) |
| step: gen 0, return PARTIAL, no sweep | return | 61-63 | owner\collect 31-33 | changed | no sweep kept; failure code 1, not 2 |
| step: sweep failure, return INVALID | return | 64-65 | Collection\state\finish 524-568 via owner\collect 33 | changed | finish returns 1 |
| step: return OK | return | 66 | owner\collect 34-36 | changed | a scratch release failure after the sweep returns 1 |

##### Module 2: lmx_gc_graph.lm2 to collection.lm2 and execution_roots.lm2

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_gc_note | fn (int a, int b) int | 29-33 | none (early returns) | not carried | worst-status accumulator; roots\mark and owner\collect return at the first failure |
| lmx_gc_leaf_payload | fn | 37-42 | none | not carried | leaf payload kinds (DESIGN-LEAF-WRITER 11.1); no "leaf" in kernel-draft |
| lmx_gc_leaf_address | fn | 45-47 | none | not carried | same as leaf_payload |
| lmx_gc_leaf_header | fn | 50-52 | none | not carried | same as leaf_payload |
| lmx_gc_scalar | fn | 56-80 | record\scan 218-219; structure\scan 233-245 | moved | classification by Types owner family; unknown family returns 1 (220) |
| lmx_gc_word | fn | 84-90 | record\scan 213-215 (pointer family); queue\push 165-175 | moved | pointer family only; values outside the arena are ignored |
| lmx_gc_value | fn (LmxWalkValue) | 94-108 | none | not carried | Value ABI fields (present, kind, scalar_abi, model, references, referent) have no counterpart; typed records instead |
| lmx_gc_cells | fn | 111-231 | record\scan 199-220; structure\scan 226-264; work\drain 392-404 | changed | walks the record reached by address, not every cell of a chunk (B-D1) |
| step: cells, SCRATCH kind skip | branch | 131-132 | none | not carried | no scratch pool kind; collector scratch is its own arena (owner\collect 20) |
| step: cells, dense element description edge | branch | 134-135 | structure\scan 238-240 | changed | description must be known (partial otherwise); not marked as an edge |
| step: cells, scalar chunk early return | branch | 136-137 | record\scan 218-219 | moved | family dispatch |
| step: cells, SOURCE_NAME skip | branch | 145-146 | weak\associations(slot_names) 535 | moved | weak table, fixed point |
| step: cells, FOREIGN profile and contexts | branch | 150-160 | none | not carried | no FOREIGN domain in layout or draft |
| step: cells, LEAF branch | branch | 162-172 | none | not carried | see leaf rows |
| step: cells, STRUCT and ARRAY parent and storage | branch | 173-180 | structure\scan 231, 247-263 | moved | parent queued; storage extent kept; element words queued |
| step: cells, POST skip | branch | 182-186 | mail\mark 313-331 | moved | Post walked explicitly |
| step: cells, pointer_read door | branch | 187-191 | record\scan 213-215 | not carried | pointer family read directly; no pointer_read callback |
| step: cells, value contexts | branch | 195-210 | none | not carried | no contexts on cells |
| step: cells, char pointer known | branch | 212-214 | none | not carried | no charptr kind in draft |
| step: cells, legacy word scan | branch | 216-223 | none | not carried | unknown family refused (collection 220) |
| lmx_gc_mark_value | fn | 234-264 | queue\push 165-175; record\shallow 180-198; record\scan 199-220; work\drain 392-404 | changed | depth bound (LMX_GC_DEPTH 64) removed; sealed handled by retained 336-379 (B-D2, B-D10) |
| lmx_gc_mark_pool | fn | 268-286 | mail\mark 328-330 (mail nodes part) | changed | mail nodes part becomes a list walk; the scratch-cell pool use has no home; PORTING 216 |
| lmx_gc_block_live | fn | 291-315 | finish chunk sweep 548-561 (set membership) | changed | no arena block list; no array inventory block (layout 64-69) |
| lmx_gc_block_dispose | sub | 317-328 | finish 559-560 | changed | no disposer callback; direct free of bytes and chunk |
| lmx_gc_value_live | fn | 336-348 | membership\live 130-137 | changed | sealed-is-live removed; prefix address also tried (133-134) |
| lmx_gc_mark_place_callables | fn | 354-405 | weak\declarations 445-466 | changed | value kept shallow, not marked deep (B-D3); budget read at 448, checked at 451 |
| lmx_gc_mark_native | fn | 409-425 | weak\associations(native) 426-444; pruning 489-504 | changed | linked list instead of table; dead rows pruned (B-D11) |
| lmx_gc_mark_metadata | fn | 427-457 | finish fixpoint 531-537 | changed | place and native parts moved into the fixpoint loop; impl part below |
| step: metadata, impl entries fixpoint | branch | 430-446 | none | not carried | no impl table in layout; lmx_implements.lm2 OPEN, NEEDS_MAP (ledger); HANDOFF 74, 78 |
| lmx_gc_values | fn | 461-469 | none | not carried | LmxWalkValue arrays of execution state; execution roots are single-value tokens |
| lmx_gc_refs | fn | 471-479 | structure\scan 257-263 (array elements only) | not carried | frame and root reference arrays have no home; pointer arrays moved |
| lmx_gc_walk_frame | fn | 481-517 | none | not carried | walk frame, work and context rows; ledger lmx_walk_values.lm2 OPEN, NEEDS_MAP; PORTING 327 |
| lmx_gc_graph_frames | fn | 519-543 | none | not carried | graph frame rows (work_open); ledger lmx_graph_run.lm2 OPEN, NEEDS_MAP; PORTING 327 |
| lmx_gc_mark_execution | fn | 547-624 | see sub-rows | changed | split by sub-root kind |
| step: execution, graph spaces | branch | 561-579 | none | not carried | no graph_metadata in KernelArena (layout 64-69); PORTING 327 |
| step: execution, activation chain | branch | 580-604 | none | not carried | no activation in layout or draft |
| step: execution, selected call places | branch | 605-608 | none | not carried | no call_places in layout or draft |
| step: execution, execution roots | branch | 609-623 | execution_roots 6-21 (retain), 26-44 (token release); roots\mark 287 | changed | one value per token; refs, held, place and scratch gone (B-D13) |
| lmx_gc_mark_types | fn | 628-640 | none | not carried | arena-local type rows; the draft keeps type rows in the canonical root (types.lm2 134, 474); local models OPEN (PORTING 91, 123) |
| lmx_gc_sweep | fn | 642-673 | Collection\state\finish 524-568 | changed | order: weak fixpoint, canonical gate, pruning, chunk sweep (B-D15) |
| step: sweep, gen 0 invalid | check | 645-646 | owner\collect 27-33 | changed | no generation |
| step: sweep, source names mark | step | 654-655 | weak\associations(slot_names) 535; pruning 543 | moved | failure returns 1 |
| step: sweep, impl prune | step | 669-671 | none | not carried | D-105 impl prune has no counterpart (implements OPEN) |

##### New items with no former counterpart in these two files

- collection.lm2: owner\collect scratch arena and canonical no-op (13-30); creation\create (41-67); set (68-81); append (82-95); span\find (101-113); memory\keep (119-124); description\known (142-160, canonical type rows under Gate); record\shallow alignment and type checks (183-198); mail\mark (313-331); retained\mark (336-379); metadata\keep (385-388); row\valid (410-421); weak\reserves (467-485); pruning (486-520); state\finish Gate (542, 567).
- execution_roots.lm2: record\retain (6-21, owned-value check 9-10); token\release (26-44).

##### Searched, not found in the new draft

Searched with git grep over lmx-dev/kernel-draft at HEAD, plus layout.lm2, PORTING.md and the ledger: activation, call_places, graph_metadata, simple, leaf (whole word), foreign, pointer_read, charptr, value_contexts, sealed, dispos, Disposer, generation, chunk mark. "impl" and "implements" occur only as OPEN text in HANDOFF.md (74, 78) and README.md (154). The arena field list has no blocks, arrays, impl, native_calls, type_rows_count, activation, call_places, graph_metadata or simple.

##### Behaviour differences, module 1 (lmx_gc.lm2 to collection.lm2)

- A-D1: lmx_gc.lm2 59-60 returns OK for a simple arena and otherwise collects any arena; collection.lm2 13-17 never collects the canonical arena (returns 0 with no work), and no simple flag exists.
- A-D2: lmx_gc.lm2 57-58 requires a thread (INVALID for t = 0); collection.lm2 18-19 accepts thread 0 and validates only a non-zero thread.
- A-D3: lmx_gc.lm2 17 and 23-38 use the argument thread's mailbox for the snapshot; collection.lm2 291-301 use roots\thread (the arena's own thread), and the argument is only queued as a record (287).
- A-D4: lmx_gc.lm2 63 returns PARTIAL (2) for a failed mark; collection.lm2 31-33 returns 1. The no-sweep rule is kept (collection 32).
- A-D5: lmx_gc.lm2 15-19 and 51-53 keep walking after a failure and report the first one; collection.lm2 274-290 return at the first failure. Final outcome is the same (no sweep).
- A-D6: lmx_gc.lm2 23-26 walk every chunk of the mailbox node pool; collection.lm2 328-330 walk the outbox, staged and free lists and api by queue, so only reached nodes keep their chunks.
- A-D7: lmx_gc.lm2 10-12 use a generation number, and graph 254-257 stamp chunk marks in the arena; the draft writes no stamp (KernelChunk has no mark field, layout 59-63) and keeps liveness in scratch sets (collection 401, 531-568).
- A-D8: collection.lm2 20-22 allocate a scratch arena (8192-byte chunks) per pass and return 1 if it fails; lmx_gc.lm2 allocates nothing.
- A-D9: lmx_gc.lm2 45-50 mark each child explicitly; collection.lm2 257-263 reach the children Array through the scan. Same set if the children are the Thread's storage words (not checked by name).

##### Behaviour differences, module 2 (lmx_gc_graph.lm2 to collection.lm2 and execution_roots.lm2)

- B-D1 (chunk granularity): graph 254-257, 263, 278-283 walk every cell of a reached chunk; collection 392-404 and 199-220 walk only records reached by address, with a visited set (401). Children of unreached cells in a live chunk are kept only by the former.
- B-D2 (depth and bounds): graph 240-241 return PARTIAL beyond LMX_GC_DEPTH 64 (seed lmx_gc.h.lm1:66); the draft has no depth check (iterative queue 165-175, 392-404) and uses a per-list budget of cells + 1 (51-57). The budget is read at 338, 429, 448, 470 and exhaustion returns 1 at 341, 432, 451, 473. Also set\contains (75-80) is a linear scan.
- B-D3 (declarations): graph 389 marks place_callable deeply through lmx_gc_mark_value. collection 460 keeps the declared value as a shallow record only, and 462-464 keep one word of the slot without queueing the value's children.
- B-D4 (weak key outside arena): graph 341-343 and 377-378 treat it as not live and continue; collection 436-437, 455-456, 477-478 return 1 (partial, no sweep) through span checks, and row\valid (410-421, called at 432, 451, 473) refuses items outside the arena (413).
- B-D5 (interior and unknown addresses): graph 251-253 keep the chunk and return OK for a non-cell address, and 242-245 return OK for an address outside every pool. collection 186-194 read the TYPE prefix first: partial if the prefix is outside the arena (186-187), the type is unknown (190-191) or misaligned (193-194).
- B-D6 (unknown family): graph 216-223 scan words for unknown cells; collection 220 returns 1 (partial).
- B-D7 (ranges outside the arena): graph 242-245 ignore them; collection memory\keep 122-124 return 1 when the range is not inside one chunk of this arena. This applies to Structure and Array storage (252), declaration slots (463), retained storage (370-375) and visit storage (375).
- B-D8 (Structure storage classification): graph 136-137 skip scalar pools, so their cells are not walked; collection 233-234 queue every storage word of a Structure as a pointer candidate, and only Array element families decide (238-243).
- B-D9 (dense element description): graph 134-135 mark the description as an edge; collection 238-240 require it to be known (partial otherwise) and do not queue it.
- B-D10 (sealed and retained): graph 248-249, 272-273, 306 and 344-345 treat sealed pools as live or skip them; collection 204-205 skip records in retained intervals and 336-379 keep the intervals by chunk membership, checking proof and visit rows (metadata\keep 385-388, row\valid 410-421). A bad proof or visit row gives partial.
- B-D11 (native table): graph 415-419 mark the descriptor when the code is live and never remove rows in this file; collection 436-441 queue the value when the key is live and pruning 489-504 (called at 545) removes dead rows.
- B-D12 (fixpoint progress): graph 392, 419, 443 use changed flags set when a value turns live; collection 531-537 repeat while the kept-chunk set grows or the queue has new entries. Equivalent in outcome because liveness is chunk membership (membership\live 130-137).
- B-D13 (execution roots): graph 609-623 walk lists of values, refs, held, place and scratch cells; execution_roots 6-21 retain one value per token, checked to be owned by the arena (9-10), and 26-44 release by identity search. collection 287 queues the token head.
- B-D14 (type rows): graph 628-640 mark every arena-local model row strongly; the draft collector never reads type rows (collection 16-17 skip the canonical arena, where the rows are kept per types.lm2 134, 474).
- B-D15 (sweep unit and gate): graph 656-668 sweep a block list (descriptor blocks always live, 296-302), call a disposer (320-324) and detach with arena_drop (664-665); collection 548-561 sweep the chunk list, free bytes and chunk directly (559-560), and hold the canonical Gate for prune and sweep (542, 567).
- B-D16 (impl): graph 430-446 and 669-671 have no counterpart; the implements table is OPEN.

##### Missing parts, module 2 (no home in the new draft)

- Activation chain (graph 580-604), graph spaces (561-579), selected call places (605-608).
- Walk frames and work rows (481-517) and graph frames (519-543): ledger rows lmx_walk_values.lm2 and lmx_graph_run.lm2 are OPEN, NEEDS_MAP.
- Impl fixpoint and prune (430-446, 669-671): implements OPEN.
- Arena-local type rows (628-640): local models OPEN.
- Value ABI walk and value contexts (94-108, 195-210), leaf payload kinds (37-52, 162-172), foreign, pointer_read, charptr and scratch pool kinds (131-132, 150-160, 187-191, 212-214).

##### Verdicts

- lmx_gc.lm2 to collection.lm2: changed. The marking of inbox letters is carried (302-307). The thread roots, mailbox node pool and snapshot are re-split and the argument thread's mailbox became the own thread's (A-D3). Missing: simple-arena check, generation stamp, PARTIAL code. Differences A-D1 to A-D9.
- lmx_gc_graph.lm2 to collection.lm2 and execution_roots.lm2: changed for the carried mechanisms (marker, weak fixpoint, sweep, execution tokens), with missing parts for activation, call places, graph spaces, walk and graph frames, impl, arena type rows, Value ABI, leaf, foreign and scratch pools. Differences B-D1 to B-D16.

##### Points the lead should decide

1. B-D1: whether record-level walking (not every cell of a reached chunk) is intended, since it changes which children stay alive.
2. B-D3: whether a declaration value must be marked deep as the former did (graph 389); the draft keeps it shallow (collection 460).
3. B-D7: whether a Structure or Array storage or a retained range outside this arena should be a partial result (collection 123-124) rather than ignored (graph 242-245).
4. B-D2: the per-list budget (cells + 1) is a new bound with no former counterpart.
5. A-D3: the snapshot now comes from roots\thread; confirm that the argument thread is always the arena's own thread at every call site.

#### 5.2.3 A3 — reparent

#### A3 reparent: former lmx_reparent.lm2 against kernel-draft reparent.lm2

Scope: the `reparent` module only. Retention and graph_transfer are compared by another helper. Read-only: no tracked file was edited, staged or committed.

##### Header

Inputs (read with `git show` at HEAD `a311de980`; line counts from `wc -l`; no blob ids):

- Former: `dev/pointer_forms/sonnet/src/l2src/lmx_reparent.lm2`, 1296 lines. The ledger treats it as an overlay on `selfbuild/src/l2src/lmx_reparent.lm2`.
- New: `lmx-dev/kernel-draft/kernel/reparent.lm2`, 472 lines.
- Porting map: `lmx-dev/kernel-draft/PORTING.md`, 328 lines (row 160 and row 162; prose 259-297; done-thread paragraph 180).
- Ledger: `lmx-dev/kernel-draft/module-ledger.json`, the row whose source is the former file (transfer_state PARTIAL; proposed_components reparent, retention, graph_transfer). All seven draft_apis exist in reparent.lm2.
- Catalogue (read-only, `build2/lmx_dev/catalogue/catalogue.sqlite`): the reparent.lm2 node extent is 472, equal to HEAD, so its declarations match. Used to locate callee homes.

Former file content: 34 `fn:` callables, no `sub:`, no top-level globals, no record blocks. Types come from the predef headers at lines 4-9, which were not read.

Callers (git grep over `selfbuild/src` and `dev/pointer_forms/sonnet/src` at HEAD):

- `lmx_reparent_preflight`: `selfbuild/src/l2src/lmx_thread.lm2` lines 328 (in `lmx_thread_child_add`) and 393-395 (in `lmx_thread_adopt`). `selfbuild/src/l2src/lmx_orphan.lm2` line 56 compares the OWNER status.
- `lmx_reparent_prepare`: `selfbuild/src/l2src/lmx_thread.lm2` line 467 (in `lmx_walk_independent`).
- The other 32 functions are called only inside this file. `lmx_reparent_selected_roots` has no caller at all (only its `fn:` and `end:` lines).

##### Table: reparent

Statuses: carried, changed, moved, merged, not carried. D-numbers refer to the difference list below.

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| `lmx_reparent_profile_root` | fn | 14-51 | `Retention\origin\branch` (retention.lm2:230-245), inferred | moved (inferred) | former scans the index for one root; new reads the admitted branch (D2) |
| `lmx_reparent_profile_retained` | fn | 56-62 | `Retention\qualified\keep` branch parent test (retention.lm2:272-273), inferred | moved (inferred) | root parent zero test (D22) |
| `lmx_reparent_owner_visible` | fn | 64-76 | `Reparent\visibility\contains` (reparent.lm2:64-73) | carried | slot null test replaced (D30) |
| `lmx_reparent_enqueue` | fn | 78-84 | `Reparent\list\append` (reparent.lm2:25-33) | changed | dedupe at append; no NOMEM (D12, D16) |
| `lmx_reparent_edges_dispose` | fn | 86-94 | none; scratch arena released (reparent.lm2:443) | not carried | replaced by arena release (D29) |
| `lmx_reparent_lmx_read` | fn | 98-103 | none; typed places (reparent.lm2:170, 209) | not carried | callback accessor ABI removed |
| `lmx_reparent_lmx_write` | fn | 105-111 | memcpy in `Reparent\staged\publish` (reparent.lm2:384-385) | not carried | replaced by LMX-level memcpy (D26) |
| `lmx_reparent_context_read` | fn | 115-120 | none | not carried | companion context absent (D8) |
| `lmx_reparent_context_write` | fn | 122-128 | none | not carried | companion context absent (D8) |
| `lmx_reparent_stored_target` | fn | 132-136 | none | not carried | only needed for companion edges (D8) |
| `lmx_reparent_context_slot_carrier` | fn | 138-152 | none | not carried | companion member inverse (D8) |
| `lmx_reparent_slot_carrier` | fn | 157-190 | `Reparent\edit\append` (reparent.lm2:173-203) with `Retention\bytes\inside` | changed | sealed and stride checks gone (D19) |
| `lmx_reparent_record_edge` | fn | 192-229 | `Reparent\edit\append` (reparent.lm2:173-203) | changed | records only home places; dedupe at record (D17) |
| `lmx_reparent_enqueue_edge` | fn | 231-240 | `Reparent\edge\follow` (reparent.lm2:211-242) | merged | edge and enqueue in one method (D2, D17) |
| `lmx_reparent_graph_preflight` | fn | 244-433 | `Reparent\graph\scan` (reparent.lm2:247-296) with `Reparent\edge\follow` | changed | D1-D11 |
| `lmx_reparent_scan` | fn | 435-516 | `Reparent\scan\subjects` (reparent.lm2:300-325) | changed | D13-D15 |
| `lmx_reparent_lost_profiles` | fn | 518-520 | `Reparent\scan\subjects` via `Reparent\operation\run` (reparent.lm2:413-444) | merged | wrapper only (D28) |
| `lmx_reparent_expand_carriers` | fn | 522-563 | none | not carried | missing; not named by the map (D21) |
| `lmx_reparent_expand_copy_set` | fn | 565-609 | `Reparent\edge\follow` first level (reparent.lm2:238-241) | changed | no fixed point (D21, D22) |
| `lmx_reparent_selected_roots` | fn | 611-650 | none | not carried | no caller anywhere in the effective tree |
| `lmx_reparent_import_profiles` | fn | 652-689 | none | not carried | no import step in new (D25) |
| `lmx_reparent_source_view` | fn | 691-751 | view argument of `Reparent\operation\run` (reparent.lm2:449-472) | changed | no opened source view (D22, D25) |
| `lmx_reparent_route_missing_profile` | fn | 756-790 | none | not carried | retry loop absent (D23) |
| `lmx_reparent_copy_stage_dispose` | fn | 794-806 | `Ownership\arena\release` (reparent.lm2:411, 443) | not carried | replaced by arena release; pending-name rollback not here (D29) |
| `lmx_reparent_stage_copy_set` | fn | 808-890 | `Reparent\staged\build` (reparent.lm2:331-351) with `GraphTransfer\record\copy` (339) | changed | copy step lives in graph_transfer (D20) |
| `lmx_reparent_qualify_copy_stage` | fn | 896-966 | `Retention\qualified\keep`, called at reparent.lm2:349 | not carried | semantic qualifier absent; map says it is open (D24) |
| `lmx_reparent_edits_dispose` | fn | 971-978 | none | not carried | replaced by scratch arena (D29) |
| `lmx_reparent_stage_edits` | fn | 980-1068 | `Reparent\edit\append` (scan) and `Reparent\staged\build` (reparent.lm2:352-370) | changed | D17-D19 |
| `lmx_reparent_drop_staged_imports` | fn | 1073-1092 | none | not carried | no import phase (D25) |
| `lmx_reparent_publish_copy_stage` | fn | 1094-1200 | `Reparent\staged\publish` (reparent.lm2:371-387) with `Ownership\pair\attach` (376) | changed | D26 |
| `lmx_reparent_probe_copy_set` | fn | 1204-1211 | none | not carried | dry run only for the retry loop (D23) |
| `lmx_reparent_prepare` | fn | 1216-1267 | `Reparent\pair\prepare` (reparent.lm2:452-454) via `Reparent\operation\run` and `Reparent\preparation\perform` (388-412) | changed | D20, D26, D27 |
| `lmx_reparent_close_copy_set` | fn | 1269-1289 | none | not carried | retry loop absent (D23) |
| `lmx_reparent_preflight` | fn | 1291-1296 | `Reparent\pair\preflight` (reparent.lm2:449-451) via `Reparent\operation\run` | changed | D27, D28 |

Counts for reparent: 34 former items; carried 1; changed 12; moved 2 (both inferred); merged 2; not carried 17.

##### Behaviour differences (reparent)

Each entry: former file:line, new file:line, one sentence.

- D1. Former 277-281 skips an opaque address (kind NONE) with `continue`; new 220-222 returns invalid when `ownership\find` gives no owner.
- D2. Former 296-313 accepts a foreign value only with a sealed profile or as an MSG_RECORD; new 218-235 skips canonical types (218), accepts Message and Thread descriptions (224-227), and otherwise requires a retained branch (233-235).
- D3. Former 296-353 keeps traversing into a foreign value whose owner is visible; new 238-239 returns ok without entering it.
- D4. Former 299-304 records a non-visible foreign profile as lost and still traverses its children (314-353); new 240-242 records a selected branch and an edit and does not traverse its contents in reparent.
- D5. New only: 238 applies the visibility skip only when external is 0, so in external mode every foreign branch is selected (PORTING.md 291-297 describes the external mode; no former counterpart).
- D6. Former 291, 549, 719, 770 look up the owner with `lmx_range_home` on the source arena only; new 121-137 searches the home arena, then the view (126), then the arenas of the proposed ancestors (129-137).
- D7. Former 326-331 records `descriptor->data` as an edit slot and accepts a backing in any arena; new 282-283 returns invalid unless the item storage lies inside the home arena.
- D8. Former 356-378 gives a typed pointer cell its pool edge and three companion edges (model, references, referent; 369-375); new 265-268 gives one target edge and no companion.
- D9. Former 381-392 (DOMAIN_KIND_PRIMITIVE: signature and owner edges) and 394-423 (LIST cells) have no counterpart in reparent.lm2; PORTING.md names neither kind.
- D10. Former 316-318 requires node membership and TYPE_STRUCT for STRUCT values, and 426-428 rejects every kind outside OP, SOURCE_SYMBOL, ROLE and MSG_RECORD; new 261-264 requires only a non-zero description and accepts any other kind.
- D11. New only: 292-294 refuses a native code body in external mode through `Tables\native_code\read`; the former graph preflight has no native check.
- D12. Former 272-276 and 287 dedupe with a copy map keyed by address; new 26 and 8-19 dedupe in `list\append`; the visited set is the same, the structure differs.
- D13. Former 472-473 silently skips an already-seen thread and 497-499 returns NOMEM for a NULL child; new 315-317 returns invalid for a NULL child, for a child whose parent link is not the subject, and for a child already in the list.
- D14. Former 479-482 requires `current->slot`, its arena and the message to be non-null; new 250-253 requires the subject's home arena and the Message fields to be non-null, with the same effect and no NOMEM path.
- D15. Former 450-458 refuses `moved == new_parent` and a moved that is an ancestor of new_parent; new 38-57 does the same (39, 49-50) and adds an is_thread test (39), an equal canonical context test (43) and a loop guard (45-56); ancestry runs only when external is 0 (429-430).
- D16. Former returns NOMEM for allocation failures (81-82, 213-216, 269-270, 461-466) and OWNER; new uses ok, invalid and owner_refused (4-7) and maps allocation failure to invalid (29-30, 162-163, 199-200).
- D17. Former 192-229 records every edge with view, read, write and source profile, and 1029-1048 dedupes later by slot, comparing before, after, view, read and write; new 173-203 records only home-owned places during the scan, dedupes by place with before and owner (186-189), and checks the stored value equals before by memcpy (176-179).
- D18. Former 1013-1017 relocates only targets whose profile is selected and refuses an after value that does not classify; new 358-361 relocates any target that `GraphTransfer\mapping\find` returns and refuses a zero result or one equal to the old address.
- D19. Former 187 refuses a slot in a sealed array, a zero stride or a NONE classification; new 363-364 checks only that the place lies in the home spans (`Retention\bytes\inside`, retention.lm2:5-11).
- D20. Former 840-877 imports retained profiles into the stage arena, creates one marker node per selected profile (859-865), calls `lmx_graph_copy_forest_remapped_staged` once and checks counts (873-874); new 339-351 calls `GraphTransfer\record\copy` once per branch (339), `GraphTransfer\repair\pointers` (342) and `GraphTransfer\mapping\find` (348), with no markers and no count check.
- D21. Former 565-609 (with 522-563) repeats the dependency expansion of selected profiles to a fixed point; new 238-241 adds only first-level foreign branches reached from the moved subjects and has no fixed point.
- D22. Former 714-717 refuses a non-retained target profile reached from a selected source; new has no such test, and `Retention\qualified\keep` (retention.lm2:272-273, branch parent test) runs after the copy at 348-350.
- D23. Former 1269-1289 and 756-790 repeat the staged copy (probe at 1204-1211) and add each reported missing profile until none is missing; new 348-350 returns invalid at once when the mapping finds nothing and never retries.
- D24. Former 896-966 qualifies staged roots in dependency order with a prior list (`lmx_qualify_tree_preflight_full`, 935), seals each profile (937) and refuses when no progress is made (955-956); new 349 calls `Retention\qualified\keep`, which builds only the physical inventory (PORTING.md 270-274 says the semantic qualifier is still open).
- D25. Former 691-751 opens a disposable source view (732) and imports selected and retained profiles (739, 742); former 1117-1131 and 1178-1197 import into and unimport from edit views; new 449-463 passes view = home for pair and external calls and imports nothing; message calls take an explicit view (470-472).
- D26. Former 1107-1116 checks each edit's slot value and target classification, 1133 attaches the stage arena (NOMEM at 1134-1135), 1140-1154 rehomes ranges, 1155 commits pending names, 1163-1164 aborts on a failed write and 1170-1173 updates the companion pointer context; new 372 reruns `build()`, 376 attaches with `Ownership\pair\attach` (invalid at 376-377) and 384-385 writes with memcpy, with no rehome, no name commit, no abort and no companion update.
- D27. Former 1216-1267 (prepare) checks only the moved slot arena (1253) before scanning; new 422-430 refuses a non-message moved or missing roots (422-423), unequal canonical contexts (424-425), a moved that is not the root owner (426-428) and an ancestry failure (429-430).
- D28. Former 1291-1296 returns OWNER when the lost map is non-empty (512-513); new 323-325 returns owner_refused under the same condition (branches non-empty), but 422-433 runs the D27 checks and opens a scratch arena first.
- D29. Former uses the C heap (calloc, realloc, copy stack and map) and disposes explicitly (86-94, 430-431, 505-511, 794-806, 971-978, 1260-1265); new uses a scratch KernelArena released by `Ownership\arena\release` (411, 443).
- D30. Former 67 tests `current->slot != 0` before comparing the arena; new 67 compares `Thread\storage\arena(current)` directly, which gives the same result only if that accessor returns 0 for a done Thread (PORTING.md 180 says `slot.arena` becomes zero; the accessor was not read).
- D31. New only: 109-114 (external subject arena) and 455-472 (external and message groups); PORTING.md 291-297 describes them; no former counterpart.

##### Verdict per module

- reparent: changed. Carried 1 of 34 (owner visibility), changed 12, moved 2 (inferred), merged 2, not carried 17.
- Missing parts in reparent:
  - semantic qualifier and its prior ordering (former 896-966; PORTING.md 272-274 says it is open);
  - dependency closure and fixed point (former 522-609);
  - missing-profile retry loop, probe and route (former 756-790, 1204-1211, 1269-1289);
  - disposable source view, imports and unimports (former 652-751, 1117-1131, 1178-1197);
  - pointer companion context and companion stamp (former 98-152, 369-375, 1170-1173);
  - DOMAIN_KIND_PRIMITIVE and LIST kinds (former 381-423; not named by PORTING.md);
  - sealed-array refusal (former 187) and the keep count check (former 873-874);
  - status collapse: NOMEM becomes invalid (D16).
- `lmx_reparent_selected_roots` (former 611-650) has no caller in the effective tree, so its absence changes nothing at run time.

##### New items without a former counterpart

- `Reparent\status` (reparent.lm2:4-7): codes ok, invalid, owner_refused; no NOMEM.
- `Reparent\external` (455-463) and `Reparent\message` (464-472): new modes (D5, D11, D31).
- `Reparent\subject\arena` (104-114): external branch for the moved message (D31).
- `Reparent\ownership\find` (115-138): owner lookup through the view and the proposed ancestors (D6).
- `Reparent\operation\run` (413-444), `Reparent\preparation\perform` (388-412), `Reparent\staged` (326-387), `Reparent\pair` (445-454): entry and staging groups that replace the former prepare and preflight bodies.
- `Reparent\search` and `Reparent\list` (8-33): replace the copy-map dedupe.
- `Reparent\ancestry\valid` (34-57): ancestry and cycle test moved out of scan (D15).
- `Reparent\context\create` (74-103): carries moved, proposed, home, view and external in a record in the scratch arena; the former passed arguments (D29).

##### Reparent-related items the porting map gives to retention or graph_transfer

One line per item: former name and line, and the new home named by the porting map.

- `lmx_reparent_preflight` (1291-1296): PORTING.md 160 names reparent.lm2, retention.lm2, graph_transfer.lm2 and thread.lm2 for `lmx_reparent_preflight/prepare`; the map does not split the item. The reparent home is `Reparent\pair\preflight` (reparent.lm2:449-451).
- `lmx_reparent_prepare` (1216-1267): same row, PORTING.md 160. The reparent home is `Reparent\pair\prepare` (452-454) and `Reparent\preparation\perform` (388-412). The independent-branch preparation that the map gives to retention and graph_transfer is not separated.
- `lmx_reparent_stage_copy_set` (808-890): PORTING.md 285-289 gives the deep physical copy to `GraphTransfer\request\copy` (one map for cycles and sharing; retained branch stays at its address), and PORTING.md 162 gives the copy callee to graph_transfer. Reparent calls `GraphTransfer\record\copy` (339), not `request\copy`; the name in the map and the call differ.
- `lmx_reparent_stage_copy_set` target map (825-865): PORTING.md 275 says the source-to-copy map does not replace full merge semantics; the single map is `GraphTransfer\mapping` (reparent.lm2:348, 358).
- `lmx_reparent_qualify_copy_stage` (896-966): PORTING.md 270-274 gives the physical inventory to `Retention\qualified\keep` (reparent.lm2:349 calls it) and leaves the semantic qualifier open; the former qualifier has no home.
- `lmx_reparent_profile_retained` (56-62) and `lmx_reparent_profile_root` (14-51): PORTING.md 265-266 (independent: root parent zero; the combination holds every occurrence until its arena dies) and 277-283 (a foreign admitted branch is identified by the immutable interval list and Visit.description) name the retention concept, not these functions. Inferred homes: `Retention\qualified\keep` (retention.lm2:272-273) and `Retention\origin\branch` (retention.lm2:230-245).

Former items the map does not name for this file (candidates for the split check only): `lmx_reparent_expand_carriers` and `lmx_reparent_expand_copy_set` (closure; possibly `Retention\closure\collect`, retention.lm2:119-180, not verified); `lmx_reparent_close_copy_set` and `lmx_reparent_route_missing_profile` (retry); `lmx_reparent_source_view` and `lmx_reparent_import_profiles` (view); `lmx_reparent_publish_copy_stage` (attach and rehome; PORTING.md 162 names ownership.lm2 for `lmx_merge_owned`, a different former file).

##### Notes

- The former callers in `selfbuild/src/l2src/lmx_thread.lm2` (lines 328, 393-395, 467) and `lmx_orphan.lm2` (line 56) still use the former names and the OWNER status. Re-pointing them is outside this comparison.

#### 5.2.4 A4 — graph_transfer, retention

#### A4: former graph copy and reparent retention items against graph_transfer and retention

Read-only comparison for request OPUS-PLAN-FIRST-G-20261206-H2 v2, item 1. No tracked file was changed, nothing was staged or committed, and no checker or compiler was run. The coding-rule review (0.2-0.4, CORE 7, array storage) is left to the lead.

##### Inputs

All inputs were read with `git show HEAD:<path>`; the blobs are the committed versions.

| role | path | HEAD blob | lines |
|---|---|---|---|
| FA: former graph copy (all items) | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_copy_owned.lm2 | 4e96eb3c0f86ee90a1b8fa10b9fed52bc0c5b9c9 | 4900 |
| FR: former reparent (retention and graph_transfer items only) | dev/pointer_forms/sonnet/src/l2src/lmx_reparent.lm2 | d8d1ae6d830c04da27b78603efa356c435b6ebcf | 1296 |
| GT: new graph_transfer | lmx-dev/kernel-draft/kernel/graph_transfer.lm2 | HEAD | 360 |
| RT: new retention | lmx-dev/kernel-draft/kernel/retention.lm2 | HEAD | 327 |
| reparent draft (new homes for FR items) | lmx-dev/kernel-draft/kernel/reparent.lm2 | HEAD | 472 |
| PM: porting map | lmx-dev/kernel-draft/PORTING.md | HEAD | 328 |
| ledger | lmx-dev/kernel-draft/module-ledger.json | HEAD | FA row 1879-1937 (proposed graph_transfer, retention; PARTIAL); FR row 2584-2633 (reparent, retention, graph_transfer; PARTIAL) |

The brief gave 4901 and 1297 lines; the blobs have 4900 and 1296 lines (the ledger says 4900 for FA).

Short names: FA, FR, GT, RT as above. Line numbers without a prefix are FA lines. A row marked "FR" in the item column gives a line of FR; GT and RT lines are given as GT:n and RT:n; reparent draft lines as reparent.lm2:n.

Porting-map lines used: PM:71 (backing is raw aligned bytes), PM:104 (used-field and selector consumers sit above the physical map), PM:160 and PM:162 (ledger rows for reparent and copy_owned), PM:254-255 (general `implements` is separate work), PM:257-265 (independent: immutable), PM:270-275 (Retention\qualified\keep; the full semantic qualifier is separate work), PM:283-289 (GraphTransfer\request\copy), PM:291-296 (reparent external and message preflight), PM:327 (fn/sub, pools and side tables are replaced at once).

##### Method and scope

- Inventory of FA: 122 top-level `fn:` and `sub:` declarations (grep of column-0 lines). FA has no top-level struct, record, global or constant blocks. Every declaration has a row below.
- Catalogue: not used. The new groups were located from the module text (group and method names with line numbers) and from the reparent draft calls.
- Status words: carried, changed, moved, merged, not carried. "moved" and "not carried" rows are listed in the last table, with the reason.
- Scope of FR: the ledger and PM name the module, not the items. The FR items below were chosen by reading: those that decide retained profiles, the retained-profile owner, the copy set, or the staged copy and its publication. Reparent's own edge walk, scan, preparation and publication entry points are not compared (listed at the end of this section).
- FR items compared (18): profile_root, profile_retained, owner_visible, lost_profiles, expand_carriers, expand_copy_set, selected_roots, import_profiles, source_view, route_missing_profile, stage_copy_set, copy_stage_dispose, qualify_copy_stage, stage_edits, drop_staged_imports, publish_copy_stage, probe_copy_set, close_copy_set.
- FR items not compared (reparent's own; their new home is reparent.lm2 and they are not retention or graph_transfer): lmx_reparent_enqueue (78-84), lmx_reparent_edges_dispose (86-94), lmx_reparent_lmx_read and _lmx_write (98-111), lmx_reparent_context_read and _context_write (115-128), lmx_reparent_stored_target (132-136), lmx_reparent_context_slot_carrier (138-152), lmx_reparent_slot_carrier (157-190), lmx_reparent_record_edge (192-229), lmx_reparent_enqueue_edge (231-240), lmx_reparent_graph_preflight (244-433), lmx_reparent_scan (435-516), lmx_reparent_edits_dispose (971-978), lmx_reparent_prepare (1216-1267), lmx_reparent_preflight (1291-1296).


##### Table 1: graph_transfer (GT)

Rows are former items whose new home is graph_transfer.lm2 (GT). FR rows are reparent items (line numbers of FR).

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_copy_map_init | fn | 158-181 | GT session\create (GT:43-63) | merged | GT builds an empty pairs array in scratch; no 64-slot table; failure returns 0 (FA returns 1); no keys/vals pair |
| lmx_copy_map_dispose | sub | 183-200 | GT request\copy scratch release (GT:359) | merged | FA frees table storage; GT releases the whole scratch arena (Ownership\arena\release) on every exit path |
| lmx_copy_map_get | fn | 202-217 | GT mapping\find (GT:68-81) | changed | FA: exact key equality, returns the stored value; GT: a source address inside [start, start+bytes) returns value + offset (GT:78-79); also GT has no null checks |
| lmx_copy_map_grow | fn | 219-262 | GT entry\append growth (GT:101-102) | merged | FA doubles a hashed table with rehash; GT grows a plain row array one element per append |
| lmx_copy_map_put | fn | 264-300 | GT entry\append (GT:82-106) | changed | FA: existing key -> value overwritten, return 0; value=0 -> return 1 (GT: no check, always appends a row, no duplicate test; find returns the first row); FA also seeds a 'fresh' footprint (289-295), not carried |
| lmx_copy_target_type | fn | 1654-1658 | GT record\copy keeps the source description (GT:153, GT:215) | changed | FA: an ordinary copy keeps the full source type; a construction may request an owner family (requested_type); GT keeps the source description always, no requested family path |
| lmx_copy_struct_storage | fn | 1664-1881 | GT record\copy structure branch (GT:151-193) | changed | FA: one storage block per Structure, slices of a parent's backing are views of the same cells (1700-1763, 1819-1826 fresh mutable/immutable pools); GT: a new header (Records\header\create GT:153), its storage copied by entry\append and memcpy (GT:161-165), no slice-view or mutable/immutable split |
| lmx_copy_ensure_graph | fn | 1883-2039 | GT record\copy header registration before children (GT:151-154, 181-193) | merged | FA: get-or-create of a destination header, upgrade of a partial header to whole (1909-1916), profile mapping (1901-1908), array typing (1926-2000); GT: the header is registered in the mapping before the children are recursed; no partial/whole distinction |
| lmx_copy_slot_owner | fn | 2070-2126 | GT record\copy structure slot names (GT:182-192) and GT repair\pointer_place (GT:318-335) | changed | FA finds the owner of a CHILDREN slot address by scanning issued Structures, failing on ambiguity (2110-2114); GT relocates slot targets through Names\structure_slot\register and the pointer map, no owner scan |
| lmx_copy_context_target | fn | 2209-2214 | GT targets\copy (GT:246-260) | merged | FA: mapped value returned, else a whole value copy; GT targets\copy: mapped value returned; a value with no description is returned at its source address (GT:258-260) |
| lmx_copy_leaf_value | fn | 2351-2366 | GT record\copy default typed branch (GT:215-218) | merged | FA: copies a kind 10 leaf with its description and enters it in the map; GT: Records\typed\write of the source, then entry\append; missing description is an error in both (FA 2356, GT 127-129) |
| lmx_copy_pointer_leaf | fn | 2372-2398 | GT record\copy pointer branch (GT:219-222) and targets\copy (GT:246-260) | changed | same order: the destination cell is entered in the map before the target (FA 2382, GT 216-218); FA refuses a missing target copy; GT targets\copy returns a target without description unchanged at its source address (GT:258-260) and sets error 3 when the owner is unknown (GT:255-257) |
| lmx_copy_dense_new | fn | 2442-2478 | GT record\copy array branch (GT:151-205); element fit in RT closure (RT:151-152, Arrays\element\dense) | changed | FA: a dense Array of a described element is made from the source TypeRef after a fit check (lmx_copy_element_fit), payload kind 3 refused as UNSUPPORTED (2461-2463); GT: the copy takes the source description, element families structure, array and description refuse with error 2 (GT:197-199), pointer elements go through targets\copy (GT:200-206), other elements are copied as bytes (GT:157-165) |
| lmx_copy_typed_array_new | fn | 2484-2532 | GT record\copy array header and storage (GT:151-165) | changed | FA: a new descriptor of a primitive base (char, uchar, int, size_t, ulong only; other bases refused, 2507-2508), TypeRef from the source, backing taken with lmx_arena_take_n_profiled; GT: Records\header\create with the source description (GT:153), backing bytes copied with memcpy (GT:161-165), no base-type table and no char table init |
| lmx_copy_value | fn | 2536-2925 | GT record\copy (GT:111-223), GT mapping\find (GT:68-81), GT targets\copy (GT:246-260) | changed | one dispatch per kind (CHILDREN, STRUCT/ARRAY, ROLE/MSG_RECORD refused as UNSUPPORTED, OP, PRIMITIVE, SOURCE_SYMBOL, scalar kinds, reference cells, LIST); GT dispatches on the description family. Differences: retained value needs a destination-visible range (FA 2573-2575) while GT keeps a retained value without that test (GT:138-142); a Message or Thread description is refused by FA (2653-2658) but GT keeps its source address (GT:130-137); FA NONE kind is UNSUPPORTED (2605-2609), GT owner-less values are error 1 (GT:126-129); scalar kinds are copied by base-type store in FA (2777-2824), GT by description (GT:215-216); no OP, SOURCE_SYMBOL, LIST or CHILDREN branch in GT |
| lmx_copy_part | fn | 3052-3077 | GT record\copy structure branch (GT:151-193) | changed | FA: copies only the Structure storage of a used part (struct storage, 3073) and ensures an Array; GT copies the whole Structure with its parent chain (GT:166-171) and children (GT:176-193); no partial part |
| lmx_copy_process | fn | 3086-3281 | GT record\copy structure and array branches (GT:151-193) | changed | FA queues the source for later edges; the parent is copied only when chain != 0 and the parent is not retained (3145-3149), so a subtree copy (chain 0) does not copy the parent; GT copies the parent of every Structure (GT:166-171); FA field fill goes through lmx_graph_ref_fill_in (3266, 3275), GT writes entries through the mapping (GT:154, 181-193) |
| lmx_copy_drain | fn | 3285-3315 | GT record\copy recursion (GT:111-223) | merged | FA: queue loop over todo and links, then native descriptor registration per copied Structure (3293-3307); GT: recursion replaces the work lists, no links queue and no native registration loop |
| lmx_graph_copy_value_mapped_staged | fn | 3319-3332 | GT request\copy (GT:342-360) | merged | FA: same-arena synchronous copy with value_policy 7 and no profiles; GT: session\create refuses source = destination (GT:44-45), so the same-arena form has no GT counterpart |
| lmx_graph_copy_drain_mapped | fn | 3336-3359 | GT request\copy (GT:342-360) and GT Tables\entry\native (GT:224-241) | changed | FA publishes names and the native table only after a complete drain (3351-3356); GT binds names (GT:184) and native entries (GT:241) during the copy and relies on Checkpoint\point\revert on failure (GT:357-358) |
| lmx_copy_names | fn | 3451-3479 | GT record\copy child name binding (GT:182-192) | merged | FA walks the whole identity map and prepares names for each copied place (3460-3473); GT binds the slot names of each structure as it copies it (GT:182-192) |
| lmx_copy_link | fn | 3877-3899 | GT record\copy parent branch and child slots (GT:166-171, 176-193) | merged | FA fills the child slot of a copied parent for a used copy; GT copies the parent with all its children, so the slot is filled by the parent's own copy |
| lmx_copy_reference_storage | fn | 3903-3955 | GT record\copy pointer branch (GT:215-222) | changed | FA reserves a reference cell first (3947-3954) by its pointer pool and sequence owner (3925-3937); GT writes the typed record (GT:215) then the target (GT:219-222); no sequence owner or CHAR_PTR scalar branch |
| lmx_copy_finish_headers | fn | 4361-4407 | GT repair\pointers parent relocation (GT:291-299) and record\copy parent branch (GT:166-171) | changed | FA resolves each fresh header's parent through the identity map (4391), keeps a retained parent by address (4384-4389), refuses a parent that is not a Structure (4381-4383); GT: the parent is copied by recursion and relocated by repair (GT:297-299); a parent with no mapping stays as is (GT:297-298) instead of being refused |
| lmx_copy_native_finish | fn | 4417-4487 | GT record\copy native branch (GT:207-213) and implementation\carry (GT:224-241) | changed | FA finishes the native descriptors of copied code after the graph (4437-4453), resolves them after the names (4470-4481) and publishes the table after success (4520, 4687); GT writes the native entry at copy time (GT:241) without a pending table |
| lmx_copy_run | fn | 4527-4721 | GT request\copy (GT:342-360) with record\copy (GT:107-223), repair\pointers (GT:278-312) | changed | FA validates every root (Structure or Array, 4598-4603), profiles (4565), use slots (4569-4591) and takes a mark for all-or-nothing (4609-4612); copies roots by ensure_graph or part (4637-4650); drains queues; finishes headers, names, native and carry records; GT: validates source and destination readiness (GT:343), copies the single graph with a scratch arena and a checkpoint (GT:345-358); root kind is not checked, parent chain always copied (GT:166-171), no use slots, no carry records (PM:254-255) |
| lmx_graph_copy_map_dispose | sub | 4771-4775 | GT request\copy scratch release (GT:359) | merged | disposes the relocated map; GT has no map handle, the scratch arena is released on every exit |
| lmx_graph_copy_qualified_leaves_staged | fn | 4830-4846 | GT request\copy (GT:342-360) | changed | subtree copy under a profile with fresh immutable storage; FA: no lexical chain (chain 0), a live destination parent kept, a foreign parent refused (4824-4829); GT copies the parent chain (GT:166-171); the profile argument is stored in the session (GT:57) and the retained test uses the retained records (GT:138-142) |
| lmx_graph_copy_qualified_leaves_owned | fn | 4850-4858 | GT request\copy (GT:342-360) | changed | as the staged form, then publishes names (4855); GT binds names during the copy (GT:184) |
| lmx_graph_copy_qualified_owned | fn | 4861-4863 | GT request\copy (GT:342-360) | merged | wrapper with no leaves and no profile list; GT request\copy with profile 0 |
| lmx_graph_copy_profiles_owned | fn | 4878-4890 | GT request\copy (GT:342-360) and Retention\profile\contains (RT:246-266) | changed | one source with a retained profile list (one entry in the public form); FA allows several retained profiles and publishes names; GT takes one profile value stored in the session (GT:57); retained membership is tested by Retention\record\contains (GT:138), not by profile |
| lmx_graph_copy_profiled_owned | fn | 4892-4896 | GT request\copy (GT:342-360) | merged | wrapper that passes one retained profile; GT request\copy profile argument |
| lmx_graph_copy_owned | fn | 4898-4900 | GT request\copy (GT:342-360) | changed | plain one-graph copy: FA refuses a root that is not a Structure or Array (4598-4603), keeps a foreign parent refused at finish (4392-4397) and copies no parent (chain 0, 3137-3149); GT: copies any root, copies the parent chain (GT:166-171), and reverts to the checkpoint on failure (GT:357-358) |
| FR lmx_reparent_owner_visible | fn | 64-76 | GT ownership\find (GT:8-30); Reparent\ownership\find (reparent.lm2:115-138) | changed | FA walks the subject's thread parents, substituting new_parent for moved, and tests slot arena = owner; GT ownership\find tests each ancestor's retained records and root owner by address (GT:21-22); the moved substitution is in Reparent\ownership\find (reparent.lm2:126-137) |
| FR lmx_reparent_stage_copy_set | fn | 808-890 | GT session\create (GT:43-63), GT record\copy (GT:111-223), GT request\copy (GT:342-360) via reparent.lm2 Reparent\staged\build (reparent.lm2:331-342) | changed | FA: one forest copy of all selected profile roots (877) with a marker node per profile (859-865), a missing-profile report (878-880), and the retained keep list imported (840-848); the draft: one record copy per selected branch on one transfer session, then repair; no marker nodes, no missing report |
| FR lmx_reparent_copy_stage_dispose | sub | 794-806 | GT request\copy scratch release (GT:359) | merged | FA releases pending names, relocated map, targets, source arrays and the stage arena; GT releases only its scratch arena; the stage arena is released by the caller (reparent.lm2 Reparent\preparation\perform) |

##### Table 2: retention (RT)

Rows are former items whose new home is retention.lm2 (RT). FR rows are reparent items (line numbers of FR).

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_copy_retained_profiles | fn | 408-429 | RT profile\contains (RT:246-266) | changed | FA: a range's profile (identity of its pool) must be in the caller's list; ROLE and MSG_RECORD ranges are refused (412-418). RT: a value is kept if it lies in the recorded closure of a retained branch (RT:250-265); ROLE/MSG_RECORD test is not repeated (Message/Thread are refused in closure, RT:116-117) |
| lmx_copy_is_terminal_profiles | fn | 431-449 | GT record\copy retained test (GT:138-142) and RT record\contains (RT:228-229) | changed | FA returns 1 only for a retained profile range; the rest of the body is comments and returns 0. GT also keeps canonical-type values (GT:123-124) and a retained branch value by its source address (GT:138-142) |
| lmx_qualify_live_span | fn | 495-524 | RT bytes\inside (RT:5-11) | changed | FA checks start, pool kind, type, stride, profile, chunk, alignment and used cells; RT checks only that count bytes lie inside the arena (Arena\span\owns) |
| lmx_qualify_span_add | fn | 528-576 | RT visit\append (RT:83-105) | changed | FA records one interval per reached chunk and grows a span array (32, then doubling); RT records one visit row per value (value, description, bytes) and grows a row array by one |
| lmx_qualify_inside_arena_interval | fn | 727-729 | RT bytes\inside (RT:5-11) | merged | FA: exact-cell lookup says NONE for an interior byte; RT: Arena\span\owns covers the interior byte by span |
| lmx_qualify_backing | fn | 734-802 | RT closure\collect array branch (RT:144-163) | changed | FA: backing must match the expected typed element stride, pool kind/type/profile, and count (capacity for List); RT: array backing is the raw storage span of length*element size, checked by bytes\inside and recorded by visit\append (RT:157-159); no type or pool identity test (PM:71 raw storage) |
| lmx_qualify_graph_header | fn | 804-806 | RT qualified\keep family test (RT:277-279) and descriptor\read_local (RT:41) | changed | FA: the node must be a live graph node and, if not a Structure cell, have a STRUCT base type; RT: the branch must be a Structure or Array description with no parent (RT:272-279); a value needs a valid description (RT:41) |
| lmx_qualify_edge | fn | 812-877 | RT enqueue\record (RT:112-118) and closure\collect (RT:119-180) | changed | FA dispatches on kind (NONE, OP, ROLE, MSG_RECORD, PRIMITIVE, STRUCT, ARRAY, others), checks profile identity and sealed prior branches, and refuses ROLE/MSG_RECORD; RT refuses a Message or Thread description (RT:116-117, failure via closure RT:129), skips canonical types (RT:113), and records every other value without a profile test |
| lmx_qualify_pointer_edge | fn | 883-896 | RT pointer\admit (RT:188-199) | changed | FA: CHILDREN cells must have their slot owner in the closure; other targets go through lmx_qualify_edge; RT: a pointer target is skipped when canonical, enqueued when it has a description, and otherwise kept in a pending list that must end inside records or canonical (RT:177-178) |
| lmx_qualify_parent_path | fn | 1072-1115 | RT closure\collect parent enqueue (RT:145-147) | changed | FA: walks parents until a closure member, then adds the path only if every node is in the selected profile (refused otherwise); RT: every visited Structure or Array enqueues its parent, and a Message or Thread parent fails the closure |
| lmx_qualify_tree_preflight | fn | 1141-1383 | RT closure\collect (RT:119-180), RT qualified\keep (RT:267-290), RT publication\keep (RT:291-327) | changed | FA: root must be a live Structure (1168); root parent must be a live header, not required to be 0 (1182-1183); prior sealed profiles, method leaves, opaque types all checked; phase 1 walks DATA parents and saved edges with fn/frame/signature roles and CHILDREN/FIELD_ADDRESSES spans; phase 2 walks reference cells, walk values, pointer edges and LIST backing. RT: closure of records with dense Array check, pointer admission, pending-pointer test, and a retained branch record; the fn, frame, signature, walk-value, CHILDREN and sealed-prior checks are absent |
| lmx_copy_leaf_description | fn | 2337-2347 | RT descriptor\read_local (RT:31-48) | changed | FA: TypeRef is the word before the value; returns 0 for a zero or short (count<6) description; RT: also bounds the prefix inside the arena (RT:35), checks Records\description\valid (RT:41), the value's alignment (RT:39, RT:46), and the width inside the arena (RT:44) |
| FR lmx_reparent_profile_retained | fn | 56-62 | RT qualified\keep (RT:271-273); called at reparent.lm2:349 | changed | FA: finds the sealed profile's root by scan (14-51) and requires root parent = 0; RT: the explicit branch must have parent = 0 (RT:272), no scan |
| FR lmx_reparent_qualify_copy_stage | fn | 896-966 | RT qualified\keep (RT:267-290) and RT publication\keep (RT:291-327); reparent.lm2:349 | changed | FA: proves each profile root in dependency order with prior profiles and seals it (935-941), fails when no progress (955-957); the draft: one keep per copied branch, no order, no seal |

##### Behaviour differences

###### graph_transfer (GT)

Each entry: former line (FA or FR) against the new line, one sentence each.

1. FA 3137-3149 and 4892-4900 against GT 166-171: a subtree or plain copy (chain 0) does not copy the source's lexical parent, which must already be mapped or live in the destination (finish at 4392-4397, INVALID otherwise); GT copies the parent of every Structure by recursion.
2. FA 2569-2577 against GT 138-142: a retained value is kept by address only if the destination arena also sees it (INVALID otherwise); GT keeps it when the owner's retained record contains it, with no destination test.
3. FA 2653-2658 against GT 130-137: a Message or Thread description is refused as UNSUPPORTED and its address is never published; GT keeps the source address unless the copy is external, where it returns error 3.
4. FA 202-217 against GT 68-81: the map lookup is exact-key; GT returns the value plus offset when the source address lies inside a copied storage interval (GT 78-79), so interior addresses resolve.
5. FA 264-300 against GT 82-106: a put overwrites an existing key and refuses value 0; GT always appends a row, so duplicate sources are allowed and the first row wins (GT 78-80).
6. FA 2015-2031 and 2880-2894 against GT 162-165: every physical cell of a copied Structure or Array (and each List cell) gets its own map entry before its edges are followed; GT maps the whole storage as one interval and resolves interior addresses by offset.
7. FA 1654-1658 and 2612 against GT 153 and 215: an ordinary copy keeps the source's full type and a construction may request an owner family; GT always keeps the source description and has no requested family.
8. FA 2777-2824 against GT 215-216: each scalar base type is copied by its own store-known call; GT copies every non-structure, non-pointer value by one typed write of its description.
9. FA 2461-2463 and 2404-2435 against GT 197-199: a dense Array of payload kind 3 is refused as UNSUPPORTED, and the element description must fit the stride (fit check); GT refuses element families structure, array and description with error 2 and has no fit check (RT 151-152 checks dense elements instead).
10. FA 2389-2394 against GT 258-260: a pointer whose target cannot be copied is refused (INVALID or UNSUPPORTED); GT targets\copy returns a target that has no description unchanged at its source address.
11. FA 2605-2609 against GT 126-129: a value with no owner (kind NONE) is UNSUPPORTED; GT reports error 1 for the same case.
12. FA 2109-2114 (slot owner) against GT 187-191: a slot address is relocated by searching the owner among issued Structures, with ambiguity refused; GT relocates slot names through Names\structure_slot\register and has no owner search.
13. FA 3336-3359, 3481-3506 and 4691 against GT 182-184 and 241: names and native entries are published only after the whole copy succeeds; GT binds names and writes the native entry during the copy and relies on Checkpoint revert on failure (GT 357-358).
14. FA 4598-4603 against GT 343: the request refuses a root that is not a Structure or Array; GT checks only for null and readiness of the arenas.
15. FA 4439-4453, 4470-4481 and 4520 against GT 207-213 and 224-241: copied code's native descriptor is registered after the graph and published with the table; GT copies the native body at once (carry at GT 241) and refuses it when the copy is external (error 3).
16. FA 4381-4397 (finish headers) against GT 297-299: a parent that has no mapping and is not in the destination makes the copy INVALID; GT leaves the parent unchanged when repair finds no mapping, and does not refuse.
17. FA 4698-4708 (outs on success) against GT 357-360: the request returns the copied root or 0; the session error codes 1-3 (GT 128, 132, 135, 140, ...) are not returned by request\copy, so the caller cannot tell refusal kinds apart.
18. FR 808-890 against GT 343-360 (through reparent.lm2 331-342): FA stages one forest copy of all selected profile roots with a marker per profile and a missing-profile report (878-880); the draft copies one branch per record copy on one transfer session.
19. Missing parts (no GT counterpart): the used copy (FA lmx_copy_use, lmx_copy_part, lmx_copy_up, lmx_copy_link; PM:104), absorb and projection (FA 3851-3871 and 3585-3849; PM:274-275), the implements carry (FA 4173-4357; PM:254-255), profile maps and target profiles (FA 1627-1647, 4743-4769), multi-root and forest entries (FA 4723-4736, 4865-4876), walk values and scalar companions (FA 2246-2334), and the OP, PRIMITIVE, CHILDREN, SOURCE_SYMBOL and LIST kinds (FA 2660-2736, 2862-2924).

###### retention (RT)

1. FA 1466-1612 and 662-722 against RT 119-180: the coverage proof (every used cell of each profile pool must lie in a visited span) has no RT counterpart; RT walks no pools and has no span list.
2. FA 495-524 against RT 5-11: FA checks start, pool kind, type, stride, profile, chunk and used cells; RT checks only that the byte span lies inside the arena (Arena\span\owns).
3. FA 734-802 against RT 151-163: FA checks the array backing against the expected element stride, pool kind and profile (and the List capacity); RT takes the raw storage as length times element description bytes and checks containment only.
4. FA 1182-1183 against RT 272: FA allows a root with a parent when the parent is a live header; RT qualified\keep refuses any branch whose parent is not zero.
5. FA 832-833 against RT 116-117 and 129: FA refuses a ROLE or MSG_RECORD range (INVALID, the whole preflight fails); RT refuses a Message or Thread description when it is reached in the closure, and there is no ROLE kind in RT.
6. FA 406-429 against RT 246-266: FA tests whether a range's sealed profile is in the caller's list; RT tests whether a value lies in the recorded closure of a retained branch.
7. FA 480-490 against RT 291-327: FA checks that a retained profile's pool is sealed; RT has no seal bit and stores one proof per branch (publication\keep); a second proof for the same branch is accepted without a new record (RT 302-303).
8. FA 1072-1115 against RT 144-147: FA walks parents up to the closure, adds the path only if all nodes lie in the selected profile, and refuses otherwise; RT enqueues every visited Structure's parent and fails on a Message or Thread parent.
9. FA 2337-2347 against RT 31-48: FA reads the description from the word before the value (count >= 6 only); RT also checks that the prefix lies in the arena, that the description is valid (RT 41), and the value's alignment (RT 39, 46).
10. FA 1883-2039 (partial and whole upgrade in the wholes map) against RT 119-180: RT has no whole or partial state; a Structure is recorded once with its contents.
11. FA 1390-1464 and 1417-1464 against RT: the coverage enqueue and the coverage code walk for Frame operands have no RT counterpart; PM:274-275 says the full semantic qualifier is separate work.
12. FA 935-1066 (frame role, code operands, signature child, fn role) and 900-930 (scalar and value context): these forms have no counterpart in RT; PM:327 says procedural fn/sub and side tables are replaced at once.
13. FA 1466-1612 (profile coverage) and 1614-1619 (preflight full): RT qualified\keep (RT 267-290) is the only entry; it does not run a coverage step.
14. FR 14-51 against RT 230-245: FA finds the root of a sealed profile by scanning the view index; RT asks per value (origin\branch) and takes the branch as an explicit argument.
15. FR 56-62 against RT 272: FA requires the scanned root to have no parent; RT requires the given branch to have no parent (same test, no scan).

##### Verdicts

- graph_transfer: changed. The core of the former copy is present in simpler form (header, storage, pointer repair, typed leaves, parent relocation, retained-branch keep, checkpoint revert). It differs from the former at the points 1-18 above. The used copy, absorb and projection, implements carry, profile maps, forest and multi-root entries, walk values and the OP, PRIMITIVE, CHILDREN, SOURCE_SYMBOL and LIST kinds are missing (point 19).
- retention: changed. The retained-branch test, closure walk, visit rows, the publication of one proof per branch and the descriptor read are present in simpler form. The former semantic qualifier (frame, signature, fn, walk value, opaque types, sealed prior profiles, span list and coverage proof) has no counterpart, which PM:274-275 states as separate work. Behaviour points 1-13 above differ.
- FR retention and graph_transfer items (18 items): changed, with missing parts. Present: the retained-branch test (FR 56-62 as RT 272), the staged forest replaced by one record copy per branch (through reparent.lm2 331-342 and 349), and the owner visibility by thread parents (GT ownership\find and reparent.lm2 115-138). Missing: the profile-root scan, the missing-profile routing and close loop, the dry run, the import and unimport of views, the ordered and sealed qualification, the companion stamping and the abort on a failed write.


##### Counts

Former items per new module (a FR item counts once, in the module that receives it). "former items" counts FA and FR rows together.

| module | former items | carried | changed | moved | merged | not carried |
|---|---|---|---|---|---|---|
| graph_transfer (rows with home GT) | 36 | 0 | 22 | 0 | 14 | 0 |
| retention (rows with home RT) | 14 | 0 | 13 | 0 | 1 | 0 |
| not carried by GT or RT (last table) | 90 | 0 | 0 | 11 | 0 | 79 |

Totals: FA rows 122, FR rows 18, all rows 140. Carried is 0: no former item is kept verbatim; each GT or RT row is a changed or merged counterpart.

##### Table 3 (last): former items not carried by graph_transfer or retention (with the reason)

Status "moved" means the mechanism is in another draft module (named in the new-home column) or in reparent.lm2; "not carried" means the draft has no counterpart. The reason is in the note.

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_copy_map_keys_data | fn | 26-34 | none (C accessor of the open-addressing table) | not carried | table removed; GT keeps pairs in TransferFields\pairs (GT:90-92) |
| lmx_copy_map_vals_data | fn | 36-44 | none | not carried | same as keys accessor |
| lmx_copy_map_keys_cap | fn | 46-52 | none | not carried | no capacity; GT pairs array grows by Arrays\size\resize (GT:102) |
| lmx_copy_map_set_keys_data | sub | 54-63 | none | not carried | raw table setter, removed with the table |
| lmx_copy_map_set_vals_data | sub | 65-74 | none | not carried | raw table setter, removed with the table |
| lmx_copy_map_set_keys_cap | sub | 76-90 | none | not carried | raw table setter, removed with the table |
| lmx_copy_stack_items_data | fn | 92-100 | none (work list) | not carried | work list removed; GT record\copy recurses (GT:111-223) |
| lmx_copy_stack_items_len | fn | 102-110 | none (work list) | not carried | work list removed |
| lmx_copy_stack_items_cap | fn | 112-118 | none (work list) | not carried | work list removed |
| lmx_copy_stack_set_items_data | sub | 120-129 | none (work list) | not carried | work list removed |
| lmx_copy_stack_set_items_len | sub | 131-140 | none (work list) | not carried | work list removed |
| lmx_copy_stack_set_items_cap | sub | 142-149 | none (work list) | not carried | work list removed |
| lmx_copy_hash | fn | 152-156 | none | not carried | hash of source address; GT mapping\find scans rows linearly (GT:68-81) |
| lmx_copy_stack_push | fn | 304-333 | none (recursion) | not carried | work list push; GT record\copy (GT:111-223) and targets\copy (GT:246-260) recurse instead |
| lmx_copy_stack_pop | fn | 335-342 | none (recursion) | not carried | work list pop, see push |
| lmx_copy_stack_dispose | sub | 344-354 | none (recursion) | not carried | work list release, see push |
| lmx_copy_profiles_valid | fn | 363-404 | none; RT profile\contains (RT:246-266) only tests membership | not carried | FA checks that each caller-named profile is a live STRUCT identity in the source or in the owner of a selected range, with a sealed pool; no GT or RT counterpart (PM:274-275: full semantic qualifier is separate work) |
| lmx_copy_is_terminal_profiled | fn | 451-453 | none (wrapper) | not carried | one-profile wrapper; GT passes the profile through the session (GT:43-63) |
| lmx_copy_is_terminal | fn | 457-459 | none | not carried | unqualified terminal query; GT always consults the retained branch (GT:138) |
| lmx_qualify_opaque_type | fn | 466-474 | none | not carried | linear search of opaque type ids; no counterpart in GT or RT |
| lmx_qualify_prior | fn | 480-490 | none | not carried | checks that a retained range sits in a sealed pool; the draft has no seal bit test; PM:274-275 (full qualifier separate) |
| lmx_qualify_span_cmp | fn | 578-596 | none | not carried | comparator of the span sort; RT has no sort (RT lookup is linear, RT:58-75) |
| lmx_qualify_spans_sort | fn | 600-660 | none | not carried | bottom-up merge sort of spans; not in the draft |
| lmx_qualify_spans_complete | fn | 662-722 | none | not carried | checks that the used cells of every profile pool are covered by spans; RT walks no pools; PM:274-275 |
| lmx_copy_scalar_context | fn | 900-907 | none | not carried | scalar companion (walk value) of a physical cell; the concept is absent from the draft (PM:327, old side structures replaced at once) |
| lmx_qualify_value_context | fn | 911-930 | none | not carried | checks the model, references, source type and referent of a walk value; concept absent from the draft (PM:327) |
| lmx_qualify_frame_role | fn | 935-958 | none | not carried | decodes a Frame from the OP code in its first slot; no Frame role in the draft (PM:327) |
| lmx_qualify_code_operand | fn | 965-1013 | none | not carried | validates stored code operands of a Frame, including the LIST backing via lmx_qualify_backing; no code operands in the draft (PM:327) |
| lmx_qualify_signature_child | fn | 1018-1036 | none | not carried | primitive signature as a child of its parent; concept absent from the draft (PM:327) |
| lmx_qualify_fn_role | fn | 1043-1066 | none | not carried | physical fn receiver role (4 or 3 parts); removed with procedural fn/sub (PM:327; AGENTS.md: no function or procedure definitions) |
| lmx_qualify_saved_child | fn | 1121-1139 | none (fn role part); parent path part in RT (see lmx_qualify_parent_path) | not carried | dispatch for a saved fn occurrence (code leaf); the fn role is removed (PM:327) |
| lmx_qualify_cover_enqueue | fn | 1390-1415 | none (coverage walk) | not carried | enqueues a physical cell of the selected profile for the coverage walk; RT has no coverage proof; PM:274-275 (full qualifier separate) |
| lmx_qualify_cover_context | fn | 1417-1436 | none | not carried | covers a walk value (model, references, source type, referent); walk value absent from the draft (PM:327) |
| lmx_qualify_cover_code | fn | 1441-1464 | none | not carried | covers saved Frame operand storage; no Frame operands in the draft (PM:327) |
| lmx_qualify_profile_coverage | fn | 1466-1612 | none | not carried | walks the selected profile to prove that sealing its arrays cannot seal an unexamined issued cell; pools, seal bits and span coverage absent from the draft (PM:274-275, PM:327) |
| lmx_qualify_tree_preflight_full | fn | 1614-1619 | none (RT qualified\keep covers the preflight part only) | not carried | preflight then profile coverage; the coverage step (1466-1612) has no counterpart |
| lmx_copy_target_profile | fn | 1627-1647 | none | not carried | maps a source's sealed profile to the destination profile; the draft has no sealed profile per cell (PM:327) |
| lmx_copy_parent_contains | fn | 2047-2068 | none (GT ownership\find walks Thread parents, GT:13-26) | not carried | Floyd-checked structural ancestry test used by slot owner search; no structure-ancestry test in the draft |
| lmx_copy_sequence_cell_owner | fn | 2131-2204 | none (GT ownership\find GT:8-30; GT repair GT:318-335) | not carried | scans issued Array/List descriptors for the unique owner of a sequence cell; the draft resolves targets by mapping and ownership, not by a scan |
| lmx_copy_value_context | fn | 2218-2242 | none | not carried | copies the model, references, source type and referent of a walk value; walk value absent from the draft (PM:327) |
| lmx_copy_reference_snapshot | fn | 2246-2261 | none | not carried | captures a walk value before following edges; walk value absent from the draft (PM:327) |
| lmx_copy_reference_fill_saved | fn | 2265-2273 | none | not carried | fills a reference cell from a saved walk value; walk value absent (PM:327) |
| lmx_copy_reference_complete_saved | fn | 2277-2286 | none | not carried | completes a snapshot; CHAR_PTR keeps its raw C-string policy (2279); GT pointer branch has no CHAR_PTR case (GT:219-222) |
| lmx_copy_reference_fill | fn | 2290-2305 | none | not carried | whole-demand record and snapshot for a reference cell; walk value and the wholes map absent from the draft |
| lmx_copy_scalar_finish | fn | 2309-2334 | none | not carried | completes a captured primitive context (scalar companion); absent from the draft (PM:327) |
| lmx_copy_element_fit | fn | 2404-2435 | arrays.lm2 Arrays\element\dense, called at RT:151-152 | moved | fit test of dense element storage against its description; moved to the arrays module and called from RT closure (RT:151-152) |
| lmx_copy_holder_operand | fn | 2935-2945 | none | not carried | walk operand contract (AT, PUT_REF, OF, ELEM ...) decides which operand is a holder; walk operations absent from the draft (PM:327) |
| lmx_copy_signature_link | fn | 2958-2983 | none | not carried | identity link of a primitive signature to a partial lexical context; used-copy concept absent (PM:104) |
| lmx_copy_up | fn | 2985-3050 | none | not carried | decides whether a holder's ancestor is linked in a used-only copy; GT copies the requested graph and its parents without a use set (PM:104) |
| lmx_copy_spelling_prepare | fn | 3365-3408 | names.lm2 Names\binding\bind, called at GT:184 | moved | pending name rows keyed by destination, with a code check and a layout check; the draft binds a name at once (GT:184) and the pending map is gone |
| lmx_copy_name_prepare | fn | 3412-3439 | names.lm2 Names\slot\lookup and Names\binding\bind, called at GT:182-184 | moved | FA prepares the bare name, the separator port (1), the registry port (-2), the child ports and the place layout (3413-3437); GT binds only the spelling of each child slot (GT:182-184) |
| lmx_graph_copy_place_metadata_mapped | fn | 3445-3449 | names.lm2 (wrapper over name prepare) | moved | wrapper of the name preparation for a merge; no counterpart in GT or RT |
| lmx_copy_names_finish | sub | 3481-3506 | none (GT binds names at once, GT:184) | not carried | publishes or cancels pending name rows and disposes the map; no pending rows in the draft |
| lmx_copy_project_address | fn | 3516-3521 | none | not carried | operation-local projection of an address (merge result); merge projection absent in GT and RT (PM:274-275) |
| lmx_copy_map_inventory_valid | fn | 3527-3583 | none | not carried | validates the open-addressing table invariants before projection; the table is removed |
| lmx_graph_copy_map_project | fn | 3585-3607 | none | not carried | applies a projection to every value of the identity map after receiving placement; merge projection absent (PM:274-275) |
| lmx_copy_project_context | fn | 3610-3629 | none | not carried | projects walk value metadata (referent, model, references, physical profile, source type); walk value absent (PM:327) |
| lmx_copy_project_cell | fn | 3633-3684 | none | not carried | projects one physical pointer cell or walk value; pointer cells are rewritten in place by a projection; absent from the draft (PM:274-275) |
| lmx_copy_project_object | fn | 3686-3823 | none | not carried | projects a Structure, Array or primitive record after placement: parent, slot rebinding, array stride check; the receiving projection is absent (PM:274-275) |
| lmx_graph_copy_project_mapped | fn | 3827-3849 | none | not carried | construction-only projection over the footprint map and the receiving Structure; absent (PM:274-275) |
| lmx_copy_absorb | fn | 3851-3871 | none | not carried | absorbs the copied roots of a composition into one target (merge result); the merge consumer is separate work (PM:162, PM:274-275) |
| lmx_copy_reference_use | fn | 3959-4026 | none | not carried | copies a reference crossed by a used path with the partial Structure policy and walk value metadata; used copy absent (PM:104) |
| lmx_copy_use | fn | 4033-4124 | none | not carried | copies one slot path from an anchor (used-field closure: each intermediate Structure in part, a value use upgrades the copy); used-field selectors are outside the physical map (PM:104) |
| lmx_copy_is_root | fn | 4127-4135 | none | not carried | tests whether a source is one of the copy roots; absorbed roots are a merge concept (PM:274-275) |
| lmx_copy_carry_target | fn | 4140-4146 | none | not carried | selects the copy of a source record for the implements correspondence; lmx_implements has no draft mapping (ledger row lmx_implements.lm2 NEEDS_MAP; PM:254-255) |
| lmx_copy_carry_records | fn | 4173-4357 | none | not carried | carries the implements rows (requirement, admitting frame, layout, holes, execution coordinates) into the copy in two passes; the general implements is separate work (PM:254-255, ledger lmx_implements.lm2 NEEDS_MAP) |
| lmx_graph_copy_native_mapped | fn | 4491-4525 | none (GT implementation\carry GT:224-241 carries one body) | not carried | binds the native descriptor of one merge-selected executable through the table; merge consumer separate (PM:274-275) and native publication absent in GT |
| lmx_graph_copy_many_profiles_staged | fn | 4723-4725 | none | not carried | multi-root wrapper over copy_run; GT request\copy copies one graph per call (GT:336-342) |
| lmx_graph_copy_forest_profiled_staged | fn | 4727-4736 | none | not carried | copies a forest into one destination profile; no destination profile per copy in the draft (PM:327) |
| lmx_graph_copy_forest_remapped_staged | fn | 4743-4769 | none | not carried | copies a forest with a source-to-destination profile map; profile map absent (PM:327) |
| lmx_graph_copy_part_used_owned | fn | 4781-4788 | none | not carried | copies a used part of one source under a lexical context; used-field copy absent (PM:104) |
| lmx_graph_copy_many_used_staged | fn | 4790-4792 | none | not carried | used-field copy of several roots; absent (PM:104) |
| lmx_graph_copy_many_used_profiled_staged | fn | 4800-4802 | none | not carried | used copy under a destination profile; absent (PM:104, PM:327) |
| lmx_graph_copy_many_used_relocated_staged | fn | 4807-4812 | none | not carried | used copy with a relocation map returned to the constructor; absent (PM:104) |
| lmx_graph_copy_many_used_constructed_staged | fn | 4817-4822 | none | not carried | construction into an explicitly requested Structure family; GT copies the source description only (GT:153, GT:215) |
| lmx_graph_copy_many_profiles_owned | fn | 4865-4872 | none | not carried | multi-root copy with retained profiles, publishes names; GT copies one graph |
| lmx_graph_copy_many_owned | fn | 4874-4876 | none | not carried | multi-root plain copy wrapper; GT copies one graph |
| FR lmx_reparent_profile_root | fn | 14-51 | none (RT origin\branch RT:230-245 answers per value) | not carried | finds the unique root of a sealed profile by scanning the view index; the draft passes the branch explicitly (RT:267-273, reparent.lm2:349) |
| FR lmx_reparent_lost_profiles | fn | 518-520 | reparent.lm2 Reparent\scan\subjects (reparent.lm2:297-325) | moved | FA: scan returns the map of profiles that would lose visibility; the draft scan refuses with owner_refused when any branch exists |
| FR lmx_reparent_expand_carriers | fn | 522-563 | reparent.lm2 Reparent\selected\append (reparent.lm2:139-166) | moved | FA: extends the selected profile map with carrier owners to a fixpoint; the draft records each selected branch with its owner and has no carrier fixpoint |
| FR lmx_reparent_expand_copy_set | fn | 565-609 | reparent.lm2 Reparent\selected\append (139-166); Reparent\ownership\find (115-138) | moved | FA: adds a retained dependency unless it is retained and visible from the subject, to a fixpoint; the draft has no dependency fixpoint |
| FR lmx_reparent_selected_roots | fn | 611-650 | reparent.lm2 Reparent\selected (139-166) | moved | FA: maps each selected profile to its root and checks home and sealed profile; the draft keeps the branch pointer and owner per row |
| FR lmx_reparent_import_profiles | fn | 652-689 | none | not carried | imports the profiles of selected or retained owners into a view; the draft has no import step; GT and RT read the arenas directly (RT bytes\inside RT:5-11) |
| FR lmx_reparent_source_view | fn | 691-751 | reparent.lm2 Reparent\preparation\perform (reparent.lm2:388-412) | moved | FA: opens a disposable source view, collects retained profiles from the edges, imports selected and retained profiles; the draft opens the staged arena in perform and builds no retained map from edges |
| FR lmx_reparent_route_missing_profile | fn | 756-790 | none | not carried | routes a profile reported missing by a failed copy into selected or retained; GT request\copy reports no missing profile (GT:342-360) |
| FR lmx_reparent_stage_edits | fn | 980-1068 | reparent.lm2 Reparent\staged\build edge loop (reparent.lm2:358-366) with GT mapping\find (GT:68-81) | moved | FA: builds the slot edit list for edges into selected profiles, checks slot carrier and read-back (1006-1011), dedups by slot (1030-1040); the draft: per edge mapping find, bytes-inside and current-value check (reparent.lm2:358-366) |
| FR lmx_reparent_drop_staged_imports | sub | 1073-1092 | none | not carried | unimports the staged profiles from the edit views on failure; the draft has no unimport step |
| FR lmx_reparent_publish_copy_stage | fn | 1094-1200 | reparent.lm2 Reparent\staged\publish (reparent.lm2:371-387); Ownership\pair\attach (ownership.lm2) | moved | FA: validates edits, imports, attaches the stage arena, rehomes range rows, binds names, writes slots and pointer companions, unimports profiles, aborts on a failed write (1177-1180); the draft attaches and writes slots only |
| FR lmx_reparent_probe_copy_set | fn | 1204-1211 | none | not carried | dry run of the staged copy that discards it; the draft has no dry-run; GT request\copy reverts only on failure (GT:357-358) |
| FR lmx_reparent_close_copy_set | fn | 1269-1289 | none | not carried | loops probe and route-missing-profile until no profile is missing; the draft has no missing-profile loop |

#### 5.2.5 A5 — executor, executor_mail

#### A5: former lmx_root.lm2 against executor.lm2 and executor_mail.lm2

Task: OPUS-PLAN-FIRST-G-20261206-H2 v2, item 1 (plan item G), part A5. Read-only comparison. Nothing tracked was edited, staged, committed or built. No evaluation against the coding rules (0.2 to 0.4, CORE 7, array storage); only the former code, the porting map and the ledger were used as reference.

##### Inputs

| Input | Source (HEAD) | Lines |
|---|---|---|
| Former file | `selfbuild/src/l2src/lmx_root.lm2` | 1448 newline-terminated lines (the file view shows an empty 1449th line) |
| New module executor | `lmx-dev/kernel-draft/kernel/executor.lm2` | 262 |
| New module executor_mail | `lmx-dev/kernel-draft/kernel/executor_mail.lm2` | 285 |
| Porting map | `lmx-dev/kernel-draft/PORTING.md` | 328; read: rows 147-164, section Message and Thread (127-189), section Input of the process and the answer of R0 (241-255), section independent immutable (257-297) |
| Ledger | `lmx-dev/kernel-draft/module-ledger.json`, row `lmx_root.lm2` | file 3485 lines; row: transfer PARTIAL, mapping MAPPED, proposed components `executor`, `executor_mail`, source_lines 1448 |
| Catalogue | `build2/lmx_dev/catalogue/catalogue.sqlite`, opened read-only | decl rows of executor (ids 677-775) and executor_mail (776-894); names and line numbers spot-checked against HEAD |
| Other draft modules read for homes | `layout.lm2` (70-82, 283-294), `thread.lm2` (79-175, 227-240, 279-475), `child.lm2` (28-170), `orphan.lm2` (1-179), `settle.lm2` (1-140), `process_deadline.lm2` (1-140), `manager.lm2` (1-172), `schedule.lm2` (1-62), `service.lm2` (160-260), `message.lm2` (1-30, 53-125), `clock.lm2` (26-40) | only for homes and for the behaviour they give to the new code |
| Searches for items with no home | `git grep HEAD` over `lmx-dev/kernel-draft/kernel/` for report, mkdir, hung, supervise, retention, close_limit, getcwd, launch, before_turn, world, half, stamp, R0; over `PORTING.md`, `HANDOFF.md`, `VERIFICATION.md`, `README.md`; over the product tree for callers of the former functions | none found except as listed below |

Former callers: the product tree (`selfbuild/`, `tools/`, `seed/`, `lm1/`) has no caller of `lmx_root_hung`, `lmx_root_report`, `lmx_root_os_mkdir`, `lmx_root_retention_set`, `lmx_root_close_limit_set`, `lmx_root_supervise_world` or `lmx_root_orphan_adopt` outside `lmx_root.lm2`. The declarations remain in `seed/base/src/l2src/lmx_root.h.lm1` (lines 245-288). Callers exist only in `dev/` experiments and in `dev/l2src_sandbox/tests/`; these were not compared.

Status legend: carried (same behaviour, name may differ); changed (behaviour differs, see the difference list); moved (to another draft module, named); merged (into another item, named); not carried (removed form, replaced by LMX-level code, or missing; reason given).

Former line numbers refer to `selfbuild/src/l2src/lmx_root.lm2`. New line numbers refer to `executor.lm2` (ex) or `executor_mail.lm2` (xm).

Working tree note: all new-module line numbers and texts are from HEAD, as the assignment requires. The working copy of `executor_mail.lm2` differs from HEAD by three changed lines (xm:177, 189, 209, found by `git diff HEAD`): the family tests `Types\family\structure`, `Types\family\array` and `Types\family\pointer` are replaced by `Types\owner\structure`, `Types\owner\characters` and `Types\owner\pointer`. The working copy is not compared here; `executor.lm2` is unchanged in the working tree.

##### Table 1: executor.lm2 (former items whose home is executor)

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_root_open_unwind | fn | 43-70 | `Executor\cleanup\allocation` (ex:95-118) | changed | three arenas released (ex:116-118); see E27, E29 |
| lmx_root_open | fn | 72-74 | `Executor\configuration\open` (ex:18-90) | changed | wrapper over open_graph with fields 0; the new open has no fields argument; see E1-E9 |
| lmx_root_open_graph | fn | 78-239 | `Executor\configuration\open` (ex:18-90) | changed | R0 reserved as a child, three arenas, item record of fields; see E1-E9 |
| lmx_root_turn | fn | 246-260 | `Executor\cycle\step`, call at ex:133 | merged | outcome now stored and checked at the end (ex:150-151); see E10 |
| lmx_root_cycle_at | fn | 265-331 | `Executor\cycle\step` (ex:124-152) | changed | poll, orphan maintain and settle keep their order; DONE paths and manager budget differ; see E10-E13 |
| lmx_root_cycle | fn | 334-338 | `Executor\launch\run` (ex:176-185), clock read at ex:183 | merged | clock read now in the run loop; no separate cycle wrapper; see L1 |
| lmx_root_supervise_world | fn | 378-390 | `Executor\supervision\bind` (ex:155-162) | carried | same refusals: state, null world, unwritten stamp; status 1 where former gave INVALID |
| lmx_root_keepalive | fn | 415-419 | `Executor\keepalive\renew` (ex:167-171) | carried | same Schedule wait call and state check; the wait is not started at open, see E7 |
| lmx_root_orphan_maintain | fn | 476-485 | `Executor\cycle\step` (ex:146) | merged | state and message checks dropped; service and manager arguments gone |
| lmx_root_close | fn | 493-495 | `Executor\owner\close` (ex:189-224) | merged | wrapper over close_report |
| lmx_root_close_report | fn | 500-597 | `Executor\owner\close` (ex:189-224) and `Executor\terminal\finish` (ex:229-262) | changed | order mostly kept; deadline reuse, lane join, members check, three arenas; report branch not carried; see E14-E28 |

##### Table 2: executor_mail.lm2 (former items whose home is executor_mail)

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_root_exit_set | fn | 847-862 | `ExecutorMail\exit\create` (xm:126-136) | changed | the static why text is no longer kept in the exit struct; no owns_text flag; exit is a typed payload; see X15 |
| lmx_root_exit_write | fn | 865-892 | `ExecutorMail\output\write` (xm:226-236) | changed | short fwrite now returns 1 (xm:231-234); see X12 |
| lmx_root_host_take | fn | 996-1036 | `ExecutorMail\host\take` (xm:243-285) | changed | model failure is an error (xm:250-252); bytes written at admission (xm:265); verdict texts differ (xm:280-283); see X7-X11, X13 |
| lmx_root_exit_model | fn | 1252-1270 | `ExecutorMail\model\exit` (xm:137-141) | changed | former model: Structure of int and two char Arrays of length 1; new model: exit payload with empty texts; see X16 |
| lmx_root_exit_admit | fn | 1275-1361 | `ExecutorMail\admission\exit` (xm:200-220) | changed | implements replaced by explicit checks; no copy into host memory; see X1-X6 |
| lmx_root_settings | fn | 1397-1448 | `ExecutorMail\environment\create` (xm:25-41), with `ExecutorMail\text\create` (xm:13-21) | changed | sealed profiled independent branch not built; working directory is a letter field; see S1-S5 |
| lmx_root_os_cwd (default branch) | os fn | 1384-1386 | `ExecutorMail\environment\create` (xm:29, `c.getcwd`) | carried | same call, same 4096-byte buffer; include `<unistd.h>` (xm:4) |

##### Table 3: former items with no home in executor or executor_mail, or moved elsewhere

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_root_create_profiled | fn | 343-356 | not found as a wrapper; mechanism `Child\reservation\reserve` (child.lm2:40), used in ex:41 only for R0 | not carried | no top-level Message creation through R0; former checked state, root thread and message graph |
| lmx_root_create | fn | 358-360 | not found | not carried | wrapper over create_profiled with a null profile |
| lmx_root_hung | fn | 421-436 | not found (grep hung and supervise over kernel/ and the docs: none) | not carried | the stub's question "is the root silent" has no counterpart; R0's own overdue test is in ex:135-136 and issues a stop request (E11) |
| lmx_root_close_limit_set | fn | 451-465 | not found as a setter; limit checked at open only (ex:19), stored at ex:73 | not carried | the half-word refusal is kept at open; the setter after open is gone |
| lmx_root_retention_set | fn | 467-472 | not found; the caller's `limit` of `Orphan\adoption\adopt` (orphan.lm2:55-56, 95) | not carried | no retention field in ExecutorFields (layout.lm2:70-82) |
| lmx_root_orphan_adopt | fn | 440-449 | `Orphan\adoption\adopt` (orphan.lm2:58-96) | moved | root-level state and message-graph checks not carried; adopt takes the child Thread, not message and arena |
| lmx_root_message | accessor | 600-604 | not found | not carried | replaced by LMX-level access to the thread record |
| lmx_root_thread | accessor | 606-610 | not found; `fields.thread` (ex:68) | not carried | replaced by `Executor\value\fields` and field access |
| lmx_root_arena | accessor | 612-616 | not found; `fields.arena` (ex:67) | not carried | replaced by field access |
| lmx_root_service | accessor | 620-624 | not found; `fields.parent_service` (ex:66) | not carried | former root registry is `parent_service`, see E9 |
| lmx_root_manager | accessor | 625-629 | not found; `Thread\references\manager` (thread.lm2:47) | not carried | manager is a field of the thread record now |
| lmx_root_orphans | accessor | 631-635 | not found; `fields.orphans` (ex:70) | not carried | field access |
| lmx_root_clock | accessor | 637-641 | not found | not carried | no stored clock reading; `Clock\ticks\now` is read in `Executor\launch\run` (ex:183) |
| lmx_root_state | accessor | 643-647 | not found; `fields.state` (ex:74, 89, 126) | not carried | field access; constants `Executor\state\preparing`, `opened`, `closed` (ex:3-5) |
| lmx_root_report_array | fn | 666-677 | not found (grep report and its Russian form over kernel/ and the four docs: none) | not carried | no porting-map row |
| lmx_root_report_contains | fn | 683-689 | not found | not carried | part of the report |
| lmx_root_report_offset | fn | 690-692 | not found | not carried | part of the report |
| lmx_root_report_ref | fn | 693-716 | not found | not carried | part of the report |
| lmx_root_report_cells | fn | 721-728 | not found | not carried | part of the report |
| lmx_root_report_cell | fn | 731-794 | not found | not carried | part of the report |
| lmx_root_report | fn | 796-844 | not found | not carried | prints the arena of a failed R0 on close; `Executor\owner\close` has no such step; see E19 |
| lmx_root_launch_refuse | fn | 895-906 | not found | not carried | refusal writer; new failures return 1 without text, except the two R0 exit texts (xm:280-283) |
| lmx_root_host_make | fn | 919-992 | R0 creation moved to `Executor\configuration\open` (ex:41-49) | not carried | installation of the R0 program (former :965) and the host-made mailbox have no counterpart; see L2 |
| lmx_root_host_entry | fn | 1040-1073 | not found | not carried | host phases 0, 1, 2 replaced by caller-driven calls to open, run and host take |
| lmx_root_launch_result | fn | 1077-1240 | split: `ExecutorMail\arguments\create` (xm:68-90), `ExecutorMail\envelope\create` (xm:47-60), `ExecutorMail\settings\post` (xm:96-117), `Executor\launch\run` (ex:176-185), `ExecutorMail\host\take` (xm:243-285), `Executor\owner\close` (ex:189-224) | changed | no single entry; out-parameter body_status (former :1088, :1213-1215) not carried; see L1-L5, A1-A3 |
| lmx_root_launch_tapped | fn | 1242-1244 | not found | not carried | before_turn tap (former :1201-1205) absent; see L4 |
| lmx_root_launch | fn | 1246-1248 | not found | not carried | wrapper; no single launch entry |
| lmx_root_os_cwd (win branch) | os fn | 1371-1373 | `ExecutorMail\environment\create` uses `c.getcwd` on every host (xm:29) | not carried | `_getcwd` and `<direct.h>` dropped; see S3 |
| lmx_root_os_mkdir (win branch) | os fn | 1374-1381 | not found (grep mkdir over kernel/: none) | not carried | no caller in the former file |
| lmx_root_os_mkdir (default branch) | os fn | 1387-1394 | not found | not carried | as above |
| predef and include block | non-callable | 1-33 | module set of the draft (ledger proposed components); includes: ex none; xm:1-4 stdio, stdlib, string, unistd | not carried | former includes errno, stdint, direct.h, sys/stat.h and pthread-free headers are not in these two modules; the predef list is not in the new modules |

##### New items without a former counterpart (added)

| new item | where | note |
|---|---|---|
| `Executor\launch\run` | ex:176-185 | loops `cycle\step` while R0 runs and has no success; see L1 |
| `Executor\terminal\finish` | ex:229-262 | the close steps after the cycle, split out; contains the lane join (ex:242), members check (ex:251-253) and token release (ex:258-261) |
| `Executor\value\fields` | ex:8-12 | checked view of the item record (length and storage) |
| second service registry `fields.service` | ex:53, 69, 256 | R0's own registry in its arena; released at close |
| parent enter and leave around the reservation | ex:38-42 | required because `Child\reservation\reserve` needs the parent in its turn (child.lm2:42) |
| `ExecutorMail\reply\send` | xm:150-166 | R0 to parent exit letter; no former counterpart |
| `ExecutorMail\shape\structure`, `ExecutorMail\characters\valid` | xm:172-193 | explicit shape and text checks; no former counterpart |
| `ExecutorMail\envelope\create`, `ExecutorMail\arguments\create`, `ExecutorMail\settings\post` | xm:47-117 | former inline code of launch_result (former :1133-1191) moved and split |

##### Behaviour differences: executor.lm2

Each line: former location, new location, one sentence.

- E1 lmx_root.lm2:148-149, 167 vs executor.lm2:30, 41: the former gives the stub and R0 separate graphs and sets R0's `graph\parent := 0`; the new builds `parent_graph` once and gives it both to the stub's Thread (ex:30) and to R0's reservation (ex:41), so R0's graph is the stub's graph.
- E2 lmx_root.lm2:104-111, 143 vs executor.lm2:21-25, 116-118, 220-224: the former has one arena holding stub, R0 and all records; the new has three arenas (canonical, parent, R0) and releases all three at close.
- E3 lmx_root.lm2:136, 250 vs executor.lm2:121, 133, 174: the former keeps `entry` in the root from open and each turn reads it; the new keeps no entry and receives it as a parameter of each step and of run.
- E4 lmx_root.lm2:96 vs executor.lm2:19: the former refuses only `limit = 0`; the new also refuses `chunk_size = 0`, `close_limit = 0` and `close_limit >= Clock\word\half()`.
- E5 lmx_root.lm2:208-214 vs executor.lm2:34, 50: the former creates one manager, for R0 only; the new creates a manager for the stub (`Thread\owned\scheduler_open`, thread.lm2:165-175) and for R0.
- E6 lmx_root.lm2:214, 218-225 vs executor.lm2:37-49: the former adds R0 to the stub after its manager and registers it after the service opens; the new reserves R0 under the stub with `parent_service` as registry, then publishes it (membership and registration, child.lm2:100-122) before R0's own scheduler, service and orphans exist (ex:50-54).
- E7 lmx_root.lm2:235-236 vs executor.lm2:171 and no call in open: the former starts R0's wait at open, so overdue detection is live from the first cycle; the new never calls `Schedule\cycle\wait` in open, so R0's record stays idle (schedule.lm2:24) until `Executor\keepalive\renew` runs (the only other caller is orphan.lm2:84).
- E8 lmx_root.lm2:231-232 vs executor.lm2:73: the former sets retention and close limit from constants at open; the new stores the close limit argument and has no retention field.
- E9 lmx_root.lm2:218-225 vs executor.lm2:37, 53, 66, 69: the former has one registry, `root\service`, holding R0 and receiving the posts; the new holds R0 and receives posts in `parent_service` (ex:37, 66) and adds a second registry `fields.service` in R0's arena (ex:53, 69).
- E10 lmx_root.lm2:248-257, 253-254, 278-279 vs executor.lm2:133, 150-151: the former maps a STOPPED turn to ROOT_DONE and returns at once, and also maps every non-OK turn result to ROOT_DONE; the new stores the outcome, runs the schedule, world, manager, orphan and settle steps, and returns 1 only when the outcome is invalid.
- E11 lmx_root.lm2:283-285 vs executor.lm2:135-136: the former returns DONE when R0's schedule is overdue, with no stop request; the new calls `Thread\stop\request(thread; now; 0U)` (thread.lm2:347-357), which clears running and stamps the stop time, and continues.
- E12 lmx_root.lm2:294-302 vs executor.lm2:137-142: the former sets `message\running := 0` and returns DONE when the world's stamp is silent; the new stop-requests R0 and continues; the new age test is `Clock\stamp_age\read` (clock.lm2:34-37), which returns 0 for stamp 1 at now 0, a case the former `now - stamp` (:297) does not special-case.
- E13 lmx_root.lm2:269, 308 vs executor.lm2:144: the former refuses `ticks = 0` and passes the caller's ticks as manager budget; the new fixes the budget at 1U and takes no ticks, and skips the manager when the thread has none (ex:143-144).
- E14 lmx_root.lm2:514-515 vs executor.lm2:199-200: the former refuses close only when the root is not OPEN; the new also refuses while R0's Thread is in its turn (state turn).
- E15 lmx_root.lm2:525-528 vs executor.lm2:201-205: the former always computes word clock plus close limit (zero becomes one); the new keeps a close deadline already published on the Thread and computes a new one only when it is zero.
- E16 lmx_root.lm2:532-533, 538-541 vs executor.lm2:206-212, 236-237: the order is kept (arm first, then orphan release); the arm now returns an arena record (process_deadline.lm2:11-92) instead of a frame-local guard, and a failed disarm is returned (ex:210-212), which the former ignored.
- E17 lmx_root.lm2:543 vs executor.lm2:238 and thread.lm2:334-357: the former clears running only; the new `Thread\stop\request` also stamps the stop time and publishes the close deadline on the Thread.
- E18 lmx_root.lm2:548 vs executor.lm2:240: the former passes the stub's service and manager into the settle of one level; the new passes thread, arena and deadline (settle.lm2:19).
- E19 lmx_root.lm2:553-555 vs none: the former prints the failed R0's arena to err on close with success 0; the new has no report.
- E20 lmx_root.lm2:558-561, 571-574 vs executor.lm2:244-245, 254-255: the former requires both mail closes to return POST_OK; the new closes each mail only when its field is non-zero.
- E21 lmx_root.lm2:562-565 vs executor.lm2:246-248: the former requires the service unregister to succeed; the new unregisters only when R0's service backref is set.
- E22 lmx_root.lm2:567-570 vs executor.lm2:249-250: the former requires the child removal to succeed; the new removes only when the stub still contains R0.
- E23 lmx_root.lm2:no line vs executor.lm2:251-253: the new requires the stub to have no members after R0 is removed; the former has no such check.
- E24 lmx_root.lm2:576-579 vs executor.lm2:256-257: the former releases one service; the new releases R0's own registry and `parent_service`.
- E25 lmx_root.lm2:no line vs executor.lm2:242-243: the new joins R0's running lane before closing its mail; the former has no lane step.
- E26 lmx_root.lm2:no line vs executor.lm2:258-262: the new releases the execution root token retained at open (ex:78-82); the former has none.
- E27 lmx_root.lm2:581-584 vs executor.lm2:220-224: the former releases one arena; the new releases R0, parent and canonical arenas after clearing their root flags (ex:214-219).
- E28 lmx_root.lm2:585-596 vs executor.lm2:213-219: the former clears the root pointer fields and sets CLOSED; the new sets `state closed` and clears the opened flags of three KernelRootFields, and keeps the item record.
- E29 lmx_root.lm2:47-66 (unwind) vs executor.lm2:95-118 (cleanup): the former unwind calls `lmx_service_unregister`, `lmx_service_release` and two post closes; the new cleanup unregisters R0 from its backref, closes mails, and releases three arenas, with no explicit service release.
- L1 lmx_root.lm2:1209-1212, 1223 vs executor.lm2:174-185: the former runs R0 once per launch (one manager round with budget 1U, then the host's second turn); the new `Executor\launch\run` loops cycle steps while R0 runs and success is 0.
- L2 lmx_root.lm2:1116-1125 vs executor.lm2:41-49: the former builds R0 inside the host's first turn before any letter; the new builds R0 in `configuration\open`, before any letter, with no host turn.
- L3 lmx_root.lm2:1191 vs xm:112: the former posts the mainArgs letter after R0 has its program installed; the new posts after open, and no program is installed on R0.
- L4 lmx_root.lm2:1201-1205 vs none: the former before_turn tap is absent in the new.
- L5 lmx_root.lm2:1088, 1213-1215 vs none: the body_status out-parameter is not carried.

##### Behaviour differences: executor_mail.lm2

- S1 lmx_root.lm2:938-942, 1415-1416, 1431-1445 vs xm:32, 36-41, 104-107: the former builds a profiled node and seals its struct, refs, array and char pools; the new builds a plain record with no profile and no seal.
- S2 lmx_root.lm2:943-947, 965 vs xm:88-89, 108: the former keeps the settings branch in the host graph and passes it to R0's program; the new puts `environment` in the letter payload (`fields.environment`), where it is a child of the payload (xm:89).
- S3 lmx_root.lm2:1368-1395 vs xm:29: the former chooses `_getcwd` on Windows and `getcwd` elsewhere; the new calls `getcwd` unconditionally.
- S4 lmx_root.lm2:1397-1399, 1405-1406 vs xm:25-27: the former returns 0 on a null arena or null profile; the new has no profile argument.
- S5 lmx_root.lm2:1420-1427 vs xm:13-21, 37: the former creates the char Array with a profile and copies n bytes; the new creates a plain text header and copies the same n bytes.
- A1 lmx_root.lm2:1149-1152 vs xm:99-101, 106, 110, 115, 164: the former opens a fresh arena for the letter; the new takes a donor arena from the canonical arena with the parent's chunk size, released on each failure.
- A2 lmx_root.lm2:1167-1168 vs xm:78-80: the former calls `strlen` on each argv entry with no null check; the new returns 0 for a null entry.
- A3 lmx_root.lm2:1183-1185, 1153 vs xm:48, 53-55: the former stores a pointer cell of kind LMX_TYPE_MSG_REF to the host message; the new writes the sender with a typed pointer to Message and checks that the sender is a Message.
- X1 lmx_root.lm2:1297-1299 vs xm:202-220: the former admits the payload with `lmx_implements_admit_receiving` against the model; the new checks shape, family, identity and text explicitly; the general implements is not used (PORTING.md:254).
- X2 lmx_root.lm2:1318-1320, 1017 vs xm:205-210: the former accepts any pointer-class sender cell and compares the address later in host take; the new requires a pointer to Message that equals R0 inside admission.
- X3 lmx_root.lm2:1304 vs xm:216: the former requires code base INT and stride sizeof(int); the new requires type identity `Types\owner\integer`.
- X4 lmx_root.lm2:1306-1315 vs xm:218, 184-193: the former checks ARRAY kind, base ARRAY_OF_CHAR and backing stride of both texts; the new checks `characters\valid` of stdout and stderr in payload and model.
- X5 lmx_root.lm2:1329-1353 vs xm:258-270: the former copies stdout and stderr into host calloc buffers at admission and owns them; the new writes the bytes from the letter, keeps the letter alive with an execution token (xm:260, released at xm:266), and copies nothing.
- X6 lmx_root.lm2:1329-1332, 850-853 vs xm:264-270: when an admitted letter from another sender is later replaced by the verdict, the former drops its copies without freeing them (a leak); the new keeps no copy.
- X7 lmx_root.lm2:1013-1016 vs xm:250-252: the former skips admission silently when the model cannot be built; the new returns 1.
- X8 lmx_root.lm2:1016-1018 vs xm:258-259: both stop at the first admitted letter from R0; the sender test is in host take in the former and inside admission in the new; the result is the same.
- X9 lmx_root.lm2:1029, 1031 vs xm:280, 283: the verdict texts differ in wording: former "R0 closed without an exit Message and with success = 0 ..." (two texts), new "lmx: R0 stopped without an exit Message" and "lmx: R0 ended its turn without success or an exit Message".
- X10 lmx_root.lm2:1025, 1028 vs xm:274, 279: the former reads success and running with plain reads; the new reads them atomically.
- X11 lmx_root.lm2:1227-1231, 874-881 vs xm:264-270, 226-236: the former writes the exit once, after the host's second turn and before close; the new writes inside host take, before close.
- X12 lmx_root.lm2:874-881 vs xm:230-235: the former ignores a short fwrite; the new returns 1 on a short write.
- X13 lmx_root.lm2:1028-1033 vs xm:278-284: the former stores the verdict text in the exit struct and writes it later, unchecked; the new writes it in host take and returns 1 when fputs fails.
- X14 lmx_root.lm2:1228-1230 vs none: the former passes err as the report target on a failed exit; the new has no report (E19).
- X15 lmx_root.lm2:847-862 vs xm:126-136: the former exit_set copies a static why text into the error slot with owns_text 0; the new stores the text as a typed payload field.
- X16 lmx_root.lm2:1259-1266 vs xm:137-141: the former model has an int and two char Arrays of length 1; the new model is an exit payload with empty texts.

##### Field map: former LmxRoot fields to ExecutorFields (ex:70-82)

| former field | new location |
|---|---|
| thread | `fields.thread` (ex:68) |
| parent | `fields.parent` (ex:65) |
| slot, parent_slot | `Thread\references\schedule` of R0 and of the stub (thread.lm2:52) |
| mail, parent_mail | Thread mail records, reached through ThreadMail (no field in ExecutorFields) |
| children, parent_children | `Thread\references\children` (thread.lm2:37) |
| manager | `Thread\references\manager` (thread.lm2:47); now also set on the stub (E5) |
| entry | parameter of `cycle\step` and `launch\run` (ex:121, 174) |
| world | `fields.world` (ex:72, 161) |
| now, limit | not stored; limit is the Schedule limit (schedule.lm2:23) |
| state | `fields.state` (ex:74, 89, 126) |
| arena (embedded) | `fields.arena` pointer (ex:67) |
| service | `fields.parent_service` (ex:66); new `fields.service` is R0's own (ex:69) |
| orphans | `fields.orphans` (ex:70) |
| retention | none |
| close_limit | `fields.close_limit` (ex:73) |
| (new) canonical, parent_arena, root_token | ex:63-64, 71, 78-82 |

##### Verdict per module

executor.lm2: CHANGED. Of the 11 former items with executor as home: carried 2 (supervise_world, keepalive), changed 5 (open_unwind, open, open_graph, cycle_at, close_report), merged 4 (turn, cycle, orphan_maintain, close), moved 0, not carried 0. Changed behaviour is listed in E1-E29 and L1-L2. Missing parts: the top-level creation wrapper (create, create_profiled), the stub's hung query, the close_limit and retention setters, the report of a failed close, the R0 program installation, and the launch's before_turn tap and body_status (see Table 3).

executor_mail.lm2: CHANGED. Of the 7 former items with executor_mail as home: carried 1 (the default-branch getcwd), changed 6 (exit_set, exit_write, host_take, exit_model, exit_admit, settings), moved 0, not carried 0. Missing parts: the Windows cwd branch, the launch refusal texts, and the report (see Table 3).

Former items with no home in these two modules: 30 callable items plus the predef and include block. Carried 0; changed 1 (launch_result, split across both modules and executor); moved 1 (orphan_adopt to orphan.lm2); not carried 28 (create, create_profiled, hung, close_limit_set, retention_set, 8 accessors, 7 report functions, launch_refuse, host_make, host_entry, launch_tapped, launch, 3 os functions); the predef and include block is not carried as such.

Totals over the 48 callable former items: carried 3; changed 12; moved 1; merged 4; not carried 28. Each former item appears once in the three tables.

#### 5.2.6 A6 — service, manager, orphan

#### A6: former service, manager and orphan modules against the kernel-draft modules

Task: OPUS-PLAN-FIRST-G-20261206-H2 v2, item 1 (plan item G). Read-only comparison. No tracked file was edited, staged or committed; no check, bootstrap or compiler was run.

##### Inputs

All sources read with `git show HEAD:<path>` at HEAD `a311de980` (read time).

Former (selfbuild/src/l2src/), line counts from `wc -l`, which `cat -n` agrees with (the brief's counts were one higher):
- lmx_service.lm2: 276 lines
- lmx_manager.lm2: 134 lines
- lmx_orphan.lm2: 185 lines

New (lmx-dev/kernel-draft/kernel/):
- service.lm2: 266 lines
- manager.lm2: 172 lines
- orphan.lm2: 179 lines

Porting map: lmx-dev/kernel-draft/PORTING.md (328 lines). Rows used: Thread section matrix (lines 127-190) for `lmx_service_*` -> service.lm2, `lmx_manager_*` -> manager.lm2, `lmx_orphan_*` -> orphan.lm2, `lmx_thread_adopt` -> reparent/retention/graph_transfer/thread, `lmx_stop_*` and `lmx_settle_*` -> settle/thread, `lmx_thread_child_*` -> thread/child.

Ledger: lmx-dev/kernel-draft/module-ledger.json (3485 lines). Rows for the three former sources: transfer_state PARTIAL, mapping_state MAPPED, proposed components service, manager, orphan. The ledger's `old_symbols` list 5 of 20 service callables, 8 of 9 manager callables and 7 of 7 orphan callables; the unlisted ones are covered here.

Catalogue: build2/lmx_dev/catalogue/catalogue.sqlite, opened read-only (`mode=ro`). Group and method line numbers for the cited new names match HEAD (spot-checked: Manager\cycle at manager.lm2:116, Service\registration\register at service.lm2:170, Orphan\reclamation\reclaim at orphan.lm2:101, Thread\adoption at thread.lm2:248).

Former callers outside the three files (selfbuild/src; selfbuild/tools/build.lm2 only holds prototype text and is not a caller): lmx_root.lm2:218, 222, 228, 308, 448, 484, 538, 1212; lmx_child.lm2:147; lmx_settle.lm2:63, 112, 117, 161; lmx_turn.lm2:87; l2_driver.lm2:3021, 3055, 3140, 3142; lmx_manager_running.lm2:181-187, 174. No caller outside the three files for `lmx_service_entries_*`, `lmx_service_address_order`, `lmx_service_compare`, `lmx_service_reserve`, `lmx_service_at`, `lmx_service_count`, `lmx_service_point`, `lmx_service_open_room`, `lmx_service_close_gap`, `lmx_service_find`, `lmx_manager_step`, `lmx_orphan_count`, `lmx_orphan_reclaimed`, `lmx_orphan_reclaim`.

Helper scope: where a former item calls a helper in another module, I compared the helper only as far as the call site's result depends on it. Those helpers are not inventoried here.

Former top-level declarations: service has 17 `fn:` and 3 `sub:` (20 callables); manager has 9 `fn:`; orphan has 7 `fn:`. None of the three files declares a top-level global, constant or record. The record types (LmxService, LmxServiceEntry, LmxManager, LmxManagerApi, LmxOrphanLedger) come from the predef headers, which are outside this comparison.

Status key: carried | changed | moved | merged | not carried.

---

##### Module 1: service

Former: lmx_service.lm2 (276 lines). New: service.lm2 (266 lines).

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_service_entries_data | fn | 8 | none; field reads inline (service.lm2:112-116, 151-154) | not carried | accessor removed; ledger does not list it |
| lmx_service_entries_len | fn | 17 | Service\population\count (service.lm2:99-103) | merged | count is its own field `\fields\count`; Array length now holds capacity |
| lmx_service_entries_cap | fn | 26 | Service\allocation\reserve (service.lm2:58-61) | merged | Array length replaces the DynamicArray capacity |
| lmx_service_entries_set_data | sub | 33 | none | not carried | setter removed; storage set by Arrays\size\resize (service.lm2:70) |
| lmx_service_entries_set_len | sub | 43 | none; count written at service.lm2:204, 232 | not carried | setter removed |
| lmx_service_entries_set_cap | sub | 53 | none; capacity set by Arrays\size\resize (service.lm2:70) | not carried | setter removed |
| lmx_service_address_order | fn | 62 | Service\comparison\order (service.lm2:40-45) | merged | one order group |
| lmx_service_compare | fn | 67 | Service\comparison\order (service.lm2:40-45) | merged | equal test first, same codes |
| lmx_service_reserve | fn | 72 | Service\allocation\reserve (service.lm2:51-74) | changed | D-S2, D-S3 |
| lmx_service_open | fn | 92 | Service\value\open (service.lm2:78-85) | carried | caller struct replaced by Service\arena\create (service.lm2:18-35) |
| lmx_service_count | fn | 99 | Service\population\count (service.lm2:99-103) | carried | |
| lmx_service_at | fn | 104 | Service\position\at (service.lm2:108-116) | carried | |
| lmx_service_point | fn | 111 | Service\point\lower (service.lm2:121-139) | carried | D-S8 (midpoint form) |
| lmx_service_open_room | fn | 129 | Service\registration\register (service.lm2:201-202, memmove) | merged | no status any more, D-S6 |
| lmx_service_close_gap | fn | 139 | Service\target\unregister (service.lm2:230-233) | merged | also clears vacated slot, D-S7 |
| lmx_service_register | fn | 150 | Service\registration\register (service.lm2:170-206) | changed | D-S1, D-S3, D-S4, D-S5, D-S6 |
| lmx_service_find | fn | 185 | Service\key\find (service.lm2:158-163) over Service\key\row (144-157) | carried | |
| lmx_service_post | fn | 198 | Service\delivery\post (service.lm2:249-266); Service\absent\release (236-242) | changed | D-S9 |
| lmx_service_unregister | fn | 239 | Service\target\unregister (service.lm2:211-235) | changed | D-S5, D-S7 |
| lmx_service_release | fn | 265 | Service\value\release (service.lm2:86-95) | changed | D-S10 |

New items with no former function (service.lm2): Service\status (4-10; names as former LMX_SERVICE_*, values not compared, they come from the predef header); Service\reference\fields (11-17); Service\arena\create (18-35); Service\key\row (140-157); Service\absent\release (236-242, inlined release calls in former post).

###### Service: behaviour differences

- D-S1 storage: former entries are inline LmxServiceEntry structs in one malloc buffer, which may move on growth (lmx_service.lm2:6-7, 85). New keeps one pointer per row to a separate record (service.lm2:187-193, 201-203); growth moves pointer slots only (memmove at 201-202).
- D-S2 growth: former doubles with no overflow test (lmx_service.lm2:82-83). New returns FULL before doubling past (size_t)-1/2 and before (size_t)-1/sizeof (service.lm2:63-68), and zero-fills the new slots (service.lm2:73).
- D-S3 register order and reserve code: former reserves first and maps every reserve failure to FULL (lmx_service.lm2:164-165). New builds the row (service.lm2:187-196) before reserve (197), and returns the reserve status unchanged (198-199); reserve's INVALID for a missing arena, fields or entries (service.lm2:53-57) comes back as INVALID.
- D-S4 duplicate check order: former checks an entry with the same address after reserve (lmx_service.lm2:164, 167-172). New checks before any allocation (service.lm2:183-185). The outcome differs only when growth would fail: FULL in former, DUPLICATE in new.
- D-S5 target test: former requires classify = MSG_RECORD, type = DOMAIN_THREAD, stride = sizeof(LmxThread) and home = target_arena (lmx_service.lm2:156-157); unregister repeats it (lmx_service.lm2:256-259). New requires Arena\value\owns(target_arena) and Message\value\is_thread (service.lm2:172-175; unregister 222-223). The stride test has no visible counterpart here; Message\value\is_thread was not read.
- D-S6 open_room status: former open_room refuses when at > len (lmx_service.lm2:131-132) and register maps that to INVALID (lmx_service.lm2:174-175). New has no such step; the memmove at service.lm2:201-202 returns no status.
- D-S7 unregister: former checks entry match (lmx_service.lm2:254-255), then kind (256-259), then target\service (260-261). New checks entry match and home (service.lm2:220-221), owns and is_thread (222-223), then thread\service (225-226). Same result codes. New also writes 0 into the vacated slot (service.lm2:233); former close_gap does not clear it (lmx_service.lm2:139-148).
- D-S8 midpoint: former `(low + high) / 2U` (lmx_service.lm2:118); new `low + (high - low) / 2U` (service.lm2:132). Same result for counts below half of the size_t range.
- D-S9 post refusals: former ignores the result of lmx_arena_release on each MISSING path (lmx_service.lm2:209, 216, 222, 230) and returns MISSING. New absent\release returns INVALID when Ownership\arena\release fails (service.lm2:240-241), otherwise MISSING (242). New also tests the thread record for null before reading its mail (service.lm2:260-262); former reads `target_thread\mail` with no null test (lmx_service.lm2:226-227).
- D-S10 release: former frees the entries buffer (lmx_service.lm2:270-272) and clears data, len, cap (273-275). New sets Array length and storage to 0 (service.lm2:93-94) and frees nothing; the storage is arena-owned.

###### Service: verdict

changed. Changed: reserve, register, post, unregister, release (D-S1 to D-S10). Carried: open, count, at, point, find. Merged: entries_len, entries_cap, address_order, compare, open_room, close_gap. Not carried: entries_data, set_data, set_len, set_cap. Moved: 0. Counts: 20 former items; carried 5, changed 5, moved 0, merged 6, not carried 4.
Missing parts: none of the 20 is absent. The target stride test (D-S5) has no visible counterpart; Message\value\is_thread was not read to confirm it is covered.

---

##### Module 2: manager

Former: lmx_manager.lm2 (134 lines). New: manager.lm2 (172 lines).

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_manager_init | fn | 7 | Manager\control\init (manager.lm2:47-51); Manager\creation\create (27-43) | changed | D-M1, D-M7 |
| lmx_manager_bind | fn | 23 | Manager\binding\bind (manager.lm2:57-66) | changed | D-M2 |
| lmx_manager_api | fn | 34 | Manager\dispatch\round (manager.lm2:162-172); table Manager\API (8-15) | merged | former caller lmx_settle.lm2:63 now calls Manager\dispatch\round (settle.lm2:49) |
| lmx_manager_add | fn | 42 | Manager\pair\add (manager.lm2:71-80) | changed | D-M3 |
| lmx_manager_remove | fn | 59 | Manager\pair\remove (manager.lm2:81-90) | carried | validation only, as former |
| lmx_manager_take | fn | 70 | Manager\reference\take (manager.lm2:94-107) | carried | D-M6 (unbound and null-child paths) |
| lmx_manager_count | fn | 89 | Manager\members\count (manager.lm2:108-115) | carried | |
| lmx_manager_step | fn | 96 | Manager\cycle\step (manager.lm2:120-141) | changed | D-M4, D-M5, D-M8 |
| lmx_manager_round | fn | 120 | Manager\round\run (manager.lm2:147-161) | carried | same loop, same codes |

New items with no former function: Manager\status (16-19); Manager\value\fields (20-26); Manager\creation\create (27-43), which replaces the allocation inside lmx_thread_scheduler_open (lmx_thread.lm2:270-289, outside this comparison).

###### Manager: behaviour differences

- D-M1 init: former init clears the owner (lmx_manager.lm2:11) and the cursor (12); the owner is bound later by bind (lmx_thread.lm2:284). New init resets only the cursor (manager.lm2:51); the owner is fixed at creation (manager.lm2:38). The scheduler_open path ends in the same state; a standalone init no longer unbinds.
- D-M2 bind: former rejects only a null owner (lmx_manager.lm2:24); new also rejects a non-Thread owner (manager.lm2:59).
- D-M3 add: former rejects a slot whose owner is not a THREAD by arena domain (lmx_manager.lm2:48-49, lmx_domain_type) before the parent lookup. New has no domain test; the parent lookup returns 0 for a non-Thread (manager.lm2:77; thread.lm2:21-24, 32-36), so INVALID comes out by another path.
- D-M4 step poll: new step first runs Thread\cycle\poll_children on the owner and returns INVALID if it fails, before any child is taken (manager.lm2:126-127; thread.lm2:383-405). Former lmx_manager_step has no poll (lmx_manager.lm2:96-119). The former poll has three callers: lmx_turn.lm2:87, lmx_root.lm2:274, lmx_settle.lm2:161. New poll also refuses a non-Thread child with INVALID (thread.lm2:390-391); former skips a null child (lmx_thread.lm2:802).
- D-M5 step null child: former returns INVALID right after the take when the child is null, before tick and finish (lmx_manager.lm2:105-107). New has no null test: tick (manager.lm2:136) and finish (137-138) run before the INVALID on the turn outcome (139-140). Reachable only when a schedule's owner is 0.
- D-M6 take: former returns 0 without moving the cursor when the owner is unbound (lmx_manager.lm2:74-75). New resets the cursor when the count is 0 (manager.lm2:100-102); the owner is always set in the new code. Former returns 0 for a null child after advancing the cursor (lmx_manager.lm2:84-86); new returns Thread\references\schedule(child) with no test (manager.lm2:105-107).
- D-M7 API table: former stores seven C function pointers per manager, filled by init (lmx_manager.lm2:13-20). New stores a pointer to the shared group DATA Manager\API (manager.lm2:8-15; set at manager.lm2:40). The seven entries match; a per-manager table no longer exists.
- D-M8 running read: former reads message\running plainly (lmx_thread.lm2:535-540); new reads it with a relaxed atomic load (thread.lm2:282-286). Minor.

###### Manager: verdict

changed. Changed: init, bind, add, step (D-M1 to D-M8). Carried: remove, take, count, round. Merged: api (into Manager\dispatch\round). Moved: 0. Counts: 9 former items; carried 4, changed 4, moved 0, merged 1, not carried 0.
Missing parts: none. The callee Thread\execution\turn (thread.lm2:425-453) differs from former lmx_thread_turn (lmx_thread.lm2:679-771); that callee is outside this item and was not compared.

---

##### Module 3: orphan

Former: lmx_orphan.lm2 (185 lines). New: orphan.lm2 (179 lines).

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_orphan_init | fn | 7 | Orphan\creation\create (orphan.lm2:6-21) | changed | D-O1 |
| lmx_orphan_count | fn | 14 | Orphan\counters\count (orphan.lm2:32-45) | carried | same loop and null skip |
| lmx_orphan_reclaimed | fn | 31 | Orphan\counters\reclaimed (orphan.lm2:46-50) | carried | |
| lmx_orphan_adopt | fn | 36 | Orphan\adoption\adopt (orphan.lm2:58-96); Thread\adoption\move (thread.lm2:252-278); Reparent\pair\preflight (reparent.lm2:449-450) | changed | D-O2 to D-O9 |
| lmx_orphan_reclaim | fn | 100 | Orphan\reclamation\reclaim (orphan.lm2:101-129) | changed | D-O10 to D-O13 |
| lmx_orphan_maintain | fn | 127 | Orphan\cycle\maintain (orphan.lm2:134-160) | changed | D-O14 to D-O16 |
| lmx_orphan_release | fn | 169 | Orphan\owner\release (orphan.lm2:164-179) | carried | former service and manager params are unused in its body; new drops them |

New items with no former function: Orphan\status (2-5; owner_refused replaces OWNER_REFUSED; no FULL); Orphan\value\fields (22-28).

###### Orphan: behaviour differences

- D-O1 init: former validates the caller-owned ledger and that the owner has a children Array (lmx_orphan.lm2:8-11). New creates a kernel record (orphan.lm2:13-21) and also requires the owner's arena to equal the given arena (orphan.lm2:11). Former had no arena test.
- D-O2 adopt inputs: former takes orphan (message) and orphan_arena and refuses unless the thread's message is that orphan and its slot arena is orphan_arena (lmx_orphan.lm2:36, 49). New has neither parameter; it refuses a zero owner or child arena (orphan.lm2:69-72).
- D-O3 adopt FULL: former maps a failed child add to ORPHAN_FULL (lmx_orphan.lm2:69-71). New has no FULL status (orphan.lm2:2-5); the same failure is INVALID from the move (orphan.lm2:75-76).
- D-O4 adopt preflight codes: former returns OWNER_REFUSED only for LMX_REPARENT_OWNER and INVALID for any other non-OK code (lmx_orphan.lm2:55-59). New returns owner_refused for any non-zero preflight result (orphan.lm2:67-68).
- D-O5 adopt move order: former detaches from the old parent first (lmx_orphan.lm2:65), then appends to the owner (67-69), re-attaching on failure (70). New Thread\adoption\move appends to the owner first (thread.lm2:269-273), then removes from the previous parent (274-276). The order is that of former lmx_thread_adopt (lmx_thread.lm2:376-418), not of former orphan adopt.
- D-O6 second preflight: former runs it inside lmx_thread_child_add (lmx_thread.lm2:326-331), only when the child has a slot or a graph, and after the child is detached. New runs it inside Thread\adoption\move (thread.lm2:259-260), unconditionally and before any change.
- D-O7 manager source: former takes the manager as a parameter (lmx_orphan.lm2:36, 87); the caller passes root\manager (lmx_root.lm2:448). New reads the owner's scheduler (orphan.lm2:85) and adds to it only when non-null (86-87). Same object only if root\manager is the owner's scheduler; not checked here.
- D-O8 registry arena: new requires a non-null registry to be owned by the owner's arena (orphan.lm2:73-74). Former has no such test.
- D-O9 rollback: former re-attaches to the old parent with no checks and ignores the result (lmx_orphan.lm2:74-75, 84-85, 91-92). New rollback calls Thread\adoption\move(child; previous) (orphan.lm2:80, 91), which re-runs preflight and membership tests (thread.lm2:257-260); its result is ignored. If that refuses, the child stays under the owner while adopt returns INVALID. Whether it can refuse on this path was not verified.
- D-O10 reclaim preconditions: former checks only ledger, child, orphaned and slot (lmx_orphan.lm2:104-105). New also refuses when the child still has children (orphan.lm2:106), when its lane has not ended (106), or when RunningLane join fails (109-110). The former lmx_thread_finish comment says finish refuses while the record has children (lmx_thread.lm2:689-695); its body returns OK unconditionally (lmx_thread.lm2:1009-1012).
- D-O11 reclaim mail: former lmx_thread_mail_close refuses when the child has no mail (lmx_thread.lm2:521-523), so reclaim returns INVALID (lmx_orphan.lm2:110-111). New skips the close when \thread\mail = 0 (orphan.lm2:114-116).
- D-O12 reclaim registry: former unregisters through the caller's service parameter, and only when it is non-null (lmx_orphan.lm2:112-116). New unregisters through the thread's own \thread\service whenever it is set (orphan.lm2:117-119).
- D-O13 reclaim arena release: former ignores lmx_arena_release's result and returns OK (lmx_orphan.lm2:123-125). New returns INVALID when Ownership\arena\release fails (orphan.lm2:126-127), after the child is detached and its orphan fields cleared (orphan.lm2:120-125); the count is not incremented. New release also refuses a thread with a lane, a parent or prepared children (ownership.lm2:160-175); former did not test these.
- D-O14 maintain signature: former takes service and manager (lmx_orphan.lm2:127). Manager is unused in its body; service goes only to reclaim (lmx_orphan.lm2:159). New takes ledger and now (orphan.lm2:134); reclaim gets the registry from the thread (D-O12).
- D-O15 maintain gate and reads: former tests running and handoff_ready inline (lmx_orphan.lm2:147); new calls Settle\value\ready (orphan.lm2:149; settle.lm2:9-13), the same two conditions with relaxed loads. Former reads message\success plainly (lmx_orphan.lm2:148); new loads it atomically (orphan.lm2:150). Former refuses a null message (lmx_orphan.lm2:144); new has no message test (orphan.lm2:142-143).
- D-O16 stop helpers: Thread\stop\request stores stopped := 1 when now = 0 (thread.lm2:352-355); former lmx_stop_request stores 0 (lmx_thread.lm2:879-880). Thread\cycle\close ages the stop with Clock\stamp_age\read (thread.lm2:379-381); former lmx_stop_close uses now - child\stopped (lmx_thread.lm2:956-958).

###### Orphan: verdict

changed. Changed: init, adopt, reclaim, maintain (D-O1 to D-O16). Carried: count, reclaimed, release. Moved: 0. Merged: 0. Not carried: 0. Counts: 7 former items; carried 3, changed 4, moved 0, merged 0, not carried 0.
Missing parts: none of the 7 is absent. Former FULL status and the orphan_arena identity check (D-O2, D-O3) are replaced, not kept.

---

##### Points for the lead

1. PORTING.md:179 says the arena of an unsuccessfully finished child is handed to the parent ("арена передаётся родителю"). Former reclaim (lmx_orphan.lm2:123) and new reclaim (orphan.lm2:126) both release it. The map sentence matches neither code version. This is a document inconsistency, not a former-to-new difference.
2. D-O9: the rollback now re-runs the reparent preflight and ignores the result. Not verified whether it can refuse.
3. D-O10: the new reclaim refusals (children, lane, join) are absent from the former body, and the former finish comment states the children rule. The new code follows the comment; the former body does not.
4. D-M4: the new manager step polls the owner's children before every turn. The former poll ran only at turn end, in the root cycle and in settle.
5. Former root passes root\manager and root\service into adopt, maintain and release (lmx_root.lm2:448, 484, 538). New adopt takes the registry as a parameter and the manager from the owner (D-O7); reclaim and maintain read the registry from the thread (D-O12, D-O14).

#### 5.2.7 A7 — ownership, child, checkpoint

#### A7: former arena (ownership and checkpoint parts) and former child vs kernel-draft ownership, child, checkpoint

##### 0. Header

Git HEAD: `a311de980`. Read only with `git show HEAD:<path>`; line numbers below are the line numbers of those blobs (`cat -n`).

| Input | Path | Lines |
| --- | --- | --- |
| Former arena | `dev/pointer_forms/sonnet/s5/src/l2src/lmx_arena.lm2` | 1166 (ledger `source_lines` 1166; the assignment said 1167) |
| Former child | `selfbuild/src/l2src/lmx_child.lm2` | 188 |
| New ownership | `lmx-dev/kernel-draft/kernel/ownership.lm2` | 185 |
| New child | `lmx-dev/kernel-draft/kernel/child.lm2` | 181 |
| New checkpoint | `lmx-dev/kernel-draft/kernel/checkpoint.lm2` | 84 |
| Porting map | `lmx-dev/kernel-draft/PORTING.md` | 328 |
| Ledger | `lmx-dev/kernel-draft/module-ledger.json` | rows at 1266-1316 (arena), 1629-1676 (child) |

Scope: the ledger row for the former arena lists components `arena`, `ownership`, `checkpoint`. Only the ownership and checkpoint items are compared (sections 2-3). The 38 arena-only callables are listed in section 5 and not compared. The former arena has 48 `fn`/`sub` callables and the former child has 9. Locations were taken from the HEAD text, not from the static catalogue.

Status legend: carried, changed, moved, merged, not carried, not compared. No item is fully carried: every ownership, checkpoint and child item differs in some behaviour (section 6).

##### 1. Summary counts

| Module | Former items | Carried | Changed | Moved | Merged | Not carried | Not compared |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ownership (arena) | 4 | 0 | 2 | 0 | 0 | 2 | (arena rows in section 5) |
| checkpoint (arena) | 6 | 0 | 2 | 0 | 1 | 3 | - |
| child (former child) | 9 | 0 | 6 | 0 | 2 | 1 | - |

Ownership and checkpoint rows here are the 10 arena callables that map to these modules. The other 38 arena callables are in section 5.

##### 2. Table: ownership

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_arena_attach | fn | 840-1001 | Ownership\pair\preflight (ownership.lm2:10-42), Ownership\pair\attach (43-82) | changed | splice of chains, reserves, absents, retained, chunk chain; no index, array, impl, type-row move; D-O1..D-O9 |
| lmx_arena_release | fn | 1009-1043 | Ownership\arena\release (160-185) calls Arena\owner\release (arena module, line 184) | changed | guards added; core release outside this module; D-O10..D-O13 |
| lmx_arena_rehome_primitive_owners | sub | 803-830 | none | not carried | only caller is attach (line 959); map silent |
| lmx_arena_impl_truncate | sub | 1097-1115 | none | not carried | called by release (line 1029); implements (D-105) not in new modules |

##### 3. Table: checkpoint

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_arena_mark | fn | 367-371 | Checkpoint\pair\mark (checkpoint.lm2:8-36) | changed | returns block-list head; new returns a record in a scratch arena; D-K1..D-K3 |
| lmx_arena_revert | fn | 377-393 | Checkpoint\point\revert (checkpoint.lm2:41-84) | changed | new validates before mutating, refuses on retained/execution-root change, rolls back chunk tail; D-K4..D-K9 |
| lmx_arena_drop | fn | 298-363 | Checkpoint\point\revert chunk release (checkpoint.lm2:63-71) | merged | only the chunk release has a counterpart; index (360), array (335), type (325), block (362) parts have none; GC use goes to collection (not reviewed) |
| lmx_arena_array_drop | fn | 233-251 | none | not carried | array list absent from new model; called by drop (335) |
| lmx_arena_hot_unlink | sub | 256-270 | none | not carried | hot-kind subsequence absent; called by array_drop (244) |
| lmx_arena_impl_prune | sub | 1117-1142 | none | not carried | called by revert (391), D-105 implements pruning; map silent |

##### 4. Table: child (former lmx_child.lm2)

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_child_create_profiled | fn | 10-43 | Child\source\create (child.lm2:12-29) | changed | D-C1..D-C7; thread record now made by Thread\source\create (child.lm2:25), not in these modules |
| lmx_child_create | fn | 45-47 | merged into Child\source\create (profile argument) | merged | wrapper with profile 0 |
| lmx_child_reserve_profiled | fn | 48-77 | Child\reservation\reserve (child.lm2:40-76) | changed | D-C8..D-C11 |
| lmx_child_reserve | fn | 79-80 | merged into Child\reservation\reserve | merged | wrapper with profile 0 |
| lmx_child_thread | fn | 82-113 | Child\prepared\bind (child.lm2:81-95) | changed | D-C12; absent from ledger old_symbols |
| lmx_child_service | fn | 115-118 | none (registry argument: child.lm2:37, 58) | not carried | parent service getter has no counterpart; absent from ledger old_symbols |
| lmx_child_publish_prepared | fn | 120-161 | Child\publication\publish (child.lm2:100-145) | changed | D-C13..D-C16 |
| lmx_child_drop_prepared | fn | 163-175 | Child\owner\drop_prepared (child.lm2:149-167) | changed | D-C17 |
| lmx_child_handoff | fn | 177-188 | Child\handoff\attach (child.lm2:173-181) + Ownership\pair\attach, Ownership\arena\release | changed | D-C18 |

##### 5. Table: arena items not compared (arena module, collection, implements)

Owner column is what the ledger or porting map names. None of these rows is in the ownership or checkpoint modules.

| former item | kind | former line | owner per map or ledger | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_arena_index_data | fn | 38-46 | arena | not compared | index accessor |
| lmx_arena_index_len | fn | 48-56 | arena | not compared | index accessor |
| lmx_arena_index_cap | fn | 58-64 | arena | not compared | index accessor |
| lmx_arena_index_set_data | sub | 66-75 | arena | not compared | index accessor |
| lmx_arena_index_set_len | sub | 77-86 | arena | not compared | index accessor |
| lmx_arena_index_set_cap | sub | 88-95 | arena | not compared | index accessor |
| lmx_arena_open | fn | 97-119 | arena (not in ledger old_symbols) | not compared | empty-arena precondition |
| lmx_arena_open_source_view | fn | 124-129 | arena | not compared | source-view flag |
| lmx_arena_open_simple | fn | 134-144 | arena | not compared | simple arena |
| lmx_arena_find | fn | 150-152 | arena | not compared | lookup |
| lmx_arena_hot_kind | fn | 162-166 | arena | not compared | hot kind test |
| lmx_arena_kind_list | fn | 172-176 | arena | not compared | list selector |
| lmx_arena_find_profiled | fn | 178-203 | arena | not compared | lookup |
| lmx_arena_array | fn | 211-228 | arena (map 90 Arena\request\allocate) | not compared | array join to list and block list |
| lmx_arena_span | fn | 274-280 | arena (index insert) | not compared | index insert |
| lmx_arena_take_n | fn | 401-403 | arena (map 90) | not compared | allocation |
| lmx_arena_take_n_profiled | fn | 405-442 | arena (map 90; ledger old_symbols) | not compared | allocation; ledger note says issue moved with ownership |
| lmx_arena_take | fn | 444-446 | arena | not compared | allocation |
| lmx_arena_seal_profile | fn | 454-471 | map silent | not compared | seals profile arrays |
| lmx_arena_take_profiled | fn | 473-475 | arena | not compared | allocation |
| lmx_arena_take_struct_role | fn | 480-482 | arena | not compared | allocation |
| lmx_arena_take_struct_physical_role | fn | 484-505 | arena | not compared | allocation |
| lmx_arena_pointer_void_read | fn | 507-513 | arena | not compared | access contract |
| lmx_arena_pointer_void_write | fn | 515-522 | arena | not compared | access contract |
| lmx_arena_pointer_char_read | fn | 524-530 | arena | not compared | access contract |
| lmx_arena_pointer_char_write | fn | 532-539 | arena | not compared | access contract |
| lmx_arena_pointer_cells_profiled | fn | 541-582 | arena | not compared | allocation |
| lmx_arena_take_record_profiled | fn | 587-589 | arena | not compared | allocation |
| lmx_arena_take_record | fn | 592-594 | arena | not compared | allocation |
| lmx_arena_take_leaf | fn | 603-642 | arena | not compared | allocation |
| lmx_arena_take_dense | fn | 651-675 | arena | not compared | allocation |
| lmx_arena_take_flat | fn | 683-708 | arena | not compared | allocation |
| lmx_arena_take_pointers | fn | 715-753 | arena | not compared | allocation |
| lmx_arena_scalar_cells_profiled | fn | 757-797 | arena | not compared | allocation |
| lmx_arena_generation_next | fn | 1049-1060 | collection (map 161) | not compared | GC generation |
| lmx_arena_impl_room | fn | 1064-1089 | implements (map 254-255, open) | not compared | implements table growth |
| lmx_arena_impl_contract_retain | sub | 1146-1150 | implements | not compared | contract refcount |
| lmx_arena_impl_contract_release | sub | 1153-1166 | implements | not compared | contract free |

##### 6. Behaviour differences

###### 6.1 Ownership (former arena vs ownership.lm2)

- D-O1 attach, empty donor: former returns 0 with no change when the donor has no index, arrays, blocks, native rows or names (arena 858-861). New has no such case; the donor must pass preflight, which requires `ready` and `root` (ownership.lm2:13) and a valid chain (line 40).
- D-O2 attach, refusals: former refuses (1) for null, source-view and self (854-857), blocks/native (865-868), impl room (871-872), donor intervals (879-916). New returns invalid (1) for null/equal (11-12), not ready or no root (13-14), non-Message owner (20-21), and invalid chain (40-41). It returns refused (2) for canonical mismatch or self-canonical (16-17), thread lane (27-28), handoff_ready 0 (29-30), running or turn (31-32), parent/prepared/mail (33-34), children (35-37) and execution roots (38-39). Former attach never returns 2.
- D-O3 attach, overlap: former refuses when a donor interval overlaps a different destination entry or a foreign unsealed array sits there (891-895, 885-886). No counterpart; the new model has no intervals.
- D-O4 attach, moves: former moves arrays and hot arrays by prepending them (960-975), index rows (917-944), names (946), native (955-956), impl table (985-996), type rows (998-999). New appends chains of slot names, declarations, native, comments, reserves, absents (53-58, 83-138), appends the chunk chain (67-72) and prepends retained (73). Impl table and type rows are not moved.
- D-O5 attach, thread state: new sets the owner thread's schedule slot arena to 0 and its state to `done` (59-66). Former attach changes no Thread state. Porting map 178-182 describes this for a finished child, so the new code follows the map.
- D-O6 attach, gate: new takes the canonical context gate around the splice (49-50, 81). Former attach takes no gate.
- D-O7 attach, rollback: former undoes inserted index rows on refusal (930-936, 946-953). New has no fallible step after preflight, so it needs no rollback.
- D-O8 attach, execution roots: former does not refuse on `execution_roots`. New refuses (38-39). Porting map 228-231 requires this refusal.
- D-O9 attach, return values: former returns 0 or 1 (the blocks move result at line 1000). New returns 0 ok, 1 invalid, 2 refused.
- D-O10 release, null: former returns 1 (1011-1012). New returns status ok, 0 (161-162).
- D-O11 release, refusals: former has none; it clears `execution_roots` (1041). New refuses for thread lane, parent, prepared, children, state turn, execution roots (163-181) and invalid chain (182-183).
- D-O12 release, result: former returns the blocks dispose status (1020, 1042). New calls Arena\owner\release (184) and returns status ok (185) whatever that call returns (the call's result is not read).
- D-O13 release, type rows and impl: former forgets type rows (1013-1015) and truncates the impl table (1029-1035). New wrapper does neither. Whether Arena\owner\release does them is not in this review.

###### 6.2 Checkpoint (former arena vs checkpoint.lm2)

- D-K1 mark signature: former takes only the arena and returns the block-list head (367-370). New takes a scratch arena and returns a record there (checkpoint.lm2:8, 14).
- D-K2 mark refusals: former refuses only a null arena (368). New also refuses: scratch null or equal to arena, arena root null, arena not ready, `arena\last = 0`, canonical arena, invalid chain (9-12). An empty former block list gives mark 0, a valid restore point (369-370); in the new code an arena with no chunk gets 0, which the caller treats as failure (child.lm2:18-21).
- D-K3 mark snapshot: former records only the block-list head. New records last chunk, used count, root, ready, nine table heads, retained head, execution-root head and opened (checkpoint.lm2:17-33).
- D-K4 revert identity: former accepts any mark. Its loop (381) drops blocks until the head equals the mark or the list is empty, so a mark not on the list drops every block. New checks arena and root identity (44-48), that the saved last chunk is in the chain (49-54) and the used bounds (53).
- D-K5 revert, retained and execution roots: new refuses (returns 1) when the retained head or execution-root head changed since the mark (56-57). Former has no such check. Porting map 195-197 requires the refusal.
- D-K6 revert, tail: new restores the saved used count of the last chunk (65-66), which is the tail rollback the map describes (194-195). Former only drops whole blocks added after the mark (381-389) and has no tail snapshot. Cells taken from a chunk that existed at mark time are therefore not rolled back in the former code. The allocation path in lmx_pool is not read here, so this should be confirmed there.
- D-K7 revert, atomicity: former returns 1 part-way if a block drop fails (383-384), after earlier blocks are gone. New finishes all refusals (42-61) before any mutation (62-83); its chunk loop cannot fail.
- D-K8 revert, arena-only steps: former also forgets type rows (325) and prunes the impl table (391). New has neither step; the map row 91 says local model rows are not supported yet.
- D-K9 revert, gate and restored state: new takes the canonical gate (62, 83) and restores root, ready, nine table heads and opened (72-82). Former takes no gate and restores none of these (the arena has no such heads in the former model).

###### 6.3 Child (former lmx_child.lm2 vs child.lm2)

- D-C1 create, result: former checks `lmx_range_home(src_arena, result) == src_arena` (18-22). New create takes no result argument; the owned-address check is only in reserve (child.lm2:46, `Arena\address\owns`).
- D-C2 create, limit: new refuses `limit = 0` (child.lm2:13) and passes limit to Thread\source\create (25). Former has no limit.
- D-C3 create, profile import: former imports the profile into the child range index and reverts on failure (24-29). New has no import; profile goes only to GraphTransfer\request\copy (22).
- D-C4 create, scratch: new opens a scratch arena (15) and releases it on every exit (20, 28). Former has no scratch arena.
- D-C5 create, mark refusal: new mark refuses an arena with no chunk and other cases (see D-K2), so create returns 0 (child.lm2:18-21). Former mark never refuses, so creation proceeds on an empty child arena. This is the main behaviour change in create.
- D-C6 create, thread record: former takes the thread record and sets running 1, success 0, handoff_ready 0 and graph (34-42). New delegates to Thread\source\create (25); the initialisation is not in these modules, so it is not compared.
- D-C7 create, revert on failure: former reverts on import, copy and thread failures (26, 32, 36). New reverts when child is 0 (27). Revert result ignored in both.
- D-C8 reserve, refusals: new refuses when the parent's arena is not source_arena, when source equals child arena (44-45), and when the registry is not owned (48-49). Former has none of these in reserve.
- D-C9 reserve, order: former creates the child first and, if the reservation take fails, releases the child arena (59-62). New creates the reservation row in source_arena first (50-61), then the child (62). On child failure new returns 0 and leaves the unlinked row in source_arena (no release). Former makes no such row.
- D-C10 reserve, thread field: former sets reservation thread to 0 (66) and only bind sets it (108). New sets entry thread to child at reserve (66). Consequence: former publish releases and refuses an unbound reservation (136-139); in the new code an unbound reservation cannot occur.
- D-C11 reserve, registry: former registers each child with the parent's service `t\service` (115-118, 146-147); the registry is not an argument. New stores a registry argument per reservation (58) and registers only when it is non-null (publish 122).
- D-C12 bind: former checks the child thread identity, its MSG_RECORD/THREAD classification, stride and home, its schedule slot's classification, stride, home and `slot\arena == arena` (86-102), and opens the children array when null (103-106). New checks the row, and that the entry arena equals the Thread arena (90); it returns invalid when the child's children array is null (90) and does not open it. Range checks have no counterpart.
- D-C13 publish, row handling: former detaches all rows, releases the child arena of every failed row and keeps none (130-132, 136-139, 143, 149-150). New keeps a failed row in `fields\prepared` when its child arena is not released (135-142, 144). It releases only when child fields are valid, child arena equals the Thread arena, and child parent is 0 (132); mail is closed first (133).
- D-C14 publish, checks: new refuses when parent's arena differs from arena (102) and when a result is not owned by arena (119-120). Former checks result only in create (19).
- D-C15 publish, result slot: former writes the child's result field before membership add (141). New writes it only after success (123). Not observable, because a failed child is released.
- D-C16 publish, membership: former removes membership on registration failure (148); new does the same (128). Carried.
- D-C17 drop_prepared: former clears the list first, releases every child arena, ignores the results, returns OK (169-175). New closes the child's mail first (160-162), releases through Ownership\arena\release with its refusals (163), returns invalid at the first failure and leaves the rest in the list (165-166).
- D-C18 handoff: former returns the attach status (0 or 1) and closes child graph metadata when the status is 0 (183-186). New returns invalid for any non-zero attach (179-180) and otherwise returns Ownership\arena\release(child_arena) (181). That release can return 2 (refused), a value not in Child's status enum (child.lm2:2-4). Graph close moves into Arena\owner\release, which is not read here.

##### 7. Verdicts

- ownership.lm2: changed. The attach and release structure is kept as preflight, splice and guarded release, but the new code changes behaviour (D-O1..D-O13). Missing parts: impl table move (arena 869-872, 985-996) and its release truncate (1029); type-row move and forget (997-999, 1013-1015); index and address merge (876-944); arrays and hot arrays (960-975); primitive owner rehome (803-830, 959); sealed-donor check (885-886); core release (arena module, line 184).
- checkpoint.lm2: changed. Mark and revert are reproduced with a different snapshot and refusal model (D-K1..D-K9). Missing parts: local model rows (map 91; arena 325, 1014); impl prune (391); array and hot unlink (233-270); range drop (360) and block dispose (387). GC part of drop goes to collection.
- child.lm2: changed. All five ledger old_symbols have a home (create, reserve, publish_prepared, drop_prepared, handoff). Two former functions are absent from the ledger old_symbols: lmx_child_thread (present as Child\prepared\bind) and lmx_child_service (not carried). Missing parts: range classification and children open in bind (89-107); result home check in create (18-22); profile import (24-29); unconditional failed-row release (136-139); the parent service getter (115-118).

##### 8. Arena items the porting map gives to ownership or checkpoint that are not in those new modules

| former item | map row (PORTING.md line) | map destination | where it is now | note |
| --- | --- | --- | --- | --- |
| lmx_arena_blocks_dispose_all, lmx_arena_release | 89 | Arena\owner\release (arena module): detach owned chunks first, then free | ownership.lm2:184 calls it after guards | core release is not in ownership.lm2 |
| lmx_arena_take_n_profiled ("issue") | 90; ledger note for arena row | Arena\request\allocate and room\take (arena module) | not in ownership.lm2 or checkpoint.lm2 | ledger note names issue ("Выдача") with ownership, attach and revert; map gives it to arena |
| local model rows: type forget and rollback in drop (325), release (1014-1015), attach (997-999) | 91 (checkpoint row: local model rows not supported yet); 122-125 (open) | open duty, given to checkpoint in row 91 | absent from checkpoint.lm2 and ownership.lm2 | map says they are not supported yet |
| implements (D-105) correspondences: prune (391), truncate (1029), attach move (985-996) | 254-255 (implements is a separate open duty of the new kernel) | not assigned to ownership or checkpoint | absent from both | listed here because revert and release call them |
| address index lookups: lmx_range_entry_at (attach 926), lmx_range_home (child former 19) | 92 (lmx_range_entry_at, lmx_range_home) | Arena\address\owns, Arena\value\owns (arena module) | not in ownership.lm2; child.lm2:46, 48 use Arena\address\owns, Arena\value\owns | the map does not name lmx_range_add_view, lmx_range_forget_view or lmx_range_drop (attach 929-950; drop 360); they have no counterpart in ownership.lm2 |

Map silent (not given to ownership or checkpoint anywhere in PORTING.md): primitive owner rehome (803-830, called at 959), sealed-donor check (885-886), arrays and hot arrays transfer in attach (960-975), `lmx_arena_seal_profile` (454-471), and `lmx_arena_open` precondition (100-116).

Present, not missing: map 150 (child publish, drop, handoff to child.lm2 and ownership.lm2) and map 227-231 (active token refuses attach and release) are in child.lm2 and ownership.lm2 (38-39, 180-181).

#### 5.2.8 A8 — manager_running, running_lane, running_work, schedule, turn

#### A8: former running manager, running lane, schedule and turn against the kernel-draft modules

Task: OPUS-PLAN-FIRST-G-20261206-H2 v2, item 1 (read-only comparison). Source: git HEAD. Nothing in the repository was edited, staged or committed; no check, bootstrap or compiler was run.

##### Inputs

Former files (`git show HEAD:<path>`, `wc -l` of the blob):

| path | lines |
| --- | --- |
| dev/pointer_forms/sonnet/s5/src/l2src/lmx_manager_running.lm2 | 243 |
| dev/pointer_forms/sonnet/s5/src/l2src/lmx_manager_running_lane.lm2 | 124 |
| selfbuild/src/l2src/lmx_schedule.lm2 | 36 |
| selfbuild/src/l2src/lmx_turn.lm2 | 102 |

The brief gave 244, 124, 37 and 103. The `wc -l` counts above are the ones used; the ledger `source_lines` (243, 124, 36, 102) agrees with them.

New modules (`git show HEAD:lmx-dev/kernel-draft/kernel/<module>.lm2`, `wc -l`):

| module | lines |
| --- | --- |
| manager_running.lm2 | 90 |
| running_lane.lm2 | 59 |
| running_work.lm2 | 142 |
| schedule.lm2 | 62 |
| turn.lm2 | 54 |

Other sources, read only to find new homes or to resolve return codes:
- Former constants and contract comments: seed/base/src/l2src/lmx_turn.h.lm1, lmx_schedule.h.lm1, lmx_manager.h.lm1, lmx_manager_running.h.lm1, lmx_gc.h.lm1, lmx_child.h.lm1, lmx_post.h.lm1.
- Former callees: selfbuild/src/l2src/lmx_manager.lm2, lmx_thread.lm2, lmx_child.lm2, lmx_post.lm2, lmx_gc.lm2; dev/pointer_forms/sonnet/s5/src/l2src/lmx_implements.lm2.
- New callees: kernel-draft kernel/manager.lm2, thread.lm2, child.lm2, post.lm2, collection.lm2, clock.lm2, platform.lm2.
- Porting map: kernel-draft/PORTING.md lines 148, 149, 154, 155. Ledger: kernel-draft/module-ledger.json, the four former rows (all PARTIAL, MAPPED).
- Catalogue: build2/lmx_dev/catalogue/catalogue.sqlite, read only, used for declaration lookup. Its file hashes equal HEAD for every kernel-draft module used here.

Legend. Former: M = lmx_manager_running.lm2, L = lmx_manager_running_lane.lm2, S = lmx_schedule.lm2, T = lmx_turn.lm2, LM = selfbuild lmx_manager.lm2, LT = lmx_thread.lm2, LC = lmx_child.lm2, LP = lmx_post.lm2, LG = lmx_gc.lm2, H = seed/base header. New (all under kernel-draft/kernel/): MR = manager_running.lm2, RL = running_lane.lm2, RW = running_work.lm2, SC = schedule.lm2, TU = turn.lm2, MG = manager.lm2, TH = thread.lm2, PL = platform.lm2, CL = clock.lm2, CH = child.lm2, PO = post.lm2, CO = collection.lm2. Line numbers are as `cat -n` shows them.

Windows search: every kernel-draft kernel/*.lm2 at HEAD was searched for CreateThread, WaitForSingleObject, Sleep, CloseHandle, GetCurrentThreadId, WAIT_OBJECT_0, WAIT_TIMEOUT, INFINITE, win32, and `os:`. No match. RW:1 includes only `<pthread.h>`; PL:1-4 include only pthread, sched, time and errno. Every Windows item below is therefore "not found".

Ledger note: the ledger `old_symbols` lists are incomplete. The row for L lists only `lmx_mgr_work_entry`. The row for M omits lane_pause, lane_start, lane_reap, lane_join and posix_start. The row for T omits lmx_turn_end, lmx_turn_boundary_fail and lmx_turn_cycle_reading.

---

##### Module 1: manager_running (former M)

New homes: MR, RL, RW; generic parts in MG, SC, PL.

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lane_pause | fn (win) | M:13 | not found | not carried | Sleep(1) absent |
| lane_start | fn (win) | M:17 | not found | not carried | CreateThread path absent |
| lane_reap | fn (win) | M:31 | not found | not carried | WaitForSingleObject, CloseHandle absent |
| lane_join | fn (win) | M:40 | not found | not carried | WaitForSingleObject(INFINITE) absent |
| lane_pause | fn (posix) | M:51 | PL:25-38 via RL:57 | changed | see M-D7 |
| posix_start | fn (posix) | M:61 | RW:128-142 (begin); pthread_create at RW:34 | merged | native callback c.lmx_callback_posix is not defined in these modules |
| lane_start | fn (posix) | M:71 | RL:27-43; RW:81-118, RW:23-38 | changed | see M-D8 |
| lane_reap | fn (posix) | M:101 | RL:10-13, RL:5-9, RL:14-22; RW:39-63 | changed | see M-D9 |
| lane_join | fn (posix) | M:118 | RL:14-22; RW:39-63 | changed | see M-D10 |
| body | fn | M:133 | RL:47-59 (execution.begin) | changed | see M-D11 |
| init | fn | M:149 | MR:13-18; MG:47-52 | changed | see M-D1 |
| add | fn | M:165 | MR:38-39; MG:71-80; SC:14 (domain check) | changed | see M-D2 |
| take | fn | M:180 | MR:45-46; MG:94-107 | changed | minor, see M-D3 |
| remove | fn | M:183 | MR:40-41; MG:81-90 | carried | same checks |
| count | fn | M:186 | MR:47-51; MG:111-115 | carried | same result for unbound |
| step | fn | M:189 | MR:56-75 | changed | see M-D4 |
| round | fn | M:212 | MR:81-90 | carried | inherits M-D4 through step |
| close | fn | M:226 | MR:19-33 | changed | see M-D5 |

Counts: 18 items; carried 3, changed 10, moved 0, merged 1, not carried 4.

Former caller of `lane_ended` (LT:979-987) maps to TH:317-321 (`Thread\control\lane_ended`) and is carried; that caller is in the thread module.

Behaviour differences:
- M-D1 init: M:153 clears `m\owner` to 0; MR:17-18 sets the API table and calls MG:47-52, which resets only the cursor, so the owner is kept. New owner is given at MG:27-43 creation; former owner came from bind (LM:23-32).
- M-D2 add: M:168-171 refuses a schedule whose arena/owner pair is not a thread (`lmx_domain_type`, implements:46-48); MG:71-80 has no such check and it moved to SC:12-16 at schedule creation. MG:59 also makes bind require `Message\value\is_thread` (former LM:24-27 did not).
- M-D3 take: unbound manager, former LM:74-75 returns 0 without touching the cursor; MG:95-101 writes `cursor := 0`.
- M-D4 step: M:189-210 never reads `now` and never polls children (H comment before `lmx_manager_running_add` says a running step does not touch the parameter); MR:61-62 calls `Thread\cycle\poll_children(owner; now)` before any lane and returns INVALID on nonzero. Former LM:96-118 (stepped step) also has no poll in the visible code.
- M-D5 close: M:239 ignores the lane join result and still resets the cursor (M:242); MR:29-30 returns INVALID on join failure before `cursor := 0` (MR:32). M:238-239 pass a child slot with no null check to join; MR:26-29 passes `Thread\references\schedule(child)`, and join of 0 returns OK (RL:16-17).
- M-D6 lane_start order and checks: former M:74-80 (slot/owner, lane != 0, running) then calloc, mutex init, `finished := 0`, back pointer, pthread_create; RL:28-43 keeps the same order but adds `arena` and `\slot\arena` checks (RL:29), an arena-ready check (RW:82), and allocates the record in the arena (RW:84) with malloc'd handle and mutex (RW:98-107). The back pointer `lane\slot` (M:89) is replaced by the record argument (RW:89).
- M-D7 lane_pause (posix): M:54-57 calls nanosleep(1 ms) and returns 0; PL:25-38 (called as RL:57 with 1U) retries on EINTR (PL:33-37), returns 1 on other errors (PL:35), and for ms = 0 calls sched_yield (PL:26-27), which matches the header "Zero yields once" (H, pause_ms comment).
- M-D8 lane_start error path: M:91-95 on pthread_create failure clears slot lane, destroys the mutex and frees; RL:40-42 clears the lane pointer and RW:33-37 does the thread bookkeeping and join; the arena check is extra (see M-D6).
- M-D9 lane_reap: M:110-115 joins only if finished, ignores the pthread_join result and always clears `slot\lane` and returns OK; RL:19-20 returns INVALID and keeps `\slot\lane` when RW:53-54 reports a join failure.
- M-D10 lane_join: M:120 dereferences slot without a null test and ignores the join result (M:122-126); RL:16 returns OK for slot 0 and RL:19-20 returns INVALID on join failure.
- M-D11 body: M:137-138 returns 0U for an invalid slot and M:147 returns 0U normally; RL:50-51 returns `Manager\status\invalid` and RL:59 returns `Manager\status\ok`, and RW:139 stores the entry result as the work status. Loop condition, `turn(owner; 0; now)`, `tick`, and the `finish` no-op (LT:1009-1012 vs TH:313-316) are unchanged.
- M-D12 take/count/remove/round: no difference beyond M-D3, except that round inherits M-D4.

Verdict: changed. Items in the former file that have no new home: the four Windows functions (lane_pause, lane_start, lane_reap, lane_join) in the win branch. Changed: init, add, take, lane_pause (posix), lane_start, lane_reap, lane_join, body, step, close. Merged: posix_start into RW:128-142.

---

##### Module 2: running_lane (former L)

New homes: RL:5-9, RW:12-22 (ended), PL:25-38 (pause), RW:123-124, 76-118, 23-38 (thread start), RW:12-22 (running), RW:39-63 (join), PL:9-10 (thread id), RW:128-142 (entry).

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lane_ended | fn (win) | L:9 | not found | not carried | WaitForSingleObject absent |
| pause_ms | fn (win) | L:16 | not found | not carried | Sleep absent |
| thread_start | fn (win) | L:20 | not found | not carried | CreateThread absent |
| thread_running | fn (win) | L:23 | not found | not carried | WAIT_TIMEOUT absent |
| thread_join | fn (win) | L:30 | not found | not carried | WaitForSingleObject(INFINITE) absent |
| thread_id | fn (win) | L:37 | not found | not carried | GetCurrentThreadId absent |
| lane_ended | fn (posix) | L:43 | RL:5-9 via RW:12-22 | changed | see L-D1 |
| pause_ms | fn (posix) | L:54 | PL:25-38 | changed | see L-D2 |
| posix_start (work) | fn (posix) | L:64 | RW:128-142 | merged | see L-D5 |
| thread_start | fn (posix) | L:74 | RW:123-124, 76-80, 81-118, 23-38 | changed | see L-D3 |
| thread_running | fn (posix) | L:91 | RW:12-22 | changed | invalid input only, L-D4 |
| thread_join | fn (posix) | L:103 | RW:39-63 | changed | see L-D6 |
| thread_id | fn (posix) | L:112 | PL:9-10 (used by PO:150, 170) | moved | same cast of pthread_self |
| lmx_mgr_work_entry | fn | L:118 | RW:128-142 | merged | see L-D5 |

Counts: 14 items; carried 0, changed 5, moved 1, merged 2, not carried 6.

Behaviour differences:
- L-D1 ended: L:46-52 returns the finished flag under the mutex and treats a NULL lane as ended; RW:13 returns 0 (running = 0, so ended) for an invalid record and RW:17-18 does the same for a NULL mutex. Former would dereference in those cases.
- L-D2 pause_ms: L:54-61 uses nanosleep without an EINTR loop and always returns 0; PL:25-38 retries on EINTR and returns 1 on other errors; ms = 0 yields (PL:26-27) instead of nanosleep(0).
- L-D3 thread_start: L:74-90 callocs a C-heap box, inits the mutex, sets `finished := 0` and calls pthread_create; RW:76-118 allocates a record in the arena (RW:84), malloc's handle and mutex (RW:98-107), builds a callback (RW:108-117), and returns the record instead of the box; launch sets `started` before pthread_create (RW:33-37).
- L-D4 thread_running: L:91-102 returns 0 only for box = 0; RW:12-22 also returns 0 for a record with a bad length (RW:13) or a NULL mutex (RW:17-18).
- L-D5 entry and callback: L:64-73 sets `finished` only after the work returns and discards its result; L:118-124 calls `work(0)` with a constant 0 argument. RW:128-142 calls `entry(argument)` (0 for work starts, the schedule for lanes, RW:133-136), stores status and finished under the mutex on both platforms (RW:137-141), and returns the outcome.
- L-D6 thread_join: L:103-111 always calls pthread_join and ignores its result, then destroys the mutex and frees the box; RW:39-63 returns 1 for an invalid record (RW:42-43) and for partly NULL handles (RW:50-51), joins only when `started` is set (RW:52-54), returns 1 when pthread_join fails (RW:53-54), releases the callback (RW:55), frees the handle and mutex (RW:57-58), and clears the fields (RW:59-62). The record stays in the arena.
- L-D7 work start preconditions: L:74-90 needs only the work pointer; RW:82 also needs a non-zero arena, `arena\ready` and a non-null entry.

Verdict: changed. Missing parts: all six Windows functions (no Win32 branch exists in any kernel-draft module). No former POSIX item is carried one-to-one; the posix thread item moved (thread id) or was merged.

---

##### Module 3: schedule (former S)

New home: SC:11-28 (init, creation), SC:40-46 (wait), SC:47-54 (tick), SC:58-62 (state); SC:29-35 is a new accessor.

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_schedule_init | fn | S:4-14 | SC:11-28 (`Schedule\creation\create`) | changed | see S-D1 to S-D4 |
| lmx_schedule_wait | fn | S:16-21 | SC:40-46 (`Schedule\cycle\wait`) | carried | same codes: 1 invalid, 0 ok |
| lmx_schedule_tick | fn | S:23-31 | SC:47-54 (`Schedule\cycle\tick`) | carried | same state and aging logic |
| lmx_schedule_state | fn | S:33-36 | SC:58-62 (`Schedule\current\read`) | carried | same; invalid is 1 |

Counts: 4 items; carried 3, changed 1, moved 0, merged 0, not carried 0.

Behaviour differences:
- S-D1 init shape: S:4 initialises a slot the caller owns; SC:16 allocates a record in the arena (`RuntimeRecords\shape\create`) and returns it (SC:28), or 0 on failure (SC:18, SC:27).
- S-D2 zero arena: S:8-9 accepts arena 0 and documents it as "this record's turn boundary collects nothing"; SC:12 returns 0 for arena = 0, so the zero-band state cannot be created. TU:52-53 still returns early for arena 0, but only where `Thread\storage\arena` returns 0 (TH:71-78: no schedule or an invalid one).
- S-D3 owner check: S:7 stores any owner; SC:14 requires `Arena\value\owns(arena; owner)` and `Message\value\is_thread(owner)`.
- S-D4 error signal: S:5-6 returns LMX_SCHEDULE_INVALID (1) for slot 0 or limit 0; SC:12 returns null for the same limit case and for arena/owner errors. TH:99 is the only new caller of create.
- S-D5 fields: S:10-13 sets started 0, state IDLE, lane 0, limit and arena and owner; SC:19-25 sets the same values through RuntimeRecords wrappers. Same.
- S-D6 accessor: SC:33-34 (in SC:29-35) returns 0 when the record length or storage is wrong; S dereferences the pointer. Invalid input only.

Verdict: changed, one item (init). Carried: wait, tick, state. Missing parts: none. The zero-arena state (S-D2) is removed by the new creation check; this is a behaviour change, not a missing item.

---

##### Module 4: turn (former T)

New home: TU:5-11 (outcome), TU:17-54 (boundary finish); TH:449-452 is the only new caller.

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_turn_outcome | fn | T:8-15 | TU:5-11 (`Turn\outcome\successful`) | changed | see T-D1 |
| lmx_turn_cycle_reading | fn | T:17-18 | not carried | not carried | identity helper, removed; TU uses `now` |
| lmx_turn_end | fn | T:20-21 | not carried | not carried | flags-only form; no product caller; sandbox callers only (dev/l2src_sandbox/tests/lmx_app_poll_stale_selftest.lm1:343, lmx_app_reroot_forbidden_selftest.lm1:547) |
| lmx_turn_boundary_fail | fn | T:23-24 | TU:20, 30, 33, 48, 51 (inline `return 1`); collection failure returned raw at TU:54 | merged | no helper in TU |
| lmx_turn_end_status | fn | T:26-102 | TU:17-54 (`Turn\boundary\finish`) | changed | see T-D2 to T-D12 |

Counts: 5 items; carried 0, changed 2, moved 0, merged 1, not carried 2.

Behaviour differences:
- T-D1 outcome: T:10-15 returns INVALID (1) for no message, FAILED (1) for running = 0 and success = 0, SUCCESS (0) otherwise; TU:6-11 returns -1 for invalid, 0 for failed, 1 for success. The 0/1 meaning is inverted, and the flags are read atomically (TU:9) instead of plain (T:13).
- T-D2 invalid and mail checks: T:38-43 and TU:18-20 return 1 for the same conditions (message/fields = 0, mail = 0). Same.
- T-D3 discard branch: T:49-51 calls `lmx_post_discard` and `lmx_child_drop_prepared`, ignores both results, and continues to the alive check and collection. TU:28-30 returns 1 when either fails and skips poll, stop and collection.
- T-D4 publish branch: T:53 ignores the `lmx_post_publish` result. TU:32-33 returns 1 when `Post\box\publish` fails (which now includes status full, PO:391-392) and skips child publication.
- T-D5 publish arena: T:54-58 takes `band` from `slot\arena` or 0; TU:22 takes `Thread\storage\arena(item)` (TH:71-78), which gives the same value. CH:102 then returns invalid for arena = 0 or when arena differs from the parent's, even when nothing is reserved (former LC:120-161 returns OK for any band when nothing is reserved). So a thread without a schedule now fails a successful turn.
- T-D6 publish failure: T:59-60 and TU:32 both end the boundary as invalid. Same.
- T-D7 alive handshake guard: T:65 also tests `lmx_thread_alive_cell(t) != 0`; LT:291-294 returns 0 only for t = 0, so the extra guard never changes the result. TU:34 omits it.
- T-D8 overdue age: T:76-79 computes `reading - (ulong) mark` directly; TU:42-44 uses `Clock\stamp_age\read(mark; now)`, which returns 0 when stamp = 1 and now = 0 (CL:34-37). Only the stamp 1 at reading 0 case differs: former gives a wrapped age and marks overdue; new gives 0 and does not. TU:42 also validates the schedule through `Schedule\value\fields` where T:75 dereferences `t\slot`.
- T-D9 overdue writes: T:82-83 writes `running` and `handoff_ready` as plain stores; TU:45-46 writes them as relaxed atomic stores.
- T-D10 poll: T:87 ignores the `lmx_poll_answer_children` result and continues to the stop and collection steps; TU:47-48 returns 1 on failure and skips them.
- T-D11 stop: T:88-92 ignores the `lmx_stop_children` result; TU:49-51 returns 1 on failure and skips collection.
- T-D12 collection: T:98-101 returns OK for arena 0 and for any `lmx_gc_collect` result except LMX_GC_PARTIAL (2), so LMX_GC_INVALID (1, LG:57-58, 64-65) is treated as OK. TU:52-54 returns the raw `Collection\owner\collect` result, so any nonzero value fails the boundary (TH:449-452). CO:11-19 also adds checks on root, ready, valid chain, canonical arena and is_thread; LG:57-58 returned INVALID for t = 0, while CO:18 accepts thread = 0.
- T-D13 codes: TU:53 returns 0 (OK) and TU:20, 25, 30, 33, 48, 51 return 1 (invalid), matching LMX_TURN_OK 0 and LMX_TURN_INVALID 1 numerically. TH:449-452 maps any nonzero to invalid, as LT:751-752 does.

Verdict: changed. Missing parts: `lmx_turn_end` (flags-only form, no product caller) and `lmx_turn_cycle_reading` (identity). Changed: `lmx_turn_outcome` (encoding), `lmx_turn_end_status` (T-D3 to T-D12, in particular the early returns and the collection result).

---

##### Verdict summary

| module | former items | carried | changed | moved | merged | not carried | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| manager_running (M) | 18 | 3 | 10 | 0 | 1 | 4 | changed |
| running_lane (L) | 14 | 0 | 5 | 1 | 2 | 6 | changed |
| schedule (S) | 4 | 3 | 1 | 0 | 0 | 0 | changed |
| turn (T) | 5 | 0 | 2 | 0 | 1 | 2 | changed |
| total | 41 | 6 | 18 | 1 | 4 | 12 | |

Missing parts, all modules: the Windows branch (10 former functions in M and L; no kernel-draft module carries any Win32 call), the flags-only `lmx_turn_end`, and the identity `lmx_turn_cycle_reading`.

New-only items (no former counterpart): RW:64-70 `RunningWork\value\result`; RW:6-8 `RunningWork` arguments; SC:29-35 `Schedule\value\fields`. RW:23-38 (`value\launch`) is a separate step for the former inline pthread_create (L:74-90, M:71-98).

##### Five most important differences

1. Turn: failed discard or drop, failed publish, failed poll and failed stop now end the boundary early and skip collection (TU:28-51); the former ignored those results (T:49-53, 87-92).
2. Schedule: the zero arena, which the former accepted as a legitimate "collects nothing" state (S:8-9), is refused at creation (SC:12), and init changes from in-place to an arena-allocated record (S:4 vs SC:16).
3. Windows: the win32 lane functions (CreateThread, WaitForSingleObject, Sleep, GetCurrentThreadId; 10 former items) have no counterpart in any kernel-draft module; PL and RW are POSIX-only.
4. Running step: MR:61-62 polls the owner's children with `now` before the lanes; the former M:189-210 never read `now` and never polled.
5. Lane join and reap now report pthread_join failure and keep the lane pointer (RL:19-20, RW:53-54), and close returns INVALID on join failure (MR:29-30); the former ignored those results (M:112-115, 122, 239).

#### 5.2.9 A9 — thread_tls, thread_mail (локальная часть)

#### A9: selfbuild/src/l2src/lmx_thread.lm2 against thread_tls and thread_mail

Task: OPUS-PLAN-FIRST-G-20261206-H2 v2, item 1 (read-only comparison). Nothing in the repository was edited, staged or run.

##### Inputs

- Commit read: HEAD 6758cd00b (main), via `git show HEAD:<path>`.
- Former: `selfbuild/src/l2src/lmx_thread.lm2`, 1133 lines (wc -l). 47 top-level `fn:` items; no `sub:`, no record blocks, no top-level globals. The TLS cell `c.lmx_thread_current_slot` is declared outside this file (see T3).
- New: `lmx-dev/kernel-draft/kernel/thread_tls.lm2`, 3 lines. `lmx-dev/kernel-draft/kernel/thread_mail.lm2`, 137 lines.
- Porting map: `lmx-dev/kernel-draft/PORTING.md`, 328 lines. Rows used: 129-138 (Message and Thread fields), 145-151, 154-160, 163, 166, 186, 233-238 (mail tests), 291-297 (reparent).
- Ledger: `lmx-dev/kernel-draft/module-ledger.json`. Row for the former file: transfer_state PARTIAL, proposed_components thread, thread_tls, calls, thread_mail. Its 13 draft_apis names all resolve in the catalogue to decls in thread.lm2. The ledger row for lmx_post.lm2 proposes post and thread_mail, so the post side of thread_mail belongs to the other helper.
- Catalogue (read-only): `build2/lmx_dev/catalogue/catalogue.sqlite`, file ids 195 (thread_mail.lm2) and 196 (thread_tls.lm2). Its decl lines for these two modules match the HEAD text. Used to locate names in thread.lm2, layout.lm2, settle.lm2, manager.lm2, reparent.lm2, calls.lm2, clock.lm2 and running_lane.lm2. Those files were not compared, only located.
- Bootstrap rules for `sys\c\tls:` (read as source, not run): lmx-dev/bootstrap/model.py 425-441 and 596-598; lmx-dev/bootstrap/compiler.py 221-225. Former declaration: selfbuild/tools/build.lm2:1918.
- Working-tree note: `lmx-dev/kernel-draft/kernel/thread_mail.lm2` has an uncommitted edit at line 115 (`Types\owner\structure(arena)` in the working copy, `Types\family\structure(arena)` at HEAD). This review uses HEAD. thread_tls.lm2 and lmx_thread.lm2 match HEAD.
- Not compared (per brief): thread.lm2 bodies (only names and line numbers and grep hits are cited), post.lm2, calls.lm2 bodies, layout.lm2 (field names only). The coding rules (0.2-0.4, CORE 7, array storage) were not evaluated.

##### Table 1: thread_tls.lm2

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_thread_current | fn, reads the TLS cell | 47-49 | cell: thread_tls.lm2:2 (`tls\lmx_thread_current`, type @void); accessor: `Thread\context\current`, thread.lm2:27-28 (not reviewed) | moved | cell kept; type and name changed; accessor sits in thread.lm2 |
| TLS cell `lmx_thread_current_slot`, `LmxThread@`, zero (declared outside this file, build.lm2:1918) | declaration | outside (see T3) | thread_tls.lm2:1-3 (`tls:` group, `sys\c\tls:` receiver) | changed | typed pointer becomes untyped pointer; name changed |

##### Table 2: thread_mail.lm2 (items from lmx_thread.lm2 only)

| former item | kind | former line | new home | status | note |
|---|---|---|---|---|---|
| lmx_thread_mail_api | fn, returns t\mail_api | 145-149 | ThreadMail\API group, thread_mail.lm2:7-11 | changed | no accessor, no NULL check; four DATA pointers |
| lmx_thread_mail_accept | fn | 498-502 | ThreadMail\incoming\accept, thread_mail.lm2:19-30 | changed | lane dispatch and donor check now in thread_mail |
| lmx_thread_mail_take | fn | 504-511 | ThreadMail\outgoing\take, thread_mail.lm2:35-47 | changed | arena source and lane dispatch differ |
| lmx_thread_mail_count | fn | 513-517 | ThreadMail\population\count, thread_mail.lm2:52-56 | carried | same guard and result; post call renamed |
| lmx_thread_mail_close | fn | 519-533 | ThreadMail\owned\close, thread_mail.lm2:61-69 | carried | same guard order; mail cleared on success |
| lmx_walk_mail_take | PRIM body | 1045-1059 | ThreadMail\graph\take, thread_mail.lm2:70-78 | changed | current thread passed in; PRIM shell not in thread_mail |
| lmx_walk_receive_if | PRIM body | 1065-1133 | ThreadMail\receiving\select, thread_mail.lm2:92-131, with \admission (79-84), \payload (132-133), \decision (134-137) | changed | admit is an injected callback; status codes and predicate differ |

##### Behaviour differences: thread_tls.lm2

- T1 (type): former `lmx_thread_current` casts the cell to `c.LmxThread@` (lmx_thread.lm2:48); the cell is declared `@: LmxThread` (build.lm2:1918). New cell is `@void:void` (thread_tls.lm2:2); the accessor returns `@c.lmx` (thread.lm2:26-28).
- T2 (name): the cell name changes from `lmx_thread_current_slot` (lmx_thread.lm2:48, 566, 578, 1018, 1032) to `lmx_thread_current` (thread_tls.lm2:2), which is also the former function name. The function no longer exists as a callable in these modules.
- T3 (declaration mechanism): former spelling `thread_local:` is written into the predef header by build.lm2:1918. New: `tls:` group with explicit `0` (thread_tls.lm2:1-2) plus the argument-free receiver `sys\c\tls:` (thread_tls.lm2:3). The bootstrap accepts only scalar or pointer fields with explicit zero (model.py:429-441) and emits `static LMX_THREAD_LOCAL <type> <name> = 0;` (compiler.py:221-225). Pointer target `void` passes the check at model.py:436-438.
- T4 (access form): former reads and writes use `c.lmx_thread_current_slot` (lmx_thread.lm2:566-567, 578-579). New uses `c.lmx_thread_current` (thread.lm2:28, 300, 308, 441, 444, 450, by grep). Bootstrap README:263-264 says `c.name` reads and writes the declared TLS place.
- T5 (writes, for the thread.lm2 reviewer): former writes the cell only in enter (lmx_thread.lm2:567, `current_cell := t`) and in leave (579, `:= 0`). New writes at thread.lm2:300 (Thread\control\enter), 308 (Thread\control\leave), and 441, 444, 450 (inside Thread\execution\turn, thread.lm2:425-453, `:= previous`). The former has no restore of a previous value in lmx_thread_turn (679-771) or lmx_thread_dispatch_native (634-677).
- T6 (reads in poll): former poll escape and abort read the cell (lmx_thread.lm2:1018, 1032). Grep finds no read of `c.lmx_thread_current` in thread.lm2:406-419 (Thread\poll groups). How the new poll groups get the thread is not checked.
- T7 (type check at the accessor, for the thread.lm2 reviewer): former comment at lmx_thread.lm2:55-57 says the exact Thread type refuses a standalone Message. The new accessor returns `@c.lmx` (thread.lm2:26), so that refusal is not made at the accessor.
- T8 (kept): both are per-OS-thread storage with zero initial value (former comments at lmx_thread.lm2:39-45; new `LMX_THREAD_LOCAL` = `__thread` or `__declspec(thread)`, compiler.py:221-223).

##### Behaviour differences: thread_mail.lm2 (thread-local part)

- M1 (API table): former `lmx_thread_mail_api` returns the per-record table `t\mail_api`, with `t = 0 -> 0` (lmx_thread.lm2:146-148). New `ThreadMail\API` is one group of four DATA pointers (thread_mail.lm2:8-11); no accessor and no NULL check.
- M1b (binding): former binds the table in each record at init (lmx_thread.lm2:124-125, 132-135). thread_mail.lm2 does not bind anything; the record still declares `api` and `mail_api` (layout.lm2:136-137 by catalogue). Whether thread.lm2 binds them is not checked.
- M2 (accept guard): former `t = 0 || t\mail = 0 -> LMX_POST_INVALID` (lmx_thread.lm2:499-500). New `fields = 0 || \fields\mail = 0 -> Post\status\invalid`, where `fields` comes from `Thread\value\fields(item)` (thread_mail.lm2:20-22), which returns 0 for non-Thread items (thread.lm2:22-23).
- M3 (accept lanes): former forwards any `lane` to `c.lmx_post_accept` (lmx_thread.lm2:501). New accepts only `Post\lane\inbox` (thread_mail.lm2:24-25) and `Post\lane\outbox` (26-29), and returns `Post\status\invalid` for any other queue (30).
- M4 (accept donor): new outbox branch refuses `donor != 0 && donor != arena` with `Post\status\refused` (thread_mail.lm2:27-28). Former signature has no donor (lmx_thread.lm2:498).
- M5 (accept post calls): former one call `lmx_post_accept(arena, t\mail, target, lane)` (lmx_thread.lm2:501). New `Post\transfer\accept(arena; box; target; donor)` for inbox (25) and `Post\outgoing\stage(arena; box; target)` for outbox (29). Post side is for the other helper.
- M6 (take arena): former arena is `t\slot\arena`, with `t\slot = 0 -> 0` (lmx_thread.lm2:507-510). New arena is `Thread\storage\arena(item)` with `arena = 0 -> 0` (thread_mail.lm2:39-41). Whether these name the same arena depends on thread.lm2:71, not reviewed.
- M7 (take lanes): former passes any lane to `lmx_post_take_owned(arena, box, lane)` (lmx_thread.lm2:510). New: inbox goes to `Post\receive\take(arena; box)` (thread_mail.lm2:43-44); outbox goes to `Post\raw\outbox(box)` with no arena (45-46); other queues return 0 (47).
- M8 (count guard): former `t = 0 || t\mail = 0 -> 0U` (lmx_thread.lm2:514-515). New `fields = 0 || \fields\mail = 0 -> 0U` (thread_mail.lm2:53-55). The null item is now detected inside Thread\value\fields (thread.lm2:22-23), not by the caller's `t = 0`.
- M9 (count call): former `lmx_post_count(t\mail, lane)` (lmx_thread.lm2:516). New `Post\interface_count\call(box; queue)` (thread_mail.lm2:56). Post side.
- M10 (close): same guards and order (lmx_thread.lm2:521-525 vs thread_mail.lm2:63-66); same clearing `t\mail := 0` (531 vs 68). Only the names of the result codes differ (LMX_POST_* vs Post\status\*). The exactly-once rule (lmx_thread.lm2:528-530) is kept by the same mail = 0 check.
- M11 (graph take, current thread): former reads the current thread from the TLS cell, `lmx_thread_current()` (lmx_thread.lm2:1053). New takes `item` as an argument (thread_mail.lm2:70-74). The TLS read moves to the caller.
- M12 (graph take, PRIM checks): former checks `out = 0 -> 1`, `\out := 0`, `nargs != 0 -> 1` (lmx_thread.lm2:1047-1052). The new body (thread_mail.lm2:70-78) has no such checks; the PRIM shell is not in thread_mail and not found by name in calls.lm2 (the ledger gives the file to `calls`).
- M13 (graph take, arena and lane): former takes from inbox through `lmx_thread_mail_take` (lmx_thread.lm2:1053), so M6 and M7 apply. New takes via `outgoing\take(item; Post\lane\inbox)` (thread_mail.lm2:74).
- M14 (graph take, result): former `\out := letter\graph` (lmx_thread.lm2:1057). New `\fields\graph` after `Message\reference\fields(letter)` (thread_mail.lm2:75-78). Same field.
- M15 (graph take, empty): former returns 0 when `letter = 0` (lmx_thread.lm2:1054-1056). New returns 0 when `fields = 0` (thread_mail.lm2:76-77), which relies on `Message\reference\fields(0)` being 0 (not checked).
- M16 (receive, operands): former derives `arena := owner` and `model := pointer_value_known(refs[0])` and requires `nargs = 1` (lmx_thread.lm2:1081-1085). New takes `arena` and `model` as arguments (thread_mail.lm2:86-88) and has no nargs check.
- M17 (receive, thread): former `lmx_thread_current()` (lmx_thread.lm2:1089). New `item` (thread_mail.lm2:98).
- M18 (receive, admit parameter): new refuses `admit = 0` with `Post\status\invalid` (thread_mail.lm2:96-97). Former has no admit parameter.
- M19 (receive, empty): former `thread = 0 || thread\mail = 0 -> return 0` (lmx_thread.lm2:1090-1091). New `fields = 0 || \fields\mail = 0 -> Post\status\ok` (thread_mail.lm2:99-100). Same empty result.
- M20 (receive, cursor open failure): former `c.lmx_post_cursor_open(...) != OK -> return 1` (lmx_thread.lm2:1098-1099). New `cursor = 0 -> Post\status\full` (thread_mail.lm2:102-104). Different status for the same step.
- M21 (receive, cursor setup): former sets the cursor fields by hand (lmx_thread.lm2:1094-1097). New calls `Post\cursor\open(arena; box)` (thread_mail.lm2:102). Post side.
- M22 (receive, structure predicate): former `lmx_range_classify(arena, graph) = LMX_KIND_STRUCT` (lmx_thread.lm2:1109). New `type\family = Types\family\structure(arena)`, from `Records\address\type_of` (thread_mail.lm2:113-115). Different predicate: range kind against type family. The working-tree copy uses `Types\owner\structure` at line 115 (see Inputs).
- M23 (receive, length): new adds `graph\length > payload\position` before the type test (thread_mail.lm2:112). Former has no length test and relies on `lmx_arena_ref_value(graph, 1U)` returning 0 (lmx_thread.lm2:1110-1111; function not checked).
- M24 (receive, field 1): former reads `lmx_arena_ref_value(graph, 1U)` (lmx_thread.lm2:1110). New `Records\value\read(graph; payload\position)` with `payload\position = 1U` (thread_mail.lm2:116, 133).
- M25 (receive, admit call): former calls `lmx_implements_admit_receiving_templates(arena, payload, model, 0, 0U, 0, @admit)` with three extra zero arguments (lmx_thread.lm2:1115). New calls the injected `admit(arena; value; model; @answer)` (thread_mail.lm2:119), of type ThreadMail\admission (79-84, no extra arguments), bound through `receiving\admit` (89).
- M26 (receive, admit failure): former closes the cursor and returns `lmx_call_note_walk_fail(admit_status)` (lmx_thread.lm2:1116-1118). New closes the cursor and returns the raw `status` (thread_mail.lm2:120-122).
- M27 (receive, NO test): former `admit != c.LMX_IMPLEMENTS_NO` (lmx_thread.lm2:1119). New `answer != decision\no` (thread_mail.lm2:123) with `decision\no = 0` (135). Same meaning only if the callback returns 0 for NO and `c.LMX_IMPLEMENTS_NO` is 0; the constant's value was not located in this review.
- M28 (receive, take failure): former `target = 0 -> return 1` after the take (lmx_thread.lm2:1121-1123). New `target = 0 -> Post\status\invalid` (thread_mail.lm2:124-127).
- M29 (receive, result): former `\out := letter\graph` (lmx_thread.lm2:1126-1127). New `\result := \letter\graph` (thread_mail.lm2:129-130).
- M30 (receive, tail): the former `return 1` after `while: 1` (lmx_thread.lm2:1132) and the new `return Post\status\invalid` (thread_mail.lm2:131) are both unreachable.

##### Verdict per module

- thread_tls.lm2: changed. The per-OS-thread cell is carried (zero initial value, thread-local storage). Changed: type (typed to untyped pointer), name (`lmx_thread_current_slot` to `lmx_thread_current`), access form, and the declaration mechanism. The accessor is moved to thread.lm2:27-28 (not reviewed). Missing parts: none inside thread_tls.lm2.
- thread_mail.lm2 (thread-local part): changed. Carried: lmx_thread_mail_count, lmx_thread_mail_close. Changed: lmx_thread_mail_api, lmx_thread_mail_accept, lmx_thread_mail_take, lmx_walk_mail_take, lmx_walk_receive_if. Missing parts: the two PRIM shells (lmx_walk_mail_take, lmx_walk_receive_if; ledger gives them to `calls`, not found by name in calls.lm2); the per-record API binding (in thread.lm2, not reviewed).

##### Section: lmx_thread.lm2 items not carried by thread_tls or thread_mail

Routing sources: PORT = PORTING.md row (line); LED = ledger row for lmx_thread.lm2 (file-level components only); NAME = catalogue decl with a matching name (located only, not reviewed). Status for all rows here: outside this review.

| former item | kind | former line | where it is sent | note |
|---|---|---|---|---|
| lmx_thread_init | fn | 51-137 | PORT 145 (layout.lm2, message.lm2, thread.lm2); NAME Thread\creation\create thread.lm2:84 | construction of prefix and tail |
| lmx_thread_api | fn | 139-143 | NAME Thread\API thread.lm2:4-8 (same four entries) | accessor of Thread API table |
| lmx_thread_message | fn | 151-155 | PORT 129, 145 (Message prefix, thread.lm2) | no name match |
| lmx_thread_parent | fn | 157-161 | NAME Thread\references\parent thread.lm2:32 | |
| lmx_thread_service | fn | 165-169 | PORT 166 (Thread.service); NAME Thread\references\service thread.lm2:42 | service.lm2 owns the registry |
| lmx_thread_children_bind | fn | 175-207 | PORT 147 (thread.lm2, child.lm2) | no name match |
| lmx_thread_children_open | fn | 209-219 | PORT 147; NAME Thread\owned\children_open thread.lm2:154 | |
| lmx_thread_children_field_new | fn | 221-237 | PORT 147 | no name match |
| lmx_thread_children | fn | 239-243 | NAME Thread\references\children thread.lm2:37 | |
| lmx_thread_child_count | fn | 245-249 | PORT 147; NAME Thread\members\count thread.lm2:179 | |
| lmx_thread_child_at | fn | 251-255 | PORT 147; NAME Thread\indexed\at thread.lm2:188 | |
| lmx_thread_manager | fn | 259-263 | NAME Thread\references\manager thread.lm2:47 | |
| lmx_thread_scheduler_open | fn | 270-289 | PORT 148 (schedule.lm2), 154 (manager.lm2); NAME Thread\owned\scheduler_open thread.lm2:165 | creates the manager |
| lmx_thread_alive_cell | fn | 291-295 | no PORT row; field layout.lm2:128 (ThreadFields\alive) | no accessor name found |
| lmx_thread_child_is | fn | 297-310 | PORT 147; NAME Thread\pair\contains thread.lm2:198 | |
| lmx_thread_child_add | fn | 314-352 | PORT 147; LED thread; NAME Thread\membership\add thread.lm2:232 | |
| lmx_thread_child_remove | fn | 354-374 | PORT 147; NAME Thread\pair\remove thread.lm2:206 | |
| lmx_thread_adopt | fn | 380-420 | PORT 160 (reparent.lm2, retention.lm2, graph_transfer.lm2, thread.lm2); NAME Thread\adoption\move thread.lm2:252 (group), Reparent\pair\preflight reparent.lm2:449 | |
| lmx_thread_reparent_operand | fn | 425-435 | no PORT row; LED `calls` (file level) | not found by name |
| lmx_walk_adopt | PRIM body | 437-453 | LED `calls` (PRIM shell); body target Thread\adoption\move thread.lm2:252 | shell not found by name in calls.lm2 |
| lmx_walk_independent | PRIM body | 455-471 | LED `calls`; PORT 160 (independent preparation); NAME Reparent\preparation\perform reparent.lm2:391 (candidate) | shell not found by name |
| lmx_thread_child_first | fn | 473-475 | PORT 147; NAME Thread\indexed\at thread.lm2:188 (index 0) | |
| lmx_thread_child_next | fn | 477-493 | PORT 147 | no name match |
| lmx_thread_running | fn | 535-541 | NAME Thread\control\running thread.lm2:282; no PORT row | |
| lmx_thread_enter | fn | 552-569 | PORT 146 (thread.lm2, thread_tls.lm2, calls.lm2, platform.lm2); NAME Thread\control\enter thread.lm2:287 | cell write at thread.lm2:300 (T5) |
| lmx_thread_leave | fn | 571-621 | PORT 146, 149 (turn.lm2); NAME Thread\control\leave thread.lm2:302 | cell clear at thread.lm2:308 (T5) |
| lmx_thread_dispatch_native | fn | 634-677 | PORT 146 (calls.lm2, platform.lm2); NAME Thread\invocation\dispatch thread.lm2:458 | |
| lmx_thread_turn | fn | 679-771 | PORT 149 (turn.lm2, thread.lm2); NAME Thread\execution\turn thread.lm2:425 | |
| lmx_thread_cycle_reading | fn | 783-785 | no PORT row; no LED symbol; no name match | identity function; not found |
| lmx_poll_answer_children | fn | 787-851 | NAME Thread\cycle\poll_children thread.lm2:383; no PORT row names it | parent half of 19.29.7.1 |
| lmx_stop_request | fn | 870-890 | PORT 158 (settle.lm2, thread.lm2); LED thread; NAME Thread\stop\request thread.lm2:347 | |
| lmx_thread_close_deadline | fn | 895-899 | NAME Thread\deadline\read thread.lm2:325; PORT 158 names only the publish | |
| lmx_thread_close_deadline_publish | fn | 903-912 | PORT 158; LED thread; NAME Thread\bound\publish thread.lm2:334 | |
| lmx_stop_close | fn | 928-969 | PORT 158 (lmx_settle_*: settle.lm2 Settle\closing\one_level settle.lm2:19) | no exact name |
| lmx_thread_lane_ended | fn | 979-987 | NAME Thread\control\lane_ended thread.lm2:317; PORT 155 (running_lane.lm2: RunningLane\value\ended running_lane.lm2:5) | |
| lmx_stop_children | fn | 989-1003 | PORT 158 ("одностороннее завершение детей"); NAME Thread\stop\children thread.lm2:358 | |
| lmx_thread_finish | fn | 1009-1013 | NAME Thread\control\finish thread.lm2:313; no PORT row | no-op hook |
| lmx_msg_poll_escape | fn | 1015-1025 | PORT 149 (turn.lm2, thread.lm2); LED thread; NAME Thread\poll\escape group thread.lm2:408 | reads the cell in former (T6) |
| lmx_msg_poll_abort | fn | 1029-1039 | PORT 149; LED thread; NAME Thread\poll\abort group thread.lm2:414 | reads the cell in former (T6) |

Count of this section: 39 items. With the 8 items in Tables 1 and 2, this covers all 47 `fn:` items.

##### Points for the lead (outside this module pair, found while comparing)

1. The TLS cell has five writes in thread.lm2 (300, 308, 441, 444, 450); the former has two (567, 579). The restore inside Thread\execution\turn is new.
2. `Thread\context\current` returns `@c.lmx` (thread.lm2:26-28), not the typed `c.LmxThread@` of the former (lmx_thread.lm2:47).
3. thread_mail's guards depend on `Thread\value\fields` returning 0 for non-Thread items (thread.lm2:22-23). The former guards checked only `t = 0`.
4. The take arena source changed from `t\slot\arena` to `Thread\storage\arena(item)` (thread.lm2:71). Equivalence is not checked.
5. `c.LMX_IMPLEMENTS_NO` value was not located in this review. thread_mail uses `decision\no = 0` (thread_mail.lm2:135).
6. Former callers of the thread_mail items: lmx_orphan.lm2:110, lmx_root.lm2:558, 571, 1008-1009, lmx_settle.lm2:108. Former TLS readers in the frontend: l2_frontend_lower.lm2:20286 (emits `lmx_thread_current()`), l2_frontend_emit.lm2:9124 (emits the `lmx_walk_mail_take` PRIM). The new callers were not checked.

#### 5.2.10 A10 — settle, process_deadline, clock (с платформой)

#### A10: settle, process deadline, clock: former vs kernel draft

Request OPUS-PLAN-FIRST-G-20261206-H2 v2, item 1 (A10). Read-only comparison at HEAD 6758cd00b.
Line numbers come from `git show HEAD:<path> | cat -n`. The read-only catalogue
(`build2/lmx_dev/catalogue/catalogue.sqlite`) gives the same method lines for the new groups
(for example `Settle\cycle\children` at settle.lm2:119, `ProcessDeadline\execution\watch` at 139).

##### Inputs

Former (effective files at HEAD):
- `selfbuild/src/l2src/lmx_settle.lm2`: 189 lines (abbreviated S:)
- `dev/pointer_forms/sonnet/s5/src/l2src/lmx_process_deadline.lm2`: 14 lines (PD:)
- `dev/pointer_forms/sonnet/s5/src/l2src/lmx_clock.lm2`: 37 lines (CL:)
- `dev/pointer_forms/sonnet/s5/src/l2src/lmx_platform.lm2`: 224 lines (PL:); only the clock and deadline items, Windows branch (PL:11-76) and POSIX branch (PL:78-223)
- Former header, constants and struct only: `seed/base/src/l2src/lmx_settle.h.lm1` (constants at 37, 38, 50, 54, 58), `seed/base/src/l2src/lmx_process_deadline.h.lm1` (struct at 29-34)

New (kernel draft at HEAD):
- `lmx-dev/kernel-draft/kernel/settle.lm2`: 144 lines (settle.lm2)
- `lmx-dev/kernel-draft/kernel/process_deadline.lm2`: 162 lines (pdl:)
- `lmx-dev/kernel-draft/kernel/clock.lm2`: 51 lines (clock.lm2)
- `lmx-dev/kernel-draft/kernel/platform.lm2`: 51 lines (read only to locate the moved native items; not an assigned module)

Maps: `lmx-dev/kernel-draft/PORTING.md` (Thread prefix at line 134; manager_running row 155; settle row 158; platform and clock row 163; process_deadline row 164). `lmx-dev/kernel-draft/module-ledger.json` (clock row at 1676; platform row at 2360; process_deadline row at 2498; settle row at 2812).

##### Module 1: settle

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_settle_ready | fn | S:9-14 | Settle\value\ready (settle.lm2:9-13) | changed | takes the Thread; reads its Message prefix; relaxed atomic reads (D1) |
| lmx_settle_close_one_level | fn | S:16-78 | Settle\closing\one_level (settle.lm2:19-57) | changed | added checks, orphan writes, 1 ms pause, round dispatch moved (D2-D8) |
| lmx_settle_one | fn | S:80-152 | Settle\pair\one (settle.lm2:58-113; method 64) | changed | service source, join, mail, release and restore changed (D9-D17) |
| lmx_settle_children | fn | S:154-189 | Settle\cycle\children (settle.lm2:114-144; method 119) | changed | poll status now checked; unused manager argument dropped (D18) |
| LMX_SETTLE_OK = 0 | const | header 37 | Settle\status\ok (settle.lm2:3) | carried | same value |
| LMX_SETTLE_INVALID = 1 | const | header 38 | Settle\status\invalid (settle.lm2:4) | carried | same value |
| LMX_SETTLE_DEFERRED = 2 | const | header 50 | Settle\status\deferred (settle.lm2:5) | carried | same value |
| LMX_SETTLE_CLOSED = 3 | const | header 54 | none | not carried | not used in selfbuild/src or s5 src (grep); header only |
| LMX_SETTLE_LIVED = 4 | const | header 58 | none | not carried | same as CLOSED |
| prototypes of the four functions | header decls | header 64-82 | none | not carried | declarations, no behaviour; settle.lm2 has no declaration text |

Rule (S:7-8, mail closes before membership acts and before any arena transfer): carried.
settle.lm2:89-98 keeps the order mail close, service unregister, pair removal, then release or handoff.

###### Behaviour differences, settle

- D1 ready (S:10-13 vs settle.lm2:9-13): S reads the message fields plainly; settle.lm2 takes the Thread and reads its Message prefix via `Message\reference\fields` with relaxed atomic loads. Thread and Message prefix are the same record (PORTING.md line 134).
- D2 entry (S:27-28 vs settle.lm2:23-24): S rejects `t = 0 || arena = 0`; settle.lm2 also rejects when `Thread\storage\arena(subject) != owner_arena`. New rejection.
- D3 arena source (S:38-43 vs settle.lm2:31-34): S takes the child arena from `child\slot\arena`; settle.lm2 takes `Thread\storage\arena(child)`. The source changed; equality with the slot arena is not shown in these modules.
- D4 null child (S:33-36 vs settle.lm2:30-34): S tests `child = 0`; settle.lm2 has no such test and relies on `child_fields = 0` (assumes `Thread\value\fields(0) = 0`; callee not compared).
- D5 orphan writes (none in S vs settle.lm2:37-39): settle.lm2 sets `orphaned := 0`, `orphan_started := 0U`, `orphan_limit := 0U` on every child of the close pass before the lane test. S never writes these fields.
- D6 manager round (S:62-69 vs settle.lm2:47-50): S calls `lmx_manager_api`, writes `\round_cell` and calls `round_fn` only if `api != 0 && api\round != 0`; settle.lm2 calls `Manager\dispatch\round(manager; 1U; ticks)` and rejects non-zero. The null guard and the cell write are not in settle.lm2; manager.lm2 was not compared, so whether the callee skips the same way is open.
- D7 arguments of the close pass (S:48 vs settle.lm2:41): S recursion passes `lmx_thread_service(child)` and `lmx_thread_manager(child)`, and top level takes caller `service` and `manager`; settle.lm2 recursion passes `(child; child_arena; inherited)` only, and manager is `Thread\references\manager(subject)` (:47). Service is no longer a parameter.
- D8 pause (S:30-77 has no pause vs settle.lm2:55-56): settle.lm2 calls `Platform\pause\milliseconds(1U)` on every pass where a child is still live.
- D9 handoff flag (S:52-56 vs settle.lm2:43): S NULL-checks the message and writes `handoff_ready := 1`; settle.lm2 writes it with `__atomic_store_n` (relaxed); the NULL check is replaced by `child_fields = 0` (:33).
- D10 entry of settle_one (S:86-95 vs settle.lm2:71-72): S checks parent, arena, child, message, slot, `slot\arena`; settle.lm2 checks owner, into, fields, child_arena and adds `Thread\references\parent(target) = owner` and `Thread\storage\arena(owner) = into`. S also rejects `child\mail = 0` (S:93-94); settle.lm2 does not (see D13). The lane test moves after the result check (S:96-98 vs settle.lm2:76-77).
- D11 result (S:84, 123-126 vs settle.lm2:73-75, 105-106): S copies `child\result` into a local after child removal and clears it before release; settle.lm2 reads `\fields\result` at entry, rejects a result outside `into` (`Arena\span\owns`), and clears it after `Ownership\arena\release`.
- D12 join (none in S vs settle.lm2:78-80): settle.lm2 calls `RunningLane\value\join(schedule)` and rejects non-zero before the member check. S has no join; S:96 is only the lane test.
- D13 mail (S:107-110 vs settle.lm2:88-91): S reads `message\success`, then always calls `lmx_thread_mail_close` (mail non-null by S:93). settle.lm2 reads `success` atomically, then closes mail only if `\fields\mail != 0`, so a zero mail is skipped instead of rejected.
- D14 service source (S:112, 117, 129, 134, 145 vs settle.lm2:92-93, 97, 103, 111): S uses the `service` argument of lmx_settle_one, supplied by the caller; settle.lm2 uses the child's own `\fields\service`. Same only if the caller's service equals each child's registry (caller not in these files).
- D15 release failure (S:127 vs settle.lm2:100-104): S calls `lmx_arena_release` and ignores any status; settle.lm2 rejects non-zero and restores membership (`Thread\membership\add`) and the service registration before returning invalid.
- D16 handoff failure (S:140-149 vs settle.lm2:108-112): S checks `lmx_thread_child_add` and the service re-register; settle.lm2 calls `Thread\membership\add` and `Service\registration\register` without checking their status, then returns invalid.
- D17 remove failure (S:115-121, 132-138 vs settle.lm2:95-98): same return value; settle.lm2 does not check the service re-register status.
- D18 close deadline (S:103 vs settle.lm2:85-86): S passes `lmx_thread_close_deadline(child)`; settle.lm2 reads `Thread\deadline\read(target)`. Name differs; equivalence is in thread.lm2 (not compared).
- D19 handoff call (S:140 vs settle.lm2:108): S passes `message`; settle.lm2 passes `target` (the Thread, same record by D1).
- D20 settle_children poll (S:161 vs settle.lm2:125-126): S ignores the result of `lmx_poll_answer_children`; settle.lm2 rejects a non-zero `Thread\cycle\poll_children`.
- D21 nested settle (S:99-101 vs settle.lm2:81-83): S passes the caller's `service` into the nested children settle; settle.lm2 calls `Settle\cycle\children(target; child_arena; reading)` without service.
- Same, checked: child walk order (orphan skip S:173-174 vs settle.lm2:135-136; ready only S:176-183 vs :135-141; index not advanced after OK S:178-183 vs :138-143; stopped child closed before the orphan test S:168-172 vs :132-134). S's `manager` parameter of lmx_settle_children (S:154) is never read; the draft drops it.

###### Verdict, settle

changed. All four functions are present with new names in settle.lm2. The status values 0, 1, 2 are equal. The differences above are all in the body (added checks, service source, join, release and restore handling, mail handling, orphan writes, pause, round dispatch). Missing parts: LMX_SETTLE_CLOSED (3) and LMX_SETTLE_LIVED (4), which the former lmx_settle.lm2 never uses.

##### Module 2: process deadline

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_process_deadline_arm | fn | PD:7-8 | ProcessDeadline\bound\arm (pdl:7-92) | changed | PD forwards to the platform arm; the draft builds the record and the thread (D21-D26) |
| lmx_process_deadline_disarm | fn | PD:10-11 | ProcessDeadline\value\disarm (pdl:93-128) | changed | join status now checked (D27-D29) |
| lmx_process_deadline_body | fn | PD:13-14 | ProcessDeadline\execution\watch (pdl:136-162) | changed | payload errors return 1 (D30); fatal path in \fatal\expire (pdl:129-135) |
| struct LmxProcessDeadline (event, thread, wait_ms, armed) | struct | header 29-34 | ProcessDeadlineFields (pdl:21-28: thread, mutex, condition, callback, wait_ms, signaled, armed) | changed | arena item instead of caller record; no event field (D22-D23) |

###### Native items from lmx_platform.lm2 (clock read and deadline)

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_platform_clock_read (win) | fn | PL:13-15 | none | not carried | no Windows branch in the draft (D35) |
| lmx_platform_clock_read (posix) | fn | PL:80-87 | Platform\clock\read (platform.lm2:15-21) | moved | same arithmetic, 0U on failure |
| lmx_platform_deadline_abs | fn | PL:88-99 | Platform\deadline\prepare (platform.lm2:39-51) | moved | same normalisation, failure value 1 |
| lmx_platform_deadline_start | fn | PL:101-104 | callback record and c.lmx_callback_posix (pdl:67, 79) | changed | thread start is now a callback (D24) |
| lmx_platform_deadline_arm (win) | fn | PL:16-46 | none | not carried | CreateEventW and CreateThread path absent (D35) |
| lmx_platform_deadline_arm (posix) | fn | PL:105-165 | ProcessDeadline\bound\arm (pdl:7-92) | changed | D21-D26 |
| lmx_platform_deadline_disarm (win) | fn | PL:47-60 | none | not carried | SetEvent and WaitForSingleObject path absent |
| lmx_platform_deadline_disarm (posix) | fn | PL:166-186 | ProcessDeadline\value\disarm (pdl:93-128) | changed | D27-D29 |
| lmx_platform_deadline_body (win) | fn | PL:61-76 | none | not carried | WaitForSingleObject path absent |
| lmx_platform_deadline_body (posix) | fn | PL:187-223 | ProcessDeadline\execution\watch (pdl:136-162) | changed | D30-D33 |
| fatal message (win PL:72; posix PL:202, PL:219) | text | PL:72, 202, 219 | ProcessDeadline\fatal\expire (pdl:132) | changed | text identical; stream differs (D31) |

###### Behaviour differences, process deadline

- D21 arm result (PL:105-113, 164 vs pdl:12-13, 92): former returns int, 1 for `d = 0 || deadline = 0U` and 0 on success; the draft returns the item, 0 for `arena = 0 || arena\ready = 0 || deadline = 0U` and the item on success. The new precondition `arena\ready` is added.
- D22 record owner (PL:105, 115-118 vs pdl:18-27): former takes the caller's record `d` and overwrites its event, thread, wait_ms and armed, without disarming an armed one; the draft allocates the record in the arena and takes no caller record.
- D23 native layout (PL:124, 180 vs pdl:31-33, 116-121): former uses one calloc'd LmxPosixDeadline (mu, cv, thread, signaled) freed in disarm; the draft uses three malloc'd handles plus a callback.
- D24 thread start (PL:154 vs pdl:67, 79): former starts `lmx_platform_deadline_start(d)`; the draft starts `c.lmx_callback_posix` with a callback from `sys\c\callback(entry; item)`, released in disarm (pdl:116). The callee was not compared.
- D25 arm failure cleanup (PL:154-161 vs pdl:80-89): former clears event, thread and wait_ms before destroy and free; the draft clears the handles and callback and releases the callback, but does not reset wait_ms. No release of the arena item is written on pdl:29-30, 68-74, 79-90.
- D26 wait and clamp (PL:107, 119-122 vs pdl:14-17): same values (`Clock\waiting\milliseconds`, `Clock\word\now`, clamp to UINT_MAX - 1; INFINITE - 1 on Windows is the same number).
- D27 disarm invalid state (PL:168-169 vs pdl:97-109): former returns 0 for `d = 0` or not armed and never tests the event; the draft returns 0 for item = 0 or not armed, 1 for storage or length mismatch, and 1 for any null handle, mutex, condition or callback.
- D28 join (PL:177 vs pdl:114-115): former ignores the `pthread_join` status, always cleans up and returns 0; the draft returns 1 before cleanup on join error, so the handles, callback and armed flag stay set.
- D29 cleanup state (PL:181-184 vs pdl:122-127): same resets, plus the callback release in the draft.
- D30 payload checks (PL:194-200 vs pdl:139-147): former returns 0U (normal exit) for a null arg or null record and has no mutex test; the draft returns 1 for a null payload, storage or length mismatch, and null mutex or condition.
- D31 fatal (PL:72, 202, 219 vs pdl:132-133): text identical; former uses `c.l1_stderr()` and `fflush(0)`; the draft uses `c.stderr` and `fflush(c.NULL)`. Same only if `l1_stderr` returns stderr (libc_abi not compared). Return after abort is 0U in former, 1 in the draft (unreachable).
- D32 deadline prepare failure (PL:201-204 vs pdl:149-150): both print, flush and abort.
- D33 wait loop (PL:206-216 vs pdl:151-161): same loop, same break conditions, same signaled read under the lock; success returns 0 in both (PL:216-217, pdl:160-161).
- D34 repeated request (PORTING.md line 164 and the ledger note of the process_deadline row): neither PL:105-113 nor pdl:12-13 tests an already armed record, so the rule that a repeated request does not restart the countdown is not in either module; it must be in the caller (not in scope).
- D35 Windows: the Windows branch (PL:11-76) has no counterpart in the draft. `lmx-dev/kernel-draft/kernel/` at HEAD has no GetTickCount, CreateThread, CreateEventW, WaitForSingleObject, SetEvent or CloseHandle, and platform.lm2 has only the pthread, sched, time and errno includes with no `os:` branch.

###### Verdict, process deadline

changed. The three PD entry points exist as ProcessDeadline groups, but the arm result, the record owner, the join handling and the payload returns changed (D21-D30). Missing parts: the Windows native path (D35) and the repeated-request guard (D34, not in this module).

##### Module 3: clock

| former item | kind | former line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_clock_now | fn | CL:6-7 | Clock\wide\now (clock.lm2:2-5) | carried | same cast |
| lmx_clock_ticks | fn | CL:9-10 | Clock\ticks\now (clock.lm2:6-9) | carried | same cast |
| lmx_clock_elapsed | fn | CL:12-16 | Clock\elapsed\between (clock.lm2:17-24) | carried | same branch and subtraction |
| lmx_clock_since | fn | CL:18-19 | Clock\since\read (clock.lm2:25-29) | carried | same value (C3) |
| lmx_clock_word | fn | CL:22-23 | Clock\word\now (clock.lm2:10-13) | carried | same cast |
| lmx_clock_half | fn | CL:25-27 | Clock\word\half (clock.lm2:14-16) | carried | same value |
| lmx_deadline_passed | fn | CL:29-32 | Clock\deadline\passed (clock.lm2:38-43) | carried | same 0/1 result (C2) |
| lmx_deadline_wait | fn | CL:34-37 | Clock\waiting\milliseconds (clock.lm2:44-51) | carried | same branch |
| (no former item) | fn | none | Clock\stamp_age\read (clock.lm2:30-37) | added | new in the draft; see C4 |

Native clock read: see the native table in module 2 (PL:13-15 not carried, PL:80-87 moved to platform.lm2:15-21).

###### Behaviour differences, clock

- C1 native read (CL:7, 10, 19, 23 vs clock.lm2:5, 9, 13, 29): the former calls `lmx_platform_clock_read`; the draft calls `Platform\clock\read`. Same casts and arithmetic; the native read itself is in platform.lm2.
- C2 deadline passed (CL:30-31 vs clock.lm2:43): former `if now - deadline < half → 1; return 0`; draft `return now - deadline < word\half()`. Same values.
- C3 since (CL:19 vs clock.lm2:29): former passes the cast reading to `lmx_clock_elapsed`; the draft calls `elapsed\between(start; wide\now())`. Same.
- C4 stamp_age (added; clock.lm2:35-36 `stamp = 1U && now = 0U` returns 0U, else `now - stamp`): no former function in CL. The former writer is `lmx_turn.lm2:68-70` (a zero reading is stored as 1). The former age arithmetic was not found: `now - stamp` has no match in selfbuild/s5 l2src. The draft's consumers are executor.lm2:141, thread.lm2:380 and 397, turn.lm2:44.
- Comments CL:4-5 and CL:21 (ABI and width remarks) are not in clock.lm2; no behaviour.

###### Verdict, clock

carried. Eight of eight functions are carried with the same arithmetic and results; one function (`stamp_age`) is added. No missing parts in clock.lm2. The native read is in platform.lm2 and, in the draft, is POSIX only (D35).

##### Proposed ledger rows

Ledger row for `lmx_clock.lm2` (module-ledger.json:1676): proposed_components `["thread"]` is not supported by the evidence. PORTING.md line 163 maps `lmx_platform.lm2, lmx_clock.lm2` to `platform.lm2, clock.lm2`, and the Thread section and matrix do not name the clock. Proposed corrected row (only the changed keys; all other keys stay as in the current row: source_sha256 `ff67fb529a133219b0b70013ca2389a576311bed4179a57873e9d7234c678fcc` matches the blob content, source_lines 37, provenance, previous_inventory):

```json
{
  "source": "dev/pointer_forms/sonnet/s5/src/l2src/lmx_clock.lm2",
  "source_blob": "529d95ea5f469476e221043aeb24f3c9e362cf91",
  "transfer_state": "OPEN",
  "mapping_state": "MAPPED",
  "proposed_components": ["clock"],
  "old_symbols": ["lmx_clock_now", "lmx_clock_ticks", "lmx_clock_elapsed", "lmx_clock_since", "lmx_clock_word", "lmx_clock_half", "lmx_deadline_passed", "lmx_deadline_wait"],
  "draft_apis": ["Clock\\wide\\now", "Clock\\ticks\\now", "Clock\\elapsed\\between", "Clock\\since\\read", "Clock\\word\\now", "Clock\\word\\half", "Clock\\deadline\\passed", "Clock\\waiting\\milliseconds", "Clock\\stamp_age\\read"],
  "note": "Часы (clock.lm2) по PORTING.md строка 163; восемь функций перенесены без изменения поведения, Clock\\stamp_age\\read добавлен. Нативное чтение часов в platform.lm2. Перенос до функциональной приёмки остаётся OPEN.",
  "module": "lmx_clock.lm2",
  "tree_path": "src/l2src/lmx_clock.lm2",
  "thread_workstream": true
}
```

Notes on the row: `mapping_state` changes from NEEDS_MAP to MAPPED because PORTING.md now maps the file; `transfer_state` stays OPEN as the current note requires. `thread_workstream` is left as it is: the inputs do not define its meaning, so the lead decides. The `note` is in Russian to match the other ledger notes.

Same defect elsewhere (not written): the platform row (module-ledger.json:2360) also has `["thread"]`; PORTING.md line 163 maps the same pair to platform.lm2, so `["platform"]` is the likely correction.

##### Verdicts (summary)

- settle: changed (4 functions changed; constants 0/1/2 carried; CLOSED and LIVED not carried, unused).
- process_deadline: changed (3 functions and the struct changed; native deadline items: 2 moved, 5 changed, 4 not carried; Windows path missing; repeated-request guard not in module).
- clock: carried (8 of 8; 1 added).

#### 5.2.11 A11 — deliver (прежний донор)

#### A11 - the deliver gap: former source, new homes, proposed ledger row

Read-only comparison at HEAD `3f3938845` (main). Nothing in the repository was edited, staged or committed. Git reads used `git grep`, `git show` and `git rev-parse` on HEAD. The static catalogue was opened read-only (`mode=ro`). Its file row 167 for `kernel/deliver.lm2` has sha256 `4b797af1...`, equal to the HEAD blob, so the catalogue is current for this module (115 decl rows).

##### former source (evidence)

**Chosen former source.** The three functions come from the L1 donor `dev/l2src_sandbox/lmx_deliver.lm1`, blob `c4c7259e3ffa33d4b150a6c723d995104c3af583`, 72 lines, sha256 `c337e1e0...`. The header (defines and prototypes) comes from the printer `decl_deliver` in `dev/pointer_forms/sonnet/s5/tools/build.lm2`, blob `1bbae95a31fad86ceb05bb1689b46dbd9ae6a299`, lines 2096-2100 (called at line 2183 under `if: kind = 34`).

Evidence for the choice:

1. `lmx-dev/kernel-draft/module-ledger.json` `routing_donors` (lines 3326-3352) names exactly this donor: `source` `dev/l2src_sandbox/lmx_deliver.lm1`, `old_symbols` = the three functions, `header_producer` = `s5/tools/build.lm2` with symbol `decl_deliver`, `draft_component` `kernel/deliver.lm2`, `transfer_state` `PARTIAL`.
2. `lmx-dev/kernel-draft/PORTING.md` lines 42-43 state the same donor and printer; line 153 is the matrix row for `lmx_deliver_child_on_path/step/hop` and `decl_deliver` -> `deliver.lm2`.
3. The ledger has no `modules` row for deliver. Of its 78 rows, none names deliver in `source`, `overlay_chain` or `old_symbols`. The donor sits only in `routing_donors`.
4. `donor_recipe.overlays` includes `dev/pointer_forms/sonnet/s5`, so the printer's layer is the effective s5 layer. The printer's output is in the effective s5 stage.

**The bodies are not in the effective overlay tree.**
- `dev/l2src_sandbox/lmx_deliver.lm1` has no `.lm2` twin. Other sandbox modules do have one (`lmx_thread`, `lmx_manager`, `lmx_post`, `lmx_service`).
- No file in `src/l2src` or in any overlay contains the function bodies. In the whole of HEAD, the three function names appear only in the L1 donor, in the header prototypes, in the printer literals, and in the `seed/` header copies. No C body exists in `seed/c`, `seed/linux/c` or `seed/rt0`.
- The only consumers of the donor are the L1 self-tests: `dev/l2src_sandbox/tests/lmx_deliver_selftest.lm1:1` and `tests/lmx_runtime_selftest.lm1:2` (`predef`).

**The header is effective but unused by any effective .lm2 module.**
- The printer's literal (`decl_deliver`) decodes to 2309 characters and is byte-identical to `dev/l2src_sandbox/lmx_deliver.h.lm1` once its BOM is removed. That file has blob `a37caf1b...`, 43 lines, sha256 `dc5ae8b6...`.
- All 34 printer copies in HEAD carry the same literal: `selfbuild/tools/build.lm2`, `tools/l2/build.lm2`, and the leaf-writer, pointer-form and physical-write trees. The copy the ledger names is the s5 one.
- Only the two L1 self-tests predef the header. No effective `.lm2` module includes it.
- `seed/base/src/l2src/lmx_deliver.h.lm1` (blob `b685fb44...`) is the same text without BOM. `seed/base/headers/l2src/lmx_deliver.lm1.h` (blob `89b5ce88...`) is generated C prototypes. `dev/mixa_sandbox/tools/legacy/headers/l2src/lmx_deliver.lm1.h` is a legacy C header "generated by l1trans". None of these is a source.

**Are the sources generated?** The donor `.lm1` is not generated by any tool at HEAD. No script or `.lm2` writer produces `dev/l2src_sandbox/lmx_deliver.lm1`, and the only writers of deliver text are the printers, which emit the header and not the bodies. It is a former L1 source kept as a routing donor. The header is generated from the printer's literal. The sandbox copy of the header is a kept copy of that text.

##### former items and new homes

Former items: the three functions, their header prototypes (the same three functions, not counted twice), the six header defines, and the printer `decl_deliver`. The new module is `lmx-dev/kernel-draft/kernel/deliver.lm2`, blob `1926b0617d6d36eb989952b5fa306eaae00cf687`, 256 lines.

| former item | kind | former file:line | new home | status | note |
| --- | --- | --- | --- | --- | --- |
| lmx_deliver_child_on_path | function, returns @LmxThread | dev/l2src_sandbox/lmx_deliver.lm1:7-25 (proto lmx_deliver.h.lm1:38) | Deliver\path\child, deliver.lm2:24-41 (the hop's next choice in Deliver\path\next, :42-50) | changed | cycle guard added (:29-30, :34-38); child membership via Thread\pair\contains (:39) replaces lmx_thread_child_is (lmx_thread.lm1:272-284); walk order and return are unchanged |
| lmx_deliver_step | function, int | dev/l2src_sandbox/lmx_deliver.lm1:27-37 (proto :35) | Deliver\route\step, deliver.lm2:55-62 | changed | Thread type guard added (:56-57); HERE/DOWN/UP order and results are unchanged |
| lmx_deliver_hop | function, int | dev/l2src_sandbox/lmx_deliver.lm1:39-72 (proto :42) | Deliver\hop\send, deliver.lm2:70-80 (next choice in Deliver\path\next, :42-50) | changed | arena equality guard (:76-77); receiver must have a schedule slot (Thread\storage\arena, thread.lm2:71-78); a fifth DATA field donor (:68) passed to ThreadMail\incoming\accept (:78); the inline HERE/DOWN/UP receiver choice is moved into path\next |
| decl_deliver | build tool printer of lmx_deliver.h.lm1 | dev/pointer_forms/sonnet/s5/tools/build.lm2:2096-2100 (call :2183) | none | not carried | no draft code prints the C header; no LMX_DELIVER name exists outside the donor; the C-declaration rule (receivers print from facts) has no deliver receiver yet |
| LMX_DELIVER_OK (0) | define | lmx_deliver.h.lm1:26 | Deliver\status\ok, deliver.lm2:3 | carried | same value |
| LMX_DELIVER_HERE (0) | define | lmx_deliver.h.lm1:27 | Deliver\status\here, deliver.lm2:4 | carried | same value; equal to OK, as in the former |
| LMX_DELIVER_UP (1) | define | lmx_deliver.h.lm1:28 | Deliver\status\up, deliver.lm2:5 | carried | same value |
| LMX_DELIVER_DOWN (2) | define | lmx_deliver.h.lm1:29 | Deliver\status\down, deliver.lm2:6 | carried | same value |
| LMX_DELIVER_REFUSED (3) | define | lmx_deliver.h.lm1:30 | Deliver\status\refused, deliver.lm2:7 | carried | same value |
| LMX_DELIVER_INVALID (4) | define | lmx_deliver.h.lm1:31 | Deliver\status\invalid, deliver.lm2:8 | carried | same value |

**Counts.** Former items: 10 (3 functions, 6 defines, 1 printer). Carried unchanged: 6. Changed: 3. Not carried: 1.

**New in deliver.lm2 with no former item in this donor** (not counted; they need their own donor or are new design): Deliver\envelope_fields (:9-12), Deliver\API with Send/Find/Turn (:13-19), Deliver\envelope\create (:81-101), Deliver\address\read (:102-126), Deliver\reference\fields (:127-133), Deliver\service\create (:134-155), Deliver\service_query\find (:156-164), Deliver\transport\post (:165-180), Deliver\service_call\turn (:181-188), Deliver\postman_call\turn (:189-226), Deliver\program\create (:227-243), Deliver\body\run (:244-256).

##### behaviour differences

Mapped items only. "Same" means the same result for every case the former handles.

| # | item | aspect | former (file:line) | new (file:line) | difference |
| --- | --- | --- | --- | --- | --- |
| B1 | child_on_path | limit | walk loop without bound (lmx_deliver.lm1:12-16) | slow/fast pointers (deliver.lm2:29-30, 34-38) | on a cyclic parent chain the former never ends; the new returns 0 (so step gives UP). Acyclic chains are unaffected. |
| B2 | child_on_path | membership check | lmx_thread_child_is linear scan (lmx_thread.lm1:272-284), called at lmx_deliver.lm1:23 | Thread\pair\contains linear scan (thread.lm2:198-205), at deliver.lm2:39 | same semantics; the walk check (:18-19) and membership check are folded into one guard with the same return 0 |
| B3 | child_on_path | walk and return | lmx_deliver.lm1:12-16, :25 | deliver.lm2:27-33, :41 | same order: child := walk, then walk := parent(walk); same return of child |
| B4 | step | guard | INVALID only if postman or destination is 0 (lmx_deliver.lm1:28-29) | INVALID unless both are Thread records via Message\value\is_thread (deliver.lm2:56-57; message.lm2:146-151) | a non-null value that is not a Thread is INVALID in the new and was routed in the former |
| B5 | step | order and results | HERE :31-32, DOWN :34-35, UP :37 | HERE :58-59, DOWN :60-61, UP :62 | same order and results |
| B6 | hop | guard | arena, postman, letter or destination 0 gives INVALID (lmx_deliver.lm1:42-43); decision INVALID gives INVALID (:44-46) | arena or letter 0, or route\step INVALID (deliver.lm2:71-72) | same return; the new route\step also covers postman and destination |
| B7 | hop | receiver choice | HERE: postman (:48-53); DOWN: child_on_path, 0 gives REFUSED (:54-62); UP: parent(postman), 0 gives REFUSED (:64-71) | Deliver\path\next: postman / child / parent(postman) (deliver.lm2:42-50); next = 0 gives REFUSED (:74-75) | same receivers and REFUSED on 0; code moved |
| B8 | hop | arena | caller's arena passed straight to lmx_thread_mail_accept (:49, :59, :69) and then lmx_post_accept (lmx_thread.lm1:464-467; lmx_post.lm1:323) with no equality check; the header comment (lmx_deliver.h.lm1:23-25) names the receiver's arena as the contract | arena != Thread\storage\arena(next) gives INVALID before any accept (deliver.lm2:76-77) | the new enforces the documented contract; the former passed a mismatched arena through to the admission check |
| B9 | hop | receiver requirement | only t and t\mail are needed (lmx_thread.lm1:465-466) | Thread\storage\arena(next) is 0 without a schedule slot (thread.lm2:75-77), so INVALID (deliver.lm2:76-77) | a receiver that has a mailbox but no schedule slot is refused in the new and delivered in the former |
| B10 | hop | donor | none; four parameters (lmx_deliver.lm1:39) | fifth DATA field donor (deliver.lm2:68), never set by the body, passed to ThreadMail\incoming\accept (:78; thread_mail.lm2:12-30) | no caller in the draft passes it; with donor = 0, post transfer\accept uses home = arena and writes source_arena = 0 (post.lm2:237-238, 259-262), matching the former inbox path |
| B11 | hop | admission predicate | lmx_post_accept checks lmx_post_admits = lmx_domain_kind == MSG_RECORD (lmx_post.lm1:332-333, def :237-244) | transfer\accept checks admission\check = owns(home, target) and is_message (post.lm2:239, def :217-226) | two different predicates; their equivalence is a post-module question, not checked here |
| B12 | hop | writes to shared state | only the receiver's inbox through lmx_post_accept (lmx_post.lm1:337-...) | the same inbox write through Post\transfer\accept (post.lm2:254-265), which also sets source_arena | the new writes one more field of the inbox slot; child_on_path and step write nothing in either version |
| B13 | all | return codes | LMX_DELIVER_* 0,0,1,2,3,4 (lmx_deliver.h.lm1:26-31); LMX_POST_OK 0, INBOX 0, INVALID 1, REFUSED 2 (lmx_post.h.lm1:5-12) | status 0,0,1,2,3,4 (deliver.lm2:3-8); Post\status ok 0, invalid 1, refused 2 (post.lm2:6-9); Post\lane\inbox 0 (post.lm2:11) | numerically identical |

##### verdict

**PARTIAL.** This is the state the routing donor already records, and the evidence supports it: the named mechanisms have draft implementations, and the module as a whole is not accepted.

- **Carried, unchanged.** The six header defines (`status\ok` to `status\invalid`, same values).
- **Carried, changed.** The three functions: `Deliver\path\child` (cycle guard, membership through `Thread\pair\contains`), `Deliver\route\step` (Thread type guard), `Deliver\hop\send` (arena equality guard, receiver schedule-slot requirement, a new donor DATA field, next choice moved into `Deliver\path\next`). The result codes and the HERE/DOWN/UP rules are the same.
- **Not carried.** `decl_deliver` (the C header printer, 3 prototypes and 6 defines). No draft code prints it.
- **Missing parts.**
  1. No draft test covers `Deliver\`. The former L1 self-test `dev/l2src_sandbox/tests/lmx_deliver_selftest.lm1` (208 lines, 20 `dl_check` calls at :136-203) is not ported. The cases are: self HERE (:136), DOWN to child, grandchild and deeper (:137-139), UP to sibling and ancestor (:140-141), root HERE (:142), hop HERE, DOWN and UP admit (:154-179), UP from root refused with no inbox write (:201-203).
  2. No caller of `Deliver\` exists outside `deliver.lm2`, so the API table (`deliver.lm2:16-19`) is unused.
  3. Two delivery routes now exist. `Service\delivery\post` (`service.lm2:243-`) is what `executor_mail.lm2:112` calls, while `Deliver\transport\post` (`deliver.lm2:165-180`) is not called from anywhere. Which one carries service delivery is not decided here.
- **Points for the author's decision (not changed here).** B1 turns a cyclic parent chain into a silent UP route instead of a hang. B9 adds a schedule-slot requirement to hop delivery. B10 adds a donor field that no caller sets.

##### proposed ledger rows

Not written to the ledger. Fields follow the existing `modules` rows. `draft_apis` holds only the three names mapped from this donor. The other two names in the existing `routing_donors` entry (`Deliver\service_call\turn`, `Deliver\program\create`) have no former item here and were left as they are.

```json
[
  {
    "module": "lmx_deliver.lm1",
    "source": "dev/l2src_sandbox/lmx_deliver.lm1",
    "source_blob": "c4c7259e3ffa33d4b150a6c723d995104c3af583",
    "source_sha256": "c337e1e042b263c89b18d3757b21f041379a9cd6cf5219bfd84994d7bda1b099",
    "source_lines": 72,
    "transfer_state": "PARTIAL",
    "mapping_state": "MAPPED",
    "proposed_components": ["deliver"],
    "old_symbols": ["lmx_deliver_child_on_path", "lmx_deliver_step", "lmx_deliver_hop"],
    "draft_apis": ["Deliver\\path\\child", "Deliver\\route\\step", "Deliver\\hop\\send"],
    "header_producer": {
      "source": "dev/pointer_forms/sonnet/s5/tools/build.lm2",
      "source_blob": "1bbae95a31fad86ceb05bb1689b46dbd9ae6a299",
      "symbol": "decl_deliver",
      "lines": "2096-2100"
    },
    "draft_component": "kernel/deliver.lm2",
    "note": "L1 donor (not an overlay; no .lm2 twin). The three functions are carried with changes: cycle guard in path child, Thread type guard in route step, arena equality and receiver schedule-slot guard and a donor DATA field in hop send. The six header defines are carried with the same values. decl_deliver (C header) is not carried. No draft test or caller of Deliver\\ exists; the former self-test (20 checks) is not ported. Keep PARTIAL until the decisions in the verdict are taken."
  }
]
```

### 5.3 Предложения строк реестра (`module-ledger.json`, не записаны)

Реестр не редактировался. Предложения сделаны субагентами (подразделы 5.2.10 и 5.2.11 содержат полный текст).

**(a) `clock` — исправление строки `lmx_clock.lm2`.** Строка реестра (`module-ledger.json:1676`) указывает компонент `["thread"]`. `PORTING.md:163` относит файл к `platform.lm2, clock.lm2`; раздел о Thread и матрица часов не упоминают. Предложение (из 5.2.10):

```json
{
  "source": "dev/pointer_forms/sonnet/s5/src/l2src/lmx_clock.lm2",
  "source_blob": "529d95ea5f469476e221043aeb24f3c9e362cf91",
  "transfer_state": "OPEN",
  "mapping_state": "MAPPED",
  "proposed_components": ["clock"],
  "draft_apis": ["Clock\\wide\\now", "Clock\\ticks\\now", "Clock\\elapsed\\between", "Clock\\since\\read", "Clock\\word\\now", "Clock\\word\\half", "Clock\\deadline\\passed", "Clock\\waiting\\milliseconds", "Clock\\stamp_age\\read"]
}
```

`transfer_state` остаётся `OPEN`, потому что примечание требует этого; `thread_workstream` не меняется — решает Опус.

**(b) `platform` — та же ошибка, не записана.** Строка `lmx_platform.lm2` (`module-ledger.json:2360`) также содержит `["thread"]`; `PORTING.md:163` относит пару к `platform.lm2`. Вероятная поправка — `["platform"]`. Субагент A10 не записывал её.

**(c) `deliver` — новая строка (отсутствует в реестре).** Прежний источник — `dev/l2src_sandbox/lmx_deliver.lm1` (blob `c4c7259e3ffa33d4b150a6c723d995104c3af583`, 72 строки), заголовок — из `decl_deliver` (`dev/pointer_forms/sonnet/s5/tools/build.lm2`, строки 2096–2100). Предложение (полный JSON в 5.2.11, раздел «proposed ledger rows»): `mapping_state` = `MAPPED`, `proposed_components` = `["deliver"]`. Донор не генерируется ни одним инструментом; тела функций в эффективном дереве не встречаются; потребители — только два L1-самотеста. Поэтому я рекомендую отметить его как донор маршрутизации (`routing_donors`, как сейчас), а не как модуль реестра; решение — за Опусом.

**(d) Прочие замечания реестра (из субагентов).** A10: `old_symbols` у `lmx_settle`, `lmx_process_deadline`, `lmx_platform` и `lmx_clock` неполны (детали в 5.2.10). A8: `old_symbols` у четырёх прежних файлов из группы `running`/`schedule`/`turn` неполны (5.2.8). A6 и A7: `PORTING.md:179` говорит, что арена упавшего потомка передаётся родителю, но и прежняя, и новая реклама освобождают её — расхождение для решения Опуса.

### 5.4 Вопрос Опуса по F1: делал ли прежний `lmx_reparent` то же самое (копия, затем присоединение)

**Да, та же схема.** Прежний файл (`dev/pointer_forms/sonnet/src/l2src/lmx_reparent.lm2`, HEAD, 1296 строк):
1. Копия «disposable forest copy» (заголовок, строка 1): `lmx_graph_copy_forest_remapped_staged(... stage\arena ...)` (строка 877) — копия выбранного леса в стадийную арену `stage\arena`.
2. Присоединение: `lmx_reparent_publish_copy_stage` вызывает `c.lmx_arena_attach(moved_arena, @ stage\arena)` (строка 1133); до этого проверяются все возможные сбои импорта (строки 1070–1072).
3. После присоединения перепривязываются строки диапазонов, которые ещё указывают на стадийный объект (строки 1137–1145 и далее): «Attach moved the physical storage without changing its address. Rehome those range rows before the disposable stage goes out of scope».
4. Освобождение стадии: `lmx_reparent_copy_stage_dispose` → `c.lmx_arena_release(@ stage\arena)` (строка 801), вызывается из строк 887, 1198, 1208, 1261. При сбое — `lmx_reparent_drop_staged_imports` (строки 1125 и 1134).

**Новый модуль** (`lmx-dev/kernel-draft/kernel/reparent.lm2`, HEAD): копия веток в сессию переноса `GraphTransfer\session\create(scratch; …)` (строка 404), `staged\publish` (строка 410) → `Ownership\pair\attach(destination; arena)` (строка 376) → `Ownership\arena\release(arena)` (строка 411), затем `Ownership\arena\release(scratch)` в ветке сканирования (строка 443). После операции второго графа не остаётся, как и в прежнем файле.

**Различия, которые надо проверить (не выводы):**
- Присоединение: прежний вызов `lmx_arena_attach` (строка 1133); новый — `Ownership\pair\attach` (то, что делает присоединение, в `ownership.lm2` не сверено построчно — см. A7).
- Перепривязка: прежний файл перепривязывает строки диапазонов **после** присоединения (1137–1145); новый вызывает `GraphTransfer\repair\pointers(transfer)` **до** публикации (строка 342). В `reparent.lm2` отдельного прохода после присоединения нет.
- Сбой: прежний — `drop_staged_imports` на пути сбоя (1094–1133); в новом модуле аналога нет: при ошибке присоединения `publish` возвращает `status\invalid` (строка 377), и освобождение происходит без очистки импортов.
- Граница: прежний путь проверяет импорты до присоединения (строки 1070–1072); новый проверяет результат `build()` (строка 372) и затем `Ownership\pair\attach`.

Вывод для F1 (по прежнему файлу): схема копия → присоединение → освобождение стадии не новшество модуля, а сохранённая из прежнего файла; различия в перепривязке и очистке при сбое — к решению Опуса, не нарушение правила 0.2–0.4.

## 6. Итоги по пунктам версии 2

| Пункт | Результат |
| --- | --- |
| 1. Снятие S1 | S1 (`settle.lm2:41`) снята: ложная. Остальные выводы по 0.4 пересмотрены: 14 вызовов «метод → сосед», 6 с последующим чтением места группы, в них записи нет. |
| 2. Q2 (`\parent :=`) | Конформно (явная системная операция). Замечание nit: `envelope:create` не проверяет владение `payload` (`executor_mail.lm2:42–60`). |
| 3. X1 (правило 0.2) | 279 строк: 264 группы, нарушающие правило, и 15 наборов констант. Предложения имён для групп часов — в разделе 3. |
| 4. X2 (правило 0.3) | 80 кандидатов с предварительными вердиктами (ссылки снимка 17:08; пересчёт при фиксе): вложить 39; оставить верхним 32; ссылок в каталоге нет 8; только внутренние ссылки 1. Объемлющие входы не читаются ни одним кандидатом. |
| 5. Г-1 (сверка) | 11 субагентов, 25 модулей, 21 прежний файл (20 из реестра и донор `deliver`). `carried` целиком — только `clock` (8 из 8); `deliver` — partial (донор маршрутизации); остальные — `changed`, для многих — `moved`/`merged`/`not carried`. Предложения строк реестра — раздел 5.3. |
| Расхождения, требующие решения Опуса | A1/A9 по `thread_mail` (счёт `moved`); `old_symbols` и `["thread"]` в реестре; `PORTING.md:179` про арену потомка; отсутствующие места (5.1). |
