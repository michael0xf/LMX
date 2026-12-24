# Места для срез «буквы» в native (по main dc445d6ea)

Запрос fifth. Только чтение; рабочая копия `lmx-dev/kernel-3/kernel/`, совпадает с main dc445d6ea. Строки даны по файлам; вывод — одной фразой.

## 1. walk.lm2 — `post:`, `ask:`, `answer:` и путь цели; список `reached`

| файл:строка | группа\метод | что делает |
| --- | --- | --- |
| walk.lm2:6187–6188 | `statement_once` | `post` с телом → `state_slot_indent_text_to_int_post\posted` |
| walk.lm2:16272–16291 | `state_slot_indent_text_to_int_post\posted` | читает части `post:` (`arena_holder_parts_wanted_to_int\read`, 16280), отказ «post: asks nothing» (16291) |
| walk.lm2:16249, 16251 | `arena_holder_parts_wanted_to_int\read` | разбирает `ask`/`answer` в частях `post:` |
| walk.lm2:16470–16482 | `state_slot_serial_answer_indent_text_to_int\row` | путь `ask:` — `\`-путь до метода; отказ «ask: names a method and does not call it» (16481) |
| walk.lm2:16495–16510 | там же | путь `answer:` — шаги от корня (`Walk\arena_named_to_ref_ref\found`, 16500), отказы 16504, 16508 |
| walk.lm2:16556–16562 | там же | отказы `post:` (адрес потока, тип операции по платформе) |
| walk.lm2:203–215 | `state_to_int\reached` | метод ставится в список работы unit, один раз: проверка `state\flat` и `state\callee` (209), таблица по адресу метода (213–215) |
| walk.lm2:13299, 13870 | `state_slot_text_to_int\…` | вызовы `reached` при записи вызова метода |
| unit.lm2:481–486 | `state_root…\reach` | достижимость от старта: методы из `LMX_FLAT_START` и вызываемые (см. ранее) |

## 2. graph_transfer.lm2 — копия тела метода и `Tables\arena_key\native`

| файл:строка | группа\метод | что делает |
| --- | --- | --- |
| graph_transfer.lm2:244–262 | `context_copied_body\carry` | несёт вход тела скопированного метода: создаёт запись `native` (`RuntimeRecords\arena_parent_count\create_shape`, 252), пишет `Tables\arena_key_value\native(arena copied native)` (260) |
| graph_transfer.lm2:497 | `context_value\copy` (вызывает `context_copied_body\carry` для тела сессии) | ветка копирования тела |
| graph_transfer.lm2:541 | `context_structure\filled` | ветка копирования структуры |
| graph_transfer.lm2:494 | `context_value\copy` | читает `Tables\arena_key_body\read(owner old @body)` — тело источника |
| graph_transfer.lm2:537 | `context_structure\filled` | то же для структуры |
| `Tables\arena_key\native` (источник) | чтение строки источника: в graph_transfer.lm2 такого прямого чтения не найдено (`Tables\arena_key_body\read` — тело); чтение `arena_key\native` — в interpreter.lm2:3226–3229 (`by_row`) и native_rows.lm2 |

## 3. native_rows.lm2 — установка строки `{row N}`

| файл:строка | группа\метод | что делает |
| --- | --- | --- |
| native_rows.lm2:166–180 | `arena_method_number\kept` (`kept`, 169–180) | создаёт `{row :size_t N}`: `Graph\arena_parent_count\create(arena 0 1U)` (170), имя `row` (`Names\arena_bytes_count\intern`, 172), число (`Records\arena_description_source\write`, 173–174) |
| native_rows.lm2:159 | `arena_root_from_to_to_int\bound` (через `arena_method_number\kept(arena method at)`) | вызов установки строки при связывании по пути |
| native_rows.lm2:216 | `arena_root_bytes_count_number\installed` | установка по пути корня: `NativeRows\arena_method_number\kept(arena method number)` (216), путь совпал через `arena_base_bytes_count_from_to_found_met` (`reached`, 211–215) |

## 4. interpreter.lm2 — `by_row` и приём `sys.endturn`

| файл:строка | группа\метод | что делает |
| --- | --- | --- |
| interpreter.lm2:3226–3236 | `state_group_method_from_count_to_int\by_row` | читает `Tables\arena_key\native(arena method)` (3230), проверяет структуру длины 1 и имя `row` (3232–3234), берёт число N (3236) |
| interpreter.lm2:3319 | `state_group_method_from_count_to_int\entered` (вызывает `by_row`) | если `described` и `same` не дали результата, спрашивает `by_row` |
| interpreter.lm2:1666–1668 | `statement_word` (слово `sys.endturn` без операндов) | возвращает `Interpreter\flows\ended` |
| interpreter.lm2:26 | комментарий | «the turn ends: `sys.endturn()` … no `catch` meets it» |
| thread.lm2:496 | `turn_to_int\end` (`item_to_ref_ThreadFields\fields(current)`, 490–496) | `c.longjmp(point@, 1)` — прыжок на точку приёма |
| thread.lm2:914 | `item_entry\landed` (`c.setjmp((cast: (@) @point))`, 914) | приёмник: `setjmp` в точке, ответ `dispatch` (915–920) |
| unit.lm2:395–405 | писатель `main` (`state\callee := landing`, `begin`) | пишет `setjmp` в теле `main`: «the turn of R0 has its landing point … sys.endturn in it comes back to the if» |

## Не проверено

- Полный разбор `graph_transfer.lm2:497` и `541` (тело ветки копирования) — только вызовы.
- Точное место записи `{row N}` в «таблицу native» для каждого метода — только `arena_method_number\kept` и вызовы.
- `Tables\arena_key\native` как источник в graph_transfer — прямого чтения не найдено.
