# Этап 3: опись прежнего ядра для переводчика

**Статус.** Опись без кода, 8 декабря 2026, по поручению Opus («подготовить этап 3», [work_plan.md](../../work_plan.md#stage-3)). База сверки: `0b5939bec`. Документ ничего не переносит и не меняет исходников. Он фиксирует: какие файлы прежнего ядра относятся к компонентам этапа 3 и что каждый делает; какие механизмы новое ядро не содержит и чем они заменяются; что уже есть в черновике `lmx-dev/kernel-draft/`; в каком порядке переносить по зависимостям. Субагенты не использовались.

## 0. Что проверено и как

- **Прежнее ядро — не только оверлей.** Поручение назвало `dev/pointer_forms/helper/s5/src/l2src/`. Там два файла: `lmx_graph_copy_owned.lm2` (242 459 байт) и `lmx_graph_run.lm2` (924 802 байта). Это слой оверлея: он переопределяет одноимённые файлы базы. Полное прежнее ядро — `selfbuild/src/l2src/`: 76 файлов, 8 742 499 байт; та же выборка перечислена в `selfbuild/inputs.list` (76 строк `src/l2src/…`). По `docs/spec/CORE.md` (строки 118–121) прежние деревья — `selfbuild/`, слои оверлея под `dev/`, `l1src/`, `l2src/` и `lm1/`. Инструмент сборки — `selfbuild/tools/` (37 файлов `.lm2`).
- **Что подключено, но в базе отсутствует.** Модули из `predef:` лежат в `seed/base/src/l2src/` (сгенерированные заголовки `*.h.lm1`, в том числе ABI-декларации), в `l1src/` (`libc_abi.lm1`, `p0.h.lm1`, `parser.lm1`) и в `l2src/` (`lmx.h.lm1`). Два модуля (`l2_driver_state_decl`, `lmx_source_name`) файла-исходника не имеют: их декларации печатает рецепт L3.
- **Метод.** Числа таблиц пересчитаны скриптом по файлам, а не набраны вручную. Считаются: определения `fn:` и `sub:`; обращения `c.…` (дверь C); обращения `LmP0` и `lm_p0_` (P0-дерево); обращения `c.L2…` (собственная модель программы); `pthread_mutex` и `pthread_cond`; строки `predef:`; вызовы имён, определённых в других файлах базы (5 306 определений `fn:`). Вызовы определяются по имени: это приближение, не граф связей.
- **Журнал `lmx-dev/kernel-draft/module-ledger.json`** (79 строк) сам называет свои компоненты «планированием по имени файла, не проверенным отображением» (`mapping_meaning`). Здесь назначение каждого файла проверено по заголовку и телу. Расхождения с журналом отмечены в разделе 5.
- **Каталог `lmx-dev`** помечает 71 путь `lmx-dev/kernel-draft/…` устаревшим (ревизия `0b5939bec`). Поэтому по черновику опора — на прямое чтение файлов, `PORTING.md` и `PORTING-RECONCILIATION.md`, а не на результаты каталога.

## 1. Файлы прежнего ядра по компонентам этапа 3 (пункт 1)

Компоненты берутся из `docs/spec/CORE.md` §0.4: `expression`, `binding`, `translator`, `l1`, `cdoor`; инструмент сборки — из [work_plan.md](../../work_plan.md#stage-3) (строки 500–505). Таблицы группируют файлы по компонентам. Колонки:

- **Байт** — размер файла.
- **fn / sub** — число определений функций и процедур (механизм M1).
- **c.** — обращения к двери C (M5).
- **P0** — обращения к P0-дереву (M2).
- **c.L2** — обращения к собственной модели программы (M2).
- **Вызывает** — модули из `predef:` и самые частые вызовы по имени (счёт вызовов в скобках).
- **Нормы и пункты плана** — ссылки из заголовка файла, и нормативный контракт компонента, если заголовок ссылок не даёт.
- **Судьба** — предложение: `P1`–`P6` — фаза переноса (раздел 4); «переписать» — перенос по правилам §0 инструкции по кодированию; «не переносить» — заменяется механизмом из раздела 2.

Назначение — одной строкой по первым строкам заголовка файла; для файлов без заголовка — по телу и по журналу, с пометкой.

### 1.1 Переводчик (`translator`)

Граница «граф → L1»: общий вход нативного метода, прямые входы C для известных вызовов, таблица нативных дескрипторов, `sys\check`, `sys\translate`, `sys\compile` (`CORE.md` §0.4, строка `translator`). Прежний фронтенд `l2_frontend_*` читает P0-дерево и держит собственную модель программы (`c.L2…`): это главные носители M2 и M5. Единственный файл, который уже работает поверх чистого графа, — `l2_frontend_graph.lm2`.

| Файл | Байт | fn / sub | c. | P0 | c.L2 | Назначение | Вызывает | Нормы и пункты плана | Судьба |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `l2_frontend_graph.lm2` | 79849 | 39 / 4 | 704 | 8 | 0 | Машинный путь фронтенда поверх чистого графа (маршрут 331): единственный файл фронтенда, который читает граф, а не P0-дерево; подключает интерпретатор `lmx_graph_run`. | predef: l2_frontend_emit, l2_frontend_intern, l2_frontend_types, l2_graph_build, libc_abi, lmx_arena … (+2) | Заголовок: маршрут 331, шаг 2; `docs/kernel-implementation.ru.md` §1a, §7, §11 пункт 3. Контракт `translator` (CORE §8). | P5 · начало; связь с интерпретатором разорвать |
| `l2_frontend_core.lm2` | 851637 | 512 / 2 | 8824 | 1997 | 781 | Прочие функции фронтенда: обход программы и выражений для перевода (вторая модель программы). | predef: l2_application, l2_consumer_uses, l2_frontend_alloc, l2_frontend_context, l2_frontend_coords, l2_frontend_helpers … (+10); по именам: lmx_walk_values ×45, lmx_arena_refs ×33, lmx_value_owned ×28 | Заголовок: «все остальные функции», без поддерживаемых L1-тел. Контракт `translator` (CORE §8); запрет второй модели — CORE §0.2. | P5 · переписать |
| `l2_frontend_emit.lm2` | 1184152 | 412 / 0 | 10487 | 2102 | 671 | Прочие функции фронтенда, часть печати: строки L1 из программы через `c.fprintf`. | predef: l2_application, l2_consumer_uses, l2_frontend_alloc, l2_frontend_context, l2_frontend_coords, l2_frontend_core … (+11); по именам: lmx_arena_refs ×112, lmx_walk_values ×88, lmx_range ×66 | Заголовок как у `l2_frontend_core`. Печать деклараций: инструкция по кодированию §0.7 (строка «декларация, напечатанная инструментом сборки»), CORE §0.5. | P5 · переписать |
| `l2_frontend_helpers.lm2` | 151331 | 267 / 3 | 1021 | 691 | 125 | Вспомогательные функции фронтенда; декларации берутся из рецепта L3. | predef: l2_application, p0 | Заголовок: декларации из существующего рецепта L3. Контракт `translator` (CORE §8). | P5 · переписать |
| `l2_frontend_alloc.lm2` | 19508 | 23 / 0 | 130 | 32 | 16 | Выделение памяти компилятора и вспомогательные тексты. | predef: l2_application, l2_frontend_helpers | Заголовок: без новых состояний и владения. Контракт `translator`, вспомогательная часть. | P5 · переписать |
| `l2_frontend_types.lm2` | 121838 | 87 / 0 | 1139 | 396 | 30 | Типы, контракты и проекции predef и снимка для перевода. | predef: l2_application, l2_frontend_alloc, l2_frontend_context, l2_frontend_helpers, l2_frontend_values, l2_frontend_views | Заголовок: проекции predef/snapshot. Граница с компонентом `types` (CORE §0.4). | P5 · переписать; таблицы типов — P1 |
| `l2_graph_build.lm2` | 79393 | 58 / 0 | 519 | 164 | 0 | Построитель чистого графа из P0-дерева: второй вход переводчика. | predef: libc_abi, lmx_arena, lmx_array_owned, lmx_graph, lmx_graph_copy_owned, lmx_graph_run … (+4); по именам: lmx_graph ×1, lmx_graph_run ×1 | Заголовок: §1a, §3, срез 338, §3.5. Заменяется разбором `parser.lm2` черновика (P0 строит граф по мере чтения, `PORTING.md`). | не переносить · заменён черновиком |
| `l2_graph_retype.lm2` | 25115 | 17 / 5 | 147 | 60 | 0 | Перевод исторической записи ссылок в текущий префиксный вид. | predef: libc_abi, p0, parser | Заголовок: шаг 23.7 плана, пункт 3, шаг 23.6. Текущие формы — префиксные: инструкция по кодированию §0.8, строка «конструктор типа после базы». | не переносить |

### 1.2 Связывание (`binding`)

Обход пространства имён, видимость, разрешение цели, кадры DATA, фактическая последовательность, допуск по `satisfies`, `required`, `dynamic`, логические места (`CORE.md` §0.4, строка `binding`; `kernel-implementation.en.md` §3.4–§3.5). Оба потребителя — интерпретатор и переводчик — используют его.

| Файл | Байт | fn / sub | c. | P0 | c.L2 | Назначение | Вызывает | Нормы и пункты плана | Судьба |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `l2_frontend_resolve.lm2` | 276644 | 148 / 0 | 2420 | 725 | 409 | Разрешение имён, путей, объявлений и значений. | predef: l2_application, l2_frontend_alloc, l2_frontend_context, l2_frontend_coords, l2_frontend_helpers, l2_frontend_types … (+4); по именам: p0_parser ×1, lmx_call ×1, l2_frontend_core ×1 | Заголовок: разрешение имён и путей. Контракт `binding` (CORE §0.4); `kernel-implementation.en.md` §3.5 (имена, приёмные виды, факты источника). | P3 · переписать; проверить M2, M11 |
| `l2_frontend_context.lm2` | 123751 | 141 / 0 | 1281 | 455 | 30 | Контекст фронтенда, видимость и идентичность источника. | predef: l2_application, l2_frontend_alloc, l2_frontend_helpers, l2_frontend_values, l2_frontend_views | Заголовок: видимость и идентичность. Контракт `binding` (видимость). | P3 · переписать |
| `l2_frontend_views.lm2` | 56792 | 87 / 0 | 543 | 191 | 71 | Виды пространств имён, вызываемых объектов и источников. | predef: l2_application, l2_frontend_alloc, l2_frontend_helpers, l2_frontend_values | Заголовок: пространство имён и виды. `kernel-implementation.en.md` §3.5; контракт `binding`. | P3 · переписать |
| `l2_frontend_coords.lm2` | 99543 | 116 / 0 | 853 | 193 | 110 | Координаты источника, пространство имён и схемы. | predef: l2_application, l2_frontend_alloc, l2_frontend_context, l2_frontend_helpers, l2_frontend_types, l2_frontend_values … (+1); по именам: lmx_call ×2, lmx_walk_values ×1, lmx_arena_refs ×1 | Заголовок: координаты, пространство имён, схема; «native dirty-value publication cache» (M9). Контракт `binding`. | P3 · переписать; M9 |
| `l2_frontend_intern.lm2` | 35893 | 19 / 0 | 380 | 60 | 0 | Интернирование сигнатур и журналы директив источника. | predef: l2_frontend_alloc, l2_frontend_helpers, l2_frontend_resolve, l2_frontend_types, l2_frontend_values, l2_frontend_views … (+1) | Заголовок: интернирование сигнатур. Контракт `binding` (допуск по сигнатурам) и `types`. | P3 · переписать |
| `l2_receiving_source.lm2` | 7729 | 6 / 0 | 67 | 38 | 2 | Приёмные объявления с деревом приёмника и аргументов; фильтр подготовленного источника. | predef: l2_application, l2_receiving_source_abi | Заголовок: приёмные объявления. Контракт `binding`. Кандидат M11 (расширение приёмников DATA в поля). | P3 · проверить M11 |
| `l2_copy_uses.lm2` | 7434 | 4 / 0 | 19 | 0 | 0 | Инвентарь использованных копий компилятора: роль 1 — исполняемое лексическое чтение; роль 2 — приёмный договор. | predef: — | Заголовок: «не рантайм-связывание». Контракт `binding` (логические места). | P3 · переписать |
| `l2_consumer_uses.lm2` | 22256 | 11 / 0 | 173 | 1 | 96 | Наблюдения записанных вызовов с исходным окружением компилятора; реестр связывания не строится. | predef: l2_application, l2_consumer_uses_abi; по именам: lmx_arena_refs ×6, lmx_walk_values ×4, lmx_range ×1 | Заголовок: реестр связывания здесь не строится. Контракт `binding`. | P3 · решить: инвентарь или не переносить |

### 1.3 Выражения (`expression`)

Один семантический группировщик, формы и приоритеты операторов, потребление контракта операции (`CORE.md` §0.4, строка `expression`; §5; `EXPRESSION_ALGORITHM.md`).

| Файл | Байт | fn / sub | c. | P0 | c.L2 | Назначение | Вызывает | Нормы и пункты плана | Судьба |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `l2_frontend_lower.lm2` | 1269265 | 621 / 0 | 11350 | 1826 | 1917 | Понижение выражений, вызовов и инструкций фронтенда; крупнейший файл фронтенда. | predef: l2_application, l2_copy_uses, l2_frontend_alloc, l2_frontend_context, l2_frontend_coords, l2_frontend_helpers … (+6); по именам: lmx_walk_values ×118, lmx_call ×114, lmx_value_owned ×54 | Заголовок: выражения, вызовы, инструкции. Контракт `expression` (CORE §5); `EXPRESSION_ALGORITHM.md`. | P4 · переписать; M2 и M5 обязательно |
| `l2_frontend_values.lm2` | 172632 | 204 / 0 | 1536 | 308 | 260 | Значения, владение и вспомогательные функции представления. | predef: l2_application, l2_frontend_alloc, l2_frontend_helpers; по именам: lmx_value_owned ×15, lmx_arena_refs ×14, lmx_range ×5 | Заголовок: значения, владение, представление. Контракт `expression` и `records`. | P4 · переписать |
| `l2_frontend_useplan.lm2` | 239187 | 164 / 0 | 1866 | 152 | 377 | Владение, конечные каталоги и выпуск плана использования. | predef: l2_application, l2_copy_uses, l2_frontend_alloc, l2_frontend_context, l2_frontend_coords, l2_frontend_helpers … (+5); по именам: lmx_arena_refs ×20, lmx_walk_values ×18, lmx_call ×15 | Заголовок: конечные каталоги и план использования. Кандидат M11 (постоянные каталоги): проверить при переносе. | P4 · проверить M11 |

### 1.4 Типы: таблица преобразований и примитивы (`types`, пробел черновика)

Таблица преобразований и примитивные профили входят в компонент `types` (`CORE.md` §0.4, строка `types`). В черновике их нет: `types.lm2` не содержит ни «conversion», ни «primitive»; `lmx-dev/kernel-draft/README.md` (строки 264–265) называет открытыми «полные модели TYPE … conversions».

| Файл | Байт | fn / sub | c. | P0 | c.L2 | Назначение | Вызывает | Нормы и пункты плана | Судьба |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `convert.lm2` | 11467 | 0 / 0 | 0 | 0 | 0 | Преобразования между типами (заголовка нет). | predef: — | Журнал предлагает `types`, `expression` (не проверено). Таблица преобразований — компонент `types` (CORE §0.4); в черновике её нет. | P1 · пробел черновика `types` |
| `primitive.lm2` | 5512 | 0 / 0 | 0 | 0 | 0 | Таблица примитивов переводчика (§GATE «все настройки в таблицах», срез 2). | predef: — | Заголовок: §GATE, срез 2, Q36, Q41, Q46. Компонент `types` (примитивные профили, CORE §0.4). | P1 · пробел черновика `types` |

### 1.5 L1 → C (`l1`)

Перевод сгенерированного L1 в C (`CORE.md` §0.4, строка `l1`; `L1_spec_en.md`).

| Файл | Байт | fn / sub | c. | P0 | c.L2 | Назначение | Вызывает | Нормы и пункты плана | Судьба |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `l1_backend_text.lm2` | 68971 | 77 / 1 | 310 | 199 | 0 | Писатель, текст и пути перевода L1 → C. | predef: l1_backend_scratch, p0 | Заголовок: писатель и пути; P0 и три автоматических буфера — декларации L3. Контракт `l1` (`L1_spec_en.md`). | P2 · переписать |
| `l1_backend_state_helpers.lm2` | 82732 | 50 / 2 | 769 | 186 | 0 | Состояние, типы и вспомогательные функции объявлений перевода L1 → C. | predef: l1_backend_scratch, l1_backend_text, p0 | Заголовок: состояние, типы, объявления; адреса ссылаются на унаследованные ячейки C. Контракты `l1` и `cdoor`; M5, M10. | P2 · переписать после cdoor |
| `l1_backend_emit.lm2` | 222293 | 53 / 0 | 2775 | 1047 | 0 | Выводящие функции выражений, деклараций и полей заголовков L1 → C. | predef: l1_backend_scratch, l1_backend_state_helpers, l1_backend_text, p0 | Заголовок: эмиттеры L1 → C. Контракт `l1`. Читает P0-дерево (M2): после переноса — граф. | P2 · переписать |
| `l1_backend_platform_posix.lm2` | 631 | 3 / 0 | 2 | 0 | 0 | Платформенные тела по умолчанию (получение рабочего каталога остаётся в заголовке цели). | predef: — | Заголовок: платформа по умолчанию. Контракт `l1`. | P2 · переписать |
| `l1_backend_platform_win.lm2` | 818 | 3 / 0 | 2 | 0 | 0 | Платформенные тела Windows; собственные заголовки владеют ABI. | predef: —; по именам: l1_backend_platform_posix ×3 | Заголовок: ветвь Windows. Ветвь уже есть в `kernel/platform.lm2` (`PORTING.md`, часть Б2). | P2 · частично в черновике |

### 1.6 Двери C (`cdoor`)

Записи C-интерфейса и приёмники, которые печатают C-декларации из записей (`CORE.md` §0.4, строка `cdoor`; §0.5). Прежние факты C-интерфейса — ABI-заголовки в `seed/` и два файла этой группы.

| Файл | Байт | fn / sub | c. | P0 | c.L2 | Назначение | Вызывает | Нормы и пункты плана | Судьба |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `l2_libc.lm2` | 314 | 2 / 0 | 6 | 0 | 0 | Тела двух доступов к потокам libc; декларации остаются без тела. | predef: — | Заголовок: тела для libc. Контракт `cdoor` (CORE §0.4); §0.5 — записи LMX и приёмники `sys\c…`. | P1 · переписать как записи C-интерфейса |
| `l2_machine_types.lm2` | 1002 | 2 / 0 | 4 | 1 | 0 | Общие контракты результатов машинных выражений C99 через интернер типов. | predef: l2_machine_types_abi, p0 | Заголовок: контракты C99 через интернер типов. Контракт `cdoor` (CORE §0.4, §0.5). | P1 · переписать |

### 1.7 Инструмент сборки

Инструмент первой сборки зовёт `sys\compile` для входа программы: «компилируется дерево вызовов от `S` с требованиями их данных, а не все исходники» ([work_plan.md](../../work_plan.md#stage-3), строки 500–505). Прежний инструмент — `selfbuild/tools/build.lm2` (рецепт: трансляция L2, трансляция L1, строгая сборка C, связывание) и драйверы в `src/l2src/`.

| Файл | Байт | fn / sub | c. | P0 | c.L2 | Назначение | Вызывает | Нормы и пункты плана | Судьба |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `l2_graph_tool.lm2` | 269163 | 111 / 30 | 2046 | 331 | 0 | Инструмент графа: выпускает программу поверх чистого графа (срез 309); читает P0-дерево. | predef: l2_graph_build, l2_graph_retype, libc_abi, lmx_arena, lmx_graph, lmx_graph_copy_owned … (+5); по именам: lmx_graph_run ×81, lmx_graph ×75, lmx_arena ×6 | Заголовок: срез 309; `kernel-implementation.ru.md` §11 пункт 0, §6, §7. Место: инструмент сборки. | P6 · переписать как инструмент |
| `l2_driver.lm2` | 176611 | 54 / 9 | 1876 | 0 | 0 | Полный драйвер запуска и наблюдения на обычном L2 (ячейки тестового процесса — явное C-хранилище). | predef: l2_driver_state_decl, lmx, lmx_arena, lmx_arena_refs, lmx_array_ref_owned, lmx_call … (+8) | Заголовок: драйвер запуска и наблюдения. CORE §0.7 (ворота первой сборки). | P6 · переписать как драйвер сборки |
| `selfbuild/tools/build.lm2` | 802512 | 117 / 1 | 933 | 410 | 0 | Рецепт программ, которые строит и запускает lmxtool: трансляция L2, трансляция L1, строгая сборка C, связывание. | predef: —; по именам: lmx_walk_values ×112, lmx_implements ×71, lmx_thread ×44 | Заголовок: рецепт lmxtool. [work_plan.md](../../work_plan.md#stage-3), строки 504–505: инструмент зовёт `sys\compile` для входа программы. | P6 · переписать; печать деклараций — M10 |
| `selfbuild/tools/lmxtool_methods.lm2` | 83794 | 60 / 0 | 655 | 0 | 0 | Нативный модуль методов прежнего инструмента: сборка и проверки. | predef: — | Заголовок: инструмент LMX, проверки и сборки. Инструмент сборки. | P6 · переписать |
| `selfbuild/tools/lmxtool.lm2` | 774 | 0 / 0 | 3 | 0 | 0 | Корень сообщения: вызывает нативный модуль методов. | predef: lmxtool_methods | Заголовок: вызов нативных методов. Инструмент сборки. | P6 · заменить корнем сообщения |
| `selfbuild/tools/l2trans.lm2` | 1635 | 0 / 0 | 5 | 0 | 0 | Фронтенд, размещённый в рантайме (маршрут 331): командная строка `lm_compiler_cli_main`. | predef: l2_frontend_host; по именам: l2_frontend_graph ×1 | Заголовок: маршрут 331, решение Codex 9 ноября. Замена: `sys\fromLmx` и `sys\compile` ([журнал 8 декабря](../../LMX_blog/2026-12-08-fromlmx-and-compile.md)). | P6 · заменить командой `sys\compile` |
| `selfbuild/tools/graph_trans.lm2` | 1292 | 0 / 0 | 3 | 0 | 0 | Инструмент графа: P0-парсер, построитель и интерпретатор над ним. | predef: l2_graph_build, l2_graph_retype, l2_graph_tool | Заголовок: срез 309, §11 пункт 0. Прежний путь «P0 → построитель → интерпретатор» заменён одним графом (CORE §0.1, пункт 1). | P6 · переписать или не переносить |

### 1.8 Модули прежнего ядра, которые этап 3 использует, но не переносит (пункт 1: «и что они подключают»)

Эти файлы не относятся к компонентам этапа 3, но стадия их вызывает или подключает. Состояние — из журнала: «передача / отображение» (`OPEN`, `PARTIAL`; `MAPPED`, `NEEDS_MAP`). Колонка «Нужен компонентам этапа 3» — файлы этапа 3, которые подключают модуль через `predef:` или вызывают его (три первых по счёту).

| Файл | Байт | Назначение | Состояние в описи (передача / отображение) | Нужен компонентам этапа 3 |
|---|---:|---|---|---|
| `lmx_ids.lm2` | 12127 | Коды идентификаторов процесса (IDENTIFIER-CODES, решение автора 7 ноября). | OPEN / MAPPED | l2_driver |
| `lmx_source_names.lm2` | 16000 | Связывание вхождений графа с кодами написаний (IDENTIFIER-CODES). | PARTIAL / MAPPED | l2_graph_tool, l2_graph_build, l2_driver |
| `lmx_language_words.lm2` | 3472 | Слова языка, которые P0 читает как вызов, и приёмники; одно множество, один предикат. | OPEN / NEEDS_MAP | — |
| `lmx_range.lm2` | 34019 | Индекс массивов арены по адресным интервалам (владение). | PARTIAL / MAPPED | l2_frontend_emit, l2_consumer_uses, l2_frontend_values |
| `lmx_walk_values.lm2` | 546650 | Операции над значениями обходчика, общие для двух движков (этап 4). | OPEN / NEEDS_MAP | l2_frontend_core, l2_frontend_emit, l2_frontend_coords, l2_consumer_uses, l2_frontend_lower |
| `lmx_implements.lm2` | 355806 | Физическое соответствие приёма и допуск использованного интерфейса (план S8.3). | OPEN / NEEDS_MAP | l2_driver, build |
| `lmx_types.lm2` | 41328 | Контекст типов процесса (коды типов, дескрипторы). | PARTIAL / MAPPED | l2_graph_tool, l2_graph_build |
| `lmx_graph.lm2` | 190665 | Чистый граф спецификации ядра: низкоуровневый слой. | PARTIAL / MAPPED | l2_frontend_graph, l2_graph_tool, l2_graph_build, l2_driver |
| `lmx_graph_run.lm2` | 571205 | Интерпретатор чистого графа (§6, срез 309): этап 4. | OPEN / NEEDS_MAP | l2_frontend_graph, l2_graph_tool, l2_graph_build |
| `lmx_graph_copy_owned.lm2` | 228785 | Карта адресов копирования «источник → копия» (план S8.3). | PARTIAL / MAPPED | l2_graph_tool, l2_graph_build |
| `lmx_arena.lm2` | 43106 | Менеджер арены. | PARTIAL / MAPPED | l2_frontend_graph, l2_graph_tool, l2_graph_build, l2_driver |
| `lmx_arena_refs.lm2` | 15953 | Массив ссылок арены. | PARTIAL / MAPPED | l2_frontend_core, l2_frontend_emit, l2_frontend_coords, l2_consumer_uses, l2_frontend_values |
| `lmx_arena_blocks.lm2` | 5813 | Блоки списков арены (владение у вызывающего). | PARTIAL / MAPPED | — |
| `lmx_array_owned.lm2` | 10462 | Запись массива скаляров (владение). | PARTIAL / MAPPED | l2_graph_build |
| `lmx_array_ref_owned.lm2` | 4183 | Заголовок графа ARRAY_OF_LMX с элементами-указателями. | OPEN / MAPPED | l2_driver |
| `lmx_value_owned.lm2` | 29477 | Записи значений в хранилище Message; чтение и запись ячейки. | OPEN / NEEDS_MAP | l2_frontend_core, l2_frontend_lower, l2_frontend_values, l2_driver |
| `lmx_call.lm2` | 28125 | Общий вызов и публикация, прямые машинные входы (L2, раздел 20). | PARTIAL / MAPPED | l2_frontend_resolve, l2_frontend_coords, l2_frontend_lower, l2_frontend_useplan, l2_driver |
| `lmx_pool.lm2` | 34195 | Типизированные служебные массивы. | PARTIAL / MAPPED | l2_driver |
| `lmx_checks.lm2` | 5368 | Модуль проверок и типов L3. | OPEN / NEEDS_MAP | — |
| `lmx_chars.lm2` | 5142 | Таблица символов для неизменяемых литералов. | OPEN / NEEDS_MAP | — |
| `lmx_platform.lm2` | 9217 | Нативная дверь ОС: часы и сторожевой таймер (мьютекс `w\mu`). | PARTIAL / MAPPED | — |
| `lmx_manager_running.lm2` | 9740 | Владение POSIX-полосами запуска (нативная дверь, мьютекс). | PARTIAL / MAPPED | — |
| `lmx_manager_running_lane.lm2` | 5313 | Полоса выполнения: вызывающий владеет дескриптором (нативная дверь, мьютекс). | PARTIAL / MAPPED | — |
| `p0_parser.lm2` | 445197 | P0-парсер (этап 2): квадратный разбор, флаги узлов, ветви отключения. | PARTIAL / MAPPED | l2_frontend_resolve |
| `p0_scan.lm2` | 13056 | Сканеры компактных лексем P0. | PARTIAL / MAPPED | — |
| `p0_text.lm2` | 3911 | Текстовый порт P0. | PARTIAL / MAPPED | — |
| `p0_own.lm2` | 10336 | Владение P0 (только источник, не входит в бутстрап). | OPEN / NEEDS_MAP | — |

## 2. Части, опирающиеся на механизмы, которых новое ядро не содержит (пункт 2)

Для каждого механизма ниже: где он найден в прежнем коде (файл, строка или счёт), какое правило его заменяет (документ и раздел) и какие файлы этапа 3 его несут. Счёт `fn:` ненулевой почти во всех файлах базы (без функций — `convert.lm2` и `primitive.lm2`), поэтому M1 записан как общий факт базы, а в таблицах раздела 1 — с числом.

### M1. Функции и процедуры: `fn:` и `sub:`

**Факт.** В описанных файлах 3291 определений `fn:` и 56 определений `sub:`. Крупнейшие по `fn:`: `l2_frontend_lower.lm2` — 621, `l2_frontend_core.lm2` — 512, `l2_frontend_emit.lm2` — 412, `l2_frontend_helpers.lm2` — 267, `l2_frontend_values.lm2` — 204, `l2_frontend_useplan.lm2` — 164 (колонка «fn / sub» таблиц раздела 1).

**Заменяет.** `CORE.md` §0 (вводный абзац: «no definitions of functions or procedures»); §0.1, пункт 3 (`base-contracts`, строка 57); §0.2 (`never-in-kernel`, строка 86). Инструкция по кодированию §0.8 (`form-gate`): определение с `fn` или `sub` в `src/` не принимается. Рядом: `kernel-implementation.en.md` §3.4 («There is no physical executable-fn/sub category», строка 274) и строка 1257 таблицы §9: «Ordinary selected Structure, actual parent DATA».

**Файлы.** Все описанные, кроме `convert.lm2` и `primitive.lm2` (без функций). Для переноса: функция с полным списком параметров становится методом группы, которая объявляет этот набор аргументов (инструкция §0.7, первая строка).

### M2. Второй граф, P0-дерево и собственная модель программы

**Факт.** Обращения к P0-дереву (`LmP0`, `lm_p0_`): всего 11163; крупнейшие: `l2_frontend_emit.lm2` — 2102, `l2_frontend_core.lm2` — 1997, `l2_frontend_lower.lm2` — 1826, `l1_backend_emit.lm2` — 1047, `l2_frontend_resolve.lm2` — 725, `l2_frontend_helpers.lm2` — 691, `l2_frontend_context.lm2` — 455, `l2_frontend_types.lm2` — 396. Обращения к собственной модели программы (`c.L2…`): всего 4895; крупнейшие: `l2_frontend_lower.lm2` — 1917, `l2_frontend_core.lm2` — 781, `l2_frontend_emit.lm2` — 671, `l2_frontend_resolve.lm2` — 409, `l2_frontend_useplan.lm2` — 377, `l2_frontend_values.lm2` — 260. Пример: `l2_frontend_lower.lm2` использует типы `c.L2Path` и `c.L2HeadExpression` — переводчик хранит своё описание программы. `l2_graph_build.lm2` строит граф из P0-дерева: это второй вход переводчика.

**Заменяет.** `CORE.md` §0.1, пункт 1 «One graph» (`base-contracts`, строка 55); §0.2, строки 90–94 («The P0 tree kept as a second input of the translator»; «A second model of the program inside the translator»); инструкция §0.7 (строка «второе описание программы для перевода → сам чистый граф, читаемый общим резолвером и допуском»); `kernel-implementation.en.md` §9, строка 1261 («Common clean graph for both consumers»); [work_plan.md](../../work_plan.md#one-graph-plan) (строка 3884); `work_plan.md` §1a (строка 1393: «полностью удалить рабочий граф»).

### M3. Тип по адресному диапазону

**Факт.** Вызовы индекса интервалов `lmx_range` в описанных файлах: `l2_frontend_emit.lm2` — 66, `l2_frontend_core.lm2` — 11, `l2_driver.lm2` — 11, `l2_frontend_lower.lm2` — 5. Сам `lmx_range.lm2` — индекс массивов арены по интервалам («The arena's index of its arrays»). В заголовке `lmx_graph_run.lm2` записано «a place by the region of the address a slot holds (§2.2)» — классификация места по адресу. Слов «address range» и «region of the address» в описанных файлах нет; классификация по интервалу, если она есть в `l2_frontend_emit`, требует чтения при переносе.

**Заменяет.** `CORE.md` §0.1, пункт 2 («an address never tells a type», строка 56); §0.2, строка 81 («A type told by an address range, typed pools, chunks per type»); `kernel-implementation.en.md` §1, строка 81 («Address ranges establish ownership, not type»); §9, строка 1252 («Type from the record's direct TypeRef; intervals only for ownership»); инструкция §0.7, строка «тип по адресу записи или её пулу → TypeRef перед значением»; `CORE.md` §0.4, строка `arena` («the interval index that tells ownership only»).

### M4. Блокировки вне почты

**Факт.** Вызовы `pthread_mutex`/`pthread_cond`: `lmx_platform.lm2` — 20 (например, `c.pthread_mutex_init(@ w\mu, 0)`, строка 127), `lmx_manager_running.lm2` — 8, `lmx_manager_running_lane.lm2` — 9. В описанных файлах этапа 3 мьютексов нет. Черновик: мьютексов нет (поиск по `kernel/*.lm2`); `kernel/process_deadline.lm2`: «disarm signals and joins, never kills».

**Заменяет.** Журнал `2026-12-06-no-locks-in-arenas.md` (заголовок «Никаких блокировок в аренах»; автор: между аренами читаются только неизменяемые данные «independent: immutable»). `CORE.md` §7 (строка 671, «Message, Thread, mail, and ownership»): один исполнитель на идентичность Message; публикация — при финализации.

### M5. `c.*` вне повторно используемых методов LMX

**Факт.** Обращения `c.`: всего 51249 в описанных файлах; крупнейшие: `l2_frontend_lower.lm2` — 11350, `l2_frontend_emit.lm2` — 10487, `l2_frontend_core.lm2` — 8824, `l1_backend_emit.lm2` — 2775, `l2_frontend_resolve.lm2` — 2420, `l2_graph_tool.lm2` — 2046, `l2_driver.lm2` — 1876, `l2_frontend_useplan.lm2` — 1866. Почти весь фронтенд и L1 живёт в этих обращениях (колонка «c.» таблиц раздела 1).

**Заменяет.** `CORE.md` §0.5 (строки 212–216: декларации печатают приёмники из записей LMX; «Nobody writes a C declaration by hand»); §0.1, пункт 8 (строка 62). Журнал `2026-12-07-lmx-types-without-c-door.md`: типы, объявленные в LMX, пишутся без двери `c.`; автор: «уберите пожалуста все эти «@c.*» отовсюду, где в них нет крайней необходимости». Образец в черновике: `kernel/memory.lm2`, «The C door stands only in these bodies: the same methods are the ones L3 provides without it».

### M6. Старый квадратный подпарсер

**Факт.** `p0_parser.lm2`, строка 2827: «The square parser owns slice colons»; флаги `LM_P0_NODE_SQUARE` в строках 3057, 4420, 8081, 8557. В графе и печати: `l2_graph_tool.lm2`, строки 3030 («SQUARE») и 3132–3133 («Square »). Счёт слов «square» и «subparser»: `p0_parser.lm2` — 31, `l2_graph_tool.lm2` — 3, `l2_graph_build.lm2` — 2.

**Заменяет.** Грамматика §5.1 («A standalone square group»: общий парсер читает скобки, построитель решает по позиции и содержимому) и §5.7 («Compact square operations»); `CORE.md` §0.1, пункт 4 (строка 58: «P0 reads the square brackets as written structure»); §0.4, строка `parser` (146); журнал `2026-12-08-square-brackets-general-parser.md`; `docs/spec/BRACKET_SUBPARSER.ru.md` (история, модель построителя).

### M7. Знак `%` как отключение

**Факт.** `p0_parser.lm2`, строка 6740: `if: ((text_length > 0U) && (text[0] = '%'))` в `lm_p0_parse_stream_step` (строка 6549). Узлы `LM_P0_NODE_DISABLED`: строки 92, 655, 2097, 3550. Описанные файлы этапа 3 знака `%` не используют.

**Заменяет.** Грамматика §2.7 («`#` written immediately before a structure disables it», строки 531–550) и `disable_prefix` в EBNF (строка 1242). Коммит `2c3a040b9` (8 декабря): «давай заменим на «#»» (слова автора). В текущей грамматике знака `%` нет.

### M8. Числовые коды типов, имён и операций

**Факт.** `lmx_ids.lm2` — «The identifier codes of the process»; `lmx_source_names.lm2` — «binding of graph occurrences to the codes of their spellings». В переводчике: `l2_frontend_emit.lm2`, строка 17203: `if: ty = 37 && …`; `l2_frontend_core.lm2`, строка 12083: `if: lm_compiler_array_code(oi) = 37`.

**Заменяет.** `CORE.md` §0.1, пункт 5 (строка 59: «Names are canonical strings… no numeric codes»); §0.2, строка 79; инструкция §0.7 (строка «целочисленный код типа, имени или операции → адрес канонического описания или канонической строки»); `kernel-implementation.en.md` §9, строки 1248–1249.

### M9. Грязные метки, сброс и копирование назад

**Факт.** `l2_frontend_coords.lm2`, строка 425: «pointer cells need the native dirty-value publication cache»; `l2_frontend_lower.lm2`, строка 2755: «store operation, including its raw fallback, validation and dirty mark»; `lmx_walk_values.lm2`, строка 9349: комментарий «no write-back -- M14» о рабочей строке активации.

**Заменяет.** Инструкция §0.7, последняя строка («значение, копируемое назад при возврате, грязная метка, сброс → место активного кадра, пишется сразу»); `kernel-implementation.en.md` §9, строка 1256 («Own places or immediate transparent caller aliases, with no graph publication»); `CORE.md` §0.2, строка 85; `kernel-implementation.en.md` §6.6 («No local-frame publication»).

### M10. Декларации, напечатанные текстом инструментом или фронтендом

**Факт.** `l2_frontend_emit.lm2`, строка 17203: `c.fprintf(out_cell[0], "%s%s[0]: lmx_array_new_child_profiled(…)")` — текст L1 печатается из программы. Декларации приходят из `predef:`-заголовков `*.h.lm1`, которые генерирует рецепт L3 (`seed/base/src/l2src/`).

**Заменяет.** Инструкция §0.7 («декларация, напечатанная инструментом сборки → запись C-интерфейса и приёмник `sys\c…`»); инструкция §0.8 (строки «`predef:` ручного заголовка» и «файл `.lm1`, `.c` или `.h`»); `CORE.md` §0.5, строки 212–216.

### M11. Кандидаты, не проверенные чтением

Не найдено по словам, но механизм перечислен в таблице `kernel-implementation.en.md` §9; проверить при переносе каждой фазы:

- `l2_frontend_useplan.lm2` («finite catalogs») и `l2_frontend_resolve.lm2`: постоянные карты допуска полей и разрешения имён (§9, строка 1254).

- `l2_receiving_source.lm2`: расширение приёмников DATA источника в поля (§9, строка 1260).

- `l2_frontend_emit.lm2`: генерированные числовые операции и селекторы как вторая программа (§9, строка 1251).

- `LmxCodeLink`, сброс `lmx_code_*`, `reset_gen` (§9, строка 1255) — в описанных файлах по словам не найдены.


## 3. Что уже есть в черновике (пункт 3)

Таблица сверяет части этапа 3 с черновиком `lmx-dev/kernel-draft/kernel/*.lm2` (56 модулей). «Состояние» — по `PORTING.md` и журналу; что нового нужно — ниже.

| Часть этапа 3 | Модули черновика | Состояние | Что остаётся |
|---|---|---|---|
| Граф и построитель | `graph.lm2`, `parser.lm2` (P0 строит граф по мере чтения) | перенесено частично (шаг 2 P0; `module-ledger.json`: `parser`, `fields` — PARTIAL, MAPPED) | `l2_graph_build` не переносить |
| Имена | `names.lm2`: канонические строки, таблица «адрес слота → имя» | в черновике; коды не переносятся (журнал: `lmx_ids` — «Numeric identity не переносится») | `lmx_source_names`: без кодов (M8) |
| Литералы | `literal.lm2`: литералы как записи графа (заголовок) | в черновике | — |
| Записи и типы | `records.lm2`, `types.lm2` (пространство имён, без преобразований и примитивов) | частично | таблица преобразований, примитивы, полные модели TYPE (`README.md`, строки 264–265) |
| Допуск объявлений в TYPE | `admission.lm2`: допуск записи объявления в TYPE | частично | `satisfies`, `required`, `dynamic` при разрешении цели — P3 |
| Разрешение имён, видимость, кадры DATA | нет (`names`, `calls`, `execution_roots` не содержат разрешения) | не начато (`HANDOFF.md`, строки 151–153) | P3 |
| Выражения | нет (нет группировщика, приоритетов, `Expression`) | не начато | P4 |
| L1 → C | нет | не начато | P2 |
| Двери C | `memory.lm2` (дверь C только в телах), `platform.lm2` (`pthread_create`/`join`, ветвь Windows) | частично; записей C-интерфейса нет | P1 |
| Переводчик | нет; `admission.lm2` — только допуск | не начато (`README.md`, строка 265: «собственный translator … открыт») | P5 |
| Инструмент сборки | нет | не начато (`HANDOFF.md`, строка 153) | P6 |
| Учёт переноса | `PORTING-RECONCILIATION.md`: ни одной строки для модулей этапа 3 (0 упоминаний `l2_frontend_`, `l1_backend_`, `l2_driver`, `l2_graph_build`, `primitive.lm2`) | не начато | завести строки при переносе |

Сводка `PORTING.md` (раздел «Сверка Г», строки 342–356): 353 строки — `carried` 29, `changed` 170, `dropped` 112, `queued` 42, `needed-now` 0. Ни одна строка не относится к стадии 3. Раздел «Полная опись» (строки 383–384) прямо называет непереведёнными части «parser, binding, interpreter, translator и conversion».

Ключевые фрагменты черновика, которые надо учесть при переносе:

- `kernel/memory.lm2`: «The C door stands only in these bodies: the same methods are the ones L3 provides without it.» — образец двери C, пригодный для `cdoor`.
- `kernel/admission.lm2`: «The translator's admission of what a declaration writes into its TYPE» — уже перенесённый кусок допуска; `satisfies` и `required` при разрешении цели в нём не найдены.
- `kernel/platform.lm2`: `c.pthread_create`/`c.pthread_join`, мьютексов нет; ветвь Windows там же.

## 4. Порядок переноса по зависимостям (пункт 4)

Фазы идут по зависимостям: фаза начинается, когда её зависимости перенесены и записаны в `PORTING-RECONCILIATION.md`. Каждый прежний файл назначен одной фазе; вторичные связи указаны в колонке «Нормы» раздела 1. Базовые модули черновика (арена, типы, записи, имена, граф, P0, допуск, двери C в `memory.lm2`) в фазы не входят: их перенос уже сделан.

### P1. Типы (пробел черновика) и двери C

**Зависимости.** Опирается на записи и типы черновика (`records.lm2`, `types.lm2`).

**Файлы.**

- `convert.lm2` — P1 · пробел черновика `types`
- `primitive.lm2` — P1 · пробел черновика `types`
- `l2_libc.lm2` — P1 · переписать как записи C-интерфейса
- `l2_machine_types.lm2` — P1 · переписать

**Проверка выхода.** Записи C-интерфейса и приёмники `sys\c…` (`CORE.md` §0.5). Проверка: проба `tests/l2/current/cdoor/c_call_one_actual.lm2` возвращает 7 (`design/stage-0/PLAN.md`, строка 79).

### P2. L1 → C

**Зависимости.** Опирается на P1: декларации печатаются из записей C-интерфейса. Вход — L1-текст переводчика, не P0-дерево (M2).

**Файлы.**

- `l1_backend_text.lm2` — P2 · переписать
- `l1_backend_state_helpers.lm2` — P2 · переписать после cdoor
- `l1_backend_emit.lm2` — P2 · переписать
- `l1_backend_platform_posix.lm2` — P2 · переписать
- `l1_backend_platform_win.lm2` — P2 · частично в черновике

**Проверка выхода.** Печать L1 по `L1_spec_en.md`; ветвь Windows сверить с `kernel/platform.lm2`.

### P3. Связывание

**Зависимости.** Опирается на имена, записи, типы и допуск черновика (`names.lm2`, `records.lm2`, `types.lm2`, `admission.lm2`). Коды имён не переносятся (M8).

**Файлы.**

- `l2_frontend_resolve.lm2` — P3 · переписать; проверить M2, M11
- `l2_frontend_context.lm2` — P3 · переписать
- `l2_frontend_views.lm2` — P3 · переписать
- `l2_frontend_coords.lm2` — P3 · переписать; M9
- `l2_frontend_intern.lm2` — P3 · переписать
- `l2_receiving_source.lm2` — P3 · проверить M11
- `l2_copy_uses.lm2` — P3 · переписать
- `l2_consumer_uses.lm2` — P3 · решить: инвентарь или не переносить
- `lmx_source_names.lm2`
- `lmx_language_words.lm2`

**Проверка выхода.** Ожидания — из правил `kernel-implementation.en.md` §3.4–§3.5, не из прогона (`CORE.md` §0.7, пункт 5).

### P4. Выражения

**Зависимости.** Опирается на P3 (связывание) и типы.

**Файлы.**

- `l2_frontend_lower.lm2` — P4 · переписать; M2 и M5 обязательно
- `l2_frontend_values.lm2` — P4 · переписать
- `l2_frontend_useplan.lm2` — P4 · проверить M11

**Проверка выхода.** Ожидания — из `EXPRESSION_ALGORITHM.md` и §5; проверка M11 для `useplan`.

### P5. Переводчик (граф → L1)

**Зависимости.** Опирается на P1, P2, P3, P4. Связь `l2_frontend_graph.lm2` с интерпретатором (`lmx_graph_run`, этап 4) разрывается: переводчик читает граф через связывание (`CORE.md` §0.1, пункт 1). `l2_graph_build.lm2` и `l2_graph_retype.lm2` не переносить.

**Файлы.**

- `l2_frontend_graph.lm2` — P5 · начало; связь с интерпретатором разорвать
- `l2_frontend_core.lm2` — P5 · переписать
- `l2_frontend_emit.lm2` — P5 · переписать
- `l2_frontend_helpers.lm2` — P5 · переписать
- `l2_frontend_alloc.lm2` — P5 · переписать
- `l2_frontend_types.lm2` — P5 · переписать; таблицы типов — P1

**Проверка выхода.** Первая программа: R0 под заглушкой, один Thread и одно Message ([work_plan.md](../../work_plan.md#stage-3), строки 505–507).

### P6. Инструмент сборки и `sys\compile`

**Зависимости.** Опирается на P1, P2, P5. Вызов `sys\fromLmx` и `sys\compile` заменяет маршрут 331 (`tools/l2trans.lm2`).

**Файлы.**

- `l2_driver.lm2` — P6 · переписать как драйвер сборки
- `tools/build.lm2` — P6 · переписать; печать деклараций — M10
- `tools/lmxtool_methods.lm2` — P6 · переписать
- `tools/lmxtool.lm2` — P6 · заменить корнем сообщения
- `tools/l2trans.lm2` — P6 · заменить командой `sys\compile`
- `tools/graph_trans.lm2` — P6 · переписать или не переносить
- `l2_graph_tool.lm2` — P6 · переписать как инструмент

**Проверка выхода.** Ворота первой сборки: [CORE.md §0.7](../../docs/spec/CORE.md#first-build), пункты 1–5; поколения 2 и 3 равны на WSL ([work_plan.md](../../work_plan.md#stage-3), строки 514–526).

**Не переносить:** `l2_graph_build.lm2` (второй вход переводчика; граф строит черновой `parser.lm2`), `l2_graph_retype.lm2` (историческая запись ссылок). Модули интерпретатора (`lmx_graph_run`, `lmx_walk_values`) — этап 4; переводчик их не вызывает (`CORE.md` §0.1, пункт 1). Если при переносе окажется, что они нужны, это вопрос лиду.


## 5. Расхождения и открытые вопросы

1. **Путь в поручении.** Поручение называло оверлей `dev/pointer_forms/helper/s5/src/l2src/` (2 файла). Полная опись построена по базе `selfbuild/src/l2src/` (76 файлов) с учётом оверлея. Если поручение имело в виду именно оверлей, опись нужно пересобрать от другой базы.
2. **Журнал против чтения тел.** Журнал предлагает компоненты по именам (42 строки `NEEDS_MAP`). Здесь назначение проверено по заголовку и телу. Спорные назначения: `l2_driver` (инструмент сборки или переводчик), `l2_graph_tool` (инструмент сборки), `convert` и `primitive` (`types` или `expression`), `l2_frontend_useplan` (`expression` или `binding`), `lmx_implements` (допуск `binding` и записи `cdoor`), `l2_consumer_uses` (инвентарь или ничего).
3. **Кандидаты M11 (не проверены чтением).** Постоянные каталоги допуска и разрешения: `l2_frontend_useplan` («finite catalogs»), `l2_frontend_resolve`. Расширение приёмников DATA в поля: `l2_receiving_source`. Генерированные селекторы операций: вероятно в `l2_frontend_emit`. Перед переносом каждый надо прочитать и решить.
4. **Знак `%`.** Журнал от 8 декабря (`2026-12-08-percent-disables-structure.md`) описывает `%`, приклеенный к структуре, как знак отключения. В тот же день автор заменил знак на `#` (коммит `2c3a040b9`: «давай заменим на "#"»). В текущей грамматике знака `%` нет. В прежнем P0 остался след: `text[0] = '%'` в `lm_p0_parse_stream_step` (`selfbuild/src/l2src/p0_parser.lm2`, строка 6740). Он относится к этапу 2, не к этапу 3.
5. **Учёт переноса стадии 3 ещё не начат.** `PORTING-RECONCILIATION.md` не содержит строк для модулей этапа 3. Перенос по фазам из раздела 4 должен завести эти строки; иначе требование «ничего не переносить дважды» не проверяется.
6. **Каталог устарел.** `lmx-dev` помечает черновик устаревшим (71 путь). Опись на каталог не опирается; при переносе стоит пересобрать каталог (`catalogue_build`) — это действие сервиса, не этой описи.
7. **Окно компилятора закрыто** (`service_status`, `compilerWindow: closed`). Опись кода не требует компилятора; проверки переноса понадобятся, когда лид откроет окно.

## 6. Проверки

- Числа в таблицах получены скриптом по файлам: строк описи — 35 (из них 5 — инструмент сборки вне `src/l2src`); байт в описанных файлах базы — 5663463 из 8742499 (вся база `selfbuild/src/l2src`); определений `fn:` в описанных базовых файлах — 3291; обращений `c.` — 51249.
- Прочитано чтением: заголовки всех описанных файлов (раздел 1); механизмы M1–M10 — по строкам раздела 2; правила — `docs/spec/CORE.md` §0.1, §0.2, §0.4, §0.5, §0.7; `docs/spec/L2_L3_CODING_INSTRUCTION.md` §0.7, §0.8; `docs/spec/kernel-implementation.en.md` §1, §1a, §3.4, §6.6, §9; `html/LMX_grammar.en.md` §2.7, §5.1, §5.7; журналы 6–8 декабря из раздела 2.
- Черновик проверен поиском по `kernel/*.lm2` и чтением `README.md`, `HANDOFF.md`, `PORTING.md`, `PORTING-RECONCILIATION.md`.
- Изменения в репозитории: только этот файл. Ни одного исходника не изменено, перенос не начат.

