# Каталог записей в граф в рантайме (OPUS-HAIKU-GRAPH-WRITES-20261129-01)

Только чтение. Сборок, прогонов, правок исходников не было.

## Область поиска

- Каталог: `selfbuild/src/l2src/` (не `build/`, не `build2/`, не корень репозитория).
- Расширение: `.lm2`.
- Файлы (5): `lmx_gc.lm2`, `lmx_gc_graph.lm2`, `lmx_graph.lm2`, `lmx_graph_copy_owned.lm2`, `lmx_graph_run.lm2`.
- Просмотр: все строки с именами `lmx_graph_put_in|set_in|replace_in|space_declarations(_part)|fn_apply|(work_)?data_find_scope`,
  все строки вида `база\поле :=`, строки с `\[`, объявления типа `c.Lmx` в тех же функциях.
- Ограничение: типы баз путевых записей определены только для переменных, объявленных как `c.Lmx@` в той же функции
  (см. раздел 3). Остальные базы — рабочие структуры обходчика или таблицы (раздел 4); их полный поштучный список
  здесь не приводится.

## Классы

- (a) явное путевое присваивание `база\поле := …` в узел;
- (b) узел создаётся в этом проходе (копия, слияние, `make`, новая запись);
- (c) запись в уже записанный узел не путём (например, приём аргументов, подготовка данных, связывание приёмника).

## 1. Вызовы `lmx_graph_put_in` (18 вызовов)

`lmx_graph_set_in` и `lmx_graph_replace_in` в этой области не встречаются (0 строк).

| файл:строка | функция | записываемый узел | класс | основание |
| --- | --- | --- | --- | --- |
| lmx_graph.lm2:526 | lmx_graph_native_field | `variant` (параметр) | (c) | узел создан вызывающим `lmx_graph_native_descriptor` (552); здесь пишется текстовая метка |
| lmx_graph.lm2:561 | lmx_graph_native_descriptor | `variant` | (b) | `variant := lmx_graph_lmx(g, variants, 6U)` в строке 552 |
| lmx_graph.lm2:563 | lmx_graph_native_descriptor | `variant` | (b) | то же |
| lmx_graph.lm2:567 | lmx_graph_native_descriptor | `variants` | (b) | `variants := lmx_graph_lmx(g, descriptor, 1U)` в строке 549 |
| lmx_graph.lm2:567 | lmx_graph_native_descriptor | `descriptor` (параметр) | (c) | второй вызов в той же строке |
| lmx_graph_run.lm2:5024 | lmx_graph_return_tail | `made` | (b) | `made := c.lmx_graph_lmx(g, 0, n)` в строке 5012 |
| lmx_graph_run.lm2:8684 | lmx_graph_merge_literal_put | `made` (параметр) | (b) | узел слияния, создан в `lmx_graph_merge_literal_open` через `@ made` |
| lmx_graph_run.lm2:8707 | lmx_graph_merge_literal_put | `made` (параметр) | (b) | то же |
| lmx_graph_run.lm2:9226 | lmx_graph_merge_seed_group | `result` (параметр) | (b) | `result := c.lmx_graph_lmx(g, 0, plan\width)` в `lmx_graph_merge_seed` (9293) |
| lmx_graph_run.lm2:9335 | lmx_graph_merge_fill | `result` = `plan\target` | (b) | узел слияния, созданный в `lmx_graph_merge_seed` (9293, 9294) |
| lmx_graph_run.lm2:9472 | lmx_graph_merge_replay | `result` (параметр) | (b) | узел слияния (тот же) |
| lmx_graph_run.lm2:9978 | lmx_graph_fn_data | `vars` | (b) | `vars := c.lmx_graph_lmx(g, owner, total)` в строке 9904 |
| lmx_graph_run.lm2:10050 | lmx_graph_fn_make | `made` | (b) | `made := …lmx_struct_new_role_profiled(…, LMX_POOL_ROLE_FN)` в строке 10044 |
| lmx_graph_run.lm2:10059 | lmx_graph_fn_make | `made` | (b) | то же |
| lmx_graph_run.lm2:10065 | lmx_graph_fn_make | `made` | (b) | то же |
| lmx_graph_run.lm2:10102 | lmx_graph_receiver_form | `form` | (b) | `form := c.lmx_graph_lmx(g, list, n)` в сигнатуре/строке 10080 |
| lmx_graph_run.lm2:10107 | lmx_graph_receiver_form | `list` (параметр) | (c) | список приёмников, созданный в `lmx_graph_receivers_open` (10124–10141) |
| lmx_graph_run.lm2:11633 | lmx_graph_form_record | `made` | (b) | `made: c.Lmx@ := c.lmx_graph_lmx(g, 0, 2U)` в строке 11627 |

