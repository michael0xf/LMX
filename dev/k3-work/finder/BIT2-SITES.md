# Бит 2 (`takes`): места в ядре (main, lmx-dev/kernel-3/kernel; запрос fifth)

Только чтение. Строки — по текущему main (`native_thunks.lm2`, `walk.lm2`, `unit.lm2` и т.д.).

## (1) native_thunks.lm2 — запись строки, имени, формы и `takes`; передача графа

| место | что делает |
| --- | --- |
| `native_thunks.lm2:107–108` | `takes :size_t NativeThunks\arena_structure_to_size_t\taken(arena group)` — биты строки считаются по формалам группы |
| `native_thunks.lm2:136–165` (`taken:`) | биты: `lm0_graph` → 1 (стр. 151–153); имя `lm_f`/`lm_f_N` → 4 (стр. 160–161); иное `lm_…` → 2 (стр. 162–163); прочее → 0 |
| `native_thunks.lm2:109–110` | `NativeThunks\text_to_int\shaped(noted declarations_text shapes @number takes)` — форма (`number`) получает биты `takes` |
| `native_thunks.lm2:113–117` | `c_name` из `L1CName\name(…)`, `signature` из `L1EmitDecl\signature_text(…)` — имя C функции |
| `native_thunks.lm2:121–125` | строка таблицы: `c_name ' ' number ' "путь" ' takes '\n'` (стр. 123 пишет `takes`) |
| `native_thunks.lm2:186–188` (`fnptr`/`G`) | при `takes & 1` второе слово сигнатуры — граф: `G` (стр. 187–188) |
| `native_thunks.lm2:267` | `fnptr: lm_native_thunk (actuals :@@; result :@; failure :@; entry :@; graph :@) int` — граф последним параметром thunk |
| `native_thunks.lm2:399–408` | в thunk: слово `G` → аргумент `graph` (стр. 407); прочие → `(cast: (…) actual)` |
| `native_thunks.lm2:424` | `lm_call :` — вызов `entry` (тело thunk) |

Сам бит 2 в `native_thunks.lm2` не читается: он только записывается (стр. 162–163) и попадает в строку (стр. 123).

## (2) unit.lm2 — методы с общим входом (`state\entries`), заполнение, номера

| место | что делает |
| --- | --- |
| `walk.lm2:8236–8239` (`state_entry_to_int\keep`) | `state\entries[state\entry_count] := method`; `state\entry_count := +1` — единственная запись в список входов |
| `walk.lm2:8195–8207` (`state_entry_to_int\kept`) | есть ли метод во входах (поиск по `state\entries`) |
| `walk.lm2:9714`, `9725` | `Walk\state_entry_to_int\shaped(state named_method)` и `\keep(...)` — регистрация при обходе адреса метода |
| `walk.lm2:14963–14967` | `\kept(state state\callee)` и `state_entry_text_to_int\name(state state\callee text)` — имя общего входа в тексте |
| `unit.lm2:653–660` | цикл очереди: записывает входы методов, чей адрес взят, и группы с скрытыми формалами |
| `unit.lm2:686–691` | `entry_method := state\entries[entry_at]`; `entry_outcome := Walk\state_entry_text_to_int\block(state entry_method entry_sink)` — **`state_entry_text_to_int\block` вызывает здесь `unit.lm2`** (`unit.lm2:691`); других вызовов `\block` нет |
| `unit.lm2:692–699` | `gnodes[groups] := entry_method`, `gsinks[groups] := entry_sink`, `entry_kind := 1` — вход попадает в группы вывода |
| `walk.lm2:8272–8283` (`state_entry_text_to_int\name`) | имя C входа: `<цепочка>_lm_entry` в группе модуля |
| `walk.lm2:8304–8346` (`\block`) | текст группы входа: `<группа>_lm_entry:` (стр. 8322–8323); скрытые места в начале (`state_holder_text_to_int\own`, стр. 8330–8331), затем вызов метода с входами по именам и `, 0U` для отсутствующих |
| `unit.lm2:1081` (`native_names:`) | номера методов: `number` — номер строки C-имени метода (комментарий стр. 1079–1080); строка на каждый `state\reach[at]` (стр. 1085–1087); пропуск вариантов (`selected`, `target`, стр. 1089–1090) |
| `unit.lm2:292–293` | `Unit\state_text_to_int\native_names(state native_names)` — вызов нумерации при сборке unit |
| `walk.lm2:146` | «the table names the entries by their numbers, so it goes with them» — таблица имён входов с номерами |

