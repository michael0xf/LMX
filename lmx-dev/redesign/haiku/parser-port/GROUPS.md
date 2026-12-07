# Группы порта парсера P0 (H22, версия 2)

Запрос: H22 от Опуса. Решения Опуса по таблице `883dcc62b` приняты и записаны в [GROUP-NAMES.md, #decisions-parser](../../../../design/plan-first-item/GROUP-NAMES.md#decisions-parser). Версия 2 покрывает весь порт: четыре файла P0, 367 определений.

- Исходники: `selfbuild/src/l2src/p0_parser.lm2`, `p0_scan.lm2`, `p0_text.lm2`, `p0_own.lm2`. Ни один из них не менялся после `fc2c790a3` (разбор H21). Только чтение.
- Файлы этой папки: этот документ; [groups.tsv](groups.tsv) (296 групп); [definitions.tsv](definitions.tsv) (367 определений); [groups_p0.py](groups_p0.py) (скрипт версии 2: `python -I -B groups_p0.py <папка> [--ignore-const]`); [run-default.log](run-default.log) (вывод прогона по умолчанию).

## 1. Итоги

| корень | файл | определений | групп | слитых (правило 3) | по входам (правило 2) | по результату (правило 5) |
|---|---|---|---|---|---|---|
| `Parser` | `p0_parser.lm2` | 311 | 259 | 36 | 251 | 8 |
| `Scan` | `p0_scan.lm2` | 16 | 7 | 3 | 7 | 0 |
| `Text` | `p0_text.lm2` | 15 | 8 | 2 | 8 | 0 |
| `Arena` | `p0_own.lm2`: аллокаторы с `c.LmOwnArena@` на входе | 9 | 7 | 2 | 7 | 0 |
| `Memory` | `p0_own.lm2`: остальные аллокаторы | 16 | 15 | 1 | 14 | 1 |
| **всего** | | **367** | **296** | **44** | **287** | **9** |

Переименования: суффикс `_to_` (шаг 4a) у 60 групп; типы входов (шаг 4b) у 28; квалификатор в имени (4q) у 18; правило 8 у 1. Открытых групп: 0. Правило 8 для `dump_indent` подтверждено Опусом (раздел 3, пункт 1).

## 2. Решения Опуса, применённые в версии 2

- **Квалификатор не сливает группы.** `const:` входит в DATA. В имени квалификатор стоит непосредственно перед своим типом: `const_char`, `x_to_const_char`, `const_ref_LmP0Node` (правило 4q, у 18 групп).
- **Порядок шага 4b.** Типы входов ставятся после имён входов и до `_to_<тип результата>`. Принято.
- **Имена методов без префикса модуля.** Префикс `lm_p0_` снят у 342 определений (311 из `p0_parser`, 16 из `p0_scan`, 15 из `p0_text`), префикс `lm_own_` снят у 25 определений `p0_own`. Всего снято у 367. Совпадений имён методов внутри одной группы после снятия нет, поэтому правило 4 для этого не понадобилось.
- **Корни модулей.** `Parser` для `p0_parser`, `Scan` для `p0_scan`, `Text` для `p0_text`. Аллокаторы `p0_own` идут в `Arena`, если их DATA содержит `c.LmOwnArena@` (9 определений), и в `Memory` в остальных случаях (16). Определений `p0_own` вне аллокаторов нет.
- **Охват порта.** Все 367 определений четырёх файлов.

## 3. Решения Опуса по открытым строкам и ответ по `should_fail`

**1. Правило 8: `dump_indent`** (`p0_parser.lm2:8425`). Подтверждено Опусом: типы всех входов. Имя группы: `dump_indent_ref_LmP0Dump_size_t`. Открытых групп после этого нет.

**2. Стек указателей не аллокатор** (решение Опуса). Порт записывает его как LMX-массив указателей `[]@` на группе `Arrays` черновика (`lmx-dev/kernel-draft/kernel/arrays.lm2`: `reserve` на строке 198, `resize` на 236, `put` на 278). Отдельный модуль Stack не портируется. Девять определений `ptr_stack_*` остаются строками таблицы для учёта, но групп `Memory` для них нет. Какой метод `Arrays` заменяет каждый `ptr_stack_*`, — открытый вопрос проекта этапа 2:


**2a. Что делает `should_fail` (ответ Опусу; решение за Опусом).** `lm_own_should_fail` (`p0_own.lm2:7–18`) — **тестовый шов, встроенный в путь выделения; реального пути отказа он не содержит.**

- Вызовы: `p0_own.lm2:21` в `lm_own_new_zero` (строки 20–24) и `p0_own.lm2:27` в `lm_own_resize` (строки 26–33). Оба стоят перед `c.calloc` и `c.realloc`: при ненулевом ответе функция возвращает `0` (отказ). Отдельный счётчик `lm_own_absorb_fails` читается в `lm_own_arena_absorb` (`p0_own.lm2:248`).
- Тело: если `lm_own_alloc_fails` не ноль, он уменьшается и функция возвращает 1; если `lm_own_ok_left` равен 0, возвращает 1; если `lm_own_ok_left` больше 0, он уменьшается; во всех остальных случаях возвращает 0.
- Значения по умолчанию задаёт сборка: `int: lm_own_alloc_fails 0`, `int: lm_own_ok_left -1`, `int: lm_own_absorb_fails 0` (генераторы `selfbuild/tools/build.lm2:4440` и `tools/l2/build.lm2:2729`; сгенерированный C: `lm1/build/own.lm1.c:5–7`, `lm1/build/l1trans.lm1.c:5–7`). При этих значениях хук всегда возвращает 0, отказ не происходит.
- Единственный писатель ячеек в дереве — тестовый C-харнесс `tests/vm/patha/own_harness_main.c`: строки 55–56 сбрасывают ячейки; строки 95–102 ставят `lm_own_alloc_fails = 1`, проверяют, что следующее `lm_own_new_zero` возвращает `NULL` и счётчик расходуется, затем восстанавливают значения. Записи в `lm_own_absorb_fails` в тестах нет.
- Вывод: хук — тестовый шов. В рабочем пути P0 его ячейки не меняются. Для порта он не переносится вместе с аллокатором; если нужна проверка отказа выделения, её придётся задать в тестах порта. Это решение за Опусом.

Строки под `Memory` в таблице: девять `ptr_stack_*` (по решению 2 переходят на `Arrays`, их методы — открытый вопрос этапа 2) и `should_fail` (ответ 2a):

| строка | метод | группа | новый путь |
|---|---|---|---|
| 7 | `should_fail` | G283 | `Memory\int\should_fail` |
| 77 | `ptr_stack_init` | G293 | `Memory\stack_delete_item\ptr_stack_init` |
| 86 | `ptr_stack_destroy` | G290 | `Memory\stack\ptr_stack_destroy` |
| 97 | `ptr_stack_new` | G282 | `Memory\delete_item\ptr_stack_new` |
| 105 | `ptr_stack_delete` | G290 | `Memory\stack\ptr_stack_delete` |
| 112 | `ptr_stack_push` | G295 | `Memory\stack_item\ptr_stack_push` |
| 135 | `ptr_stack_pop` | G296 | `Memory\stack_ref_LmOwnPtrStack_to_ref\ptr_stack_pop` |
| 145 | `ptr_stack_at` | G294 | `Memory\stack_index\ptr_stack_at` |
| 151 | `ptr_stack_top` | G291 | `Memory\stack_const_ref_LmOwnPtrStack_to_ref\ptr_stack_top` |
| 157 | `ptr_stack_truncate` | G292 | `Memory\stack_count\ptr_stack_truncate` |

**3. Слияние с группами черновика не проверено.** Группы порта под `Arena` и `Memory` по правилу 3 могли бы совпасть по DATA с уже существующими группами черновика этих корней. Проверка требует таблицы типов порта: в DATA стоят старые имена C-типов (`c.LmOwnArena@`, `c.LmOwnPtrStack@`), а в черновике другие имена типов.

**4. Имена типов в именах групп — старые имена C-типов** (`LmP0Node`, `LmOwnArena`, `LmP0Text` и другие). Решения о типах порта нет. Если типы переименуют, имена групп изменятся по правилу 4.

## 4. Изменения относительно 883dcc62b

- 28 определений `p0_parser` сменили имя группы:
  - 26 — из-за формы квалификатора: 15 определений, где `const_` стоит в самом имени, и 11 определений, где простой вход пары с квалифицированным получил тег типа (`document_to_int` → `document_ref_LmP0Document_to_int`);
  - 1 — исправление шага 4b, строка 5099 (`stack_ref_LmP0Stack_to_size_t` → `stack_to_size_t`). В `883dcc62b` шаг 4b применялся ко всем группам с общим именем основы; теперь только к группам с совпавшим именем (правило 4). Эту ошибку версии 1 я исправил сам;
  - 1 — правило 8, строка 8425 (`dump_indent`, см. пункт 1 раздела 3).
- Имена методов `p0_parser` все без префикса `lm_p0_` (311 определений).
- Охват расширен с 311 до 367 определений.

## 5. Применённые правила

- **Правило 9.** Все 367 определений — методы: в теле каждого есть CODE (проверено скриптом).
- **Правило 3.** Внутри корня одинаковая DATA (вход: квалификатор, тип, имя по порядку; результат: квалификатор и тип) — одна группа.
- **Правила 2 и 5.** Основа имени — имена входов в написанном порядке через `_`, а у группы без входов — тип результата.
- **Правило 4, шаг 4a.** Суффикс `_to_<тип результата>` у групп одного корня с общими именами входов и разным результатом или типом. Группы без результата суффикса не получают.
- **Правило 4, шаг 4b.** Если имена всё ещё совпадают, после имён входов добавляются типы тех входов, в которых группы различаются. Здесь берутся только совпавшие группы.
- **Правило 4q (решение Опуса).** Квалификатор стоит непосредственно перед своим типом.
- **Правило 8.** Слово языка или имя метода снимается как в правиле 4; для группы без результата см. раздел 3, пункт 1.
- **Запись типов в именах.** `T@` → `ref_T` (`char@` → `ref_char`, `size_t@` → `ref_size_t`); `T@@` → `ref_ref_T` (`c.LmP0Trailer@@` → `ref_ref_LmP0Trailer`); дверь `c.` опускается (`c.LmP0Node@` → `ref_LmP0Node`).

## 6. Таблица групп (296)

Строка группы: идентификатор, корень, имя, входы, результат, число методов, правила (2 или 5 — основа имени; 3 — слияние; 4a, 4b, 4q, 8 — переименование), открыто. Под строкой — методы группы без префикса.

| группа | корень | имя группы | входы (квалификатор тип имя) | результат | методов | правила | открыто |
|---|---|---|---|---|---|---|---|
| G001 | Parser | `base_level` | `size_t base_level` | `c.LmP0DisabledState@` | 1 | 2 | - |
| | методы: `disabled_state_new` | | | | | | |
| G002 | Parser | `column` | `size_t column` | `size_t` | 1 | 2 | - |
| | методы: `indent_tab_column` | | | | | | |
| G003 | Parser | `destination_source` | `c.LmP0Structure@ destination, c.LmP0Structure@ source` | — | 1 | 2 | - |
| | методы: `append_field_chain` | | | | | | |
| G004 | Parser | `document` | `c.LmP0Document@ document` | — | 3 | 2 | - |
| | методы: `document_destroy_owners`, `document_freeze_tree`, `document_destroy` | | | | | | |
| G005 | Parser | `document_anchor_pointer` | `c.LmP0Document@ document, const: char@ anchor_pointer` | — | 1 | 2 | - |
| | методы: `probe_anchor` | | | | | | |
| G006 | Parser | `document_atom_node_text_byte_count_start_end_index` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t byte_count, size_t start, size_t end_index` | `int` | 1 | 2 | - |
| | методы: `scan_quoted_atom_marks` | | | | | | |
| G007 | Parser | `document_atom_node_text_content_start_content_end_atom_start_atom_line_atom_column` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t content_start, size_t content_end, size_t atom_start, size_t atom_line, size_t atom_column` | `int` | 1 | 2 | - |
| | методы: `scan_string_marks` | | | | | | |
| G008 | Parser | `document_atom_node_text_start_limit_index_span_line_span_column_atom_char` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t start, size_t limit_index, size_t span_line, size_t span_column, size_t atom_char` | `int` | 1 | 2 | - |
| | методы: `record_string_mark` | | | | | | |
| G009 | Parser | `document_body` | `c.LmP0Document@ document, c.LmP0Structure@ body` | `int` | 1 | 2 | - |
| | методы: `lower_cast_pointer` | | | | | | |
| G010 | Parser | `document_bracket_out_indent_out_dots` | `c.LmP0Document@ document, const: char@ bracket, size_t@ out_indent, size_t@ out_dots` | — | 1 | 2 | - |
| | методы: `group_open_prefix` | | | | | | |
| G011 | Parser | `document_bytes_count_complete` | `c.LmP0Document@ document, const: char@ bytes, size_t count, int complete` | `int` | 1 | 2 | - |
| | методы: `parse_append` | | | | | | |
| G012 | Parser | `document_code_line_column_message` | `c.LmP0Document@ document, int code, size_t line, size_t column, const: char@ message` | — | 1 | 2 | - |
| | методы: `set_diagnostic` | | | | | | |
| G013 | Parser | `document_const_ref_LmP0Document_to_int` | `const: c.LmP0Document@ document` | `int` | 1 | 2,4a,4b | - |
| | методы: `document_owners_belong_to_actor` | | | | | | |
| G014 | Parser | `document_dots_line_source_column_out_level` | `c.LmP0Document@ document, size_t dots, size_t line, size_t source_column, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `stream_dot_level` | | | | | | |
| G015 | Parser | `document_indent_stack_group_tail_base_set_indent_column_line_source_column_out_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ indent_stack, int group_tail, int@ base_set, size_t indent_column, size_t line, size_t source_column, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `stream_indent_level` | | | | | | |
| G016 | Parser | `document_indent_stack_structure_text_byte_count_index_line_column_flags_short_source_level_layout_base_level_current_source_level_stopped_by_source_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ indent_stack, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column, unsigned flags, size_t short_source_level, size_t layout_base_level, size_t@ current_source_level, int@ stopped_by_source_level` | `int` | 1 | 2 | - |
| | методы: `skip_field_space` | | | | | | |
| G017 | Parser | `document_indent_stack_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_layout_base_level_index` | `c.LmP0Document@ document, c.LmP0IndentStack@ indent_stack, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, size_t short_source_level, size_t initial_source_level, size_t layout_base_level, size_t@ index` | `int` | 1 | 2 | - |
| | методы: `parse_fields_until_with_layout` | | | | | | |
| G018 | Parser | `document_indent_stack_text_byte_count_index_line_column_base_level_content_index_out_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ indent_stack, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column, size_t base_level, size_t@ content_index, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `source_level_after_line_break` | | | | | | |
| G019 | Parser | `document_kind` | `c.LmP0Document@ document, c.LmP0NodeKind kind` | `c.LmP0Node@` | 1 | 2 | - |
| | методы: `new_node` | | | | | | |
| G020 | Parser | `document_kind_route_how_open_at_close_at_token_at` | `c.LmP0Document@ document, int kind, int route, int how, size_t open_at, size_t close_at, size_t token_at` | `size_t` | 1 | 2 | - |
| | методы: `probe_row` | | | | | | |
| G021 | Parser | `document_kind_route_open_pointer_close_pointer_token_pointer` | `c.LmP0Document@ document, int kind, int route, const: char@ open_pointer, const: char@ close_pointer, const: char@ token_pointer` | `size_t` | 1 | 2 | - |
| | методы: `probe_form` | | | | | | |
| G022 | Parser | `document_kind_spans_lines_open_pointer_close_pointer` | `c.LmP0Document@ document, int kind, int spans_lines, const: char@ open_pointer, const: char@ close_pointer` | `size_t` | 1 | 2 | - |
| | методы: `probe_body` | | | | | | |
| G023 | Parser | `document_line_column_to_ref_LmOwnPtrStack` | `c.LmP0Document@ document, size_t line, size_t column` | `c.LmOwnPtrStack@` | 1 | 2,4a | - |
| | методы: `field_parse_loop_stack_new` | | | | | | |
| G024 | Parser | `document_line_column_to_ref_LmP0Frame` | `c.LmP0Document@ document, size_t line, size_t column` | `c.LmP0Frame@` | 1 | 2,4a | - |
| | методы: `new_frame` | | | | | | |
| G025 | Parser | `document_line_column_to_ref_LmP0Structure` | `c.LmP0Document@ document, size_t line, size_t column` | `c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `new_structure` | | | | | | |
| G026 | Parser | `document_m` | `c.LmP0Document@ document, c.LmP0DisabledScan@ m` | `int` | 1 | 2 | - |
| | методы: `disabled_scan_run` | | | | | | |
| G027 | Parser | `document_m_has_event` | `c.LmP0Document@ document, c.LmP0DisabledScan@ m, int@ has_event` | `int` | 1 | 2 | - |
| | методы: `disabled_scan_next` | | | | | | |
| G028 | Parser | `document_m_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags_layout_fence` | `c.LmP0Document@ document, c.LmP0DisabledScan@ m, c.LmP0IndentStack@ indent_stack, int group_base_set, size_t first_next_offset, size_t first_next_line, size_t base_level, size_t header_line, size_t header_column, size_t header_offset, size_t header_length, unsigned node_flags, c.LmP0LayoutScan@ layout, c.LmP0FenceScan@ fence` | `int` | 1 | 2 | - |
| | методы: `disabled_scan_open` | | | | | | |
| G029 | Parser | `document_nested_base_offset_base_line_base_column_quiet_out_structure` | `c.LmP0Document@ document, c.LmP0Document@ nested, size_t base_offset, size_t base_line, size_t base_column, int quiet, c.LmP0Structure@@ out_structure` | `int` | 1 | 2 | - |
| | методы: `nested_chain` | | | | | | |
| G030 | Parser | `document_offset_line_phase` | `c.LmP0Document@ document, size_t@ offset, size_t@ line, int@ phase` | `int` | 1 | 2 | - |
| | методы: `stream_wait_place` | | | | | | |
| G031 | Parser | `document_open_pointer_after_pointer_route` | `c.LmP0Document@ document, const: char@ open_pointer, const: char@ after_pointer, int route` | — | 1 | 2 | - |
| | методы: `probe_mark` | | | | | | |
| G032 | Parser | `document_p0_node` | `c.LmP0Document@ document, c.LmP0Node@ p0_node` | `int` | 5 | 2 | - |
| | методы: `postprocess_node`, `check_conditionals_node`, `lower_types_bare`, `lower_types_frame`, `lower_types_node` | | | | | | |
| G033 | Parser | `document_p0_node_base_offset_at_offset_at_line_at_column` | `c.LmP0Document@ document, c.LmP0Node@ p0_node, size_t base_offset, size_t@ at_offset, size_t@ at_line, size_t@ at_column` | — | 1 | 2 | - |
| | методы: `adjust_node_span_to_document` | | | | | | |
| G034 | Parser | `document_p0_node_spelling_spelling_length_flags_line_column` | `c.LmP0Document@ document, c.LmP0Node@ p0_node, const: char@ spelling, size_t spelling_length, unsigned flags, size_t line, size_t column` | `c.LmP0Trailer@` | 1 | 2 | - |
| | методы: `attach_trailer` | | | | | | |
| G035 | Parser | `document_payload_document_payload_offset` | `c.LmP0Document@ document, const: c.LmP0Document@ payload_document, size_t payload_offset` | — | 1 | 2 | - |
| | методы: `copy_payload_diagnostic` | | | | | | |
| G036 | Parser | `document_pending_event_ref_LmP0PendingDelimiter_to_int` | `c.LmP0Document@ document, c.LmP0PendingDelimiter@ pending, const: c.LmP0StreamEvent@ event` | `int` | 1 | 2,4a,4b | - |
| | методы: `pending_delimiter_set` | | | | | | |
| G037 | Parser | `document_pending_event_ref_LmP0PendingMix_to_int` | `c.LmP0Document@ document, c.LmP0PendingMix@ pending, const: c.LmP0StreamEvent@ event` | `int` | 1 | 2,4a,4b | - |
| | методы: `pending_mix_push` | | | | | | |
| G038 | Parser | `document_pointer` | `c.LmP0Document@ document, const: char@ pointer` | `size_t` | 1 | 2 | - |
| | методы: `probe_root_offset` | | | | | | |
| G039 | Parser | `document_pointer_out_offset` | `const: c.LmP0Document@ document, const: char@ pointer, size_t@ out_offset` | `int` | 1 | 2 | - |
| | методы: `pointer_source_offset` | | | | | | |
| G040 | Parser | `document_probe_row_close_pointer_token_pointer_next_pointer` | `c.LmP0Document@ document, size_t probe_row, const: char@ close_pointer, const: char@ token_pointer, const: char@ next_pointer` | — | 1 | 2 | - |
| | методы: `probe_returned` | | | | | | |
| G041 | Parser | `document_read` | `c.LmP0Document@ document, int read` | `int` | 1 | 2 | - |
| | методы: `parse_end` | | | | | | |
| G042 | Parser | `document_ref_LmP0Document_to_int` | `c.LmP0Document@ document` | `int` | 5 | 2,4a,4b | - |
| | методы: `document_init_owners`, `parse_stream`, `parse_read`, `parse_continue`, `lower_types` | | | | | | |
| G043 | Parser | `document_route_open_pointer` | `c.LmP0Document@ document, int route, const: char@ open_pointer` | `size_t` | 1 | 2 | - |
| | методы: `probe_returned_open` | | | | | | |
| G044 | Parser | `document_run_run_size_operand_at_span_length` | `c.LmP0Document@ document, const: char@ run, size_t run_size, c.LmP0Node@ operand, const: c.LmP0Node@ at, size_t span_length` | `c.LmP0Node@` | 1 | 2 | - |
| | методы: `lower_types_reference` | | | | | | |
| G045 | Parser | `document_source_byte_count_line_column` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, size_t line, size_t column` | `c.LmP0Text@` | 1 | 2 | - |
| | методы: `new_text` | | | | | | |
| G046 | Parser | `document_source_byte_count_line_line_start_line_end` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, size_t line, size_t line_start, size_t line_end` | — | 1 | 2 | - |
| | методы: `blank_after_open_pair` | | | | | | |
| G047 | Parser | `document_source_byte_count_line_start_line_event_next_offset_next_line` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, size_t line_start, size_t line, c.LmP0StreamEvent@ event, size_t@ next_offset, size_t@ next_line` | `int` | 1 | 2 | - |
| | методы: `scan_block_string_event` | | | | | | |
| G048 | Parser | `document_source_byte_count_line_start_line_next_offset_next_line` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, size_t line_start, size_t line, size_t@ next_offset, size_t@ next_line` | `int` | 1 | 2 | - |
| | методы: `scan_raw_comment_block` | | | | | | |
| G049 | Parser | `document_source_byte_count_patch_slot_line_column` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, const: char@@ patch_slot, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `document_register_lazy_text` | | | | | | |
| G050 | Parser | `document_source_byte_count_scan` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, c.LmP0LayoutScan@ scan` | `int` | 1 | 2 | - |
| | методы: `layout_scan_run` | | | | | | |
| G051 | Parser | `document_source_byte_count_scan_next_offset_next_line_event` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, c.LmP0FenceScan@ scan, size_t@ next_offset, size_t@ next_line, c.LmP0StreamEvent@ event` | `int` | 1 | 2 | - |
| | методы: `fence_scan_run` | | | | | | |
| G052 | Parser | `document_source_count_at` | `c.LmP0Document@ document, const: char@ source, size_t count, const: c.LmP0Node@ at` | `c.LmP0Node@` | 1 | 2 | - |
| | методы: `lower_types_atom` | | | | | | |
| G053 | Parser | `document_source_line_column` | `c.LmP0Document@ document, const: c.LmP0IndentStack@ source, size_t line, size_t column` | `c.LmP0IndentStack@` | 1 | 2 | - |
| | методы: `indent_stack_clone` | | | | | | |
| G054 | Parser | `document_spelling_spelling_length_line_column` | `c.LmP0Document@ document, const: char@ spelling, size_t spelling_length, size_t line, size_t column` | `c.LmP0Trailer@` | 1 | 2 | - |
| | методы: `new_trailer` | | | | | | |
| G055 | Parser | `document_stack_base_level_p0_node` | `c.LmP0Document@ document, c.LmP0Stack@ stack, size_t base_level, c.LmP0Node@ p0_node` | `int` | 1 | 2 | - |
| | методы: `stack_install_node_lineage` | | | | | | |
| G056 | Parser | `document_stack_column_base_level_line_source_column_out_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ stack, size_t column, size_t base_level, size_t line, size_t source_column, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `relaxed_level_from_column` | | | | | | |
| G057 | Parser | `document_stack_column_line_source_column` | `c.LmP0Document@ document, c.LmP0IndentStack@ stack, size_t column, size_t line, size_t source_column` | `int` | 1 | 2 | - |
| | методы: `indent_stack_push` | | | | | | |
| G058 | Parser | `document_stack_column_line_source_column_out_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ stack, size_t column, size_t line, size_t source_column, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `indent_level_from_column` | | | | | | |
| G059 | Parser | `document_stack_event` | `c.LmP0Document@ document, c.LmP0Stack@ stack, const: c.LmP0StreamEvent@ event` | `int` | 2 | 2 | - |
| | методы: `stream_apply_item_event`, `stream_apply_mix_event` | | | | | | |
| G060 | Parser | `document_stack_indent_stack_indent_stack_owned_structure_text_byte_count_line_column_offset_flags_short_source_level_layout_base_level_i_current_source_level_allow_empty_fields_expect_field_headless_group_after_separator_continuation_p0_node_start_close_index_single_line_from_probe_row` | `c.LmP0Document@ document, c.LmOwnPtrStack@ stack, c.LmP0IndentStack@ indent_stack, int indent_stack_owned, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, size_t short_source_level, size_t layout_base_level, size_t i, size_t current_source_level, int allow_empty_fields, int expect_field, int headless_group_after_separator, c.LmP0FieldParseLoopContinuation continuation, c.LmP0Node@ p0_node, size_t start, size_t close_index, size_t single_line_from, size_t probe_row` | `int` | 1 | 2 | - |
| | методы: `field_parse_loop_push` | | | | | | |
| G061 | Parser | `document_stack_level` | `c.LmP0Document@ document, c.LmP0Stack@ stack, size_t level` | `int` | 2 | 2 | - |
| | методы: `stack_ensure`, `stack_ensure_root_level_alias` | | | | | | |
| G062 | Parser | `document_stack_parent_level_line_column_offset` | `c.LmP0Document@ document, c.LmP0Stack@ stack, size_t parent_level, size_t line, size_t column, size_t offset` | `int` | 1 | 2 | - |
| | методы: `stack_open_implicit_anonymous` | | | | | | |
| G063 | Parser | `document_stack_pending_delimiter_pending_mix_level` | `c.LmP0Document@ document, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending_delimiter, c.LmP0PendingMix@ pending_mix, size_t level` | `int` | 1 | 2 | - |
| | методы: `pending_mix_flush` | | | | | | |
| G064 | Parser | `document_stack_pending_event` | `c.LmP0Document@ document, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, const: c.LmP0StreamEvent@ event` | `int` | 1 | 2 | - |
| | методы: `stream_apply_event` | | | | | | |
| G065 | Parser | `document_stack_pending_next_level` | `c.LmP0Document@ document, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, size_t next_level` | `int` | 1 | 2 | - |
| | методы: `stream_resolve_pending_delimiter` | | | | | | |
| G066 | Parser | `document_stack_pending_pending_mix_indent_stack` | `c.LmP0Document@ document, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, c.LmP0PendingMix@ pending_mix, c.LmP0IndentStack@ indent_stack` | `int` | 1 | 2 | - |
| | методы: `stream_apply_blank` | | | | | | |
| G067 | Parser | `document_stack_ref_LmOwnPtrStack_to_int` | `c.LmP0Document@ document, c.LmOwnPtrStack@ stack` | `int` | 1 | 2,4a,4b | - |
| | методы: `postprocess_run` | | | | | | |
| G068 | Parser | `document_stack_ref_LmP0IndentStack_to_int` | `c.LmP0Document@ document, c.LmP0IndentStack@ stack` | `int` | 1 | 2,4a,4b | - |
| | методы: `indent_stack_init` | | | | | | |
| G069 | Parser | `document_state` | `c.LmP0Document@ document, c.LmP0StreamState@ state` | `int` | 2 | 2 | - |
| | методы: `parse_stream_step`, `parse_stream_state` | | | | | | |
| G070 | Parser | `document_state_event_done_after_event_done_before_event` | `c.LmP0Document@ document, c.LmP0DisabledState@ state, c.LmP0StreamEvent@ event, int@ done_after_event, int@ done_before_event` | `int` | 1 | 2 | - |
| | методы: `disabled_state_accept_event` | | | | | | |
| G071 | Parser | `document_state_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags` | `c.LmP0Document@ document, c.LmP0StreamState@ state, c.LmP0IndentStack@ indent_stack, int group_base_set, size_t first_next_offset, size_t first_next_line, size_t base_level, size_t header_line, size_t header_column, size_t header_offset, size_t header_length, unsigned node_flags` | `int` | 1 | 2 | - |
| | методы: `stream_disabled_open` | | | | | | |
| G072 | Parser | `document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `c.LmP0Document@ document, c.LmP0StreamState@ state, size_t offset, size_t line, c.LmP0IndentStack@ indent_stack, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, c.LmP0PendingMix@ pending_mix, c.LmP0StreamEvent@ event, int has_last_physical_level, int group_base_set, size_t last_physical_level` | `int` | 2 | 2 | - |
| | методы: `stream_fence_finish`, `stream_disabled_finish` | | | | | | |
| G073 | Parser | `document_status` | `c.LmP0Document@ document, int status` | `int` | 1 | 2 | - |
| | методы: `parse_finish` | | | | | | |
| G074 | Parser | `document_structure` | `c.LmP0Document@ document, c.LmP0Structure@ structure` | `int` | 3 | 2 | - |
| | методы: `group_segments`, `check_conditionals_structure`, `lower_types_structure` | | | | | | |
| G075 | Parser | `document_structure_after_made` | `c.LmP0Document@ document, c.LmP0Structure@ structure, c.LmP0Field@ after, c.LmP0Node@ made` | `int` | 1 | 2 | - |
| | методы: `lower_types_insert` | | | | | | |
| G076 | Parser | `document_structure_after_text_size_at_base_offset` | `c.LmP0Document@ document, c.LmP0Structure@ structure, c.LmP0Field@ after, const: char@ text, size_t size, const: c.LmP0Node@ at, size_t base_offset` | `int` | 1 | 2 | - |
| | методы: `lower_types_base` | | | | | | |
| G077 | Parser | `document_structure_base_offset_at_offset_at_line_at_column` | `c.LmP0Document@ document, c.LmP0Structure@ structure, size_t base_offset, size_t@ at_offset, size_t@ at_line, size_t@ at_column` | — | 1 | 2 | - |
| | методы: `adjust_structure_spans_to_document` | | | | | | |
| G078 | Parser | `document_structure_head_line_inline_event_end_offset` | `c.LmP0Document@ document, c.LmP0Structure@ structure, size_t head_line, size_t inline_event_end_offset` | `int` | 1 | 2 | - |
| | методы: `wrap_fields_from_line` | | | | | | |
| G079 | Parser | `document_structure_p0_node` | `c.LmP0Document@ document, c.LmP0Structure@ structure, c.LmP0Node@ p0_node` | `int` | 1 | 2 | - |
| | методы: `append_field` | | | | | | |
| G080 | Parser | `document_structure_p0_node_flags_allow_empty_fields_expect_field_headless_group_after_separator` | `c.LmP0Document@ document, c.LmP0Structure@ structure, c.LmP0Node@ p0_node, unsigned flags, int allow_empty_fields, int@ expect_field, int@ headless_group_after_separator` | `int` | 1 | 2 | - |
| | методы: `parse_append_node_and_update` | | | | | | |
| G081 | Parser | `document_structure_separators` | `c.LmP0Document@ document, c.LmP0Structure@ structure, size_t separators` | `int` | 1 | 2 | - |
| | методы: `group_index_fields` | | | | | | |
| G082 | Parser | `document_structure_text_byte_count_index_line_column` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `consume_brace_mark` | | | | | | |
| G083 | Parser | `document_structure_text_byte_count_index_line_column_record` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column, int record` | `int` | 1 | 2 | - |
| | методы: `skip_brace_mark_ex` | | | | | | |
| G084 | Parser | `document_structure_text_byte_count_line_column_offset` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset` | `int` | 1 | 2 | - |
| | методы: `parse_fields_into` | | | | | | |
| G085 | Parser | `document_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, size_t short_source_level, size_t initial_source_level, size_t@ index` | `int` | 1 | 2 | - |
| | методы: `parse_fields_until` | | | | | | |
| G086 | Parser | `document_structure_text_byte_count_line_column_offset_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t index` | `int` | 1 | 2 | - |
| | методы: `append_positional_skip` | | | | | | |
| G087 | Parser | `document_structure_text_byte_count_line_column_offset_level` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t level` | `int` | 1 | 2 | - |
| | методы: `parse_item_fields_into` | | | | | | |
| G088 | Parser | `document_structure_text_byte_count_line_column_offset_open_index_close_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t open_index, size_t close_index` | `int` | 2 | 2 | - |
| | методы: `index_content`, `append_prefix_group` | | | | | | |
| G089 | Parser | `document_structure_text_byte_count_line_column_offset_start_end_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t start, size_t end_index` | `int` | 1 | 2 | - |
| | методы: `append_atom_slice` | | | | | | |
| G090 | Parser | `document_structure_text_byte_count_line_column_offset_start_end_index_implicit_address_base` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t start, size_t end_index, int implicit_address_base` | `int` | 1 | 2 | - |
| | методы: `append_compact_atom_pieces` | | | | | | |
| G091 | Parser | `document_structure_text_byte_count_line_column_start_limit_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t start, size_t limit_index` | `int` | 1 | 2 | - |
| | методы: `record_mix_mark` | | | | | | |
| G092 | Parser | `document_target_source_line_column` | `c.LmP0Document@ document, c.LmP0IndentStack@ target, const: c.LmP0IndentStack@ source, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `indent_stack_copy` | | | | | | |
| G093 | Parser | `document_target_text_byte_count_line_column_offset_flags_out_body` | `c.LmP0Document@ document, c.LmP0Node@ target, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, c.LmP0Structure@@ out_body` | `int` | 1 | 2 | - |
| | методы: `parse_trailer_item` | | | | | | |
| G094 | Parser | `document_text_byte_count_base_line_base_column_group_group_item_flags_group_indent_group_dots_quiet_out_structure` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t base_line, size_t base_column, int group, unsigned group_item_flags, size_t group_indent, size_t group_dots, int quiet, c.LmP0Structure@@ out_structure` | `int` | 1 | 2 | - |
| | методы: `parse_nested` | | | | | | |
| G095 | Parser | `document_text_byte_count_index_line_base_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t base_column` | `int` | 3 | 2 | - |
| | методы: `scan_c_char`, `scan_c_prefixed_quote`, `scan_python_string` | | | | | | |
| G096 | Parser | `document_text_byte_count_index_line_column_include_implicit_type` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column, int include_implicit_type` | `int` | 1 | 2 | - |
| | методы: `field_start_looks_explicit_frame` | | | | | | |
| G097 | Parser | `document_text_byte_count_index_line_column_out_end_out_canonical` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column, size_t@ out_end, int@ out_canonical` | `int` | 1 | 2 | - |
| | методы: `depth_designator` | | | | | | |
| G098 | Parser | `document_text_byte_count_index_line_column_quoted_head_implicit_address_base` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column, int@ quoted_head, int@ implicit_address_base` | `int` | 1 | 2 | - |
| | методы: `scan_head` | | | | | | |
| G099 | Parser | `document_text_byte_count_index_line_column_ref_size_t_to_int` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column` | `int` | 1 | 2,4a,4b | - |
| | методы: `skip_brace_mark` | | | | | | |
| G100 | Parser | `document_text_byte_count_index_line_column_size_t_to_int` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column` | `int` | 1 | 2,4a,4b | - |
| | методы: `require_quoted_token_boundary` | | | | | | |
| G101 | Parser | `document_text_byte_count_index_quote_line_base_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, char quote, size_t line, size_t base_column` | `int` | 1 | 2 | - |
| | методы: `scan_quoted` | | | | | | |
| G102 | Parser | `document_text_byte_count_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column` | `int` | 2 | 2 | - |
| | методы: `validate_dash_fence_line`, `validate_disabled_item_text` | | | | | | |
| G103 | Parser | `document_text_byte_count_line_column_colon_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ colon_index` | `int` | 1 | 2 | - |
| | методы: `find_colon` | | | | | | |
| G104 | Parser | `document_text_byte_count_line_column_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ index` | `int` | 1 | 2 | - |
| | методы: `skip_leading_brace_marks` | | | | | | |
| G105 | Parser | `document_text_byte_count_line_column_index_record` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ index, int record` | `int` | 1 | 2 | - |
| | методы: `skip_leading_brace_marks_ex` | | | | | | |
| G106 | Parser | `document_text_byte_count_line_column_open_index_close_index_item_flags_out_structure` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t open_index, size_t close_index, unsigned item_flags, c.LmP0Structure@@ out_structure` | `int` | 1 | 2 | - |
| | методы: `parse_group` | | | | | | |
| G107 | Parser | `document_text_byte_count_line_column_out_is_mix` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, int@ out_is_mix` | `int` | 1 | 2 | - |
| | методы: `line_is_standalone_mix_run` | | | | | | |
| G108 | Parser | `document_text_byte_count_line_column_out_prefix_start_out_prefix_end_out_anchor` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ out_prefix_start, size_t@ out_prefix_end, size_t@ out_anchor` | `int` | 1 | 2 | - |
| | методы: `scan_leading_mix_prefix` | | | | | | |
| G109 | Parser | `document_text_byte_count_open_index_line_base_column_close_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t open_index, size_t line, size_t base_column, size_t@ close_index` | `int` | 2 | 2 | - |
| | методы: `find_matching_paren`, `find_matching_bracket` | | | | | | |
| G110 | Parser | `document_text_byte_count_open_index_line_column_after_close_out` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t open_index, size_t line, size_t column, size_t@ after, size_t@ close_out` | `int` | 1 | 2 | - |
| | методы: `counter_after` | | | | | | |
| G111 | Parser | `document_text_byte_count_start_index_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t start, size_t index, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `joined_dot_refused` | | | | | | |
| G112 | Parser | `document_text_byte_count_start_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t start, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `surface_tail_refused` | | | | | | |
| G113 | Parser | `document_text_end_index_start_allow_signed_number_line_column_piece_end` | `c.LmP0Document@ document, const: char@ text, size_t end_index, size_t start, int allow_signed_number, size_t line, size_t column, size_t@ piece_end` | `int` | 1 | 2 | - |
| | методы: `compact_piece` | | | | | | |
| G114 | Parser | `document_to_const_ref_LmP0Diagnostic` | `const: c.LmP0Document@ document` | `const: c.LmP0Diagnostic@` | 1 | 2,4a | - |
| | методы: `document_diagnostic` | | | | | | |
| G115 | Parser | `document_to_const_ref_LmP0Node` | `const: c.LmP0Document@ document` | `const: c.LmP0Node@` | 1 | 2,4a | - |
| | методы: `document_root` | | | | | | |
| G116 | Parser | `document_to_ref_LmP0IndentStack` | `c.LmP0Document@ document` | `c.LmP0IndentStack@` | 1 | 2,4a | - |
| | методы: `indent_stack_new` | | | | | | |
| G117 | Parser | `document_to_ref_LmP0Node` | `c.LmP0Document@ document` | `c.LmP0Node@` | 1 | 2,4a | - |
| | методы: `document_mutable_root` | | | | | | |
| G118 | Parser | `document_to_ref_LmP0StreamState` | `c.LmP0Document@ document` | `c.LmP0StreamState@` | 1 | 2,4a | - |
| | методы: `stream_state_new` | | | | | | |
| G119 | Parser | `document_to_ref_char` | `const: c.LmP0Document@ document` | `char@` | 1 | 2,4a | - |
| | методы: `dump_alloc` | | | | | | |
| G120 | Parser | `document_token_at_next_at` | `c.LmP0Document@ document, size_t token_at, size_t next_at` | — | 1 | 2 | - |
| | методы: `probe_resume` | | | | | | |
| G121 | Parser | `document_token_pointer_next_pointer` | `c.LmP0Document@ document, const: char@ token_pointer, const: char@ next_pointer` | — | 1 | 2 | - |
| | методы: `probe_return` | | | | | | |
| G122 | Parser | `dump` | `c.LmP0Dump@ dump` | — | 1 | 2 | - |
| | методы: `dump_delete` | | | | | | |
| G123 | Parser | `dump_extra` | `c.LmP0Dump@ dump, size_t extra` | `int` | 1 | 2 | - |
| | методы: `dump_reserve` | | | | | | |
| G124 | Parser | `dump_field_count` | `c.LmP0Dump@ dump, size_t field_count` | — | 1 | 2 | - |
| | методы: `dump_append_field_count_line` | | | | | | |
| G125 | Parser | `dump_indent_ref_LmP0Dump_size_t` | `c.LmP0Dump@ dump, size_t indent` | — | 1 | 2,8 | - |
| | методы: `dump_indent` | | | | | | |
| G126 | Parser | `dump_p0_node_indent` | `c.LmP0Dump@ dump, const: c.LmP0Node@ p0_node, size_t indent` | — | 1 | 2 | - |
| | методы: `dump_node` | | | | | | |
| G127 | Parser | `dump_stack` | `c.LmP0Dump@ dump, c.LmOwnPtrStack@ stack` | — | 1 | 2 | - |
| | методы: `dump_run` | | | | | | |
| G128 | Parser | `dump_text_byte_count` | `c.LmP0Dump@ dump, const: char@ text, size_t byte_count` | — | 1 | 2 | - |
| | методы: `dump_append` | | | | | | |
| G129 | Parser | `dump_text_const_ref_LmP0Text` | `c.LmP0Dump@ dump, const: c.LmP0Text@ text` | — | 1 | 2,4b | - |
| | методы: `dump_text` | | | | | | |
| G130 | Parser | `dump_text_const_ref_char` | `c.LmP0Dump@ dump, const: char@ text` | — | 1 | 2,4b | - |
| | методы: `dump_append_cstr` | | | | | | |
| G131 | Parser | `dump_to_ref_char` | `c.LmP0Dump@ dump` | `char@` | 1 | 2,4a | - |
| | методы: `dump_take_data` | | | | | | |
| G132 | Parser | `dump_value` | `c.LmP0Dump@ dump, size_t value` | — | 1 | 2 | - |
| | методы: `dump_append_size` | | | | | | |
| G133 | Parser | `event` | `c.LmP0StreamEvent@ event` | — | 1 | 2 | - |
| | методы: `stream_event_delete` | | | | | | |
| G134 | Parser | `event_to_int` | `const: c.LmP0StreamEvent@ event` | `int` | 2 | 2,4a | - |
| | методы: `stream_event_is_tail_cutter`, `disabled_event_is_tail_cutter` | | | | | | |
| G135 | Parser | `event_to_ref_LmP0StreamEvent` | `const: c.LmP0StreamEvent@ event` | `c.LmP0StreamEvent@` | 1 | 2,4a | - |
| | методы: `stream_event_new_copy` | | | | | | |
| G136 | Parser | `field_to_int` | `const: c.LmP0Field@ field` | `int` | 1 | 2,4a | - |
| | методы: `lower_types_field_live` | | | | | | |
| G137 | Parser | `field_to_ref_LmP0Field` | `c.LmP0Field@ field` | `c.LmP0Field@` | 1 | 2,4a | - |
| | методы: `lower_types_first_live` | | | | | | |
| G138 | Parser | `frame_to_const_ref_LmP0Structure` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `frame_body` | | | | | | |
| G139 | Parser | `frame_to_const_ref_LmP0Text` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `frame_head` | | | | | | |
| G140 | Parser | `frame_to_const_ref_LmP0Trailer` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Trailer@` | 1 | 2,4a | - |
| | методы: `frame_trailer` | | | | | | |
| G141 | Parser | `frame_to_int` | `const: c.LmP0Frame@ frame` | `int` | 2 | 2,4a | - |
| | методы: `colon_frame_empty`, `end_closes_empty_colon` | | | | | | |
| G142 | Parser | `indent_column_dot_level_base_indent_column_base_dot_level` | `size_t indent_column, size_t dot_level, size_t base_indent_column, size_t base_dot_level` | `int` | 1 | 2 | - |
| | методы: `layout_prefix_is_deeper` | | | | | | |
| G143 | Parser | `kind` | `c.LmP0NodeKind kind` | `const: char@` | 1 | 2 | - |
| | методы: `node_kind_class_name` | | | | | | |
| G144 | Parser | `m` | `c.LmP0DisabledScan@ m` | — | 1 | 2 | - |
| | методы: `disabled_scan_close` | | | | | | |
| G145 | Parser | `object` | `@ object` | — | 4 | 2 | - |
| | методы: `indent_stack_free_any`, `field_parse_loop_frame_delete_any`, `stack_free_any`, `pending_mix_free_any` | | | | | | |
| G146 | Parser | `p0_node` | `c.LmP0Node@ p0_node` | — | 2 | 2 | - |
| | методы: `free_node`, `close_empty_by_end_in_node` | | | | | | |
| G147 | Parser | `p0_node_const_ref_LmP0Node_to_int` | `const: c.LmP0Node@ p0_node` | `int` | 3 | 2,4a,4b | - |
| | методы: `field_expects_next`, `lower_types_live`, `lower_types_part` | | | | | | |
| G148 | Parser | `p0_node_name_const_ref_LmP0Text_to_int` | `const: c.LmP0Node@ p0_node, const: c.LmP0Text@ name` | `int` | 1 | 2,4a,4b | - |
| | методы: `atom_names` | | | | | | |
| G149 | Parser | `p0_node_name_const_ref_char_to_int` | `const: c.LmP0Node@ p0_node, const: char@ name` | `int` | 1 | 2,4a,4b | - |
| | методы: `node_head_is` | | | | | | |
| G150 | Parser | `p0_node_ref_LmP0Node_to_int` | `c.LmP0Node@ p0_node` | `int` | 2 | 2,4a,4b | - |
| | методы: `active_node`, `node_keeps_source_child_level` | | | | | | |
| G151 | Parser | `p0_node_to_const_ref_LmP0Frame` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Frame@` | 1 | 2,4a | - |
| | методы: `node_frame` | | | | | | |
| G152 | Parser | `p0_node_to_const_ref_LmP0Structure` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `node_structure` | | | | | | |
| G153 | Parser | `p0_node_to_const_ref_LmP0Text` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `node_atom` | | | | | | |
| G154 | Parser | `p0_node_to_ref_LmP0Field` | `const: c.LmP0Node@ p0_node` | `c.LmP0Field@` | 1 | 2,4a | - |
| | методы: `lower_types_slot` | | | | | | |
| G155 | Parser | `p0_node_to_ref_LmP0Structure` | `c.LmP0Node@ p0_node` | `c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `node_child_structure` | | | | | | |
| G156 | Parser | `p0_node_to_ref_ref_LmP0Trailer` | `c.LmP0Node@ p0_node` | `c.LmP0Trailer@@` | 1 | 2,4a | - |
| | методы: `node_trailer_slot` | | | | | | |
| G157 | Parser | `p0_node_wanted` | `c.LmP0Node@ p0_node, char wanted` | `int` | 1 | 2 | - |
| | методы: `node_is_mark` | | | | | | |
| G158 | Parser | `parse_stack_indent_stack_indent_stack_owned` | `c.LmOwnPtrStack@@ parse_stack, c.LmP0IndentStack@@ indent_stack, int@ indent_stack_owned` | `int` | 1 | 2 | - |
| | методы: `field_parse_fail` | | | | | | |
| G159 | Parser | `path_extension` | `const: char@ path, const: char@ extension` | `int` | 1 | 2 | - |
| | методы: `path_has_extension` | | | | | | |
| G160 | Parser | `path_out_document` | `const: char@ path, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_file` | | | | | | |
| G161 | Parser | `path_probe_out_document` | `const: char@ path, c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_file_observed` | | | | | | |
| G162 | Parser | `pending_ref_LmP0PendingDelimiter` | `c.LmP0PendingDelimiter@ pending` | — | 2 | 2,4b | - |
| | методы: `pending_delimiter_clear`, `pending_delimiter_delete` | | | | | | |
| G163 | Parser | `pending_ref_LmP0PendingMix` | `c.LmP0PendingMix@ pending` | — | 2 | 2,4b | - |
| | методы: `pending_mix_free`, `pending_mix_delete` | | | | | | |
| G164 | Parser | `phase` | `int phase` | `c.LmP0PostprocessFrame@` | 1 | 2 | - |
| | методы: `postprocess_frame_new` | | | | | | |
| G165 | Parser | `phase_indent` | `int phase, size_t indent` | `c.LmP0DumpFrame@` | 1 | 2 | - |
| | методы: `dump_frame_new` | | | | | | |
| G166 | Parser | `positions_value` | `c.LmP0IndentStack@ positions, size_t value` | `int` | 1 | 2 | - |
| | методы: `positions_push` | | | | | | |
| G167 | Parser | `probe` | `c.LmP0BoundaryProbe@ probe` | `c.LmP0Document@` | 1 | 2 | - |
| | методы: `document_new` | | | | | | |
| G168 | Parser | `probe_out_document` | `c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_begin` | | | | | | |
| G169 | Parser | `ptr` | `@ ptr` | — | 1 | 2 | - |
| | методы: `free` | | | | | | |
| G170 | Parser | `ref_LmOwnPtrStack` | — | `c.LmOwnPtrStack@` | 2 | 5 | - |
| | методы: `postprocess_stack_new`, `dump_stack_new` | | | | | | |
| G171 | Parser | `ref_LmP0Dump` | — | `c.LmP0Dump@` | 1 | 5 | - |
| | методы: `dump_new` | | | | | | |
| G172 | Parser | `ref_LmP0IndentStack` | — | `c.LmP0IndentStack@` | 1 | 5 | - |
| | методы: `indent_stack_new_empty` | | | | | | |
| G173 | Parser | `ref_LmP0PendingDelimiter` | — | `c.LmP0PendingDelimiter@` | 1 | 5 | - |
| | методы: `pending_delimiter_new` | | | | | | |
| G174 | Parser | `ref_LmP0PendingMix` | — | `c.LmP0PendingMix@` | 1 | 5 | - |
| | методы: `pending_mix_new` | | | | | | |
| G175 | Parser | `ref_LmP0Stack` | — | `c.LmP0Stack@` | 1 | 5 | - |
| | методы: `stack_new` | | | | | | |
| G176 | Parser | `ref_LmP0StreamEvent` | — | `c.LmP0StreamEvent@` | 1 | 5 | - |
| | методы: `stream_event_new` | | | | | | |
| G177 | Parser | `ref_LmP0Text` | — | `c.LmP0Text@` | 1 | 5 | - |
| | методы: `text_ref_new_empty` | | | | | | |
| G178 | Parser | `role` | `c.LmP0TrailerRole role` | `int` | 1 | 2 | - |
| | методы: `trailer_role_is_tail_cutter` | | | | | | |
| G179 | Parser | `role_target` | `c.LmP0TrailerRole role, const: c.LmP0Node@ target` | `int` | 1 | 2 | - |
| | методы: `trailer_role_accepts_target` | | | | | | |
| G180 | Parser | `scan` | `c.LmP0LayoutScan@ scan` | — | 1 | 2 | - |
| | методы: `layout_c_quoted_ends` | | | | | | |
| G181 | Parser | `scan_kind_line_start_line` | `c.LmP0FenceScan@ scan, int kind, size_t line_start, size_t line` | — | 1 | 2 | - |
| | методы: `fence_scan_start` | | | | | | |
| G182 | Parser | `source_byte_count` | `const: char@ source, size_t byte_count` | `size_t` | 1 | 2 | - |
| | методы: `single_line_from` | | | | | | |
| G183 | Parser | `source_byte_count_incomplete_scan` | `const: char@ source, size_t byte_count, int incomplete, c.LmP0LayoutScan@ scan` | `int` | 1 | 2 | - |
| | методы: `prefix_scan_step` | | | | | | |
| G184 | Parser | `source_byte_count_incomplete_scan_from` | `const: char@ source, size_t byte_count, int incomplete, c.LmP0LayoutScan@ scan, size_t from` | `int` | 1 | 2 | - |
| | методы: `layout_scan_prefix` | | | | | | |
| G185 | Parser | `source_byte_count_index_incomplete` | `const: char@ source, size_t byte_count, size_t index, int incomplete` | `int` | 1 | 2 | - |
| | методы: `break_provisional` | | | | | | |
| G186 | Parser | `source_byte_count_line_start_line_end_offset_line` | `const: char@ source, size_t byte_count, size_t line_start, size_t line_end, size_t@ offset, size_t@ line` | — | 1 | 2 | - |
| | методы: `advance_layout_line` | | | | | | |
| G187 | Parser | `source_byte_count_scan_start_has_prefix_prefix_indent_prefix_dots` | `const: char@ source, size_t byte_count, c.LmP0LayoutScan@ scan, size_t start, int has_prefix, size_t prefix_indent, size_t prefix_dots` | — | 1 | 2 | - |
| | методы: `layout_scan_start` | | | | | | |
| G188 | Parser | `source_byte_count_start` | `const: char@ source, size_t byte_count, size_t start` | `size_t` | 2 | 2 | - |
| | методы: `find_physical_line_end`, `find_layout_line_end` | | | | | | |
| G189 | Parser | `source_byte_count_start_has_prefix_prefix_indent_prefix_dots` | `const: char@ source, size_t byte_count, size_t start, int has_prefix, size_t prefix_indent, size_t prefix_dots` | `size_t` | 1 | 2 | - |
| | методы: `find_layout_line_end_from` | | | | | | |
| G190 | Parser | `source_byte_count_start_out_offset_out_indent_column_out_dot_level` | `const: char@ source, size_t byte_count, size_t start, size_t@ out_offset, size_t@ out_indent_column, size_t@ out_dot_level` | — | 1 | 2 | - |
| | методы: `scan_layout_prefix` | | | | | | |
| G191 | Parser | `source_line_start_line_end_eq_count` | `const: char@ source, size_t line_start, size_t line_end, size_t eq_count` | `int` | 1 | 2 | - |
| | методы: `match_block_string_fence_line` | | | | | | |
| G192 | Parser | `source_line_start_line_end_star_count` | `const: char@ source, size_t line_start, size_t line_end, size_t star_count` | `int` | 1 | 2 | - |
| | методы: `match_raw_comment_fence_line` | | | | | | |
| G193 | Parser | `source_out_document` | `const: char@ source, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_string` | | | | | | |
| G194 | Parser | `source_source_length` | `const: char@ source, size_t source_length` | `int` | 1 | 2 | - |
| | методы: `source_has_question` | | | | | | |
| G195 | Parser | `source_source_length_out_document` | `const: char@ source, size_t source_length, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_bytes` | | | | | | |
| G196 | Parser | `source_source_length_probe_out_document` | `const: char@ source, size_t source_length, c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_bytes_observed` | | | | | | |
| G197 | Parser | `source_start_limit_index_out_offset_out_column` | `const: char@ source, size_t start, size_t limit_index, size_t@ out_offset, size_t@ out_column` | — | 1 | 2 | - |
| | методы: `scan_indent_column` | | | | | | |
| G198 | Parser | `source_start_limit_index_to_int` | `const: char@ source, size_t start, size_t limit_index` | `int` | 1 | 2,4a | - |
| | методы: `line_rest_is_horizontal_space` | | | | | | |
| G199 | Parser | `source_start_limit_index_to_size_t` | `const: char@ source, size_t start, size_t limit_index` | `size_t` | 2 | 2,4a | - |
| | методы: `visual_column_between`, `count_line_breaks` | | | | | | |
| G200 | Parser | `stack_event_level` | `c.LmP0Stack@ stack, size_t event_level` | `size_t` | 1 | 2 | - |
| | методы: `stack_collapse_soft_to_event` | | | | | | |
| G201 | Parser | `stack_frame_ref_LmP0DumpFrame_to_int` | `c.LmOwnPtrStack@ stack, c.LmP0DumpFrame@ frame` | `int` | 1 | 2,4a,4b | - |
| | методы: `dump_push_frame` | | | | | | |
| G202 | Parser | `stack_frame_ref_LmP0PostprocessFrame_to_int` | `c.LmOwnPtrStack@ stack, c.LmP0PostprocessFrame@ frame` | `int` | 1 | 2,4a,4b | - |
| | методы: `postprocess_push_frame` | | | | | | |
| G203 | Parser | `stack_level` | `c.LmP0Stack@ stack, size_t level` | — | 1 | 2 | - |
| | методы: `stack_truncate_deeper` | | | | | | |
| G204 | Parser | `stack_level_to_int` | `const: c.LmP0Stack@ stack, size_t level` | `int` | 1 | 2,4a | - |
| | методы: `stack_level_is_trailer_body` | | | | | | |
| G205 | Parser | `stack_p0_node` | `c.LmOwnPtrStack@ stack, c.LmP0Node@ p0_node` | `int` | 2 | 2 | - |
| | методы: `postprocess_push_node`, `postprocess_push_frame_wrap` | | | | | | |
| G206 | Parser | `stack_p0_node_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Node@ p0_node, size_t indent` | `int` | 1 | 2 | - |
| | методы: `dump_push_node` | | | | | | |
| G207 | Parser | `stack_pending` | `const: c.LmP0Stack@ stack, const: c.LmP0PendingDelimiter@ pending` | `size_t` | 1 | 2 | - |
| | методы: `stream_block_string_level` | | | | | | |
| G208 | Parser | `stack_ref_LmOwnPtrStack` | `c.LmOwnPtrStack@ stack` | — | 1 | 2,4b | - |
| | методы: `field_parse_loop_stack_delete` | | | | | | |
| G209 | Parser | `stack_ref_LmP0IndentStack` | `c.LmP0IndentStack@ stack` | — | 2 | 2,4b | - |
| | методы: `indent_stack_free`, `indent_stack_delete` | | | | | | |
| G210 | Parser | `stack_ref_LmP0Stack` | `c.LmP0Stack@ stack` | — | 2 | 2,4b | - |
| | методы: `stack_free`, `stack_delete` | | | | | | |
| G211 | Parser | `stack_ref_ref_LmOwnPtrStack` | `c.LmOwnPtrStack@@ stack` | — | 2 | 2,4b | - |
| | методы: `postprocess_stack_delete`, `dump_stack_delete` | | | | | | |
| G212 | Parser | `stack_structure` | `c.LmOwnPtrStack@ stack, c.LmP0Structure@ structure` | `int` | 1 | 2 | - |
| | методы: `postprocess_push_structure` | | | | | | |
| G213 | Parser | `stack_structure_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Structure@ structure, size_t indent` | `int` | 1 | 2 | - |
| | методы: `dump_push_structure` | | | | | | |
| G214 | Parser | `stack_to_size_t` | `const: c.LmP0Stack@ stack` | `size_t` | 1 | 2,4a | - |
| | методы: `stack_top_level` | | | | | | |
| G215 | Parser | `stack_trailer` | `c.LmOwnPtrStack@ stack, c.LmP0Trailer@ trailer` | `int` | 1 | 2 | - |
| | методы: `postprocess_push_trailer` | | | | | | |
| G216 | Parser | `stack_trailer_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Trailer@ trailer, size_t indent` | `int` | 1 | 2 | - |
| | методы: `dump_push_trailer` | | | | | | |
| G217 | Parser | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `c.LmP0StreamState@ state, size_t@ offset, size_t@ line, c.LmP0IndentStack@@ indent_stack, c.LmP0Stack@@ stack, c.LmP0PendingDelimiter@@ pending, c.LmP0PendingMix@@ pending_mix, c.LmP0StreamEvent@@ event, int@ has_last_physical_level, int@ group_base_set, size_t@ last_physical_level` | — | 1 | 2 | - |
| | методы: `parse_stream_load` | | | | | | |
| G218 | Parser | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level_answer` | `c.LmP0StreamState@ state, size_t offset, size_t line, c.LmP0IndentStack@ indent_stack, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, c.LmP0PendingMix@ pending_mix, c.LmP0StreamEvent@ event, int has_last_physical_level, int group_base_set, size_t last_physical_level, int answer` | `int` | 1 | 2 | - |
| | методы: `parse_stream_leave` | | | | | | |
| G219 | Parser | `state_ref_LmP0DisabledState` | `c.LmP0DisabledState@ state` | — | 1 | 2,4b | - |
| | методы: `disabled_state_delete` | | | | | | |
| G220 | Parser | `state_ref_LmP0StreamState` | `c.LmP0StreamState@ state` | — | 1 | 2,4b | - |
| | методы: `stream_state_delete` | | | | | | |
| G221 | Parser | `structure` | `c.LmP0Structure@ structure` | — | 3 | 2 | - |
| | методы: `mark_document_fields`, `structure_recount`, `close_empty_by_end_in_structure` | | | | | | |
| G222 | Parser | `structure_after_read` | `c.LmP0Structure@ structure, c.LmP0Field@ after, c.LmP0Structure@ read` | `int` | 1 | 2 | - |
| | методы: `lower_types_splice` | | | | | | |
| G223 | Parser | `structure_field` | `c.LmP0Structure@ structure, c.LmP0Field@ field` | — | 1 | 2 | - |
| | методы: `link_field` | | | | | | |
| G224 | Parser | `structure_to_const_ref_LmP0Trailer` | `const: c.LmP0Structure@ structure` | `const: c.LmP0Trailer@` | 1 | 2,4a | - |
| | методы: `structure_trailer` | | | | | | |
| G225 | Parser | `structure_to_int` | `c.LmP0Structure@ structure` | `int` | 1 | 2,4a | - |
| | методы: `pending_conditionals` | | | | | | |
| G226 | Parser | `structure_to_ref_LmP0Node` | `c.LmP0Structure@ structure` | `c.LmP0Node@` | 1 | 2,4a | - |
| | методы: `structure_last_colon_frame` | | | | | | |
| G227 | Parser | `target` | `const: c.LmP0Node@ target` | `int` | 2 | 2 | - |
| | методы: `head_is_call`, `return_closes_declaration` | | | | | | |
| G228 | Parser | `text` | `c.LmP0Text@ text` | — | 1 | 2 | - |
| | методы: `text_ref_delete` | | | | | | |
| G229 | Parser | `text_byte_count` | `const: char@@ text, size_t@ byte_count` | — | 2 | 2 | - |
| | методы: `trim_right`, `trim_trailing_line_comment` | | | | | | |
| G230 | Parser | `text_byte_count_index_base_line_base_column_out_line_out_column` | `const: char@ text, size_t byte_count, size_t index, size_t base_line, size_t base_column, size_t@ out_line, size_t@ out_column` | — | 1 | 2 | - |
| | методы: `position_in_slice` | | | | | | |
| G231 | Parser | `text_byte_count_index_to_int` | `const: char@ text, size_t byte_count, size_t index` | `int` | 2 | 2,4a | - |
| | методы: `dot_operator_at`, `dot_boundary_at` | | | | | | |
| G232 | Parser | `text_byte_count_index_to_size_t` | `const: char@ text, size_t byte_count, size_t index` | `size_t` | 1 | 2,4a | - |
| | методы: `mark_skip_protected` | | | | | | |
| G233 | Parser | `text_byte_count_known` | `const: char@ text, size_t byte_count, size_t known` | `size_t` | 1 | 2 | - |
| | методы: `single_line_known` | | | | | | |
| G234 | Parser | `text_byte_count_line_column` | `const: char@ text, size_t byte_count, size_t line, size_t column` | `size_t` | 1 | 2 | - |
| | методы: `offset_from_line_column` | | | | | | |
| G235 | Parser | `text_byte_count_name_allow_bare` | `const: char@ text, size_t byte_count, const: char@ name, int allow_bare` | `int` | 1 | 2 | - |
| | методы: `text_has_prefix_name` | | | | | | |
| G236 | Parser | `text_byte_count_open_index_close_index_single_line_from` | `const: char@ text, size_t byte_count, size_t open_index, size_t close_index, size_t@ single_line_from` | `int` | 1 | 2 | - |
| | методы: `body_spans_lines` | | | | | | |
| G237 | Parser | `text_byte_count_out_dash_count` | `const: char@ text, size_t byte_count, size_t@ out_dash_count` | `c.LmP0DashFenceStatus` | 2 | 2 | - |
| | методы: `dash_fence_status`, `dash_fence_status_after_comment_trim` | | | | | | |
| G238 | Parser | `text_byte_count_start` | `const: char@ text, size_t byte_count, size_t start` | `size_t` | 1 | 2 | - |
| | методы: `skip_python_string_unchecked` | | | | | | |
| G239 | Parser | `text_byte_count_start_closed` | `const: char@ text, size_t byte_count, size_t start, int@ closed` | `size_t` | 1 | 2 | - |
| | методы: `scan_brace_mark_unchecked` | | | | | | |
| G240 | Parser | `text_byte_count_start_fence_char` | `const: char@ text, size_t byte_count, size_t start, char fence_char` | `size_t` | 1 | 2 | - |
| | методы: `skip_fence_block_unchecked` | | | | | | |
| G241 | Parser | `text_byte_count_start_index` | `const: char@ text, size_t byte_count, size_t start, size_t index` | `int` | 2 | 2 | - |
| | методы: `dot_ends_piece`, `depth_stop_at` | | | | | | |
| G242 | Parser | `text_byte_count_start_out_end` | `const: char@ text, size_t byte_count, size_t start, size_t@ out_end` | `int` | 1 | 2 | - |
| | методы: `find_python_string_end` | | | | | | |
| G243 | Parser | `text_byte_count_to_LmP0TrailerRole` | `const: char@ text, size_t byte_count` | `c.LmP0TrailerRole` | 2 | 2,4a | - |
| | методы: `trailer_role`, `legacy_trailer_role` | | | | | | |
| G244 | Parser | `text_byte_count_to_size_t` | `const: char@ text, size_t byte_count` | `size_t` | 1 | 2,4a | - |
| | методы: `count_characters` | | | | | | |
| G245 | Parser | `text_end_index_index` | `const: char@ text, size_t end_index, size_t index` | `int` | 1 | 2 | - |
| | методы: `level_dot_at` | | | | | | |
| G246 | Parser | `text_end_index_pos` | `const: char@ text, size_t end_index, size_t pos` | `int` | 1 | 2 | - |
| | методы: `type_base_follows` | | | | | | |
| G247 | Parser | `text_end_index_start_after` | `const: char@ text, size_t end_index, size_t start, size_t@ after` | `int` | 3 | 2 | - |
| | методы: `skip_exact`, `skip_bounded`, `empty_square_at` | | | | | | |
| G248 | Parser | `text_end_index_start_count` | `const: char@ text, size_t end_index, size_t start, size_t@ count` | `size_t` | 1 | 2 | - |
| | методы: `scan_suffix_run` | | | | | | |
| G249 | Parser | `text_head_size` | `const: char@ text, size_t head_size` | `int` | 1 | 2 | - |
| | методы: `head_is_simple_word` | | | | | | |
| G250 | Parser | `text_head_size_base_end_base_kind` | `const: char@ text, size_t head_size, size_t@ base_end, int@ base_kind` | `int` | 1 | 2 | - |
| | методы: `lower_types_head` | | | | | | |
| G251 | Parser | `text_head_size_base_end_count_kind` | `const: char@ text, size_t head_size, size_t@ base_end, size_t@ count, int@ kind` | `int` | 1 | 2 | - |
| | методы: `head_split` | | | | | | |
| G252 | Parser | `text_head_size_base_end_kind` | `const: char@ text, size_t head_size, size_t@ base_end, int@ kind` | `int` | 1 | 2 | - |
| | методы: `split_base` | | | | | | |
| G253 | Parser | `text_index` | `const: char@ text, size_t index` | `int` | 1 | 2 | - |
| | методы: `index_is_line_start` | | | | | | |
| G254 | Parser | `text_open_index_close_index` | `const: char@ text, size_t open_index, size_t close_index` | `int` | 1 | 2 | - |
| | методы: `index_has_deeper_event` | | | | | | |
| G255 | Parser | `trailer_to_const_ref_LmP0Structure` | `const: c.LmP0Trailer@ trailer` | `const: c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `trailer_body` | | | | | | |
| G256 | Parser | `trailer_to_const_ref_LmP0Text` | `const: c.LmP0Trailer@ trailer` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `trailer_spelling` | | | | | | |
| G257 | Parser | `trailer_to_int` | `const: c.LmP0Trailer@ trailer` | `int` | 1 | 2,4a | - |
| | методы: `colon_trailer_empty` | | | | | | |
| G258 | Parser | `value_char_to_int` | `char value` | `int` | 4 | 2,4a,4b | - |
| | методы: `is_word_byte`, `byte_ends_operand`, `is_depth_operator_byte`, `is_word_start_byte` | | | | | | |
| G259 | Parser | `value_ref_LmP0Node_to_int` | `c.LmP0Node@ value` | `int` | 1 | 2,4a,4b | - |
| | методы: `segment_standalone` | | | | | | |
| G260 | Scan | `character` | `char character` | `int` | 3 | 2 | - |
| | методы: `is_bare_identifier_start`, `is_bare_identifier_rest`, `is_hex_digit` | | | | | | |
| G261 | Scan | `text_end_index_quote_index` | `const: char@ text, size_t end_index, size_t quote_index` | `size_t` | 1 | 2 | - |
| | методы: `scan_c_quoted_token` | | | | | | |
| G262 | Scan | `text_end_index_start_allow_signed_number` | `const: char@ text, size_t end_index, size_t start, int allow_signed_number` | `size_t` | 1 | 2 | - |
| | методы: `scan_compact_atom_piece` | | | | | | |
| G263 | Scan | `text_end_index_start_out_end` | `const: char@ text, size_t end_index, size_t start, size_t@ out_end` | `int` | 1 | 2 | - |
| | методы: `scan_number_token` | | | | | | |
| G264 | Scan | `text_end_index_start_to_int` | `const: char@ text, size_t end_index, size_t start` | `int` | 3 | 2,4a | - |
| | методы: `starts_c_prefixed_quote`, `starts_c_surface_atom`, `surface_tail_is_empty` | | | | | | |
| G265 | Scan | `text_end_index_start_to_size_t` | `const: char@ text, size_t end_index, size_t start` | `size_t` | 6 | 2,4a | - |
| | методы: `scan_registry_compact_atom_piece`, `scan_c_char_token`, `scan_c_prefixed_quote_token`, `surface_prefix_length`, `scan_c_surface_atom`, `scan_c_surface_piece` | | | | | | |
| G266 | Scan | `value` | `char value` | `int` | 1 | 2 | - |
| | методы: `is_c_surface_top_boundary` | | | | | | |
| G267 | Text | `atom_out_payload` | `const: c.LmP0Text@ atom, c.LmP0Text@ out_payload` | `int` | 1 | 2 | - |
| | методы: `identifier_payload` | | | | | | |
| G268 | Text | `source_byte_count` | `const: char@ source, size_t byte_count` | `char@` | 1 | 2 | - |
| | методы: `copy_bytes` | | | | | | |
| G269 | Text | `source_byte_count_index` | `const: char@ source, size_t byte_count, size_t index` | `size_t` | 1 | 2 | - |
| | методы: `line_break_width_at` | | | | | | |
| G270 | Text | `text` | `c.LmP0Text@ text` | — | 1 | 2 | - |
| | методы: `text_view_delete` | | | | | | |
| G271 | Text | `text_byte_count_index` | `const: char@ text, size_t byte_count, size_t index` | `int` | 1 | 2 | - |
| | методы: `starts_python_string` | | | | | | |
| G272 | Text | `text_to_ref_LmP0Text` | `const: char@ text` | `c.LmP0Text@` | 2 | 2,4a | - |
| | методы: `text_view_new_cstr`, `text_from_cstr` | | | | | | |
| G273 | Text | `text_value` | `const: c.LmP0Text@ text, const: char@ value` | `int` | 1 | 2 | - |
| | методы: `text_equals` | | | | | | |
| G274 | Text | `value` | `char value` | `int` | 7 | 2 | - |
| | методы: `is_horizontal_space`, `is_line_break`, `is_field_space`, `is_field_separator`, `is_short_form_separator`, `is_quoted_token_boundary`, `is_decimal_digit` | | | | | | |
| G275 | Arena | `arena` | `c.LmOwnArena@ arena` | — | 2 | 2 | - |
| | методы: `arena_destroy`, `arena_freeze` | | | | | | |
| G276 | Arena | `arena_old_block_old_size_new_size` | `c.LmOwnArena@ arena, @ old_block, size_t old_size, size_t new_size` | `char@` | 1 | 2 | - |
| | методы: `arena_grow_bytes` | | | | | | |
| G277 | Arena | `arena_size` | `c.LmOwnArena@ arena, size_t size` | `@` | 1 | 2 | - |
| | методы: `arena_new_zero` | | | | | | |
| G278 | Arena | `arena_source_byte_count` | `c.LmOwnArena@ arena, const: char@ source, size_t byte_count` | `char@` | 1 | 2 | - |
| | методы: `arena_copy_bytes` | | | | | | |
| G279 | Arena | `arena_to_int` | `c.LmOwnArena@ arena` | `int` | 2 | 2,4a | - |
| | методы: `arena_init`, `tree_cut` | | | | | | |
| G280 | Arena | `target_source` | `c.LmOwnArena@ target, c.LmOwnArena@ source` | `int` | 1 | 2 | - |
| | методы: `arena_absorb` | | | | | | |
| G281 | Arena | `target_source_source_ptr_size_patch_slot` | `c.LmOwnArena@ target, c.LmOwnArena@ source, const: @ source_ptr, size_t size, const: @@ patch_slot` | `int` | 1 | 2 | - |
| | методы: `arena_add_lazy_edge` | | | | | | |
| G282 | Memory | `delete_item` | `c.LmOwnDelete delete_item` | `c.LmOwnPtrStack@` | 1 | 2 | - |
| | методы: `ptr_stack_new` | | | | | | |
| G283 | Memory | `int` | — | `int` | 1 | 5 | - |
| | методы: `should_fail` | | | | | | |
| G284 | Memory | `items_count_delete_item` | `@@ items, size_t count, c.LmOwnDelete delete_item` | — | 1 | 2 | - |
| | методы: `pointer_array_delete` | | | | | | |
| G285 | Memory | `object` | `@ object` | — | 1 | 2 | - |
| | методы: `delete_plain` | | | | | | |
| G286 | Memory | `object_destroy_fields` | `@ object, c.LmOwnDestroyFields destroy_fields` | — | 1 | 2 | - |
| | методы: `delete` | | | | | | |
| G287 | Memory | `object_size` | `@ object, size_t size` | `@` | 1 | 2 | - |
| | методы: `resize` | | | | | | |
| G288 | Memory | `size` | `size_t size` | `@` | 1 | 2 | - |
| | методы: `new_zero` | | | | | | |
| G289 | Memory | `source_byte_count` | `const: char@ source, size_t byte_count` | `char@` | 1 | 2 | - |
| | методы: `copy_bytes` | | | | | | |
| G290 | Memory | `stack` | `c.LmOwnPtrStack@ stack` | — | 2 | 2 | - |
| | методы: `ptr_stack_destroy`, `ptr_stack_delete` | | | | | | |
| G291 | Memory | `stack_const_ref_LmOwnPtrStack_to_ref` | `const: c.LmOwnPtrStack@ stack` | `@` | 1 | 2,4a,4b | - |
| | методы: `ptr_stack_top` | | | | | | |
| G292 | Memory | `stack_count` | `c.LmOwnPtrStack@ stack, size_t count` | — | 1 | 2 | - |
| | методы: `ptr_stack_truncate` | | | | | | |
| G293 | Memory | `stack_delete_item` | `c.LmOwnPtrStack@ stack, c.LmOwnDelete delete_item` | — | 1 | 2 | - |
| | методы: `ptr_stack_init` | | | | | | |
| G294 | Memory | `stack_index` | `const: c.LmOwnPtrStack@ stack, size_t index` | `@` | 1 | 2 | - |
| | методы: `ptr_stack_at` | | | | | | |
| G295 | Memory | `stack_item` | `c.LmOwnPtrStack@ stack, @ item` | `int` | 1 | 2 | - |
| | методы: `ptr_stack_push` | | | | | | |
| G296 | Memory | `stack_ref_LmOwnPtrStack_to_ref` | `c.LmOwnPtrStack@ stack` | `@` | 1 | 2,4a,4b | - |
| | методы: `ptr_stack_pop` | | | | | | |

## 7. Таблица определений (367)

Столбцы: файл, строка, вид, старое имя, метод (без префикса), корень, группа, имя группы, новый путь (`корень\группа\метод`), правила, открыто (◆ — открытая группа из раздела 3). Правила определения: 9 — метод; 2 или 5 — основа имени группы; 3 — слияние; 4a, 4b, 4q — переименование; 8 — правило 8.

| файл | строка | вид | старое имя | метод | корень | группа | имя группы | новый путь | правила | открыто |
|---|---|---|---|---|---|---|---|---|---|---|
| parser | 12 | fn | `lm_p0_document_init_owners` | `document_init_owners` | Parser | G042 | `document_ref_LmP0Document_to_int` | `Parser\document_ref_LmP0Document_to_int\document_init_owners` | 9,2,4a,4b,3 | - |
| parser | 43 | fn | `lm_p0_document_owners_belong_to_actor` | `document_owners_belong_to_actor` | Parser | G013 | `document_const_ref_LmP0Document_to_int` | `Parser\document_const_ref_LmP0Document_to_int\document_owners_belong_to_actor` | 9,2,4a,4b,4q | - |
| parser | 48 | sub | `lm_p0_document_destroy_owners` | `document_destroy_owners` | Parser | G004 | `document` | `Parser\document\document_destroy_owners` | 9,2,3 | - |
| parser | 69 | sub | `lm_p0_document_freeze_tree` | `document_freeze_tree` | Parser | G004 | `document` | `Parser\document\document_freeze_tree` | 9,2,3 | - |
| parser | 78 | fn | `lm_p0_trailer_role` | `trailer_role` | Parser | G243 | `text_byte_count_to_LmP0TrailerRole` | `Parser\text_byte_count_to_LmP0TrailerRole\trailer_role` | 9,2,4a,3 | - |
| parser | 85 | fn | `lm_p0_node_kind_class_name` | `node_kind_class_name` | Parser | G143 | `kind` | `Parser\kind\node_kind_class_name` | 9,2 | - |
| parser | 98 | sub | `lm_p0_indent_stack_free` | `indent_stack_free` | Parser | G209 | `stack_ref_LmP0IndentStack` | `Parser\stack_ref_LmP0IndentStack\indent_stack_free` | 9,2,4b,3 | - |
| parser | 106 | sub | `lm_p0_indent_stack_free_any` | `indent_stack_free_any` | Parser | G145 | `object` | `Parser\object\indent_stack_free_any` | 9,2,3 | - |
| parser | 113 | fn | `lm_p0_indent_stack_push` | `indent_stack_push` | Parser | G057 | `document_stack_column_line_source_column` | `Parser\document_stack_column_line_source_column\indent_stack_push` | 9,2 | - |
| parser | 136 | fn | `lm_p0_indent_stack_init` | `indent_stack_init` | Parser | G068 | `document_stack_ref_LmP0IndentStack_to_int` | `Parser\document_stack_ref_LmP0IndentStack_to_int\indent_stack_init` | 9,2,4a,4b | - |
| parser | 142 | fn | `lm_p0_indent_stack_new_empty` | `indent_stack_new_empty` | Parser | G172 | `ref_LmP0IndentStack` | `Parser\ref_LmP0IndentStack\indent_stack_new_empty` | 9,5 | - |
| parser | 147 | fn | `lm_p0_indent_stack_new` | `indent_stack_new` | Parser | G116 | `document_to_ref_LmP0IndentStack` | `Parser\document_to_ref_LmP0IndentStack\indent_stack_new` | 9,2,4a | - |
| parser | 160 | sub | `lm_p0_indent_stack_delete` | `indent_stack_delete` | Parser | G209 | `stack_ref_LmP0IndentStack` | `Parser\stack_ref_LmP0IndentStack\indent_stack_delete` | 9,2,4b,3 | - |
| parser | 165 | fn | `lm_p0_indent_stack_copy` | `indent_stack_copy` | Parser | G092 | `document_target_source_line_column` | `Parser\document_target_source_line_column\indent_stack_copy` | 9,2 | - |
| parser | 187 | fn | `lm_p0_indent_stack_clone` | `indent_stack_clone` | Parser | G053 | `document_source_line_column` | `Parser\document_source_line_column\indent_stack_clone` | 9,2 | - |
| parser | 200 | fn | `lm_p0_indent_tab_column` | `indent_tab_column` | Parser | G002 | `column` | `Parser\column\indent_tab_column` | 9,2 | - |
| parser | 205 | sub | `lm_p0_scan_indent_column` | `scan_indent_column` | Parser | G197 | `source_start_limit_index_out_offset_out_column` | `Parser\source_start_limit_index_out_offset_out_column\scan_indent_column` | 9,2 | - |
| parser | 224 | fn | `lm_p0_visual_column_between` | `visual_column_between` | Parser | G199 | `source_start_limit_index_to_size_t` | `Parser\source_start_limit_index_to_size_t\visual_column_between` | 9,2,4a,3 | - |
| parser | 252 | fn | `lm_p0_count_line_breaks` | `count_line_breaks` | Parser | G199 | `source_start_limit_index_to_size_t` | `Parser\source_start_limit_index_to_size_t\count_line_breaks` | 9,2,4a,3 | - |
| parser | 274 | fn | `lm_p0_single_line_from` | `single_line_from` | Parser | G182 | `source_byte_count` | `Parser\source_byte_count\single_line_from` | 9,2 | - |
| parser | 286 | fn | `lm_p0_single_line_known` | `single_line_known` | Parser | G233 | `text_byte_count_known` | `Parser\text_byte_count_known\single_line_known` | 9,2 | - |
| parser | 295 | fn | `lm_p0_body_spans_lines` | `body_spans_lines` | Parser | G236 | `text_byte_count_open_index_close_index_single_line_from` | `Parser\text_byte_count_open_index_close_index_single_line_from\body_spans_lines` | 9,2 | - |
| parser | 302 | sub | `lm_p0_position_in_slice` | `position_in_slice` | Parser | G230 | `text_byte_count_index_base_line_base_column_out_line_out_column` | `Parser\text_byte_count_index_base_line_base_column_out_line_out_column\position_in_slice` | 9,2 | - |
| parser | 328 | sub | `lm_p0_advance_layout_line` | `advance_layout_line` | Parser | G186 | `source_byte_count_line_start_line_end_offset_line` | `Parser\source_byte_count_line_start_line_end_offset_line\advance_layout_line` | 9,2 | - |
| parser | 344 | fn | `lm_p0_index_is_line_start` | `index_is_line_start` | Parser | G253 | `text_index` | `Parser\text_index\index_is_line_start` | 9,2 | - |
| parser | 351 | fn | `lm_p0_line_rest_is_horizontal_space` | `line_rest_is_horizontal_space` | Parser | G198 | `source_start_limit_index_to_int` | `Parser\source_start_limit_index_to_int\line_rest_is_horizontal_space` | 9,2,4a | - |
| parser | 363 | fn | `lm_p0_find_physical_line_end` | `find_physical_line_end` | Parser | G188 | `source_byte_count_start` | `Parser\source_byte_count_start\find_physical_line_end` | 9,2,3 | - |
| parser | 373 | fn | `lm_p0_text_has_prefix_name` | `text_has_prefix_name` | Parser | G235 | `text_byte_count_name_allow_bare` | `Parser\text_byte_count_name_allow_bare\text_has_prefix_name` | 9,2 | - |
| parser | 388 | fn | `lm_p0_legacy_trailer_role` | `legacy_trailer_role` | Parser | G243 | `text_byte_count_to_LmP0TrailerRole` | `Parser\text_byte_count_to_LmP0TrailerRole\legacy_trailer_role` | 9,2,4a,3 | - |
| parser | 399 | fn | `lm_p0_trailer_role_is_tail_cutter` | `trailer_role_is_tail_cutter` | Parser | G178 | `role` | `Parser\role\trailer_role_is_tail_cutter` | 9,2 | - |
| parser | 404 | fn | `lm_p0_node_head_is` | `node_head_is` | Parser | G149 | `p0_node_name_const_ref_char_to_int` | `Parser\p0_node_name_const_ref_char_to_int\node_head_is` | 9,2,4a,4b,4q | - |
| parser | 422 | fn | `lm_p0_is_word_byte` | `is_word_byte` | Parser | G258 | `value_char_to_int` | `Parser\value_char_to_int\is_word_byte` | 9,2,4a,4b,3 | - |
| parser | 429 | fn | `lm_p0_byte_ends_operand` | `byte_ends_operand` | Parser | G258 | `value_char_to_int` | `Parser\value_char_to_int\byte_ends_operand` | 9,2,4a,4b,3 | - |
| parser | 433 | fn | `lm_p0_skip_exact` | `skip_exact` | Parser | G247 | `text_end_index_start_after` | `Parser\text_end_index_start_after\skip_exact` | 9,2,3 | - |
| parser | 447 | fn | `lm_p0_skip_bounded` | `skip_bounded` | Parser | G247 | `text_end_index_start_after` | `Parser\text_end_index_start_after\skip_bounded` | 9,2,3 | - |
| parser | 482 | fn | `lm_p0_empty_square_at` | `empty_square_at` | Parser | G247 | `text_end_index_start_after` | `Parser\text_end_index_start_after\empty_square_at` | 9,2,3 | - |
| parser | 502 | fn | `lm_p0_scan_suffix_run` | `scan_suffix_run` | Parser | G248 | `text_end_index_start_count` | `Parser\text_end_index_start_count\scan_suffix_run` | 9,2 | - |
| parser | 519 | fn | `lm_p0_split_base` | `split_base` | Parser | G252 | `text_head_size_base_end_kind` | `Parser\text_head_size_base_end_kind\split_base` | 9,2 | - |
| parser | 573 | fn | `lm_p0_head_split` | `head_split` | Parser | G251 | `text_head_size_base_end_count_kind` | `Parser\text_head_size_base_end_count_kind\head_split` | 9,2 | - |
| parser | 583 | fn | `lm_p0_head_is_simple_word` | `head_is_simple_word` | Parser | G249 | `text_head_size` | `Parser\text_head_size\head_is_simple_word` | 9,2 | - |
| parser | 595 | fn | `lm_p0_head_is_call` | `head_is_call` | Parser | G227 | `target` | `Parser\target\head_is_call` | 9,2,3 | - |
| parser | 608 | fn | `lm_p0_return_closes_declaration` | `return_closes_declaration` | Parser | G227 | `target` | `Parser\target\return_closes_declaration` | 9,2,3 | - |
| parser | 621 | fn | `lm_p0_trailer_role_accepts_target` | `trailer_role_accepts_target` | Parser | G179 | `role_target` | `Parser\role_target\trailer_role_accepts_target` | 9,2 | - |
| parser | 640 | fn | `lm_p0_node_structure` | `node_structure` | Parser | G152 | `p0_node_to_const_ref_LmP0Structure` | `Parser\p0_node_to_const_ref_LmP0Structure\node_structure` | 9,2,4a,4q | - |
| parser | 647 | fn | `lm_p0_node_frame` | `node_frame` | Parser | G151 | `p0_node_to_const_ref_LmP0Frame` | `Parser\p0_node_to_const_ref_LmP0Frame\node_frame` | 9,2,4a,4q | - |
| parser | 654 | fn | `lm_p0_node_atom` | `node_atom` | Parser | G153 | `p0_node_to_const_ref_LmP0Text` | `Parser\p0_node_to_const_ref_LmP0Text\node_atom` | 9,2,4a,4q | - |
| parser | 661 | fn | `lm_p0_structure_trailer` | `structure_trailer` | Parser | G224 | `structure_to_const_ref_LmP0Trailer` | `Parser\structure_to_const_ref_LmP0Trailer\structure_trailer` | 9,2,4a,4q | - |
| parser | 668 | fn | `lm_p0_frame_head` | `frame_head` | Parser | G139 | `frame_to_const_ref_LmP0Text` | `Parser\frame_to_const_ref_LmP0Text\frame_head` | 9,2,4a,4q | - |
| parser | 675 | fn | `lm_p0_frame_body` | `frame_body` | Parser | G138 | `frame_to_const_ref_LmP0Structure` | `Parser\frame_to_const_ref_LmP0Structure\frame_body` | 9,2,4a,4q | - |
| parser | 682 | fn | `lm_p0_frame_trailer` | `frame_trailer` | Parser | G140 | `frame_to_const_ref_LmP0Trailer` | `Parser\frame_to_const_ref_LmP0Trailer\frame_trailer` | 9,2,4a,4q | - |
| parser | 689 | fn | `lm_p0_trailer_spelling` | `trailer_spelling` | Parser | G256 | `trailer_to_const_ref_LmP0Text` | `Parser\trailer_to_const_ref_LmP0Text\trailer_spelling` | 9,2,4a,4q | - |
| parser | 696 | fn | `lm_p0_trailer_body` | `trailer_body` | Parser | G255 | `trailer_to_const_ref_LmP0Structure` | `Parser\trailer_to_const_ref_LmP0Structure\trailer_body` | 9,2,4a,4q | - |
| parser | 703 | fn | `lm_p0_stream_event_is_tail_cutter` | `stream_event_is_tail_cutter` | Parser | G134 | `event_to_int` | `Parser\event_to_int\stream_event_is_tail_cutter` | 9,2,4a,3 | - |
| parser | 708 | fn | `lm_p0_find_python_string_end` | `find_python_string_end` | Parser | G242 | `text_byte_count_start_out_end` | `Parser\text_byte_count_start_out_end\find_python_string_end` | 9,2 | - |
| parser | 735 | fn | `lm_p0_skip_python_string_unchecked` | `skip_python_string_unchecked` | Parser | G238 | `text_byte_count_start` | `Parser\text_byte_count_start\skip_python_string_unchecked` | 9,2 | - |
| parser | 744 | fn | `lm_p0_level_dot_at` | `level_dot_at` | Parser | G245 | `text_end_index_index` | `Parser\text_end_index_index\level_dot_at` | 9,2 | - |
| parser | 761 | fn | `lm_p0_prefix_scan_step` | `prefix_scan_step` | Parser | G183 | `source_byte_count_incomplete_scan` | `Parser\source_byte_count_incomplete_scan\prefix_scan_step` | 9,2 | - |
| parser | 820 | fn | `lm_p0_layout_scan_prefix` | `layout_scan_prefix` | Parser | G184 | `source_byte_count_incomplete_scan_from` | `Parser\source_byte_count_incomplete_scan_from\layout_scan_prefix` | 9,2 | - |
| parser | 833 | sub | `lm_p0_scan_layout_prefix` | `scan_layout_prefix` | Parser | G190 | `source_byte_count_start_out_offset_out_indent_column_out_dot_level` | `Parser\source_byte_count_start_out_offset_out_indent_column_out_dot_level\scan_layout_prefix` | 9,2 | - |
| parser | 850 | fn | `lm_p0_break_provisional` | `break_provisional` | Parser | G185 | `source_byte_count_index_incomplete` | `Parser\source_byte_count_index_incomplete\break_provisional` | 9,2 | - |
| parser | 857 | fn | `lm_p0_layout_prefix_is_deeper` | `layout_prefix_is_deeper` | Parser | G142 | `indent_column_dot_level_base_indent_column_base_dot_level` | `Parser\indent_column_dot_level_base_indent_column_base_dot_level\layout_prefix_is_deeper` | 9,2 | - |
| parser | 864 | fn | `lm_p0_dash_fence_status` | `dash_fence_status` | Parser | G237 | `text_byte_count_out_dash_count` | `Parser\text_byte_count_out_dash_count\dash_fence_status` | 9,2,3 | - |
| parser | 899 | fn | `lm_p0_validate_dash_fence_line` | `validate_dash_fence_line` | Parser | G102 | `document_text_byte_count_line_column` | `Parser\document_text_byte_count_line_column\validate_dash_fence_line` | 9,2,3 | - |
| parser | 912 | fn | `lm_p0_match_block_string_fence_line` | `match_block_string_fence_line` | Parser | G191 | `source_line_start_line_end_eq_count` | `Parser\source_line_start_line_end_eq_count\match_block_string_fence_line` | 9,2 | - |
| parser | 934 | fn | `lm_p0_match_raw_comment_fence_line` | `match_raw_comment_fence_line` | Parser | G192 | `source_line_start_line_end_star_count` | `Parser\source_line_start_line_end_star_count\match_raw_comment_fence_line` | 9,2 | - |
| parser | 950 | sub | `lm_p0_dump_append_size` | `dump_append_size` | Parser | G132 | `dump_value` | `Parser\dump_value\dump_append_size` | 9,2 | - |
| parser | 966 | sub | `lm_p0_dump_append_field_count_line` | `dump_append_field_count_line` | Parser | G124 | `dump_field_count` | `Parser\dump_field_count\dump_append_field_count_line` | 9,2 | - |
| parser | 973 | fn | `lm_p0_text_ref_new_empty` | `text_ref_new_empty` | Parser | G177 | `ref_LmP0Text` | `Parser\ref_LmP0Text\text_ref_new_empty` | 9,5 | - |
| parser | 978 | sub | `lm_p0_text_ref_delete` | `text_ref_delete` | Parser | G228 | `text` | `Parser\text\text_ref_delete` | 9,2 | - |
| parser | 983 | fn | `lm_p0_document_register_lazy_text` | `document_register_lazy_text` | Parser | G049 | `document_source_byte_count_patch_slot_line_column` | `Parser\document_source_byte_count_patch_slot_line_column\document_register_lazy_text` | 9,2 | - |
| parser | 998 | fn | `lm_p0_new_text` | `new_text` | Parser | G045 | `document_source_byte_count_line_column` | `Parser\document_source_byte_count_line_column\new_text` | 9,2 | - |
| parser | 1020 | fn | `lm_p0_new_structure` | `new_structure` | Parser | G025 | `document_line_column_to_ref_LmP0Structure` | `Parser\document_line_column_to_ref_LmP0Structure\new_structure` | 9,2,4a | - |
| parser | 1030 | fn | `lm_p0_new_frame` | `new_frame` | Parser | G024 | `document_line_column_to_ref_LmP0Frame` | `Parser\document_line_column_to_ref_LmP0Frame\new_frame` | 9,2,4a | - |
| parser | 1046 | fn | `lm_p0_new_trailer` | `new_trailer` | Parser | G054 | `document_spelling_spelling_length_line_column` | `Parser\document_spelling_spelling_length_line_column\new_trailer` | 9,2 | - |
| parser | 1062 | sub | `lm_p0_set_diagnostic` | `set_diagnostic` | Parser | G012 | `document_code_line_column_message` | `Parser\document_code_line_column_message\set_diagnostic` | 9,2 | - |
| parser | 1075 | sub | `lm_p0_trim_right` | `trim_right` | Parser | G229 | `text_byte_count` | `Parser\text_byte_count\trim_right` | 9,2,3 | - |
| parser | 1082 | sub | `lm_p0_trim_trailing_line_comment` | `trim_trailing_line_comment` | Parser | G229 | `text_byte_count` | `Parser\text_byte_count\trim_trailing_line_comment` | 9,2,3 | - |
| parser | 1148 | fn | `lm_p0_indent_level_from_column` | `indent_level_from_column` | Parser | G058 | `document_stack_column_line_source_column_out_level` | `Parser\document_stack_column_line_source_column_out_level\indent_level_from_column` | 9,2 | - |
| parser | 1170 | fn | `lm_p0_skip_fence_block_unchecked` | `skip_fence_block_unchecked` | Parser | G240 | `text_byte_count_start_fence_char` | `Parser\text_byte_count_start_fence_char\skip_fence_block_unchecked` | 9,2 | - |
| parser | 1224 | fn | `lm_p0_find_layout_line_end` | `find_layout_line_end` | Parser | G188 | `source_byte_count_start` | `Parser\source_byte_count_start\find_layout_line_end` | 9,2,3 | - |
| parser | 1236 | sub | `lm_p0_layout_scan_start` | `layout_scan_start` | Parser | G187 | `source_byte_count_scan_start_has_prefix_prefix_indent_prefix_dots` | `Parser\source_byte_count_scan_start_has_prefix_prefix_indent_prefix_dots\layout_scan_start` | 9,2 | - |
| parser | 1266 | sub | `lm_p0_layout_c_quoted_ends` | `layout_c_quoted_ends` | Parser | G180 | `scan` | `Parser\scan\layout_c_quoted_ends` | 9,2 | - |
| parser | 1294 | fn | `lm_p0_layout_scan_run` | `layout_scan_run` | Parser | G050 | `document_source_byte_count_scan` | `Parser\document_source_byte_count_scan\layout_scan_run` | 9,2 | - |
| parser | 1662 | fn | `lm_p0_find_layout_line_end_from` | `find_layout_line_end_from` | Parser | G189 | `source_byte_count_start_has_prefix_prefix_indent_prefix_dots` | `Parser\source_byte_count_start_has_prefix_prefix_indent_prefix_dots\find_layout_line_end_from` | 9,2 | - |
| parser | 1676 | fn | `lm_p0_mark_skip_protected` | `mark_skip_protected` | Parser | G232 | `text_byte_count_index_to_size_t` | `Parser\text_byte_count_index_to_size_t\mark_skip_protected` | 9,2,4a | - |
| parser | 1734 | fn | `lm_p0_scan_brace_mark_unchecked` | `scan_brace_mark_unchecked` | Parser | G239 | `text_byte_count_start_closed` | `Parser\text_byte_count_start_closed\scan_brace_mark_unchecked` | 9,2 | - |
| parser | 1765 | fn | `lm_p0_skip_brace_mark_ex` | `skip_brace_mark_ex` | Parser | G083 | `document_structure_text_byte_count_index_line_column_record` | `Parser\document_structure_text_byte_count_index_line_column_record\skip_brace_mark_ex` | 9,2 | - |
| parser | 1786 | fn | `lm_p0_skip_brace_mark` | `skip_brace_mark` | Parser | G099 | `document_text_byte_count_index_line_column_ref_size_t_to_int` | `Parser\document_text_byte_count_index_line_column_ref_size_t_to_int\skip_brace_mark` | 9,2,4a,4b | - |
| parser | 1791 | fn | `lm_p0_consume_brace_mark` | `consume_brace_mark` | Parser | G082 | `document_structure_text_byte_count_index_line_column` | `Parser\document_structure_text_byte_count_index_line_column\consume_brace_mark` | 9,2 | - |
| parser | 1796 | fn | `lm_p0_skip_leading_brace_marks_ex` | `skip_leading_brace_marks_ex` | Parser | G105 | `document_text_byte_count_line_column_index_record` | `Parser\document_text_byte_count_line_column_index_record\skip_leading_brace_marks_ex` | 9,2 | - |
| parser | 1811 | fn | `lm_p0_skip_leading_brace_marks` | `skip_leading_brace_marks` | Parser | G104 | `document_text_byte_count_line_column_index` | `Parser\document_text_byte_count_line_column_index\skip_leading_brace_marks` | 9,2 | - |
| parser | 1816 | fn | `lm_p0_line_is_standalone_mix_run` | `line_is_standalone_mix_run` | Parser | G107 | `document_text_byte_count_line_column_out_is_mix` | `Parser\document_text_byte_count_line_column_out_is_mix\line_is_standalone_mix_run` | 9,2 | - |
| parser | 1845 | fn | `lm_p0_scan_leading_mix_prefix` | `scan_leading_mix_prefix` | Parser | G108 | `document_text_byte_count_line_column_out_prefix_start_out_prefix_end_out_anchor` | `Parser\document_text_byte_count_line_column_out_prefix_start_out_prefix_end_out_anchor\scan_leading_mix_prefix` | 9,2 | - |
| parser | 1887 | fn | `lm_p0_dash_fence_status_after_comment_trim` | `dash_fence_status_after_comment_trim` | Parser | G237 | `text_byte_count_out_dash_count` | `Parser\text_byte_count_out_dash_count\dash_fence_status_after_comment_trim` | 9,2,3 | - |
| parser | 1906 | sub | `lm_p0_fence_scan_start` | `fence_scan_start` | Parser | G181 | `scan_kind_line_start_line` | `Parser\scan_kind_line_start_line\fence_scan_start` | 9,2 | - |
| parser | 1919 | fn | `lm_p0_fence_scan_run` | `fence_scan_run` | Parser | G051 | `document_source_byte_count_scan_next_offset_next_line_event` | `Parser\document_source_byte_count_scan_next_offset_next_line_event\fence_scan_run` | 9,2 | - |
| parser | 2040 | fn | `lm_p0_scan_raw_comment_block` | `scan_raw_comment_block` | Parser | G048 | `document_source_byte_count_line_start_line_next_offset_next_line` | `Parser\document_source_byte_count_line_start_line_next_offset_next_line\scan_raw_comment_block` | 9,2 | - |
| parser | 2057 | fn | `lm_p0_scan_block_string_event` | `scan_block_string_event` | Parser | G047 | `document_source_byte_count_line_start_line_event_next_offset_next_line` | `Parser\document_source_byte_count_line_start_line_event_next_offset_next_line\scan_block_string_event` | 9,2 | - |
| parser | 2070 | fn | `lm_p0_new_node` | `new_node` | Parser | G019 | `document_kind` | `Parser\document_kind\new_node` | 9,2 | - |
| parser | 2107 | sub | `lm_p0_link_field` | `link_field` | Parser | G223 | `structure_field` | `Parser\structure_field\link_field` | 9,2 | - |
| parser | 2118 | fn | `lm_p0_append_field` | `append_field` | Parser | G079 | `document_structure_p0_node` | `Parser\document_structure_p0_node\append_field` | 9,2 | - |
| parser | 2143 | fn | `lm_p0_segment_standalone` | `segment_standalone` | Parser | G259 | `value_ref_LmP0Node_to_int` | `Parser\value_ref_LmP0Node_to_int\segment_standalone` | 9,2,4a,4b | - |
| parser | 2152 | fn | `lm_p0_group_segments` | `group_segments` | Parser | G074 | `document_structure` | `Parser\document_structure\group_segments` | 9,2,3 | - |
| parser | 2224 | fn | `lm_p0_pointer_source_offset` | `pointer_source_offset` | Parser | G039 | `document_pointer_out_offset` | `Parser\document_pointer_out_offset\pointer_source_offset` | 9,2 | - |
| parser | 2238 | fn | `lm_p0_offset_from_line_column` | `offset_from_line_column` | Parser | G234 | `text_byte_count_line_column` | `Parser\text_byte_count_line_column\offset_from_line_column` | 9,2 | - |
| parser | 2267 | sub | `lm_p0_copy_payload_diagnostic` | `copy_payload_diagnostic` | Parser | G035 | `document_payload_document_payload_offset` | `Parser\document_payload_document_payload_offset\copy_payload_diagnostic` | 9,2 | - |
| parser | 2282 | sub | `lm_p0_adjust_node_span_to_document` | `adjust_node_span_to_document` | Parser | G033 | `document_p0_node_base_offset_at_offset_at_line_at_column` | `Parser\document_p0_node_base_offset_at_offset_at_line_at_column\adjust_node_span_to_document` | 9,2 | - |
| parser | 2312 | sub | `lm_p0_adjust_structure_spans_to_document` | `adjust_structure_spans_to_document` | Parser | G077 | `document_structure_base_offset_at_offset_at_line_at_column` | `Parser\document_structure_base_offset_at_offset_at_line_at_column\adjust_structure_spans_to_document` | 9,2 | - |
| parser | 2324 | sub | `lm_p0_mark_document_fields` | `mark_document_fields` | Parser | G221 | `structure` | `Parser\structure\mark_document_fields` | 9,2,3 | - |
| parser | 2337 | fn | `lm_p0_nested_chain` | `nested_chain` | Parser | G029 | `document_nested_base_offset_base_line_base_column_quiet_out_structure` | `Parser\document_nested_base_offset_base_line_base_column_quiet_out_structure\nested_chain` | 9,2 | - |
| parser | 2374 | fn | `lm_p0_parse_nested` | `parse_nested` | Parser | G094 | `document_text_byte_count_base_line_base_column_group_group_item_flags_group_indent_group_dots_quiet_out_structure` | `Parser\document_text_byte_count_base_line_base_column_group_group_item_flags_group_indent_group_dots_quiet_out_structure\parse_nested` | 9,2 | - |
| parser | 2425 | sub | `lm_p0_group_open_prefix` | `group_open_prefix` | Parser | G010 | `document_bracket_out_indent_out_dots` | `Parser\document_bracket_out_indent_out_dots\group_open_prefix` | 9,2 | - |
| parser | 2449 | fn | `lm_p0_parse_group` | `parse_group` | Parser | G106 | `document_text_byte_count_line_column_open_index_close_index_item_flags_out_structure` | `Parser\document_text_byte_count_line_column_open_index_close_index_item_flags_out_structure\parse_group` | 9,2 | - |
| parser | 2460 | fn | `lm_p0_record_mix_mark` | `record_mix_mark` | Parser | G091 | `document_structure_text_byte_count_line_column_start_limit_index` | `Parser\document_structure_text_byte_count_line_column_start_limit_index\record_mix_mark` | 9,2 | - |
| parser | 2491 | fn | `lm_p0_count_characters` | `count_characters` | Parser | G244 | `text_byte_count_to_size_t` | `Parser\text_byte_count_to_size_t\count_characters` | 9,2,4a | - |
| parser | 2511 | fn | `lm_p0_record_string_mark` | `record_string_mark` | Parser | G008 | `document_atom_node_text_start_limit_index_span_line_span_column_atom_char` | `Parser\document_atom_node_text_start_limit_index_span_line_span_column_atom_char\record_string_mark` | 9,2 | - |
| parser | 2543 | fn | `lm_p0_positions_push` | `positions_push` | Parser | G166 | `positions_value` | `Parser\positions_value\positions_push` | 9,2 | - |
| parser | 2581 | fn | `lm_p0_scan_string_marks` | `scan_string_marks` | Parser | G007 | `document_atom_node_text_content_start_content_end_atom_start_atom_line_atom_column` | `Parser\document_atom_node_text_content_start_content_end_atom_start_atom_line_atom_column\scan_string_marks` | 9,2 | - |
| parser | 2664 | fn | `lm_p0_scan_quoted_atom_marks` | `scan_quoted_atom_marks` | Parser | G006 | `document_atom_node_text_byte_count_start_end_index` | `Parser\document_atom_node_text_byte_count_start_end_index\scan_quoted_atom_marks` | 9,2 | - |
| parser | 2684 | fn | `lm_p0_scan_c_char` | `scan_c_char` | Parser | G095 | `document_text_byte_count_index_line_base_column` | `Parser\document_text_byte_count_index_line_base_column\scan_c_char` | 9,2,3 | - |
| parser | 2698 | fn | `lm_p0_scan_c_prefixed_quote` | `scan_c_prefixed_quote` | Parser | G095 | `document_text_byte_count_index_line_base_column` | `Parser\document_text_byte_count_index_line_base_column\scan_c_prefixed_quote` | 9,2,3 | - |
| parser | 2712 | fn | `lm_p0_append_atom_slice` | `append_atom_slice` | Parser | G089 | `document_structure_text_byte_count_line_column_offset_start_end_index` | `Parser\document_structure_text_byte_count_line_column_offset_start_end_index\append_atom_slice` | 9,2 | - |
| parser | 2729 | fn | `lm_p0_append_positional_skip` | `append_positional_skip` | Parser | G086 | `document_structure_text_byte_count_line_column_offset_index` | `Parser\document_structure_text_byte_count_line_column_offset_index\append_positional_skip` | 9,2 | - |
| parser | 2748 | fn | `lm_p0_surface_tail_refused` | `surface_tail_refused` | Parser | G112 | `document_text_byte_count_start_line_column` | `Parser\document_text_byte_count_start_line_column\surface_tail_refused` | 9,2 | - |
| parser | 2758 | fn | `lm_p0_compact_piece` | `compact_piece` | Parser | G113 | `document_text_end_index_start_allow_signed_number_line_column_piece_end` | `Parser\document_text_end_index_start_allow_signed_number_line_column_piece_end\compact_piece` | 9,2 | - |
| parser | 2772 | fn | `lm_p0_index_has_deeper_event` | `index_has_deeper_event` | Parser | G254 | `text_open_index_close_index` | `Parser\text_open_index_close_index\index_has_deeper_event` | 9,2 | - |
| parser | 2815 | sub | `lm_p0_append_field_chain` | `append_field_chain` | Parser | G003 | `destination_source` | `Parser\destination_source\append_field_chain` | 9,2 | - |
| parser | 2828 | fn | `lm_p0_group_index_fields` | `group_index_fields` | Parser | G081 | `document_structure_separators` | `Parser\document_structure_separators\group_index_fields` | 9,2 | - |
| parser | 2865 | fn | `lm_p0_index_content` | `index_content` | Parser | G088 | `document_structure_text_byte_count_line_column_offset_open_index_close_index` | `Parser\document_structure_text_byte_count_line_column_offset_open_index_close_index\index_content` | 9,2,3 | - |
| parser | 2966 | fn | `lm_p0_append_prefix_group` | `append_prefix_group` | Parser | G088 | `document_structure_text_byte_count_line_column_offset_open_index_close_index` | `Parser\document_structure_text_byte_count_line_column_offset_open_index_close_index\append_prefix_group` | 9,2,3 | - |
| parser | 2989 | fn | `lm_p0_type_base_follows` | `type_base_follows` | Parser | G246 | `text_end_index_pos` | `Parser\text_end_index_pos\type_base_follows` | 9,2 | - |
| parser | 2999 | fn | `lm_p0_append_compact_atom_pieces` | `append_compact_atom_pieces` | Parser | G090 | `document_structure_text_byte_count_line_column_offset_start_end_index_implicit_address_base` | `Parser\document_structure_text_byte_count_line_column_offset_start_end_index_implicit_address_base\append_compact_atom_pieces` | 9,2 | - |
| parser | 3114 | sub | `lm_p0_free_node` | `free_node` | Parser | G146 | `p0_node` | `Parser\p0_node\free_node` | 9,2,3 | - |
| parser | 3119 | fn | `lm_p0_relaxed_level_from_column` | `relaxed_level_from_column` | Parser | G056 | `document_stack_column_base_level_line_source_column_out_level` | `Parser\document_stack_column_base_level_line_source_column_out_level\relaxed_level_from_column` | 9,2 | - |
| parser | 3165 | fn | `lm_p0_source_level_after_line_break` | `source_level_after_line_break` | Parser | G018 | `document_indent_stack_text_byte_count_index_line_column_base_level_content_index_out_level` | `Parser\document_indent_stack_text_byte_count_index_line_column_base_level_content_index_out_level\source_level_after_line_break` | 9,2 | - |
| parser | 3204 | fn | `lm_p0_skip_field_space` | `skip_field_space` | Parser | G016 | `document_indent_stack_structure_text_byte_count_index_line_column_flags_short_source_level_layout_base_level_current_source_level_stopped_by_source_level` | `Parser\document_indent_stack_structure_text_byte_count_index_line_column_flags_short_source_level_layout_base_level_current_source_level_stopped_by_source_level\skip_field_space` | 9,2 | - |
| parser | 3242 | fn | `lm_p0_scan_python_string` | `scan_python_string` | Parser | G095 | `document_text_byte_count_index_line_base_column` | `Parser\document_text_byte_count_index_line_base_column\scan_python_string` | 9,2,3 | - |
| parser | 3255 | fn | `lm_p0_scan_quoted` | `scan_quoted` | Parser | G101 | `document_text_byte_count_index_quote_line_base_column` | `Parser\document_text_byte_count_index_quote_line_base_column\scan_quoted` | 9,2 | - |
| parser | 3307 | fn | `lm_p0_require_quoted_token_boundary` | `require_quoted_token_boundary` | Parser | G100 | `document_text_byte_count_index_line_column_size_t_to_int` | `Parser\document_text_byte_count_index_line_column_size_t_to_int\require_quoted_token_boundary` | 9,2,4a,4b | - |
| parser | 3318 | fn | `lm_p0_find_matching_paren` | `find_matching_paren` | Parser | G109 | `document_text_byte_count_open_index_line_base_column_close_index` | `Parser\document_text_byte_count_open_index_line_base_column_close_index\find_matching_paren` | 9,2,3 | - |
| parser | 3372 | fn | `lm_p0_find_matching_bracket` | `find_matching_bracket` | Parser | G109 | `document_text_byte_count_open_index_line_base_column_close_index` | `Parser\document_text_byte_count_open_index_line_base_column_close_index\find_matching_bracket` | 9,2,3 | - |
| parser | 3435 | fn | `lm_p0_find_colon` | `find_colon` | Parser | G103 | `document_text_byte_count_line_column_colon_index` | `Parser\document_text_byte_count_line_column_colon_index\find_colon` | 9,2 | - |
| parser | 3509 | fn | `lm_p0_dot_operator_at` | `dot_operator_at` | Parser | G231 | `text_byte_count_index_to_int` | `Parser\text_byte_count_index_to_int\dot_operator_at` | 9,2,4a,3 | - |
| parser | 3519 | fn | `lm_p0_is_depth_operator_byte` | `is_depth_operator_byte` | Parser | G258 | `value_char_to_int` | `Parser\value_char_to_int\is_depth_operator_byte` | 9,2,4a,4b,3 | - |
| parser | 3529 | fn | `lm_p0_dot_boundary_at` | `dot_boundary_at` | Parser | G231 | `text_byte_count_index_to_int` | `Parser\text_byte_count_index_to_int\dot_boundary_at` | 9,2,4a,3 | - |
| parser | 3546 | fn | `lm_p0_active_node` | `active_node` | Parser | G150 | `p0_node_ref_LmP0Node_to_int` | `Parser\p0_node_ref_LmP0Node_to_int\active_node` | 9,2,4a,4b,3 | - |
| parser | 3560 | fn | `lm_p0_node_is_mark` | `node_is_mark` | Parser | G157 | `p0_node_wanted` | `Parser\p0_node_wanted\node_is_mark` | 9,2 | - |
| parser | 3573 | fn | `lm_p0_pending_conditionals` | `pending_conditionals` | Parser | G225 | `structure_to_int` | `Parser\structure_to_int\pending_conditionals` | 9,2,4a | - |
| parser | 3598 | fn | `lm_p0_is_word_start_byte` | `is_word_start_byte` | Parser | G258 | `value_char_to_int` | `Parser\value_char_to_int\is_word_start_byte` | 9,2,4a,4b,3 | - |
| parser | 3605 | fn | `lm_p0_dot_ends_piece` | `dot_ends_piece` | Parser | G241 | `text_byte_count_start_index` | `Parser\text_byte_count_start_index\dot_ends_piece` | 9,2,3 | - |
| parser | 3633 | fn | `lm_p0_depth_stop_at` | `depth_stop_at` | Parser | G241 | `text_byte_count_start_index` | `Parser\text_byte_count_start_index\depth_stop_at` | 9,2,3 | - |
| parser | 3645 | fn | `lm_p0_joined_dot_refused` | `joined_dot_refused` | Parser | G111 | `document_text_byte_count_start_index_line_column` | `Parser\document_text_byte_count_start_index_line_column\joined_dot_refused` | 9,2 | - |
| parser | 3659 | fn | `lm_p0_depth_designator` | `depth_designator` | Parser | G097 | `document_text_byte_count_index_line_column_out_end_out_canonical` | `Parser\document_text_byte_count_index_line_column_out_end_out_canonical\depth_designator` | 9,2 | - |
| parser | 3721 | fn | `lm_p0_counter_after` | `counter_after` | Parser | G110 | `document_text_byte_count_open_index_line_column_after_close_out` | `Parser\document_text_byte_count_open_index_line_column_after_close_out\counter_after` | 9,2 | - |
| parser | 3760 | fn | `lm_p0_scan_head` | `scan_head` | Parser | G098 | `document_text_byte_count_index_line_column_quoted_head_implicit_address_base` | `Parser\document_text_byte_count_index_line_column_quoted_head_implicit_address_base\scan_head` | 9,2 | - |
| parser | 3869 | fn | `lm_p0_field_start_looks_explicit_frame` | `field_start_looks_explicit_frame` | Parser | G096 | `document_text_byte_count_index_line_column_include_implicit_type` | `Parser\document_text_byte_count_index_line_column_include_implicit_type\field_start_looks_explicit_frame` | 9,2 | - |
| parser | 3893 | sub | `lm_p0_field_parse_loop_frame_delete_any` | `field_parse_loop_frame_delete_any` | Parser | G145 | `object` | `Parser\object\field_parse_loop_frame_delete_any` | 9,2,3 | - |
| parser | 3905 | fn | `lm_p0_field_parse_loop_stack_new` | `field_parse_loop_stack_new` | Parser | G023 | `document_line_column_to_ref_LmOwnPtrStack` | `Parser\document_line_column_to_ref_LmOwnPtrStack\field_parse_loop_stack_new` | 9,2,4a | - |
| parser | 3916 | sub | `lm_p0_field_parse_loop_stack_delete` | `field_parse_loop_stack_delete` | Parser | G208 | `stack_ref_LmOwnPtrStack` | `Parser\stack_ref_LmOwnPtrStack\field_parse_loop_stack_delete` | 9,2,4b | - |
| parser | 3924 | fn | `lm_p0_field_parse_loop_push` | `field_parse_loop_push` | Parser | G060 | `document_stack_indent_stack_indent_stack_owned_structure_text_byte_count_line_column_offset_flags_short_source_level_layout_base_level_i_current_source_level_allow_empty_fields_expect_field_headless_group_after_separator_continuation_p0_node_start_close_index_single_line_from_probe_row` | `Parser\document_stack_indent_stack_indent_stack_owned_structure_text_byte_count_line_column_offset_flags_short_source_level_layout_base_level_i_current_source_level_allow_empty_fields_expect_field_headless_group_after_separator_continuation_p0_node_start_close_index_single_line_from_probe_row\field_parse_loop_push` | 9,2 | - |
| parser | 3960 | fn | `lm_p0_field_parse_fail` | `field_parse_fail` | Parser | G158 | `parse_stack_indent_stack_indent_stack_owned` | `Parser\parse_stack_indent_stack_indent_stack_owned\field_parse_fail` | 9,2 | - |
| parser | 3974 | fn | `lm_p0_parse_append_node_and_update` | `parse_append_node_and_update` | Parser | G080 | `document_structure_p0_node_flags_allow_empty_fields_expect_field_headless_group_after_separator` | `Parser\document_structure_p0_node_flags_allow_empty_fields_expect_field_headless_group_after_separator\parse_append_node_and_update` | 9,2 | - |
| parser | 3989 | fn | `lm_p0_field_expects_next` | `field_expects_next` | Parser | G147 | `p0_node_const_ref_LmP0Node_to_int` | `Parser\p0_node_const_ref_LmP0Node_to_int\field_expects_next` | 9,2,4a,4b,3,4q | - |
| parser | 3996 | fn | `lm_p0_parse_fields_until_with_layout` | `parse_fields_until_with_layout` | Parser | G017 | `document_indent_stack_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_layout_base_level_index` | `Parser\document_indent_stack_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_layout_base_level_index\parse_fields_until_with_layout` | 9,2 | - |
| parser | 4970 | fn | `lm_p0_parse_fields_until` | `parse_fields_until` | Parser | G085 | `document_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_index` | `Parser\document_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_index\parse_fields_until` | 9,2 | - |
| parser | 4983 | fn | `lm_p0_parse_fields_into` | `parse_fields_into` | Parser | G084 | `document_structure_text_byte_count_line_column_offset` | `Parser\document_structure_text_byte_count_line_column_offset\parse_fields_into` | 9,2 | - |
| parser | 4992 | fn | `lm_p0_parse_item_fields_into` | `parse_item_fields_into` | Parser | G087 | `document_structure_text_byte_count_line_column_offset_level` | `Parser\document_structure_text_byte_count_line_column_offset_level\parse_item_fields_into` | 9,2 | - |
| parser | 5003 | fn | `lm_p0_stream_dot_level` | `stream_dot_level` | Parser | G014 | `document_dots_line_source_column_out_level` | `Parser\document_dots_line_source_column_out_level\stream_dot_level` | 9,2 | - |
| parser | 5018 | fn | `lm_p0_stream_indent_level` | `stream_indent_level` | Parser | G015 | `document_indent_stack_group_tail_base_set_indent_column_line_source_column_out_level` | `Parser\document_indent_stack_group_tail_base_set_indent_column_line_source_column_out_level\stream_indent_level` | 9,2 | - |
| parser | 5037 | fn | `lm_p0_stack_ensure` | `stack_ensure` | Parser | G061 | `document_stack_level` | `Parser\document_stack_level\stack_ensure` | 9,2,3 | - |
| parser | 5085 | sub | `lm_p0_stack_truncate_deeper` | `stack_truncate_deeper` | Parser | G203 | `stack_level` | `Parser\stack_level\stack_truncate_deeper` | 9,2 | - |
| parser | 5099 | fn | `lm_p0_stack_top_level` | `stack_top_level` | Parser | G214 | `stack_to_size_t` | `Parser\stack_to_size_t\stack_top_level` | 9,2,4a | - |
| parser | 5112 | fn | `lm_p0_stack_level_is_trailer_body` | `stack_level_is_trailer_body` | Parser | G204 | `stack_level_to_int` | `Parser\stack_level_to_int\stack_level_is_trailer_body` | 9,2,4a | - |
| parser | 5127 | fn | `lm_p0_stack_collapse_soft_to_event` | `stack_collapse_soft_to_event` | Parser | G200 | `stack_event_level` | `Parser\stack_event_level\stack_collapse_soft_to_event` | 9,2 | - |
| parser | 5138 | sub | `lm_p0_stack_free` | `stack_free` | Parser | G210 | `stack_ref_LmP0Stack` | `Parser\stack_ref_LmP0Stack\stack_free` | 9,2,4b,3 | - |
| parser | 5149 | sub | `lm_p0_stack_free_any` | `stack_free_any` | Parser | G145 | `object` | `Parser\object\stack_free_any` | 9,2,3 | - |
| parser | 5154 | fn | `lm_p0_stack_new` | `stack_new` | Parser | G175 | `ref_LmP0Stack` | `Parser\ref_LmP0Stack\stack_new` | 9,5 | - |
| parser | 5159 | sub | `lm_p0_stack_delete` | `stack_delete` | Parser | G210 | `stack_ref_LmP0Stack` | `Parser\stack_ref_LmP0Stack\stack_delete` | 9,2,4b,3 | - |
| parser | 5164 | fn | `lm_p0_pending_delimiter_new` | `pending_delimiter_new` | Parser | G173 | `ref_LmP0PendingDelimiter` | `Parser\ref_LmP0PendingDelimiter\pending_delimiter_new` | 9,5 | - |
| parser | 5169 | fn | `lm_p0_stream_event_new` | `stream_event_new` | Parser | G176 | `ref_LmP0StreamEvent` | `Parser\ref_LmP0StreamEvent\stream_event_new` | 9,5 | - |
| parser | 5174 | fn | `lm_p0_stream_event_new_copy` | `stream_event_new_copy` | Parser | G135 | `event_to_ref_LmP0StreamEvent` | `Parser\event_to_ref_LmP0StreamEvent\stream_event_new_copy` | 9,2,4a | - |
| parser | 5186 | sub | `lm_p0_stream_event_delete` | `stream_event_delete` | Parser | G133 | `event` | `Parser\event\stream_event_delete` | 9,2 | - |
| parser | 5191 | sub | `lm_p0_pending_delimiter_clear` | `pending_delimiter_clear` | Parser | G162 | `pending_ref_LmP0PendingDelimiter` | `Parser\pending_ref_LmP0PendingDelimiter\pending_delimiter_clear` | 9,2,4b,3 | - |
| parser | 5200 | fn | `lm_p0_pending_delimiter_set` | `pending_delimiter_set` | Parser | G036 | `document_pending_event_ref_LmP0PendingDelimiter_to_int` | `Parser\document_pending_event_ref_LmP0PendingDelimiter_to_int\pending_delimiter_set` | 9,2,4a,4b | - |
| parser | 5225 | sub | `lm_p0_pending_delimiter_delete` | `pending_delimiter_delete` | Parser | G162 | `pending_ref_LmP0PendingDelimiter` | `Parser\pending_ref_LmP0PendingDelimiter\pending_delimiter_delete` | 9,2,4b,3 | - |
| parser | 5233 | fn | `lm_p0_pending_mix_new` | `pending_mix_new` | Parser | G174 | `ref_LmP0PendingMix` | `Parser\ref_LmP0PendingMix\pending_mix_new` | 9,5 | - |
| parser | 5238 | sub | `lm_p0_pending_mix_free` | `pending_mix_free` | Parser | G163 | `pending_ref_LmP0PendingMix` | `Parser\pending_ref_LmP0PendingMix\pending_mix_free` | 9,2,4b,3 | - |
| parser | 5248 | sub | `lm_p0_pending_mix_free_any` | `pending_mix_free_any` | Parser | G145 | `object` | `Parser\object\pending_mix_free_any` | 9,2,3 | - |
| parser | 5253 | sub | `lm_p0_pending_mix_delete` | `pending_mix_delete` | Parser | G163 | `pending_ref_LmP0PendingMix` | `Parser\pending_ref_LmP0PendingMix\pending_mix_delete` | 9,2,4b,3 | - |
| parser | 5258 | fn | `lm_p0_pending_mix_push` | `pending_mix_push` | Parser | G037 | `document_pending_event_ref_LmP0PendingMix_to_int` | `Parser\document_pending_event_ref_LmP0PendingMix_to_int\pending_mix_push` | 9,2,4a,4b | - |
| parser | 5282 | fn | `lm_p0_disabled_state_new` | `disabled_state_new` | Parser | G001 | `base_level` | `Parser\base_level\disabled_state_new` | 9,2 | - |
| parser | 5295 | sub | `lm_p0_disabled_state_delete` | `disabled_state_delete` | Parser | G219 | `state_ref_LmP0DisabledState` | `Parser\state_ref_LmP0DisabledState\disabled_state_delete` | 9,2,4b | - |
| parser | 5300 | fn | `lm_p0_node_keeps_source_child_level` | `node_keeps_source_child_level` | Parser | G150 | `p0_node_ref_LmP0Node_to_int` | `Parser\p0_node_ref_LmP0Node_to_int\node_keeps_source_child_level` | 9,2,4a,4b,3 | - |
| parser | 5307 | fn | `lm_p0_node_child_structure` | `node_child_structure` | Parser | G155 | `p0_node_to_ref_LmP0Structure` | `Parser\p0_node_to_ref_LmP0Structure\node_child_structure` | 9,2,4a | - |
| parser | 5316 | fn | `lm_p0_structure_last_colon_frame` | `structure_last_colon_frame` | Parser | G226 | `structure_to_ref_LmP0Node` | `Parser\structure_to_ref_LmP0Node\structure_last_colon_frame` | 9,2,4a | - |
| parser | 5327 | fn | `lm_p0_stack_install_node_lineage` | `stack_install_node_lineage` | Parser | G055 | `document_stack_base_level_p0_node` | `Parser\document_stack_base_level_p0_node\stack_install_node_lineage` | 9,2 | - |
| parser | 5364 | fn | `lm_p0_stack_ensure_root_level_alias` | `stack_ensure_root_level_alias` | Parser | G061 | `document_stack_level` | `Parser\document_stack_level\stack_ensure_root_level_alias` | 9,2,3 | - |
| parser | 5376 | fn | `lm_p0_stack_open_implicit_anonymous` | `stack_open_implicit_anonymous` | Parser | G062 | `document_stack_parent_level_line_column_offset` | `Parser\document_stack_parent_level_line_column_offset\stack_open_implicit_anonymous` | 9,2 | - |
| parser | 5403 | fn | `lm_p0_node_trailer_slot` | `node_trailer_slot` | Parser | G156 | `p0_node_to_ref_ref_LmP0Trailer` | `Parser\p0_node_to_ref_ref_LmP0Trailer\node_trailer_slot` | 9,2,4a | - |
| parser | 5412 | fn | `lm_p0_attach_trailer` | `attach_trailer` | Parser | G034 | `document_p0_node_spelling_spelling_length_flags_line_column` | `Parser\document_p0_node_spelling_spelling_length_flags_line_column\attach_trailer` | 9,2 | - |
| parser | 5431 | fn | `lm_p0_parse_trailer_item` | `parse_trailer_item` | Parser | G093 | `document_target_text_byte_count_line_column_offset_flags_out_body` | `Parser\document_target_text_byte_count_line_column_offset_flags_out_body\parse_trailer_item` | 9,2 | - |
| parser | 5495 | fn | `lm_p0_stream_resolve_pending_delimiter` | `stream_resolve_pending_delimiter` | Parser | G065 | `document_stack_pending_next_level` | `Parser\document_stack_pending_next_level\stream_resolve_pending_delimiter` | 9,2 | - |
| parser | 5573 | fn | `lm_p0_stream_apply_item_event` | `stream_apply_item_event` | Parser | G059 | `document_stack_event` | `Parser\document_stack_event\stream_apply_item_event` | 9,2,3 | - |
| parser | 5698 | fn | `lm_p0_stream_apply_mix_event` | `stream_apply_mix_event` | Parser | G059 | `document_stack_event` | `Parser\document_stack_event\stream_apply_mix_event` | 9,2,3 | - |
| parser | 5744 | fn | `lm_p0_stream_apply_event` | `stream_apply_event` | Parser | G064 | `document_stack_pending_event` | `Parser\document_stack_pending_event\stream_apply_event` | 9,2 | - |
| parser | 5762 | fn | `lm_p0_pending_mix_flush` | `pending_mix_flush` | Parser | G063 | `document_stack_pending_delimiter_pending_mix_level` | `Parser\document_stack_pending_delimiter_pending_mix_level\pending_mix_flush` | 9,2 | - |
| parser | 5791 | fn | `lm_p0_stream_block_string_level` | `stream_block_string_level` | Parser | G207 | `stack_pending` | `Parser\stack_pending\stream_block_string_level` | 9,2 | - |
| parser | 5805 | fn | `lm_p0_validate_disabled_item_text` | `validate_disabled_item_text` | Parser | G102 | `document_text_byte_count_line_column` | `Parser\document_text_byte_count_line_column\validate_disabled_item_text` | 9,2,3 | - |
| parser | 5898 | fn | `lm_p0_disabled_scan_next` | `disabled_scan_next` | Parser | G027 | `document_m_has_event` | `Parser\document_m_has_event\disabled_scan_next` | 9,2 | - |
| parser | 6068 | fn | `lm_p0_disabled_event_is_tail_cutter` | `disabled_event_is_tail_cutter` | Parser | G134 | `event_to_int` | `Parser\event_to_int\disabled_event_is_tail_cutter` | 9,2,4a,3 | - |
| parser | 6075 | fn | `lm_p0_disabled_state_accept_event` | `disabled_state_accept_event` | Parser | G070 | `document_state_event_done_after_event_done_before_event` | `Parser\document_state_event_done_after_event_done_before_event\disabled_state_accept_event` | 9,2 | - |
| parser | 6145 | fn | `lm_p0_disabled_scan_run` | `disabled_scan_run` | Parser | G026 | `document_m` | `Parser\document_m\disabled_scan_run` | 9,2 | - |
| parser | 6200 | fn | `lm_p0_disabled_scan_open` | `disabled_scan_open` | Parser | G028 | `document_m_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags_layout_fence` | `Parser\document_m_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags_layout_fence\disabled_scan_open` | 9,2 | - |
| parser | 6244 | sub | `lm_p0_disabled_scan_close` | `disabled_scan_close` | Parser | G144 | `m` | `Parser\m\disabled_scan_close` | 9,2 | - |
| parser | 6264 | fn | `lm_p0_stream_apply_blank` | `stream_apply_blank` | Parser | G066 | `document_stack_pending_pending_mix_indent_stack` | `Parser\document_stack_pending_pending_mix_indent_stack\stream_apply_blank` | 9,2 | - |
| parser | 6275 | sub | `lm_p0_blank_after_open_pair` | `blank_after_open_pair` | Parser | G046 | `document_source_byte_count_line_line_start_line_end` | `Parser\document_source_byte_count_line_line_start_line_end\blank_after_open_pair` | 9,2 | - |
| parser | 6314 | sub | `lm_p0_parse_stream_load` | `parse_stream_load` | Parser | G217 | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `Parser\state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level\parse_stream_load` | 9,2 | - |
| parser | 6328 | fn | `lm_p0_parse_stream_leave` | `parse_stream_leave` | Parser | G218 | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level_answer` | `Parser\state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level_answer\parse_stream_leave` | 9,2 | - |
| parser | 6342 | fn | `lm_p0_stream_state_new` | `stream_state_new` | Parser | G118 | `document_to_ref_LmP0StreamState` | `Parser\document_to_ref_LmP0StreamState\stream_state_new` | 9,2,4a | - |
| parser | 6434 | sub | `lm_p0_stream_state_delete` | `stream_state_delete` | Parser | G220 | `state_ref_LmP0StreamState` | `Parser\state_ref_LmP0StreamState\stream_state_delete` | 9,2,4b | - |
| parser | 6463 | fn | `lm_p0_stream_fence_finish` | `stream_fence_finish` | Parser | G072 | `document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `Parser\document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level\stream_fence_finish` | 9,2,3 | - |
| parser | 6493 | fn | `lm_p0_stream_disabled_open` | `stream_disabled_open` | Parser | G071 | `document_state_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags` | `Parser\document_state_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags\stream_disabled_open` | 9,2 | - |
| parser | 6514 | fn | `lm_p0_stream_disabled_finish` | `stream_disabled_finish` | Parser | G072 | `document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `Parser\document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level\stream_disabled_finish` | 9,2,3 | - |
| parser | 6549 | fn | `lm_p0_parse_stream_step` | `parse_stream_step` | Parser | G069 | `document_state` | `Parser\document_state\parse_stream_step` | 9,2,3 | - |
| parser | 6826 | fn | `lm_p0_parse_stream_state` | `parse_stream_state` | Parser | G069 | `document_state` | `Parser\document_state\parse_stream_state` | 9,2,3 | - |
| parser | 6858 | fn | `lm_p0_parse_stream` | `parse_stream` | Parser | G042 | `document_ref_LmP0Document_to_int` | `Parser\document_ref_LmP0Document_to_int\parse_stream` | 9,2,4a,4b,3 | - |
| parser | 6870 | sub | `lm_p0_structure_recount` | `structure_recount` | Parser | G221 | `structure` | `Parser\structure\structure_recount` | 9,2,3 | - |
| parser | 6883 | fn | `lm_p0_postprocess_frame_new` | `postprocess_frame_new` | Parser | G164 | `phase` | `Parser\phase\postprocess_frame_new` | 9,2 | - |
| parser | 6893 | fn | `lm_p0_postprocess_push_frame` | `postprocess_push_frame` | Parser | G202 | `stack_frame_ref_LmP0PostprocessFrame_to_int` | `Parser\stack_frame_ref_LmP0PostprocessFrame_to_int\postprocess_push_frame` | 9,2,4a,4b | - |
| parser | 6904 | fn | `lm_p0_postprocess_push_node` | `postprocess_push_node` | Parser | G205 | `stack_p0_node` | `Parser\stack_p0_node\postprocess_push_node` | 9,2,3 | - |
| parser | 6916 | fn | `lm_p0_postprocess_push_structure` | `postprocess_push_structure` | Parser | G212 | `stack_structure` | `Parser\stack_structure\postprocess_push_structure` | 9,2 | - |
| parser | 6929 | fn | `lm_p0_postprocess_push_trailer` | `postprocess_push_trailer` | Parser | G215 | `stack_trailer` | `Parser\stack_trailer\postprocess_push_trailer` | 9,2 | - |
| parser | 6941 | fn | `lm_p0_postprocess_push_frame_wrap` | `postprocess_push_frame_wrap` | Parser | G205 | `stack_p0_node` | `Parser\stack_p0_node\postprocess_push_frame_wrap` | 9,2,3 | - |
| parser | 6953 | fn | `lm_p0_postprocess_stack_new` | `postprocess_stack_new` | Parser | G170 | `ref_LmOwnPtrStack` | `Parser\ref_LmOwnPtrStack\postprocess_stack_new` | 9,5,3 | - |
| parser | 6963 | sub | `lm_p0_postprocess_stack_delete` | `postprocess_stack_delete` | Parser | G211 | `stack_ref_ref_LmOwnPtrStack` | `Parser\stack_ref_ref_LmOwnPtrStack\postprocess_stack_delete` | 9,2,4b,3 | - |
| parser | 6972 | fn | `lm_p0_postprocess_run` | `postprocess_run` | Parser | G067 | `document_stack_ref_LmOwnPtrStack_to_int` | `Parser\document_stack_ref_LmOwnPtrStack_to_int\postprocess_run` | 9,2,4a,4b | - |
| parser | 7039 | fn | `lm_p0_postprocess_node` | `postprocess_node` | Parser | G032 | `document_p0_node` | `Parser\document_p0_node\postprocess_node` | 9,2,3 | - |
| parser | 7053 | fn | `lm_p0_wrap_fields_from_line` | `wrap_fields_from_line` | Parser | G078 | `document_structure_head_line_inline_event_end_offset` | `Parser\document_structure_head_line_inline_event_end_offset\wrap_fields_from_line` | 9,2 | - |
| parser | 7103 | fn | `lm_p0_colon_frame_empty` | `colon_frame_empty` | Parser | G141 | `frame_to_int` | `Parser\frame_to_int\colon_frame_empty` | 9,2,4a,3 | - |
| parser | 7116 | fn | `lm_p0_colon_trailer_empty` | `colon_trailer_empty` | Parser | G257 | `trailer_to_int` | `Parser\trailer_to_int\colon_trailer_empty` | 9,2,4a | - |
| parser | 7128 | fn | `lm_p0_atom_names` | `atom_names` | Parser | G148 | `p0_node_name_const_ref_LmP0Text_to_int` | `Parser\p0_node_name_const_ref_LmP0Text_to_int\atom_names` | 9,2,4a,4b,4q | - |
| parser | 7146 | fn | `lm_p0_end_closes_empty_colon` | `end_closes_empty_colon` | Parser | G141 | `frame_to_int` | `Parser\frame_to_int\end_closes_empty_colon` | 9,2,4a,3 | - |
| parser | 7169 | sub | `lm_p0_close_empty_by_end_in_node` | `close_empty_by_end_in_node` | Parser | G146 | `p0_node` | `Parser\p0_node\close_empty_by_end_in_node` | 9,2,3 | - |
| parser | 7194 | sub | `lm_p0_close_empty_by_end_in_structure` | `close_empty_by_end_in_structure` | Parser | G221 | `structure` | `Parser\structure\close_empty_by_end_in_structure` | 9,2,3 | - |
| parser | 7207 | fn | `lm_p0_source_has_question` | `source_has_question` | Parser | G194 | `source_source_length` | `Parser\source_source_length\source_has_question` | 9,2 | - |
| parser | 7223 | fn | `lm_p0_check_conditionals_structure` | `check_conditionals_structure` | Parser | G074 | `document_structure` | `Parser\document_structure\check_conditionals_structure` | 9,2,3 | - |
| parser | 7288 | fn | `lm_p0_check_conditionals_node` | `check_conditionals_node` | Parser | G032 | `document_p0_node` | `Parser\document_p0_node\check_conditionals_node` | 9,2,3 | - |
| parser | 7323 | fn | `lm_p0_probe_root_offset` | `probe_root_offset` | Parser | G038 | `document_pointer` | `Parser\document_pointer\probe_root_offset` | 9,2 | - |
| parser | 7333 | fn | `lm_p0_probe_row` | `probe_row` | Parser | G020 | `document_kind_route_how_open_at_close_at_token_at` | `Parser\document_kind_route_how_open_at_close_at_token_at\probe_row` | 9,2 | - |
| parser | 7368 | sub | `lm_p0_probe_resume` | `probe_resume` | Parser | G120 | `document_token_at_next_at` | `Parser\document_token_at_next_at\probe_resume` | 9,2 | - |
| parser | 7389 | fn | `lm_p0_probe_form` | `probe_form` | Parser | G021 | `document_kind_route_open_pointer_close_pointer_token_pointer` | `Parser\document_kind_route_open_pointer_close_pointer_token_pointer\probe_form` | 9,2 | - |
| parser | 7396 | fn | `lm_p0_probe_body` | `probe_body` | Parser | G022 | `document_kind_spans_lines_open_pointer_close_pointer` | `Parser\document_kind_spans_lines_open_pointer_close_pointer\probe_body` | 9,2 | - |
| parser | 7402 | sub | `lm_p0_probe_return` | `probe_return` | Parser | G121 | `document_token_pointer_next_pointer` | `Parser\document_token_pointer_next_pointer\probe_return` | 9,2 | - |
| parser | 7410 | fn | `lm_p0_probe_returned_open` | `probe_returned_open` | Parser | G043 | `document_route_open_pointer` | `Parser\document_route_open_pointer\probe_returned_open` | 9,2 | - |
| parser | 7415 | sub | `lm_p0_probe_returned` | `probe_returned` | Parser | G040 | `document_probe_row_close_pointer_token_pointer_next_pointer` | `Parser\document_probe_row_close_pointer_token_pointer_next_pointer\probe_returned` | 9,2 | - |
| parser | 7433 | sub | `lm_p0_probe_mark` | `probe_mark` | Parser | G031 | `document_open_pointer_after_pointer_route` | `Parser\document_open_pointer_after_pointer_route\probe_mark` | 9,2 | - |
| parser | 7462 | sub | `lm_p0_probe_anchor` | `probe_anchor` | Parser | G005 | `document_anchor_pointer` | `Parser\document_anchor_pointer\probe_anchor` | 9,2 | - |
| parser | 7485 | fn | `lm_p0_document_new` | `document_new` | Parser | G167 | `probe` | `Parser\probe\document_new` | 9,2 | - |
| parser | 7499 | fn | `lm_p0_parse_end` | `parse_end` | Parser | G041 | `document_read` | `Parser\document_read\parse_end` | 9,2 | - |
| parser | 7526 | fn | `lm_p0_parse_read` | `parse_read` | Parser | G042 | `document_ref_LmP0Document_to_int` | `Parser\document_ref_LmP0Document_to_int\parse_read` | 9,2,4a,4b,3 | - |
| parser | 7532 | fn | `lm_p0_parse_bytes` | `parse_bytes` | Parser | G195 | `source_source_length_out_document` | `Parser\source_source_length_out_document\parse_bytes` | 9,2 | - |
| parser | 7539 | fn | `lm_p0_parse_bytes_observed` | `parse_bytes_observed` | Parser | G196 | `source_source_length_probe_out_document` | `Parser\source_source_length_probe_out_document\parse_bytes_observed` | 9,2 | - |
| parser | 7574 | fn | `lm_p0_parse_begin` | `parse_begin` | Parser | G168 | `probe_out_document` | `Parser\probe_out_document\parse_begin` | 9,2 | - |
| parser | 7606 | fn | `lm_p0_parse_append` | `parse_append` | Parser | G011 | `document_bytes_count_complete` | `Parser\document_bytes_count_complete\parse_append` | 9,2 | - |
| parser | 7644 | fn | `lm_p0_parse_finish` | `parse_finish` | Parser | G073 | `document_status` | `Parser\document_status\parse_finish` | 9,2 | - |
| parser | 7661 | fn | `lm_p0_parse_continue` | `parse_continue` | Parser | G042 | `document_ref_LmP0Document_to_int` | `Parser\document_ref_LmP0Document_to_int\parse_continue` | 9,2,4a,4b,3 | - |
| parser | 7685 | fn | `lm_p0_stream_wait_place` | `stream_wait_place` | Parser | G030 | `document_offset_line_phase` | `Parser\document_offset_line_phase\stream_wait_place` | 9,2 | - |
| parser | 7699 | fn | `lm_p0_parse_string` | `parse_string` | Parser | G193 | `source_out_document` | `Parser\source_out_document\parse_string` | 9,2 | - |
| parser | 7707 | fn | `lm_p0_parse_file` | `parse_file` | Parser | G160 | `path_out_document` | `Parser\path_out_document\parse_file` | 9,2 | - |
| parser | 7713 | fn | `lm_p0_parse_file_observed` | `parse_file_observed` | Parser | G161 | `path_probe_out_document` | `Parser\path_probe_out_document\parse_file_observed` | 9,2 | - |
| parser | 7751 | fn | `lm_p0_path_has_extension` | `path_has_extension` | Parser | G159 | `path_extension` | `Parser\path_extension\path_has_extension` | 9,2 | - |
| parser | 7782 | sub | `lm_p0_document_destroy` | `document_destroy` | Parser | G004 | `document` | `Parser\document\document_destroy` | 9,2,3 | - |
| parser | 7797 | fn | `lm_p0_document_root` | `document_root` | Parser | G115 | `document_to_const_ref_LmP0Node` | `Parser\document_to_const_ref_LmP0Node\document_root` | 9,2,4a,4q | - |
| parser | 7804 | fn | `lm_p0_document_mutable_root` | `document_mutable_root` | Parser | G117 | `document_to_ref_LmP0Node` | `Parser\document_to_ref_LmP0Node\document_mutable_root` | 9,2,4a | - |
| parser | 7820 | fn | `lm_p0_lower_types_live` | `lower_types_live` | Parser | G147 | `p0_node_const_ref_LmP0Node_to_int` | `Parser\p0_node_const_ref_LmP0Node_to_int\lower_types_live` | 9,2,4a,4b,3,4q | - |
| parser | 7826 | fn | `lm_p0_lower_types_field_live` | `lower_types_field_live` | Parser | G136 | `field_to_int` | `Parser\field_to_int\lower_types_field_live` | 9,2,4a | - |
| parser | 7834 | fn | `lm_p0_lower_types_first_live` | `lower_types_first_live` | Parser | G137 | `field_to_ref_LmP0Field` | `Parser\field_to_ref_LmP0Field\lower_types_first_live` | 9,2,4a | - |
| parser | 7842 | fn | `lm_p0_lower_types_head` | `lower_types_head` | Parser | G250 | `text_head_size_base_end_base_kind` | `Parser\text_head_size_base_end_base_kind\lower_types_head` | 9,2 | - |
| parser | 7866 | fn | `lm_p0_lower_types_part` | `lower_types_part` | Parser | G147 | `p0_node_const_ref_LmP0Node_to_int` | `Parser\p0_node_const_ref_LmP0Node_to_int\lower_types_part` | 9,2,4a,4b,3,4q | - |
| parser | 7878 | fn | `lm_p0_lower_types_atom` | `lower_types_atom` | Parser | G052 | `document_source_count_at` | `Parser\document_source_count_at\lower_types_atom` | 9,2 | - |
| parser | 7899 | fn | `lm_p0_lower_types_reference` | `lower_types_reference` | Parser | G044 | `document_run_run_size_operand_at_span_length` | `Parser\document_run_run_size_operand_at_span_length\lower_types_reference` | 9,2 | - |
| parser | 7925 | fn | `lm_p0_lower_types_insert` | `lower_types_insert` | Parser | G075 | `document_structure_after_made` | `Parser\document_structure_after_made\lower_types_insert` | 9,2 | - |
| parser | 7944 | fn | `lm_p0_lower_types_splice` | `lower_types_splice` | Parser | G222 | `structure_after_read` | `Parser\structure_after_read\lower_types_splice` | 9,2 | - |
| parser | 7966 | fn | `lm_p0_lower_types_base` | `lower_types_base` | Parser | G076 | `document_structure_after_text_size_at_base_offset` | `Parser\document_structure_after_text_size_at_base_offset\lower_types_base` | 9,2 | - |
| parser | 7994 | fn | `lm_p0_lower_types_slot` | `lower_types_slot` | Parser | G154 | `p0_node_to_ref_LmP0Field` | `Parser\p0_node_to_ref_LmP0Field\lower_types_slot` | 9,2,4a | - |
| parser | 8031 | fn | `lm_p0_lower_types_bare` | `lower_types_bare` | Parser | G032 | `document_p0_node` | `Parser\document_p0_node\lower_types_bare` | 9,2,3 | - |
| parser | 8064 | fn | `lm_p0_lower_cast_pointer` | `lower_cast_pointer` | Parser | G009 | `document_body` | `Parser\document_body\lower_cast_pointer` | 9,2 | - |
| parser | 8120 | fn | `lm_p0_lower_types_frame` | `lower_types_frame` | Parser | G032 | `document_p0_node` | `Parser\document_p0_node\lower_types_frame` | 9,2,3 | - |
| parser | 8215 | fn | `lm_p0_lower_types_structure` | `lower_types_structure` | Parser | G074 | `document_structure` | `Parser\document_structure\lower_types_structure` | 9,2,3 | - |
| parser | 8303 | fn | `lm_p0_lower_types_node` | `lower_types_node` | Parser | G032 | `document_p0_node` | `Parser\document_p0_node\lower_types_node` | 9,2,3 | - |
| parser | 8362 | fn | `lm_p0_lower_types` | `lower_types` | Parser | G042 | `document_ref_LmP0Document_to_int` | `Parser\document_ref_LmP0Document_to_int\lower_types` | 9,2,4a,4b,3 | - |
| parser | 8374 | fn | `lm_p0_document_diagnostic` | `document_diagnostic` | Parser | G114 | `document_to_const_ref_LmP0Diagnostic` | `Parser\document_to_const_ref_LmP0Diagnostic\document_diagnostic` | 9,2,4a,4q | - |
| parser | 8381 | sub | `lm_p0_free` | `free` | Parser | G169 | `ptr` | `Parser\ptr\free` | 9,2 | - |
| parser | 8386 | fn | `lm_p0_dump_reserve` | `dump_reserve` | Parser | G123 | `dump_extra` | `Parser\dump_extra\dump_reserve` | 9,2 | - |
| parser | 8411 | sub | `lm_p0_dump_append` | `dump_append` | Parser | G128 | `dump_text_byte_count` | `Parser\dump_text_byte_count\dump_append` | 9,2 | - |
| parser | 8420 | sub | `lm_p0_dump_append_cstr` | `dump_append_cstr` | Parser | G130 | `dump_text_const_ref_char` | `Parser\dump_text_const_ref_char\dump_append_cstr` | 9,2,4b,4q | - |
| parser | 8425 | sub | `lm_p0_dump_indent` | `dump_indent` | Parser | G125 | `dump_indent_ref_LmP0Dump_size_t` | `Parser\dump_indent_ref_LmP0Dump_size_t\dump_indent` | 9,2,8 | - |
| parser | 8435 | sub | `lm_p0_dump_text` | `dump_text` | Parser | G129 | `dump_text_const_ref_LmP0Text` | `Parser\dump_text_const_ref_LmP0Text\dump_text` | 9,2,4b,4q | - |
| parser | 8444 | fn | `lm_p0_dump_frame_new` | `dump_frame_new` | Parser | G165 | `phase_indent` | `Parser\phase_indent\dump_frame_new` | 9,2 | - |
| parser | 8455 | fn | `lm_p0_dump_push_frame` | `dump_push_frame` | Parser | G201 | `stack_frame_ref_LmP0DumpFrame_to_int` | `Parser\stack_frame_ref_LmP0DumpFrame_to_int\dump_push_frame` | 9,2,4a,4b | - |
| parser | 8466 | fn | `lm_p0_dump_push_node` | `dump_push_node` | Parser | G206 | `stack_p0_node_indent` | `Parser\stack_p0_node_indent\dump_push_node` | 9,2 | - |
| parser | 8478 | fn | `lm_p0_dump_push_structure` | `dump_push_structure` | Parser | G213 | `stack_structure_indent` | `Parser\stack_structure_indent\dump_push_structure` | 9,2 | - |
| parser | 8491 | fn | `lm_p0_dump_push_trailer` | `dump_push_trailer` | Parser | G216 | `stack_trailer_indent` | `Parser\stack_trailer_indent\dump_push_trailer` | 9,2 | - |
| parser | 8503 | fn | `lm_p0_dump_stack_new` | `dump_stack_new` | Parser | G170 | `ref_LmOwnPtrStack` | `Parser\ref_LmOwnPtrStack\dump_stack_new` | 9,5,3 | - |
| parser | 8513 | sub | `lm_p0_dump_stack_delete` | `dump_stack_delete` | Parser | G211 | `stack_ref_ref_LmOwnPtrStack` | `Parser\stack_ref_ref_LmOwnPtrStack\dump_stack_delete` | 9,2,4b,3 | - |
| parser | 8522 | sub | `lm_p0_dump_run` | `dump_run` | Parser | G127 | `dump_stack` | `Parser\dump_stack\dump_run` | 9,2 | - |
| parser | 8645 | sub | `lm_p0_dump_node` | `dump_node` | Parser | G126 | `dump_p0_node_indent` | `Parser\dump_p0_node_indent\dump_node` | 9,2 | - |
| parser | 8662 | fn | `lm_p0_dump_new` | `dump_new` | Parser | G171 | `ref_LmP0Dump` | `Parser\ref_LmP0Dump\dump_new` | 9,5 | - |
| parser | 8667 | fn | `lm_p0_dump_take_data` | `dump_take_data` | Parser | G131 | `dump_to_ref_char` | `Parser\dump_to_ref_char\dump_take_data` | 9,2,4a | - |
| parser | 8679 | sub | `lm_p0_dump_delete` | `dump_delete` | Parser | G122 | `dump` | `Parser\dump\dump_delete` | 9,2 | - |
| parser | 8687 | fn | `lm_p0_dump_alloc` | `dump_alloc` | Parser | G119 | `document_to_ref_char` | `Parser\document_to_ref_char\dump_alloc` | 9,2,4a | - |
| scan | 6 | fn | `lm_p0_scan_registry_compact_atom_piece` | `scan_registry_compact_atom_piece` | Scan | G265 | `text_end_index_start_to_size_t` | `Scan\text_end_index_start_to_size_t\scan_registry_compact_atom_piece` | 9,2,4a,3 | - |
| scan | 52 | fn | `lm_p0_is_bare_identifier_start` | `is_bare_identifier_start` | Scan | G260 | `character` | `Scan\character\is_bare_identifier_start` | 9,2,3 | - |
| scan | 56 | fn | `lm_p0_is_bare_identifier_rest` | `is_bare_identifier_rest` | Scan | G260 | `character` | `Scan\character\is_bare_identifier_rest` | 9,2,3 | - |
| scan | 60 | fn | `lm_p0_is_hex_digit` | `is_hex_digit` | Scan | G260 | `character` | `Scan\character\is_hex_digit` | 9,2,3 | - |
| scan | 64 | fn | `lm_p0_scan_number_token` | `scan_number_token` | Scan | G263 | `text_end_index_start_out_end` | `Scan\text_end_index_start_out_end\scan_number_token` | 9,2 | - |
| scan | 138 | fn | `lm_p0_scan_c_quoted_token` | `scan_c_quoted_token` | Scan | G261 | `text_end_index_quote_index` | `Scan\text_end_index_quote_index\scan_c_quoted_token` | 9,2 | - |
| scan | 163 | fn | `lm_p0_starts_c_prefixed_quote` | `starts_c_prefixed_quote` | Scan | G264 | `text_end_index_start_to_int` | `Scan\text_end_index_start_to_int\starts_c_prefixed_quote` | 9,2,4a,3 | - |
| scan | 167 | fn | `lm_p0_scan_c_char_token` | `scan_c_char_token` | Scan | G265 | `text_end_index_start_to_size_t` | `Scan\text_end_index_start_to_size_t\scan_c_char_token` | 9,2,4a,3 | - |
| scan | 173 | fn | `lm_p0_scan_c_prefixed_quote_token` | `scan_c_prefixed_quote_token` | Scan | G265 | `text_end_index_start_to_size_t` | `Scan\text_end_index_start_to_size_t\scan_c_prefixed_quote_token` | 9,2,4a,3 | - |
| scan | 187 | fn | `lm_p0_surface_prefix_length` | `surface_prefix_length` | Scan | G265 | `text_end_index_start_to_size_t` | `Scan\text_end_index_start_to_size_t\surface_prefix_length` | 9,2,4a,3 | - |
| scan | 197 | fn | `lm_p0_starts_c_surface_atom` | `starts_c_surface_atom` | Scan | G264 | `text_end_index_start_to_int` | `Scan\text_end_index_start_to_int\starts_c_surface_atom` | 9,2,4a,3 | - |
| scan | 205 | fn | `lm_p0_surface_tail_is_empty` | `surface_tail_is_empty` | Scan | G264 | `text_end_index_start_to_int` | `Scan\text_end_index_start_to_int\surface_tail_is_empty` | 9,2,4a,3 | - |
| scan | 217 | fn | `lm_p0_is_c_surface_top_boundary` | `is_c_surface_top_boundary` | Scan | G266 | `value` | `Scan\value\is_c_surface_top_boundary` | 9,2 | - |
| scan | 221 | fn | `lm_p0_scan_c_surface_atom` | `scan_c_surface_atom` | Scan | G265 | `text_end_index_start_to_size_t` | `Scan\text_end_index_start_to_size_t\scan_c_surface_atom` | 9,2,4a,3 | - |
| scan | 246 | fn | `lm_p0_scan_c_surface_piece` | `scan_c_surface_piece` | Scan | G265 | `text_end_index_start_to_size_t` | `Scan\text_end_index_start_to_size_t\scan_c_surface_piece` | 9,2,4a,3 | - |
| scan | 267 | fn | `lm_p0_scan_compact_atom_piece` | `scan_compact_atom_piece` | Scan | G262 | `text_end_index_start_allow_signed_number` | `Scan\text_end_index_start_allow_signed_number\scan_compact_atom_piece` | 9,2 | - |
| text | 7 | fn | `lm_p0_text_equals` | `text_equals` | Text | G273 | `text_value` | `Text\text_value\text_equals` | 9,2 | - |
| text | 15 | fn | `lm_p0_identifier_payload` | `identifier_payload` | Text | G267 | `atom_out_payload` | `Text\atom_out_payload\identifier_payload` | 9,2 | - |
| text | 26 | fn | `lm_p0_is_horizontal_space` | `is_horizontal_space` | Text | G274 | `value` | `Text\value\is_horizontal_space` | 9,2,3 | - |
| text | 30 | fn | `lm_p0_is_line_break` | `is_line_break` | Text | G274 | `value` | `Text\value\is_line_break` | 9,2,3 | - |
| text | 34 | fn | `lm_p0_line_break_width_at` | `line_break_width_at` | Text | G269 | `source_byte_count_index` | `Text\source_byte_count_index\line_break_width_at` | 9,2 | - |
| text | 46 | fn | `lm_p0_is_field_space` | `is_field_space` | Text | G274 | `value` | `Text\value\is_field_space` | 9,2,3 | - |
| text | 50 | fn | `lm_p0_is_field_separator` | `is_field_separator` | Text | G274 | `value` | `Text\value\is_field_separator` | 9,2,3 | - |
| text | 54 | fn | `lm_p0_is_short_form_separator` | `is_short_form_separator` | Text | G274 | `value` | `Text\value\is_short_form_separator` | 9,2,3 | - |
| text | 58 | fn | `lm_p0_is_quoted_token_boundary` | `is_quoted_token_boundary` | Text | G274 | `value` | `Text\value\is_quoted_token_boundary` | 9,2,3 | - |
| text | 66 | fn | `lm_p0_starts_python_string` | `starts_python_string` | Text | G271 | `text_byte_count_index` | `Text\text_byte_count_index\starts_python_string` | 9,2 | - |
| text | 83 | fn | `lm_p0_is_decimal_digit` | `is_decimal_digit` | Text | G274 | `value` | `Text\value\is_decimal_digit` | 9,2,3 | - |
| text | 87 | fn | `lm_p0_copy_bytes` | `copy_bytes` | Text | G268 | `source_byte_count` | `Text\source_byte_count\copy_bytes` | 9,2 | - |
| text | 91 | fn | `lm_p0_text_view_new_cstr` | `text_view_new_cstr` | Text | G272 | `text_to_ref_LmP0Text` | `Text\text_to_ref_LmP0Text\text_view_new_cstr` | 9,2,4a,3 | - |
| text | 103 | sub | `lm_p0_text_view_delete` | `text_view_delete` | Text | G270 | `text` | `Text\text\text_view_delete` | 9,2 | - |
| text | 107 | fn | `lm_p0_text_from_cstr` | `text_from_cstr` | Text | G272 | `text_to_ref_LmP0Text` | `Text\text_to_ref_LmP0Text\text_from_cstr` | 9,2,4a,3 | - |
| own | 7 | fn | `lm_own_should_fail` | `should_fail` | Memory | G283 | `int` | `Memory\int\should_fail` | 9,5 | - |
| own | 20 | fn | `lm_own_new_zero` | `new_zero` | Memory | G288 | `size` | `Memory\size\new_zero` | 9,2 | - |
| own | 26 | fn | `lm_own_resize` | `resize` | Memory | G287 | `object_size` | `Memory\object_size\resize` | 9,2 | - |
| own | 35 | fn | `lm_own_copy_bytes` | `copy_bytes` | Memory | G289 | `source_byte_count` | `Memory\source_byte_count\copy_bytes` | 9,2 | - |
| own | 48 | sub | `lm_own_delete` | `delete` | Memory | G286 | `object_destroy_fields` | `Memory\object_destroy_fields\delete` | 9,2 | - |
| own | 57 | sub | `lm_own_delete_plain` | `delete_plain` | Memory | G285 | `object` | `Memory\object\delete_plain` | 9,2 | - |
| own | 61 | sub | `lm_own_pointer_array_delete` | `pointer_array_delete` | Memory | G284 | `items_count_delete_item` | `Memory\items_count_delete_item\pointer_array_delete` | 9,2 | - |
| own | 77 | sub | `lm_own_ptr_stack_init` | `ptr_stack_init` | Memory | G293 | `stack_delete_item` | `Memory\stack_delete_item\ptr_stack_init` | 9,2 | - |
| own | 86 | sub | `lm_own_ptr_stack_destroy` | `ptr_stack_destroy` | Memory | G290 | `stack` | `Memory\stack\ptr_stack_destroy` | 9,2,3 | - |
| own | 97 | fn | `lm_own_ptr_stack_new` | `ptr_stack_new` | Memory | G282 | `delete_item` | `Memory\delete_item\ptr_stack_new` | 9,2 | - |
| own | 105 | sub | `lm_own_ptr_stack_delete` | `ptr_stack_delete` | Memory | G290 | `stack` | `Memory\stack\ptr_stack_delete` | 9,2,3 | - |
| own | 112 | fn | `lm_own_ptr_stack_push` | `ptr_stack_push` | Memory | G295 | `stack_item` | `Memory\stack_item\ptr_stack_push` | 9,2 | - |
| own | 135 | fn | `lm_own_ptr_stack_pop` | `ptr_stack_pop` | Memory | G296 | `stack_ref_LmOwnPtrStack_to_ref` | `Memory\stack_ref_LmOwnPtrStack_to_ref\ptr_stack_pop` | 9,2,4a,4b | - |
| own | 145 | fn | `lm_own_ptr_stack_at` | `ptr_stack_at` | Memory | G294 | `stack_index` | `Memory\stack_index\ptr_stack_at` | 9,2 | - |
| own | 151 | fn | `lm_own_ptr_stack_top` | `ptr_stack_top` | Memory | G291 | `stack_const_ref_LmOwnPtrStack_to_ref` | `Memory\stack_const_ref_LmOwnPtrStack_to_ref\ptr_stack_top` | 9,2,4a,4b,4q | - |
| own | 157 | sub | `lm_own_ptr_stack_truncate` | `ptr_stack_truncate` | Memory | G292 | `stack_count` | `Memory\stack_count\ptr_stack_truncate` | 9,2 | - |
| own | 170 | fn | `lm_own_arena_init` | `arena_init` | Arena | G279 | `arena_to_int` | `Arena\arena_to_int\arena_init` | 9,2,4a,3 | - |
| own | 180 | sub | `lm_own_arena_destroy` | `arena_destroy` | Arena | G275 | `arena` | `Arena\arena\arena_destroy` | 9,2,3 | - |
| own | 197 | sub | `lm_own_arena_freeze` | `arena_freeze` | Arena | G275 | `arena` | `Arena\arena\arena_freeze` | 9,2,3 | - |
| own | 203 | fn | `lm_own_arena_new_zero` | `arena_new_zero` | Arena | G277 | `arena_size` | `Arena\arena_size\arena_new_zero` | 9,2 | - |
| own | 216 | fn | `lm_own_arena_copy_bytes` | `arena_copy_bytes` | Arena | G278 | `arena_source_byte_count` | `Arena\arena_source_byte_count\arena_copy_bytes` | 9,2 | - |
| own | 226 | fn | `lm_own_arena_add_lazy_edge` | `arena_add_lazy_edge` | Arena | G281 | `target_source_source_ptr_size_patch_slot` | `Arena\target_source_source_ptr_size_patch_slot\arena_add_lazy_edge` | 9,2 | - |
| own | 240 | fn | `lm_own_tree_cut` | `tree_cut` | Arena | G279 | `arena_to_int` | `Arena\arena_to_int\tree_cut` | 9,2,4a,3 | - |
| own | 246 | fn | `lm_own_arena_absorb` | `arena_absorb` | Arena | G280 | `target_source` | `Arena\target_source\arena_absorb` | 9,2 | - |
| own | 298 | fn | `lm_own_arena_grow_bytes` | `arena_grow_bytes` | Arena | G276 | `arena_old_block_old_size_new_size` | `Arena\arena_old_block_old_size_new_size\arena_grow_bytes` | 9,2 | - |

## 8. Файлы

- `groups.tsv` и `definitions.tsv` — машинные таблицы; содержание совпадает с разделами 6 и 7.
- `groups_p0.py` — скрипт версии 2 (правила раздела 5 в коде). Запуск: `python -I -B groups_p0.py <папка>`; ключ `--ignore-const` — вариант без квалификатора, которого решения Опуса не принимают.
- `run-default.log` — вывод прогона по умолчанию.