Итог по `put_in`: 15 из 18 записей пишут в узлы, которые создаются этим же проходом (b); 3 записи —
в узлы, созданные раньше в той же ветке или приходящие параметром (c): 526 (`variant`), 567 (`descriptor`),
10107 (`list`). Все 18 вызовов — внутри функций, которые исполняются при обходе; ни одного вызова в фазе построения
чистого графа здесь нет.

## 2. Моменты вызова подготовки: `space_declarations`, `space_declarations_part`, `fn_apply`

Вызовы `lmx_graph_space_declarations` (и `_part`):

| файл:строка | вызывающая функция | момент |
| --- | --- | --- |
| lmx_graph_run.lm2:725 | lmx_graph_work_scope | вход в область (блок), подготовка объявлений раньше достигнутого кода |
| lmx_graph_run.lm2:1491 | lmx_graph_work_open_parts | открытие кадра вызова (вход во фрейм) |
| lmx_graph_run.lm2:1493 | lmx_graph_work_open_parts | то же |
| lmx_graph_run.lm2:2435 | lmx_graph_binding_source_read | при чтении источника привязки (достигнутое чтение) |
| lmx_graph_run.lm2:3632 | lmx_graph_preflight_body | предпроверка тела до запуска (вход в блок) |
| lmx_graph_run.lm2:4320 | lmx_graph_construct | построение чистого графа (фаза построения) |
| lmx_graph_run.lm2:4323, 4325 | lmx_graph_construct | `_part` для аргументов условия (фаза построения) |
| lmx_graph_run.lm2:4328 | lmx_graph_construct | фаза построения |
| lmx_graph_run.lm2:10870 | lmx_graph_space_callable | создание callable при входе в блок |
| lmx_graph_run.lm2:10873 | lmx_graph_space_callable | то же |
| lmx_graph_run.lm2:10901 | lmx_graph_space_declarations | определение: делегирует `_part` (0 .. count) |
| lmx_graph_run.lm2:11045 | lmx_graph_space_open | открытие корня (вход в программу) |

Итог: вызовы на входе в блок, фрейм или корень (725, 1491, 1493, 3632, 10870, 10873, 11045) — это подготовка объявлений
раньше достигнутого кода; вызовы в `lmx_graph_construct` (4320–4328) — фаза построения чистого графа; вызов 2435 — при
достигнутом чтении.

Вызовы `lmx_graph_fn_apply` (определение 10927):

| файл:строка | вызывающая функция | момент |
| --- | --- | --- |
| lmx_graph_run.lm2:2793 | lmx_graph_select_binding | при выборе привязки в чтении (достигнутое чтение) |
| lmx_graph_run.lm2:5261 | lmx_graph_block_body | «там, где корень его достигает» (достигнутый оператор), по комментарию 5256–5257 |
| lmx_graph_run.lm2:11011 | lmx_graph_data_reach_next | при достижении данных обходом (достигнутый шаг) |

Итог: `fn_apply` вызывается только на достигнутом операторе или шаге; в комментариях 10821 и 10888 это сказано явно.
Внутри `fn_apply` путевые записи пишут в рабочую строку `row` (10983–10984), не в узел.

## 3. Путевые записи в переменные типа узла (`c.Lmx`)

Найдены по объявлению базы как `c.Lmx@` в той же функции. Из 285 путевых записей (94 в lmx_graph.lm2, 191 в
lmx_graph_run.lm2) только одна имеет базу, объявленную как узел в своей функции.

| файл:строка | функция | запись | класс | основание |
| --- | --- | --- | --- | --- |
| lmx_graph_run.lm2:9792 | lmx_graph_copy_metadata | `target_node\parent := …` | (b) | `target_node` — узел копии (объявлен c.Lmx@ в строке 9765), создаётся в этом проходе |

Путевые записи в других функциях с базами `leaf` (lmx_graph.lm2:558–560, `leaf\fn`, `leaf\signature`, `leaf\owner`),
`plan\target\parent` (lmx_graph_run.lm2:9638) и `target\names` (lmx_graph.lm2:764–805, таблица имён `target
ames`, `donor
ames`) не отнесены к классу узла:
тип базы в этих функциях не объявлен как `c.Lmx` (рабочая структура слияния, таблица имён или лист описания). Для `leaf` и
`plan\target` проверить тип базы отдельно.

Явных записей в узел через `lmx_graph_set_in`/`lmx_graph_replace_in` нет.

Остальные 285 − 1 = 284 путевые записи не классифицированы поштучно; здесь описан только класс их баз.

## 4. Прочие путевые записи (не в узлы графа)

Базы: таблица интернирования `state\…` (lmx_graph.lm2:81–292, инициализация имён), таблица имён `g\names…`
(678–839), записи в рабочие строки и кадры обходчика `row\…`, `frame\…`, `cursor\…`, `input\…`, `activation\…`
(lmx_graph_run.lm2:296–1509, 1767–2064), записи в копии слияния `plan\…`, `job\…`, `letter\…`. Это не записи в узлы
графа (класс не относится). Полный поштучный список не выписан.

## 5. Поиск полей: порядок полей или позиция читателя