Порядок входов: `state\entries` — порядок регистрации при обходе; номер строки = порядок `state\reach` (`unit.lm2:1085`).

## (3) walk.lm2 — `state_holder_up_text_to_int\hidden` и `state_slot_text_to_int\hidden`

| место | что |
| --- | --- |
| `walk.lm2:8413` | определение `state_holder_up_text_to_int:` |
| `walk.lm2:8422` (`hidden:`) | скрытые формалы, которые владелец даёт группе-держателю: `lm_name :@TYPE` для каждого места владельца, которое не затенено ближе |
| **вызов** `unit.lm2:1370` | `Walk\state_holder_up_text_to_int\hidden(state holder up state\unit 8U)` — **единственный вызов** (в `walk.lm2` вызовов нет) |
| `walk.lm2:14665` (`hidden:` в `state_slot_text_to_int`) | определение `state_slot_text_to_int:` (объявлен на стр. 13393) |
| вызов `walk.lm2:8366` | `Walk\state_slot_text_to_int\hidden(state 0 call)` — в `\block` (вход метода: вызов без владельца) |
| вызов `walk.lm2:15861` | `Walk\state_slot_text_to_int\hidden(state slot text)` — в `state_slot_…` при вызове из ячейки |

Порядок сигнатуры общего входа (по `\block`, `walk.lm2:8304–8346`): сначала скрытые места, сделанные в голове (`\own`, стр. 8330), затем входы группы **по именам в порядке объявления** (`places_list`, стр. 8333–8340), затем `0U` для отсутствующих (стр. 8343–8344). То есть порядок: lexical (скрытые) → formals. Этот порядок записан в комментарии `walk.lm2:8302–8305`: «the hidden places made at its head, then the call of the method».

## (4) читатели `takes & 6` / `takes & 2` / `takes & 1`

| место | что читает |
| --- | --- |
| `interpreter.lm2:3482` | `if: (row\takes & 6U) != 0U` → `flows\next` (метод не вызывается строкой: биты 2 и 4 не выполняются) — `by_row` |
| `interpreter.lm2:3485` | `(row\takes & 1U) != 0U && Calls\lexical_graph\root(method) != graph` → `flows\next` — граф только у своего потока |
| `calls.lm2:58` | `(row\takes & 6U) != 0U` → 1 (отказ `row_thunks_count_actuals_result_failure_graph\call`) |
| `native_thunks.lm2:187` | `(takes & 1U) != 0U` при разборе сигнатуры: второе слово — граф (`G`) |
| `native_thunks.lm2:108, 123, 167` | запись `takes` (не чтение): строка таблицы, поле `takes` |
| `layout.lm2:441` | поле `takes :uint` в `KernelNativeRow` |
| `native_rows.lm2` | **не читает `takes`**: строки переносятся без него (`Tables\arena_key_value\native`, `native_rows.lm2:216`) |
| `interpreter_numbers.lm2` | не читает `takes` (строка `c.lm_native_rows`, `interpreter_numbers.lm2:36–37`) |
| `thread.lm2`, `graph_transfer.lm2` | не читают `takes` (только `Tables\arena_key\native_row` / перенос строки) |

Bit 2 (другой `lm_`-формал, не `lm_f`, не `lm0_graph`) проверяется **только** в `interpreter.lm2:3482` и `calls.lm2:58` через маску `6`; отдельно `& 2` в коде не читается.

## Оговорки

- Номера строк проверены по выводу grep/sed на текущем main; base 0862708a3 не сверялся построчно.
- Ссылка «строка таблицы — C-имя» (`native_thunks.lm2:113–117`) — имя из `L1CName\name`; сама генерация имени не разбиралась.
