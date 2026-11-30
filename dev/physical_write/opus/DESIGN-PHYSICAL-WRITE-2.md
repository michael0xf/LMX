# §21.18, второй дизайн: запись по пути и индексу без проверки модификаторов

Opus, 30 ноября 2026, черновик 3, на проверку Fable, затем Codex и Astra. Правило — письмо Fable
`FABLE-OPUS-PW-CORRECTED-RULE-20261130-01` и его ревью 9.14 (`3cb15af20`); черновик 1 (`1d9b00e29`) Fable прочёл в
9.15 (`66ec9b56f`), черновик 2 вносит его условия; черновик 2 Fable принял для счётчика в 9.16 (`577679644`),
черновик 3 вносит его замечания и поправку Sonnet. Документы — `569608abd`, `0e98f7db0`, `6cdf3706f`. Первый дизайн
`DESIGN-PHYSICAL-WRITE.md` отозван (`FABLE-OPUS-PW-STOP-20261130-01`): его таблица 3.1 давала элементу тип значения.
Строки кода — по опубликованной базе `selfbuild/src/l2src` (`17ef30dab`): `lmx_graph_run.lm2` `ea55840d`,
`lmx_graph.lm2` `54ffb461`, `l2_graph_tool.lm2` `242bc66d`, `lmx_walk_values.lm2` `da21b813`. Тяжёлых запусков до
решения Fable нет.

**Чего срез не достигает.** Из исходного текста запись по пути под записью `const:` или `immutable:` отвергается с 4
раньше, при чтении вида места (раздел 5, шаг пути): норма `#receiver-replacement` (`D\const\value := 8` записывает 8)
этим срезом из исходного текста не достигается. Её даёт шаг пути по слову головы записи модификатора — следующий дизайн
после этого среза. Контроли Sonnet с такими записями несут ожидание по норме; до среза шага пути каждый записывается
тремя строками: правило, ожидаемый исход, наблюдаемый исход. Ожидание к ядру не подгоняется.

## 1. Правило

Книга, `docs/spec/LMX_semantics.ru.md#receiver-replacement`, `#assign-known`, `#structure-index`:
- присваивание записывает значение в выбранное место и не меняет его тип; тип меняет только повторное объявление;
- присваивание отслеживают по `satisfies` транслятор, интерпретатор и нативный L3; нативный L2 этого автоматически не
  делает, как и проверку границ массивов, но присваивает только значения;
- запись по пути или индексу модификаторы прежнего объявления, `const` и `immutable` в том числе, не проверяет;
  проверки адреса — проверки обычной записи в массив на данном уровне;
- правая часть `:=` в роли CODE — Expression: группа из одного выражения даёт его значение, `S\x := (k)` пишет значение
  `k`; запись по индексу — запись в ячейку массива, значение присваивается как есть, и правая часть `S[i] := …` своим
  чтением не меняется (слова автора 30 ноября в `#structure-index`); `(a b c) := (c d a)` — групповое присваивание.

## 2. Что меняется

### 2.1. Барьер неизменяемости на записи элемента

`lmx_graph_write_slot` (`lmx_graph.lm2:2473-2485`) проверяет адрес: узел (`lmx_graph_node_in`), ячейку слота
(`lmx_graph_cell_in`), доступ по типу массива (`lmx_value_cell_access`, R34–R38) — и затем барьер
`lmx_range_write_exact_blocked` (`:2484`): тип ячейки `immutable` (R32, `lmx_range.lm2:116`) и запечатанный профиль
(R33, `:118`). Барьер — проверка модификатора, по правилу 1 записи по пути и индексу его не проходят.

Вызывающие `lmx_graph_write_slot`:
- запись по пути проверяемого маршрута: `lmx_graph_replace_leaf` (`lmx_graph_run.lm2:2033-2039`), её зовут
  `lmx_graph_store_path_int` (`:2068`), `lmx_graph_store_path_reference` (`:2088`), `lmx_graph_store_path_scalar`
  (`:2119`);
- индексная запись: `lmx_graph_index_write_parts` (`lmx_graph.lm2:3834`);
- публикация `lmx_graph_publish` (`lmx_graph.lm2:2606`) из `lmx_graph_construct_field` (`lmx_graph_run.lm2:4409`):
  построение ссылочного поля, не присваивание.

Изменение — одно тело: внутренняя функция `lmx_graph_write_element` в `lmx_graph.lm2` — проверки адреса и запись
`lmx_graph_slot_store`; `lmx_graph_write_slot` становится "барьер, затем `lmx_graph_write_element`" (форма 2.2).
`lmx_graph_replace_leaf` и `lmx_graph_index_write_parts` зовут `lmx_graph_write_element`; публикация зовёт
`lmx_graph_write_slot` и барьер сохраняет. Нативный L2 барьера уже не имеет: `lmx_graph_leaf_store` пишет
`lmx_graph_slot_store` (`lmx_graph_run.lm2:2056-2062`), `lmx_graph_reference_index_store` — `lmx_graph_element_store`
(`lmx_graph.lm2:3817-3819`).