- `lmx_graph_data_find_scope` (lmx_graph_run.lm2:2327–2379): **порядок полей учитывается, позиция читателя — нет**.
  Цикл `i` от 0 до `count` (2342–2345 и далее); выбор по индексу: `places = n` даёт `place_at := i` (2352–2353),
  `found = n` даёт `at_out[0] := i` (2357–2358): то есть n-е вхождение по порядку полей. `dynamic` пропускает приватные
  поля (2345). Параметров позиции читателя нет (`g, data, name, mode, n, at_out, dynamic, fold`).
- `lmx_graph_data_find` (2375–2376): вызывает `data_find_scope` с `fold = 1`; тот же порядок полей, позиция читателя не
  учитывается.
- `lmx_graph_work_data_find_scope` (lmx_graph_run.lm2:732–765): **позиция читателя в DATA не учитывается**. Функция
  спрашивает, является ли владелец выполняемым телом: `code_role` равен `lmx_graph_code_within(g, body, owner)` для
  кадра вызова (741) и для активных кадров цепочки `g\arena\activation` (742–747). Если да — поиск по полям владельца
  в порядке полей, первая подходящая запись (751–760). Если нет — возврат `lmx_graph_data_find_scope` (749–750).
  Комментарий у строки 730–731: «Ordinary DATA and bidirectional named Structures keep the existing lookup»; CODE-места
  отвечают только через достигнутые строки.
- `lmx_graph_work_data_find` (766–767) вызывает `work_data_find_scope` с `dynamic = 0`.

## Замечание к фазе (для решения автора)

Вызовы подготовки на входе в блок (раздел 2, строки 725, 1491, 1493, 3632, 10870, 10873, 11045) исполняются до
достижения кода блока. Вызовы из `lmx_graph_construct` (4320–4328) относятся к построению чистого графа. По уточнению
автора 2026-11-29 вместе с чистым графом ничего не создаётся: один раз строится только сам граф, вызов заполняет кадр
аргументами. Строки для проверки: 725, 1491, 1493, 3632, 10870, 10873, 11045 (подготовка при входе в блок).

## Проверка фазы (статический граф вызовов)

Добавлено по уточнению автора (чистый граф строится целиком до выполнения; имена дают только объявления; ресиверы лежат
в чистом графе как есть). Граф вызовов по пяти файлам: 675 определений, связи — имена `lmx_*(`, найденные в телах
функций (комментарии исключены).

| создатель узла (раздел 1 и 3) | файл:строка | достижим из `lmx_graph_construct`/`preflight` | достижим из `lmx_graph_run` |
| --- | --- | --- | --- |
| lmx_graph_merge_operand | lmx_graph_run.lm2:9662 | да | да |
| lmx_graph_merge_values | lmx_graph_run.lm2:9552 | да | да |
| lmx_graph_merge_literal_put | lmx_graph_run.lm2:8671 | да | да |
| lmx_graph_fn_make | lmx_graph_run.lm2:10013 | да | да |
| lmx_graph_fn_data | lmx_graph_run.lm2:9848 | да | да |
| lmx_graph_receiver_form | lmx_graph_run.lm2:10079 | да | да |
| lmx_graph_receivers_open | lmx_graph_run.lm2:10124 | да | да |
| lmx_graph_receiver_make | lmx_graph_run.lm2:10703 | да | да |
| lmx_graph_form_record | lmx_graph_run.lm2:11625 | да | да |
| lmx_graph_return_tail | lmx_graph_run.lm2:5000 | да | да |
| lmx_graph_space_declare | lmx_graph_run.lm2:10839 | да | да |
| lmx_graph_copy_metadata | lmx_graph_run.lm2:9759 | да | да |

Достижимость из `construct` и `preflight`: 509 функций; из `run`: 488.

Прямые вызовы из фазы построения: `lmx_graph_receivers_open` (lmx_graph_run.lm2:4281, внутри `lmx_graph_construct`);
`lmx_graph_space_declarations` и `_part` (4320, 4323, 4325, 4328); `lmx_graph_space_declarations` из `lmx_graph_preflight_body`
(3632).

Вывод. Статически фазу не отделить: построение и обход вызывают одни и те же функции вычисления (слияние, `fn_make`,
`receiver_form`, `return_tail`). Поэтому класс (b) в разделах 1 и 3 надо читать как «узел создаётся при вычислении
выражения»; фаза, в которой это происходит (построение чистого графа или обход), не установлена. Решение по фазам —
за автором и Fable; для него нужна динамическая проверка (трасса вызовов на одном прогоне) или чтение предварительной
проверки (`preflight`) отдельно.

Ограничения: статический граф, связи — текстовые; при регулярных выражениях граф избыточен (лишние рёбра через общие
вспомогательные функции), поэтому «достижим» означает «может быть достигнут», не «достигается на каждом прогоне».

SHA-256 этого файла: см. сообщение Opus.
