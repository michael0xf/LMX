# NativeRows: от ссылки на Structure метода (ячейка графа) к C-входу

Запрос coder (после `return: (x y z)`). Только чтение, база — рабочая копия main (kernel-3). Строки — `lmx-dev/kernel-3/kernel/`.

## Путь от ячейки графа к C-функции

1. **Ячейка метода** — Structure метода в графе, её адрес — ключ. Таблица «адрес → строка» — `Tables\arena_key_value\native` (`tables.lm2:77–…`, запись) и `Tables\arena_key\native_row` (`tables.lm2:45–…`, чтение; индекс `roots\native_index` по адресу, как в `names.lm2`).
2. **Строка** — Structure `{row :size_t N}`: `NativeRows\arena_method_number\kept` (`native_rows.lm2:166–216`) создаёт `row` (`Graph\arena_parent_count\create(arena 0 1U)`, стр. 173), пишет N в поле `row` (стр. 175–180, `Names\arena_slot_record\rename` стр. 182), кладёт в таблицу через `Tables\arena_key_value\native(arena method row)` (стр. 216 — строка возврата).
3. **Номер N → C-таблица** — N меньше `c.lm_native_row_count` — ядро (`c.lm_native_rows`), иначе программа (`c.lm_program_rows`, номер минус ядро). Поиск по пути `Module\group\method` при старте: `NativeRows\arena_root_from_to_to_int\bound` (`native_rows.lm2:85`; поиск по имени — `arena_base_…` стр. 12–84), `NativeRows\arena_root_bytes_count_number\installed` (`native_rows.lm2:186`), путь программы начинается с `lm_program__` (шапка модуля, `native_rows.lm2:1–8`).
4. **Строка таблицы C** — `KernelNativeRow` (`layout.lm2:434–442`): поля `entry :@` (указатель на функцию), `shape :uint` (класс сигнатуры → thunk), `path :@char`, `takes :uint` (бит 1 — граф первым, 2 — скрытые места, 4 — объявляет failure).
5. **Вход для вызова** — thunk по форме `lm_native_thunks[shape]`: `fnptr: lm_native_thunk (actuals :@@; result :@; failure :@; entry :@; graph :@) int` (`native_thunks.lm2:267`); в thunk строка `lm_call :` вызывает `entry` (`native_thunks.lm2:424`). Сама функция — `fnptr: lm_native_fn () void` (там же, 267).

## Сигнатура входа (кто и что передаёт)

- `Calls\row_thunks_count_actuals_result_failure_graph\call(row thunks count actuals result failure graph)` — `calls.lm2:48–…` (`row :@KernelNativeRow`, `thunks :@@`, `count :size_t`, `actuals :@@`, `result :@`, `failure :@`, `graph :@`, `return: int`). Отказ (1), если строки нет, shape вне таблицы или `takes & 6`.
- Адреса формалов — `actuals[at]`; массив передаётся адресом указателя (`interpreter.lm2:3509`).

## Где таблица уже используется

- **Интерпретатор — путь вызова строки:** `Interpreter\state_group_method_from_count_to_int\by_row` (`interpreter.lm2:3459–3530`); читает `c.lm_native_rows` (3471), `c.lm_native_thunks` (3472), `c.lm_native_row_count` (3470); вызывает через `Calls\row_thunks_count_actuals_result_failure_graph\call` (`interpreter.lm2:3514`). Вызывается из `interpreter.lm2:3552`.
- **Интерпретатор — числа:** `interpreter_numbers.lm2:36–37, 68` — те же `c.lm_native_rows` / `c.lm_native_thunks`; путь по `path_to_ref_row` (`interpreter_numbers.lm2:31`).
- **Вызов графа через строку:** `calls.lm2:83` (`Tables\arena_key_value\native(arena graph entry)`, запись) и `calls.lm2:114` (`arena_graph_row_result\call(arena graph Tables\arena_key\native_row(arena graph) result)`, чтение), `calls.lm2:108–116` — `invoke`.
- **Поток:** `thread.lm2:890` — `context\row := Tables\arena_key\native_row(arena graph)` (кэш строки для графа потока).
- **Копия графа:** `graph_transfer.lm2:260` — `Tables\arena_key_value\native(arena copied native)` переносит строку на копию.
- **Печать C (запись таблицы):** `native_thunks.lm2:1–8` (шапка: `lm_native_rows` `{entry, shape, path}`, `lm_native_row_count`, `lm_native_thunks`), `native_thunks.lm2:267–308` (объявления и `lm_program_rows`), `native_thunks.lm2:424` (строка thunk `lm_call :`).

## Что не найдено

- В сгенерированном C программы нет вызовов через `lm_native_rows` из пользовательских методов: таблица читается интерпретатором ядра (`by_row`, `interpreter_numbers`) и `Calls\row_thunks…\call`. Прямой C-вызов метода программы в этих файлах не виден.
- Тестов, которые читают строку напрямую, по имени `NativeRows` в этом проходе не искал.
