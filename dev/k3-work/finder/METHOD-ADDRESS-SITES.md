# Адрес метода: где он становится значением, где решается по типу, где через него вызывают

Поиск только чтения по `lmx-dev/kernel-3/kernel/*.lm2` на main (коммит — тот, что был на HEAD при поиске, 24 декабря 2026). Одна строка на место. Путь `kernel/` опущен, если совпадает с именем файла.

## 1. Где метод пишется как значение (адрес C-функции или её входа), а не вызов

- walk.lm2:10099–10100 — комментарий: путь, который называет метод и не вызывает его, — это ссылка, записанная адресом C-функции; у метода со скрытыми формалами адрес — адрес входа.
- walk.lm2:10155 — `out\method_ref := named_method`: ссылка фиксируется в поле выхода (это место, где адрес метода становится значением).
- walk.lm2:10102–10152 — решение, адрес это или вход: `Walk\state_slot_to_int\callable`, `hidden_places`, `state_entry_to_int\keep`, отказы `method_entry` (10149), `method_ref_hidden` (10146), `context_address`.
- walk.lm2:16084–16091 — при печати ссылки: `graph_cell\method_ref` → `state\callee`; если вход сохранён, пишется имя входа через `Walk\state_entry_text_to_int\name` (16091), иначе `state_slot_text_to_int\named_path`.
- walk.lm2:8650–8668 — `state_entry_text_to_int\name`: C-имя входа `<цепочка>_lm_entry` из модуля метода.
- walk.lm2:8691 — печать определения входа `_lm_entry:` (строка текста).
- walk.lm2:8526–8541 — раздел «THE ENTRY OF A METHOD WITH HIDDEN FORMALS» (`Walk\state_entry_to_int`, решение общего входа Calls\Body / Calls\Host).
- walk.lm2:15975–15990 — указатель, объявленный с методом (`answer :@Host @(P\lexical\answer)`): адрес функции печатается как объявление пишет его.
- walk.lm2:15155 — ошибка: метод после ведущего `\` (ссылка не вызывается).
- layout.lm2:891 — поле `method_ref` (состояние разбора); layout.lm2:1217 `method_ref_seen`; layout.lm2:1189, 1198 — комментарии о поле.
- walk.lm2:379, 9381 — сбросы `method_ref := 0`.
- l1_emit_expr.lm2:1276–1289 — L1-писатель: `&name` и `&(…)` для адреса имени или пути (ссылка на метод через путь; проверено только по строке).
- l1_emit_expr.lm2:958, 986, 1167, 1282 — `word\add("&")` для адреса имени (не метода).
- unit.lm2:735 — отказ «the entry of a method whose address is taken is not written».
- unit.lm2:1248 — отказ «the address of a method that reads the program graph is taken».
- interpreter.lm2:1534–1544 — адрес метода `@` в интерпретаторе: `arena_method_to_ref\coded` → машинный код; без кода `-1` и сообщение «no machine code of a method whose address is taken as `@`».
- interpreter.lm2:2553 — отказ «the address of a method that has no machine code here cannot go where its TYPE is lost».
- interpreter.lm2:4320 — `codes[at] := coded(named_method)` для входа сигнатуры.

## 2. Где решают по типу указателя, по `is_method` / `holds_code` / `holds_method` / `callable`, что `@` даёт код или узел

- walk.lm2:519–528 — определение `holds_code`; вызовы walk.lm2:1096, 2940, 3671.
- walk.lm2:514 — `is_method` в проверке ячейки (`state_cell_check_to_int\form`).
- walk.lm2:9105–9112 — определение `callable` (ячейка-Frame, не знак, не дверь, не слово оператора).
- walk.lm2:10102 — `callable(named_method)` решает, попадает ли путь в адрес метода.
- walk.lm2:13647, 13750 — `callable` при выборе ячейки и вызова.
- unit_declarations.lm2:466–472 — определение `is_method` (Frame или группа с первым `return:`); вызовы unit_declarations.lm2:348, 358, 414; walk.lm2:514; interpreter.lm2:1538; builder.lm2:297.
- builder.lm2:345–352 — `holds_method` (сборщик); builder.lm2:297 — `is_method` && `holds_method`.
- unit.lm2:1563–1575 — `holds_method` (объявления пакета); вызов unit.lm2:1585; interpreter.lm2:1538 через `Unit\state_slot_to_int\holds_method`.
- l1_emit_fn.lm2:380–388 — `holds_method` (L1): код — это Structure-метод или хранит такой; реестр записей не хранит.
- printer.lm2:958–966 — `callable` для головы записи/слова (`Printer\arena_type\callable`, `Printer\arena_name\callable`).
- printer.lm2:990–1000 — `callable` по TYPE (внутренний имя или указатели).
- printer.lm2:1012–1018 — `callable` для строки-головы.
- interpreter.lm2:1047, 1527 — `state_type_to_ref_lmx_record\signature` (тип входа — сигнатура).
- interpreter.lm2:2335–2345 — вызов через место, держащее адрес метода (`labels` по сигнатуре, `aimed_method`).
- interpreter.lm2:4315–4320 — вход сигнатуры держит адрес метода: машинный код или интерпретация.
- interpreter.lm2:2548–2553 — указательный тип `pointered`: значение `lost = -1LL` → отказ.

## 3. Где вызывают через такой указатель (компилированный код, интерпретатор, двери C, SLJIT, sys.toLmx)

- Компилированный код (текст C): l1_emit_decl.lm2:492 — объявление указателя на функцию ` (*NAME)(` ; l1_emit_expr.lm2:385, 444, 1184 и l1_emit_stmt.lm2:514 — `(*lm_rc_…)` для ячеек (не функция, но та же форма вызова через указатель).
- Вызов по записи строки таблицы (native): calls.lm2:61 `return: thunk(actuals result failure (row\entry) graph)`; calls.lm2:104 `return: body(arena parent(graph) result)`.
- native_thunks.lm2:432 — печать `lm_call(` в тексте оболочки (вызов через таблицу).
- Двери C (callback): callback.lm2:58 и 123 — `callee :@Callback_Entry (cast …)`; callback.lm2:64 и 126 — `answer :int callee((fields\argument)@)`.
- Интерпретатор: interpreter.lm2:2345 (вызов по имени через место с адресом), interpreter.lm2:4320 (машинный код входа сигнатуры).
- SLJIT: в kernel *.lm2 вызовов SLJIT нет; только native_rows.lm2:1 (комментарий о связывании строк, mac-sonnet). Проверено по имени.
- sys.toLmx: в ядре нет записи метода в текст; printer.lm2:900 — «An entry holds plain words, not references … sys.toLmx never sees it». Ссылку на метод sys.toLmx не печатает (проверено по `toLmx` рядом со словами method/pointer/code/entry/callee).

## 4. Тесты, которые закрепляют сегодняшнее поведение

Из tools/lmx_dev/acceptance_cases.tsv и tests/ (kernel-3):
- Адрес метода: shared_ref_2 (`@(Root\B)`, ожидание 0). Файлы refused_immutable_address.lm2 и address_other_layout_refused.lm2 есть в tests/, но строк в acceptance_cases.tsv не имеют (не закреплены приёмкой).
- Адрес метода, значения: interpreter_bare (адрес метода там, где тип потерян: машинный код или отказ по имени), interpreter_signatures (вызов через место сигнатуры с метками), named_through (именованные actual через типизированную ссылку), signature_inline, signature_literal, layout_alias (псевдоним функции — ее TYPE).
- Путь к методу и адрес через путь: path_group_address, path_into_literals, return_of_address, thread_methods (методы Thread для оболочек), native_row, native_rows_call (строка таблицы и thunk), callback, interpreter_check, climbed_parent, walk_v3_p1_decl_paren (+ negative control).
- Все программы tests/ с объявлением указателя на метод или вызовом `call(@(…))` (`:@Тип @(…)` или `call(@(…))`): 37 файлов, список: address_other_layout_refused, array_literal, at_group_input, branch_copy, callback, climbed_parent, data_rows, exchange_loop, executor, interpreter_bare, interpreter_check, interpreter_records, interpreter_signatures, layout_alias, method_table_by_path, named_through, native_row, native_rows_call, parser_service, path_group_address, path_into_literals, path_store, places, pointer_deref_field, pointer_part, refused_immutable_address, refused_rows_a, refused_rows_c, root_call_write, service_text, shape_local, shared_ref_2, signature_inline, signature_literal, thread, turn_lent, walk_v3_p1_decl_paren, walk_v3_p1_decl_paren_negative_control.

## Оговорки

- Номера строк — по рабочему дереву `lmx-dev/kernel-3/kernel/` на main, тому же, что в поиске.
- Группы решений по типу (раздел 2) перечислены по определениям и основным вызовам; полный обход всех `callable(` не выполнен.
- Раздел 3 для SLJIT и sys.toLmx — отрицательный результат по именам; может быть пропущен в файлах вне kernel-3/kernel/.