### 2.2. Барьер на скалярной записи по пути

`lmx_graph_store_path_scalar` (`lmx_graph_run.lm2:2119-2135`) делает свежую ячейку пула прежней ячейки — её тип,
профиль и ABI, контекст прежней ячейки — и пишет в неё значение обычной скалярной записью `lmx_graph_scalar_store_cell`
(`:1938-1951`, над `lmx_walk_value_prepare_scalar_store` и `lmx_walk_value_store`). Обе функции обхода проверяют тот же
барьер: `lmx_walk_values.lm2:3275` и `:3298`. Для ячейки `immutable` свежая ячейка того же типа, и запись в неё
отвергается с ответом 4.

Изменение сохраняет объявленный тип (свежая ячейка остаётся типа прежней, отметка `immutable` при ней) и снимает только
барьер:
- в `lmx_walk_values.lm2` тело `lmx_walk_value_prepare_scalar_store` без барьера становится
  `lmx_walk_value_prepare_scalar_place`, а тело `lmx_walk_value_store_with_writer` без барьера —
  `lmx_walk_value_store_place`; прежние функции — барьер и вызов новой, их поведение и вызовы в выпущенном коде не
  меняются;
- `lmx_graph_store_path_scalar` пишет в свежую ячейку через новые функции (внутренняя `lmx_graph_scalar_store_fresh`);
  сверка типа значения с типом места (`lmx_walk_value_receive_scalar`, `lmx_walk_value_scalar_storage`) остаётся: это
  сверка проверяемого уровня. Прежняя ячейка и её байты не меняются.

Голая запись в место кадра (`lmx_graph_place_store_scalar`, `:1975`) и `lmx_graph_known_place` (`:2011`) барьер
сохраняют: голое имя обращается к привязке кадра, и модификатор на ней действует (`#receiver-replacement`, второй
абзац).

### 2.3. Правая часть `:=` по контракту 0

Сегодня место вида 6 читает правую часть по контракту 2, и написанная группа остаётся группой. Ветвь общая для голого
имени и пути в обоих исполнителях:
- interp: `lmx_graph_eval_assignment`, `lmx_graph_run.lm2:2276-2278`;
- эмиттер: `lm_graph_emit_assignment_value`, `l2_graph_tool.lm2:1743-1744`.

Изменение снимает выбор контракта 2 в этих двух местах: правая часть читается контрактом 0 (`lmx_graph_eval_value`,
его классификация групп — `lmx_graph_group_expression`), по `#assign-known` для любого `:=` в CODE.

Индексная форма остаётся как на базе (Fable 9.15, пункт 4): `lmx_graph_eval_index_write` (`lmx_graph_run.lm2:2204`) и
`lm_graph_emit_assignment` (`l2_graph_tool.lm2:1817`) читают по контракту 2, нативный индекс L2 — без контракта
(`:1792`, `:1802`). `@:`-объявление в CODE (`lm_graph_emit_block`, `l2_graph_tool.lm2:2247-2248`) — объявление, не `:=`.

### 2.4. Тип записи, которую запись по пути оставляет в элементе

Правило: запись, которую запись по пути кладёт в элемент, имеет объявленный тип места — полный тип заменяемой записи,
отметка `immutable` в том числе. Для скаляра это уже так (2.2). Для int и ссылок — сегодня:
- Выбор ветви — по виду места `lmx_graph_kind` (`lmx_graph.lm2:600`) = `lmx_l3_type` (`lmx_checks.lm2:21`), который
  знает только положительные коды: int — 1, указатель на int — 5, на Lmx — 6, их места без значения — 3, 8, 9.
  `immutable`-варианты (`-INT`, `-GRAPH_INT_REF`, `-GRAPH_LMX_REF`, `-UNINIT_*`) дают 0, и
  `lmx_graph_eval_assignment` отвечает 4 (`lmx_graph_run.lm2:2259-2260`): это отказ по модификатору. Такие места
  появляются при построении копии в неизменяемое семейство: `lmx_copy_target_type`
  (`lmx_graph_copy_owned.lm2:1640-1643`) через `lmx_type_storage_like` (`lmx_range.lm2:76-81`) даёт элементам тип
  `immutable(base)`; из исходного текста Sonnet такого места не получил (`dev/physical_write/sonnet/controls2`,
  `77c09aab8`): записи по пути под `immutable:` и `const:` отвечают 4 `PW-KIND` раньше, при чтении вида места
  (раздел 5, шаг пути).
