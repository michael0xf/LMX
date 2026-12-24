# Карта: печать одной C-функции метода, внутренний метод, скрытые места и вызов (для `cycles\iterate`)

Запрос sonnet. Карта в `dev/k3-work/finder/` (каталогизация — здесь; код не меняю). Только чтение. Номера — рабочая копия `lmx-dev/kernel-3/kernel/`, она совпадает с `HEAD` (ff3f90736), `604152062` — в истории. Фразы — по комментариям кода, если не сказано иное.

## (1) Список методов к печати; кто добавляет вызываемые

- Вход: `unit.lm2:309–316` (`arena_state_root_to_out`): метод `main` и вызовы из `external:`; «These methods are reached HERE, before the walk writes the unit, as a call reaches its callee: `Walk\state_slot_text_to_int\named_path` writes the name of the method that `state\callee` holds and puts the method on the work list».
- Список по достижимости: `unit.lm2:481–486` (`arena_…_key_to_int`, «the unit by reach … each method once»): «the methods named by LMX_FLAT_START go on the state, each method that is written puts the callees of its calls on it (Walk reached)».
- Добавление вызываемых: `unit.lm2:526` — `if: Walk\state_to_int\reached(state) != 0` (первое место, где вызов добавляет метод); `unit.lm2:532` — «its text is written first, so that the calls it makes are on the work list»; `unit.lm2:627–628` — цикл `while: done < state\reach_count || entry_at < state\entry_count`: сначала методы списка, затем входы методов, чей адрес взят.
- Добавление из обхода: `walk.lm2` — `state_named_path` (12446), `state\callee := …` (1958 и другие места с `state\callee :=`). Место, где вызов реально ставит метод в список: `Walk\state_to_int\reached(state)` (`walk.lm2`, поиск по имени; `unit.lm2:84`, `702`).

## (2) Печать одной C-функции метода: поля и функции

- Цикл групп и методов: `unit.lm2:700–760`. Перед телом выставляются: `state\method := node` (753), `state\group := group` (754); `state\auto_name`, `state\auto_type` (710, 745–746) для метода с автоматическим TYPE входа; `state\writing := number_now` (~747).
- Заголовок функции: `Unit\state_list_key_to_int\visit(state node made\bytes 0U)` (~747), затем `Unit\state_slot_key_to_int\block(state members + member made\bytes)` (~749).
- Тело: `unit.lm2:1800–1816` (`state_slot_key_to_int\block`): `Walk\state_node_text_to_int\written` (1805) — имя метода; `state\form := 0`, `state\ruled := 0`, `state\top := 0U`; тело пишется первым (`body_text`), «since its calls decide which locals stand at the head of the method»; временные имена: `state\heads_serial := 0U`, `state\array_serial := 0U`.
- Обход тела: `Walk\state_slot_indent_text_to_int\cells(state slot 4U body_text)` — `unit.lm2:1837` (строка 13 относительно 1826). Возврат: `Walk\state_type_indent_text_to_int\returned(state owed 4U body_text)` (1849–1850).
- Для R0: `walk.lm2`-вызов `Walk\state_slot_indent_text_to_int\cells(state held 4U r0body)` — `unit.lm2:564`.

## (3) Скрытые места внутреннего метода: один проход или отдельный; где список

- Где строится список владельцев группы: `walk.lm2:7089–7093` (`THE PLACES OF AN OWNER THAT A GROUP BELOW IT NEEDS … a place of an owner is a hidden formal of a group below it`).
- Где пишутся `lm_name :@TYPE` в заголовке группы: `unit.lm2:1328–1336` (цикл `up := holder\parent` с `while: up != 0 && up\parent != 0 && up != state\code_root`); `Walk\state_holder_up_text_to_int\hidden` — `unit.lm2:1335`, определение `walk.lm2:7825–7834`.
- Номер отказа для группы с `throws:`: `unit.lm2:1343–1345` (`lm_f :@size_t`); формалы группы: `unit.lm2:1347`.
- Вход метода по адресу, который делает скрытые места сам: `walk.lm2:7601–7603`, `state_entry_to_int` (7604).
- **Один проход или отдельный:** отдельного прохода по владельцам нет. Скрытые места ищутся внутри обхода вызова: `state\want_on := 1` / `state\want_at := index` / `state\want_name := 0` (`walk.lm2:12790–12800`) и `Walk\state_container_cell_size_to_int\before(state above 0 @probe)` (≈12780); результат — в списке мест `places_list`: `walk.lm2:2398` (`Walk\state_places_ensure\ensure(state holder)`), восстановление `Walk\state_places_restore\restore` (`walk.lm2:7765`, `4496`).

## (4) Печать вызова внутреннего метода с адресами скрытых мест

- Точка: `walk.lm2:7760–7770` — перед вызовом `state\callee := method`, `state\group := 0`, `state\method := method`, `state\list := method`, `state\want_at := count`; затем `Walk\state_slot_text_to_int\hidden(state 0 call)` (`walk.lm2:7773`).
- Сам писатель скрытых аргументов: `walk.lm2:12767` (`state_slot_text_to_int\hidden`): `caller := state\group`, `above := state\callee\parent\parent`; цикл по владельцам (12772–12800); «a caller that stands outside the module has no active frame of it: the module's places are the callee's own, at their initial state».
- Имя вызванного метода: `walk.lm2:12446` (`state_slot_text_to_int\named_path`), вызов с actuals — `walk.lm2:12336` (`state_slot_text_to_int\called`).

## (5) Statement-фрейм вызова → C-вызов (путь `\`, имя)

- Оператор: `walk.lm2:14815–14845` (`state_root_slot_unsure_indent_text_to_int\statement_calls`): для `field = frame`: имя (`Names\arena_slot\lookup`), ветки `if`/`return`/`:=`; `throws expression` (14839); по умолчанию — `taken_out(state slot slot 0 indent text)` (14843).
- Оператор в теле: `walk.lm2:5749` (`statement_told`), `5876` (`statement_once`): через `state_slot_indent_text_to_int`.
- Выражение с вызовом: `walk.lm2:8582` (`state_slot_out_to_int\call`) — метки `[`, `var[]`, `sizeof`, `parent`, `type`, затем системные `sys_method` и обычные вызовы; дальше `state_slot_text_to_int\called` (12336) → `named_path` (12446) → `hidden` (12767).
- Для `cycles\iterate: item :int numbers\next()` (инструкция sonnet): вызов `cycles\iterate` со стороны печати — это `state_slot_text_to_int\called` (12336); путь `cycles\iterate` печатается `named_path` (12446) через `Walk\state_group_text_to_int\chain` и `Walk\state_node_text_to_int\written` (как в `unit.lm2:757–759`). Объявление `item :int numbers\next()` в аргументах не обрабатывается в этом пути (ветка `Printer\field\declaration` в `statement_calls` даёт `taken_out` на 14826–14828 только при длине ≥3).

## Не прослежено (нужен прогон или отдельный проход)

- Точное место, где актуалы-декларации `item :int numbers\next()` превращаются в вход `iteration` (для `iterate`): по `calls.lm2:24–29` (`body_data`) и `interpreter.lm2:1724–1732` — только по тексту.
- Полный разбор `state_slot_text_to_int\called` (12336–12445) по строкам — не читал весь.
- Вызывающие `state_slot_limit_into_to_int` и `statement_once` — не прослежены.