- Новая запись — без типа места: int — `lmx_graph_int` (`lmx_graph.lm2:399`, `LMX_TYPE_INT`); ссылка —
  `lmx_graph_reference_holding` (`lmx_graph.lm2:2352-2363`, `GRAPH_INT_REF` или `GRAPH_LMX_REF` по виду). Нативный L2 —
  те же функции (`lmx_graph_path_int_store`, `lmx_graph_path_reference_store`, `lmx_graph_run.lm2:2078-2117`).
  Сегодня это совпадает с объявленным типом только потому, что `immutable`-места до них не доходят.

Изменение:
- внутренняя `lmx_graph_place_type(g, owner, slot, @ kind)` в `lmx_graph_run.lm2`: лист места под записями модификаторов
  (`lmx_graph_receiving_place`), его полный тип (`lmx_range_type_of`); место без значения (база `UNINIT_INT`,
  `UNINIT_GRAPH_INT_REF`, `UNINIT_GRAPH_LMX_REF`) — тип записанного значения той же отметки (`INT`, `GRAPH_INT_REF`,
  `GRAPH_LMX_REF`); вид — по базе типа (1, 5, 6); запись объявления без значения — по `lmx_graph_own_kind`, тип
  положительный;
- `lmx_graph_eval_assignment` выбирает ветвь пути по этому виду (ветви int, ссылки, скаляра прежние);
- int: новая ячейка `lmx_scalar_new_physical_profiled(arena, type, 0)` (`lmx_value_owned.lm2:158`, путь заполнения и для
  `immutable`) и `lmx_int_store_known`; ссылка: держатель того же вида с типом места (параметр типа у создающей
  функции, `lmx_arena_pointer_cells_profiled` уже его принимает); сверка ссылки `lmx_check_reference` — по виду, как
  сегодня;
- нативный L2 (`lmx_graph_path_int_store`, `lmx_graph_path_reference_store`) создаёт запись тем же способом: тип он
  читает, не сверяет. Цена — поиск пула на запись (`lmx_range_cell_pool`).

Остальное прежнее: int — новая ячейка заменяет фрагмент (`#frame-and-graph-assignment`: `S\novalue := 5` даёт
`{int 5}`); ссылка — по полезной нагрузке `lmx_graph_reference_payload` (`lmx_graph.lm2:2366`), 0 — нулевой адрес
(`lmx_check_nulled`), иное — `lmx_check_reference` (`lmx_checks.lm2:71`), ответ 4 — сверка `satisfies` проверяемого
уровня.

Списки экспорта не меняются: новые функции внутренние, сигнатуры выпускаемых входов прежние. build-self не нужен.

## 3. Строки

По спискам счётчика pwn01 (`counter/lists/OUTCOMES-pwn01.md`, `310778a9a`) и pwn02 (`counter2/lists/OUTCOMES-pwn02.md`,
`ca64ed99c`):
- **Барьер 2.1.** Строка `PW-SLOT barrier` печаталась только в самопроверке `graph_fn_data_typed` (forced и native), ни
  в одной строке набора. Меняется `graph_fn_data_typed.lm2:368`: `lmx_graph_index_write` в неизменяемый узел
  `protected_node` отвечает 0, слот 0 держит `target`, нативный вход узла прежний (`fd_callback`). Возврат 166
  по-прежнему ловит расхождение.
- **Барьер 2.2.** Только самопроверка `graph_scalar_working.lm2:437` (`Protected`: `data\x := data\y` над
  `immutable_data`). Вход отвечает 0; слот 0 — свежая ячейка типа `immutable_x` (`-FOREIGN`, ABI x) со значением y;
  `immutable_x`, его байты и контекст `before` прежние; y и `saved` прежние. Возврат 132 ловит расхождение.
- **Тип 2.4.** Отказ 4 по виду места печатал `PW-KIND` pwn01 — одна строка, `path_write_double_field`: её место —
  не int и не ссылка, выбор по базе типа её не меняет. Строк набора с `immutable`-местом int или ссылки нет.
- **Контракт 0.** `PW-CONTRACT2` — две строки пути, обе FAIL сегодня:
  - `received_assignment_snapshots`: `node\held := (k)`, `held` — `@: held ()`, вид 6, k = 8. Значение k — int 8;
    `lmx_graph_reference_payload` вида 6 берёт число как адрес 8 (`lmx_graph_reference_target`), `lmx_check_reference`
    отвечает 4: сверка `satisfies` проверяемого уровня. interp и forced: `Literal()` отвечает 4 на записи (чтение).
    Нативный L2 типы не сверяет: `lmx_graph_path_reference_store` кладёт адрес 8, `length(State\data\held)` читает через
    него — исход native не вычисляю (долг 5, транслятор).
  - `received_structure_values`: `data\held := (missing_path)` в `Own()` — имя читается и отвечает 3
    (`lmx_graph_operand_read`), `Own()` отвечает 3. Раньше в той же `Own()` — голое `held := (int: q touch())`, место
    вида 6; его чтение меняется по 2.3, исход — по счётчику.
  Обе строки остаются FAIL; их ожидания закрепляют выбор по принимающему месту и уходят в перевод тестов.
- **Контракт 0, голое имя.** Строк не знаю: счётчики голые имена не перечисляли.
- **Индекс** не меняется.
- Строки a, b, c прежнего списка не меняются: a и b — отказ 4 сверки ссылки, c — `D\p := 0` обнуляет указатель,
  `after_null` 1001025.

## 4. Счётчик pwn03 до кандидата

Над базой, без изменения поведения, строки на stderr:
- `PW3-CONTRACT name|path k` — правая часть `:=` — написанная группа (`lmx_graph_written_group`) и читается
  контрактом 2; k — вид места; в interp (`:2276`) и в выпущенном коде (`l2_graph_tool.lm2:1744`);
- `PW3-CONTRACT index` — то же у индексной формы (`:2204`, `:1817`), для сведения: эти строки не меняются;
- `PW3-BARRIER slot path|index` — `lmx_graph_write_slot` отвергает барьером на записи по пути или индексу;
- `PW3-BARRIER scalar` — запись в свежую ячейку `lmx_graph_store_path_scalar` отвергается барьером;
- `PW3-IMMUTABLE t` — запись по пути встречает место, полный тип которого `immutable` (t — тип).

Прогон — четыре части набора и самопроверки ядра, как pwn01. По спискам я вычисляю исход каждой строки по правилу и
отправляю Fable до кандидата. Окно — у Codex.

Условие кандидата (Fable 9.16, пункт 3): для мест без отметки `immutable` новая запись равна сегодняшней;
доказательство — побайтное равенство вердиктов набора с базой во всех строках, кроме вычисленных заранее.

Контроль кандидата сверх набора (Fable, `FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01`): программа D с `first` и `second`,
`int: a D\first()`, ожидается 7.

## 5. Долги вне среза

- **Транслятор.** Присваивание отслеживается по `satisfies`, а Graph tool не сверяет тип правой части с объявленным
  типом места. Пока это так, нативный L2 исполняет программу, которую транслятор должен отвергнуть (строка
  `received_assignment_snapshots`).
- **Шаг пути по норме — следующий дизайн:** через запись модификатора по слову её головы (`D\const\value`,
  `#receiver-replacement`). Сегодня (чтение Sonnet, проверено): шаг по имени выбирает поле D, держащее запись
  модификатора (`lmx_graph_step_index` → `lmx_graph_data_find_scope`, `lmx_graph_run.lm2:2520`, `:2394`), и
  `lmx_graph_step_place` (`:2703-2728`) под запись не спускается; `lmx_graph_binding_leaf` (`lmx_graph.lm2:1967-1983`)
  проходит внутрь только записей `private`, для `const` и `immutable` даёт саму запись — место не int и не ссылка,
  запись отвечает 4 (`lmx_graph_run.lm2:2259-2260`). Сама запись элемента (`lmx_graph_receiving_place`) проходит все
  четыре модификатора.
- **Имена при исполнении** (`#names-not-at-execution`): шаг пути интерпретатора ищет поле по имени, выпущенный код —
  тоже.
- **Служебные записи в графе** (`#no-service-structures`): служебный указатель места int без значения, обёртки ссылок
  без значения, `$type`, `$array-type`, `$array-place`, группа вокруг литерала не int.
- **Читатель группы:** группа из одного поля-числа остаётся группой (`lmx_graph_group_expression`, ветвь count 1):
  `(5)` и `(2.5)`; строки `path_write_double_field`, `frame_place_double`. Служит и фактическим вызовов — свой список.
- **Видимость при вызове** (Fable, `FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01`): граница поиска короткого имени из
  исполняемого CODE — пройденная обходчиком DATA, а не позиция метода (`lmx_graph_data_visible`,
  `lmx_graph_run.lm2:2453`, по чтению Fable); контроль — в разделе 4.
- **Запись по пути в иные примитивы** — одно общее решение: одна запись по объявленному типу места для любого
  примитива (тип даёт `lmx_graph_place_type` 2.4), не ветвь на каждый вид. Сегодня поле `long` отвечает 4 `PW-KIND` и
  без модификатора (Sonnet, `controls2`): ветви пути есть только у int, ссылок и profile-scalar ячеек.
- **Ресиверы `sys\changeParent` и `sys\moveStruct`** (`#system-change-parent`, M13 пункт 5, OPEN) — план, не срез.
