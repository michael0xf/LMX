# Группы порта парсера P0 (H22, версия 3)

Запрос: H22 от Опуса. Решения Опуса по таблице `883dcc62b` приняты и записаны в [GROUP-NAMES.md, #decisions-parser](../../../../design/plan-first-item/GROUP-NAMES.md#decisions-parser). Версия 2 покрывала весь порт на `selfbuild`: 367 определений. Версия 3 — замороженный набор: 374 определения по [P0-SCOPE](../../sonnet/parser-port/P0-SCOPE.md), раздел 1.

- Исходники (версия 3): `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2`, `dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2`, `dev/leaf_writer/opus/l1/tree1c/src/l2src/p0_text.lm2`, `selfbuild/src/l2src/p0_own.lm2`. Слова правила 8 — замороженный `dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2` (54 слова; в версии 2 брались из `selfbuild`, 49). Только чтение.
- Файлы этой папки: этот документ; [groups.tsv](groups.tsv) (300 групп); [definitions.tsv](definitions.tsv) (374 определения); [groups_p0.py](groups_p0.py) (скрипт версии 3: `python -I -B groups_p0.py <папка> [--ignore-const]`); [run-default.log](run-default.log) (вывод прогона по умолчанию).

Разделы 1, 6, 7 и 8 версии 3 пересобраны скриптом из замороженного набора. Разделы 2–4 описывают решения и изменения версии 2 на `selfbuild`: номера строк и имена групп в них относятся к версии 2 и сохранены как история. Раздел 5 — правила, действующие и в версии 3.

## 1. Итоги

| корень | файл | определений | групп | слитых (правило 3) | по входам (правило 2) | по результату (правило 5) |
|---|---|---|---|---|---|---|
| `Parser` | `p0_parser.lm2` | 318 | 264 | 38 | 256 | 8 |
| `Scan` | `p0_scan.lm2` | 16 | 6 | 3 | 6 | 0 |
| `Text` | `p0_text.lm2` | 15 | 8 | 2 | 8 | 0 |
| `Arena` | `p0_own.lm2`: аллокаторы с `c.LmOwnArena@` на входе | 9 | 7 | 2 | 7 | 0 |
| `Memory` | `p0_own.lm2`: остальные аллокаторы | 16 | 15 | 1 | 14 | 1 |
| **всего** | | **374** | **300** | **46** | **291** | **9** |

Переименования: суффикс `_to_` (шаг 4a) у 63 групп; типы входов (шаг 4b) у 32; квалификатор в имени (4q) у 20; правило 8 у 1. Открытых групп: 0. Правило 8 для `dump_indent` подтверждено Опусом (раздел 3, пункт 1).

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

- **Правило 9.** Все 374 определения — методы: в теле каждого есть CODE (проверено скриптом).
- **Правило 3.** Внутри корня одинаковая DATA (вход: квалификатор, тип, имя по порядку; результат: квалификатор и тип) — одна группа.
- **Правила 2 и 5.** Основа имени — имена входов в написанном порядке через `_`, а у группы без входов — тип результата.
- **Правило 4, шаг 4a.** Суффикс `_to_<тип результата>` у групп одного корня с общими именами входов и разным результатом или типом. Группы без результата суффикса не получают.
- **Правило 4, шаг 4b.** Если имена всё ещё совпадают, после имён входов добавляются типы тех входов, в которых группы различаются. Здесь берутся только совпавшие группы.
- **Правило 4q (решение Опуса).** Квалификатор стоит непосредственно перед своим типом.
- **Правило 8.** Слово языка или имя метода снимается как в правиле 4; для группы без результата см. раздел 3, пункт 1.
- **Запись типов в именах.** `T@` → `ref_T` (`char@` → `ref_char`, `size_t@` → `ref_size_t`); `T@@` → `ref_ref_T` (`c.LmP0Trailer@@` → `ref_ref_LmP0Trailer`); дверь `c.` опускается (`c.LmP0Node@` → `ref_LmP0Node`).

## 6. Таблица групп (300)

Строка группы: идентификатор, корень, имя, входы, результат, число методов, правила (2 или 5 — основа имени; 3 — слияние; 4a, 4b, 4q, 8 — переименование), открыто. Под строкой — методы группы без префикса. Машинная таблица [groups.tsv](groups.tsv) дополнительно даёт место каждого метода (`файл:строка`, ключ к [definitions.tsv](definitions.tsv)).

| группа | корень | имя группы | входы (квалификатор тип имя) | результат | методов | правила | открыто |
|---|---|---|---|---|---|---|---|
| G001 | Parser | `base_level` | `size_t base_level` | `c.LmP0DisabledState@` | 1 | 2 | - |
| | методы: `disabled_state_new` | | | | | | |
| G002 | Parser | `column` | `size_t column` | `size_t` | 1 | 2 | - |
| | методы: `indent_tab_column` | | | | | | |
| G003 | Parser | `data_byte_count_body_start_body_end` | `const: char@ data, size_t byte_count, size_t@ body_start, size_t@ body_end` | — | 1 | 2 | - |
| | методы: `block_atom_body_span` | | | | | | |
| G004 | Parser | `destination_source` | `c.LmP0Structure@ destination, c.LmP0Structure@ source` | — | 1 | 2 | - |
| | методы: `append_field_chain` | | | | | | |
| G005 | Parser | `document` | `c.LmP0Document@ document` | — | 3 | 2 | - |
| | методы: `document_destroy_owners`, `document_freeze_tree`, `document_destroy` | | | | | | |
| G006 | Parser | `document_anchor_pointer` | `c.LmP0Document@ document, const: char@ anchor_pointer` | — | 1 | 2 | - |
| | методы: `probe_anchor` | | | | | | |
| G007 | Parser | `document_atom_node_text_byte_count_start_end_index` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t byte_count, size_t start, size_t end_index` | `int` | 1 | 2 | - |
| | методы: `scan_quoted_atom_marks` | | | | | | |
| G008 | Parser | `document_atom_node_text_content_start_content_end_atom_start_atom_line_atom_column` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t content_start, size_t content_end, size_t atom_start, size_t atom_line, size_t atom_column` | `int` | 1 | 2 | - |
| | методы: `scan_string_marks` | | | | | | |
| G009 | Parser | `document_atom_node_text_start_limit_index_span_line_span_column_atom_char` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t start, size_t limit_index, size_t span_line, size_t span_column, size_t atom_char` | `int` | 1 | 2 | - |
| | методы: `record_string_mark` | | | | | | |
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
| G032 | Parser | `document_p0_node` | `c.LmP0Document@ document, c.LmP0Node@ p0_node` | `int` | 4 | 2 | - |
| | методы: `postprocess_node`, `check_conditionals_node`, `lower_types_frame`, `lower_types_node` | | | | | | |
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
| G074 | Parser | `document_structure` | `c.LmP0Document@ document, c.LmP0Structure@ structure` | `int` | 4 | 2 | - |
| | методы: `group_segments`, `finish_segments`, `check_conditionals_structure`, `lower_types_structure` | | | | | | |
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
| G081 | Parser | `document_structure_text_byte_count_index_line_column` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `consume_brace_mark` | | | | | | |
| G082 | Parser | `document_structure_text_byte_count_index_line_column_record` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column, int record` | `int` | 1 | 2 | - |
| | методы: `skip_brace_mark_ex` | | | | | | |
| G083 | Parser | `document_structure_text_byte_count_line_column_offset` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset` | `int` | 1 | 2 | - |
| | методы: `parse_fields_into` | | | | | | |
| G084 | Parser | `document_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, size_t short_source_level, size_t initial_source_level, size_t@ index` | `int` | 1 | 2 | - |
| | методы: `parse_fields_until` | | | | | | |
| G085 | Parser | `document_structure_text_byte_count_line_column_offset_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t index` | `int` | 1 | 2 | - |
| | методы: `append_positional_skip` | | | | | | |
| G086 | Parser | `document_structure_text_byte_count_line_column_offset_level` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t level` | `int` | 1 | 2 | - |
| | методы: `parse_item_fields_into` | | | | | | |
| G087 | Parser | `document_structure_text_byte_count_line_column_offset_open_index_close_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t open_index, size_t close_index` | `int` | 2 | 2 | - |
| | методы: `index_content`, `append_prefix_group` | | | | | | |
| G088 | Parser | `document_structure_text_byte_count_line_column_offset_start_end_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t start, size_t end_index` | `int` | 1 | 2 | - |
| | методы: `append_atom_slice` | | | | | | |
| G089 | Parser | `document_structure_text_byte_count_line_column_offset_start_end_index_implicit_address_base` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t start, size_t end_index, int implicit_address_base` | `int` | 1 | 2 | - |
| | методы: `append_compact_atom_pieces` | | | | | | |
| G090 | Parser | `document_structure_text_byte_count_line_column_start_limit_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t start, size_t limit_index` | `int` | 1 | 2 | - |
| | методы: `record_mix_mark` | | | | | | |
| G091 | Parser | `document_target_source_line_column` | `c.LmP0Document@ document, c.LmP0IndentStack@ target, const: c.LmP0IndentStack@ source, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `indent_stack_copy` | | | | | | |
| G092 | Parser | `document_target_text_byte_count_line_column_offset_flags_out_body` | `c.LmP0Document@ document, c.LmP0Node@ target, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, c.LmP0Structure@@ out_body` | `int` | 1 | 2 | - |
| | методы: `parse_trailer_item` | | | | | | |
| G093 | Parser | `document_text_byte_count_base_line_base_column_group_group_item_flags_group_indent_group_dots_quiet_out_structure` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t base_line, size_t base_column, int group, unsigned group_item_flags, size_t group_indent, size_t group_dots, int quiet, c.LmP0Structure@@ out_structure` | `int` | 1 | 2 | - |
| | методы: `parse_nested` | | | | | | |
| G094 | Parser | `document_text_byte_count_index_line_base_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t base_column` | `int` | 3 | 2 | - |
| | методы: `scan_c_char`, `scan_c_prefixed_quote`, `scan_python_string` | | | | | | |
| G095 | Parser | `document_text_byte_count_index_line_column_include_implicit_type` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column, int include_implicit_type` | `int` | 1 | 2 | - |
| | методы: `field_start_looks_explicit_frame` | | | | | | |
| G096 | Parser | `document_text_byte_count_index_line_column_out_end_out_canonical` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column, size_t@ out_end, int@ out_canonical` | `int` | 1 | 2 | - |
| | методы: `depth_designator` | | | | | | |
| G097 | Parser | `document_text_byte_count_index_line_column_quoted_head_implicit_address_base` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column, int@ quoted_head, int@ implicit_address_base` | `int` | 1 | 2 | - |
| | методы: `scan_head` | | | | | | |
| G098 | Parser | `document_text_byte_count_index_line_column_ref_size_t_to_int` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column` | `int` | 1 | 2,4a,4b | - |
| | методы: `skip_brace_mark` | | | | | | |
| G099 | Parser | `document_text_byte_count_index_line_column_size_t_to_int` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column` | `int` | 1 | 2,4a,4b | - |
| | методы: `require_quoted_token_boundary` | | | | | | |
| G100 | Parser | `document_text_byte_count_index_quote_line_base_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, char quote, size_t line, size_t base_column` | `int` | 1 | 2 | - |
| | методы: `scan_quoted` | | | | | | |
| G101 | Parser | `document_text_byte_count_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column` | `int` | 2 | 2 | - |
| | методы: `validate_dash_fence_line`, `validate_disabled_item_text` | | | | | | |
| G102 | Parser | `document_text_byte_count_line_column_colon_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ colon_index` | `int` | 1 | 2 | - |
| | методы: `find_colon` | | | | | | |
| G103 | Parser | `document_text_byte_count_line_column_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ index` | `int` | 1 | 2 | - |
| | методы: `skip_leading_brace_marks` | | | | | | |
| G104 | Parser | `document_text_byte_count_line_column_index_record` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ index, int record` | `int` | 1 | 2 | - |
| | методы: `skip_leading_brace_marks_ex` | | | | | | |
| G105 | Parser | `document_text_byte_count_line_column_open_index_close_index_item_flags_out_structure` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t open_index, size_t close_index, unsigned item_flags, c.LmP0Structure@@ out_structure` | `int` | 1 | 2 | - |
| | методы: `parse_group` | | | | | | |
| G106 | Parser | `document_text_byte_count_line_column_out_is_mix` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, int@ out_is_mix` | `int` | 1 | 2 | - |
| | методы: `line_is_standalone_mix_run` | | | | | | |
| G107 | Parser | `document_text_byte_count_line_column_out_prefix_start_out_prefix_end_out_anchor` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ out_prefix_start, size_t@ out_prefix_end, size_t@ out_anchor` | `int` | 1 | 2 | - |
| | методы: `scan_leading_mix_prefix` | | | | | | |
| G108 | Parser | `document_text_byte_count_open_index_line_base_column_close_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t open_index, size_t line, size_t base_column, size_t@ close_index` | `int` | 2 | 2 | - |
| | методы: `find_matching_paren`, `find_matching_bracket` | | | | | | |
| G109 | Parser | `document_text_byte_count_open_index_line_column_after_close_out` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t open_index, size_t line, size_t column, size_t@ after, size_t@ close_out` | `int` | 1 | 2 | - |
| | методы: `counter_after` | | | | | | |
| G110 | Parser | `document_text_byte_count_start_index_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t start, size_t index, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `joined_dot_refused` | | | | | | |
| G111 | Parser | `document_text_byte_count_start_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t start, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `surface_tail_refused` | | | | | | |
| G112 | Parser | `document_text_end_index_start_line_column_piece_end` | `c.LmP0Document@ document, const: char@ text, size_t end_index, size_t start, size_t line, size_t column, size_t@ piece_end` | `int` | 1 | 2 | - |
| | методы: `compact_piece` | | | | | | |
| G113 | Parser | `document_to_const_ref_LmP0Diagnostic` | `const: c.LmP0Document@ document` | `const: c.LmP0Diagnostic@` | 1 | 2,4a | - |
| | методы: `document_diagnostic` | | | | | | |
| G114 | Parser | `document_to_const_ref_LmP0Node` | `const: c.LmP0Document@ document` | `const: c.LmP0Node@` | 1 | 2,4a | - |
| | методы: `document_root` | | | | | | |
| G115 | Parser | `document_to_ref_LmP0Dump` | `const: c.LmP0Document@ document` | `c.LmP0Dump@` | 1 | 2,4a | - |
| | методы: `dump_alloc_struct` | | | | | | |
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
| G122 | Parser | `dump` | `c.LmP0Dump@ dump` | — | 2 | 2 | - |
| | методы: `dump_delete`, `dump_free_struct` | | | | | | |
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
| G136 | Parser | `field_@c.LmP0Field_to_ref_LmP0Field` | `@c.LmP0Field field` | `c.LmP0Field@` | 1 | 2,4a,4b | - |
| | методы: `type_adjacent` | | | | | | |
| G137 | Parser | `field_array_chain_kind_depth_operand_next` | `@c.LmP0Field field, @int array_chain, @int kind, @size_t depth, @@c.LmP0Node operand, @@c.LmP0Field next` | `int` | 1 | 2 | - |
| | методы: `type_level` | | | | | | |
| G138 | Parser | `field_ref_LmP0Field_to_ref_LmP0Field` | `c.LmP0Field@ field` | `c.LmP0Field@` | 1 | 2,4a,4b | - |
| | методы: `lower_types_first_live` | | | | | | |
| G139 | Parser | `field_to_int` | `const: c.LmP0Field@ field` | `int` | 1 | 2,4a | - |
| | методы: `lower_types_field_live` | | | | | | |
| G140 | Parser | `frame_to_const_ref_LmP0Structure` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `frame_body` | | | | | | |
| G141 | Parser | `frame_to_const_ref_LmP0Text` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `frame_head` | | | | | | |
| G142 | Parser | `frame_to_const_ref_LmP0Trailer` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Trailer@` | 1 | 2,4a | - |
| | методы: `frame_trailer` | | | | | | |
| G143 | Parser | `frame_to_int` | `const: c.LmP0Frame@ frame` | `int` | 2 | 2,4a | - |
| | методы: `colon_frame_empty`, `end_closes_empty_colon` | | | | | | |
| G144 | Parser | `indent_column_dot_level_base_indent_column_base_dot_level` | `size_t indent_column, size_t dot_level, size_t base_indent_column, size_t base_dot_level` | `int` | 1 | 2 | - |
| | методы: `layout_prefix_is_deeper` | | | | | | |
| G145 | Parser | `kind` | `c.LmP0NodeKind kind` | `const: char@` | 1 | 2 | - |
| | методы: `node_kind_class_name` | | | | | | |
| G146 | Parser | `m` | `c.LmP0DisabledScan@ m` | — | 1 | 2 | - |
| | методы: `disabled_scan_close` | | | | | | |
| G147 | Parser | `object` | `@ object` | — | 4 | 2 | - |
| | методы: `indent_stack_free_any`, `field_parse_loop_frame_delete_any`, `stack_free_any`, `pending_mix_free_any` | | | | | | |
| G148 | Parser | `p0_node` | `c.LmP0Node@ p0_node` | — | 2 | 2 | - |
| | методы: `free_node`, `close_empty_by_end_in_node` | | | | | | |
| G149 | Parser | `p0_node_const_ref_LmP0Node_to_int` | `const: c.LmP0Node@ p0_node` | `int` | 3 | 2,4a,4b | - |
| | методы: `field_expects_next`, `lower_types_live`, `lower_types_part` | | | | | | |
| G150 | Parser | `p0_node_name_const_ref_LmP0Text_to_int` | `const: c.LmP0Node@ p0_node, const: c.LmP0Text@ name` | `int` | 1 | 2,4a,4b | - |
| | методы: `atom_names` | | | | | | |
| G151 | Parser | `p0_node_name_const_ref_char_to_int` | `const: c.LmP0Node@ p0_node, const: char@ name` | `int` | 1 | 2,4a,4b | - |
| | методы: `node_head_is` | | | | | | |
| G152 | Parser | `p0_node_ref_LmP0Node_to_int` | `c.LmP0Node@ p0_node` | `int` | 2 | 2,4a,4b | - |
| | методы: `active_node`, `node_keeps_source_child_level` | | | | | | |
| G153 | Parser | `p0_node_to_const_ref_LmP0Frame` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Frame@` | 1 | 2,4a | - |
| | методы: `node_frame` | | | | | | |
| G154 | Parser | `p0_node_to_const_ref_LmP0Structure` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `node_structure` | | | | | | |
| G155 | Parser | `p0_node_to_const_ref_LmP0Text` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `node_atom` | | | | | | |
| G156 | Parser | `p0_node_to_ref_LmP0Structure` | `c.LmP0Node@ p0_node` | `c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `node_child_structure` | | | | | | |
| G157 | Parser | `p0_node_to_ref_ref_LmP0Trailer` | `c.LmP0Node@ p0_node` | `c.LmP0Trailer@@` | 1 | 2,4a | - |
| | методы: `node_trailer_slot` | | | | | | |
| G158 | Parser | `p0_node_wanted` | `c.LmP0Node@ p0_node, char wanted` | `int` | 1 | 2 | - |
| | методы: `node_is_mark` | | | | | | |
| G159 | Parser | `parse_stack_indent_stack_indent_stack_owned` | `c.LmOwnPtrStack@@ parse_stack, c.LmP0IndentStack@@ indent_stack, int@ indent_stack_owned` | `int` | 1 | 2 | - |
| | методы: `field_parse_fail` | | | | | | |
| G160 | Parser | `part` | `const: @c.LmP0Node part` | `int` | 2 | 2 | - |
| | методы: `type_group`, `type_square_empty` | | | | | | |
| G161 | Parser | `path_extension` | `const: char@ path, const: char@ extension` | `int` | 1 | 2 | - |
| | методы: `path_has_extension` | | | | | | |
| G162 | Parser | `path_out_document` | `const: char@ path, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_file` | | | | | | |
| G163 | Parser | `path_probe_out_document` | `const: char@ path, c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_file_observed` | | | | | | |
| G164 | Parser | `pending_ref_LmP0PendingDelimiter` | `c.LmP0PendingDelimiter@ pending` | — | 2 | 2,4b | - |
| | методы: `pending_delimiter_clear`, `pending_delimiter_delete` | | | | | | |
| G165 | Parser | `pending_ref_LmP0PendingMix` | `c.LmP0PendingMix@ pending` | — | 2 | 2,4b | - |
| | методы: `pending_mix_free`, `pending_mix_delete` | | | | | | |
| G166 | Parser | `phase` | `int phase` | `c.LmP0PostprocessFrame@` | 1 | 2 | - |
| | методы: `postprocess_frame_new` | | | | | | |
| G167 | Parser | `phase_indent` | `int phase, size_t indent` | `c.LmP0DumpFrame@` | 1 | 2 | - |
| | методы: `dump_frame_new` | | | | | | |
| G168 | Parser | `positions_value` | `c.LmP0IndentStack@ positions, size_t value` | `int` | 1 | 2 | - |
| | методы: `positions_push` | | | | | | |
| G169 | Parser | `probe` | `c.LmP0BoundaryProbe@ probe` | `c.LmP0Document@` | 1 | 2 | - |
| | методы: `document_new` | | | | | | |
| G170 | Parser | `probe_out_document` | `c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_begin` | | | | | | |
| G171 | Parser | `ptr` | `@ ptr` | — | 1 | 2 | - |
| | методы: `free` | | | | | | |
| G172 | Parser | `ref_LmOwnPtrStack` | — | `c.LmOwnPtrStack@` | 2 | 5 | - |
| | методы: `postprocess_stack_new`, `dump_stack_new` | | | | | | |
| G173 | Parser | `ref_LmP0Dump` | — | `c.LmP0Dump@` | 1 | 5 | - |
| | методы: `dump_new` | | | | | | |
| G174 | Parser | `ref_LmP0IndentStack` | — | `c.LmP0IndentStack@` | 1 | 5 | - |
| | методы: `indent_stack_new_empty` | | | | | | |
| G175 | Parser | `ref_LmP0PendingDelimiter` | — | `c.LmP0PendingDelimiter@` | 1 | 5 | - |
| | методы: `pending_delimiter_new` | | | | | | |
| G176 | Parser | `ref_LmP0PendingMix` | — | `c.LmP0PendingMix@` | 1 | 5 | - |
| | методы: `pending_mix_new` | | | | | | |
| G177 | Parser | `ref_LmP0Stack` | — | `c.LmP0Stack@` | 1 | 5 | - |
| | методы: `stack_new` | | | | | | |
| G178 | Parser | `ref_LmP0StreamEvent` | — | `c.LmP0StreamEvent@` | 1 | 5 | - |
| | методы: `stream_event_new` | | | | | | |
| G179 | Parser | `ref_LmP0Text` | — | `c.LmP0Text@` | 1 | 5 | - |
| | методы: `text_ref_new_empty` | | | | | | |
| G180 | Parser | `role` | `c.LmP0TrailerRole role` | `int` | 1 | 2 | - |
| | методы: `trailer_role_is_tail_cutter` | | | | | | |
| G181 | Parser | `role_target` | `c.LmP0TrailerRole role, const: c.LmP0Node@ target` | `int` | 1 | 2 | - |
| | методы: `trailer_role_accepts_target` | | | | | | |
| G182 | Parser | `scan` | `c.LmP0LayoutScan@ scan` | — | 1 | 2 | - |
| | методы: `layout_c_quoted_ends` | | | | | | |
| G183 | Parser | `scan_kind_line_start_line` | `c.LmP0FenceScan@ scan, int kind, size_t line_start, size_t line` | — | 1 | 2 | - |
| | методы: `fence_scan_start` | | | | | | |
| G184 | Parser | `source_byte_count` | `const: char@ source, size_t byte_count` | `size_t` | 1 | 2 | - |
| | методы: `single_line_from` | | | | | | |
| G185 | Parser | `source_byte_count_incomplete_scan` | `const: char@ source, size_t byte_count, int incomplete, c.LmP0LayoutScan@ scan` | `int` | 1 | 2 | - |
| | методы: `prefix_scan_step` | | | | | | |
| G186 | Parser | `source_byte_count_incomplete_scan_from` | `const: char@ source, size_t byte_count, int incomplete, c.LmP0LayoutScan@ scan, size_t from` | `int` | 1 | 2 | - |
| | методы: `layout_scan_prefix` | | | | | | |
| G187 | Parser | `source_byte_count_index_incomplete` | `const: char@ source, size_t byte_count, size_t index, int incomplete` | `int` | 1 | 2 | - |
| | методы: `break_provisional` | | | | | | |
| G188 | Parser | `source_byte_count_line_start_line_end_offset_line` | `const: char@ source, size_t byte_count, size_t line_start, size_t line_end, size_t@ offset, size_t@ line` | — | 1 | 2 | - |
| | методы: `advance_layout_line` | | | | | | |
| G189 | Parser | `source_byte_count_scan_start_has_prefix_prefix_indent_prefix_dots` | `const: char@ source, size_t byte_count, c.LmP0LayoutScan@ scan, size_t start, int has_prefix, size_t prefix_indent, size_t prefix_dots` | — | 1 | 2 | - |
| | методы: `layout_scan_start` | | | | | | |
| G190 | Parser | `source_byte_count_start` | `const: char@ source, size_t byte_count, size_t start` | `size_t` | 2 | 2 | - |
| | методы: `find_physical_line_end`, `find_layout_line_end` | | | | | | |
| G191 | Parser | `source_byte_count_start_has_prefix_prefix_indent_prefix_dots` | `const: char@ source, size_t byte_count, size_t start, int has_prefix, size_t prefix_indent, size_t prefix_dots` | `size_t` | 1 | 2 | - |
| | методы: `find_layout_line_end_from` | | | | | | |
| G192 | Parser | `source_byte_count_start_out_offset_out_indent_column_out_dot_level` | `const: char@ source, size_t byte_count, size_t start, size_t@ out_offset, size_t@ out_indent_column, size_t@ out_dot_level` | — | 1 | 2 | - |
| | методы: `scan_layout_prefix` | | | | | | |
| G193 | Parser | `source_line_start_line_end_eq_count` | `const: char@ source, size_t line_start, size_t line_end, size_t eq_count` | `int` | 1 | 2 | - |
| | методы: `match_block_string_fence_line` | | | | | | |
| G194 | Parser | `source_line_start_line_end_star_count` | `const: char@ source, size_t line_start, size_t line_end, size_t star_count` | `int` | 1 | 2 | - |
| | методы: `match_raw_comment_fence_line` | | | | | | |
| G195 | Parser | `source_out_document` | `const: char@ source, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_string` | | | | | | |
| G196 | Parser | `source_source_length` | `const: char@ source, size_t source_length` | `int` | 1 | 2 | - |
| | методы: `source_has_question` | | | | | | |
| G197 | Parser | `source_source_length_out_document_const_@char_@@c.LmP0Document_to_int` | `const: @char source, size_t source_length, @@c.LmP0Document out_document` | `int` | 1 | 2,4a,4b | - |
| | методы: `type_head` | | | | | | |
| G198 | Parser | `source_source_length_out_document_const_ref_char_ref_ref_LmP0Document_to_int` | `const: char@ source, size_t source_length, c.LmP0Document@@ out_document` | `int` | 1 | 2,4a,4b | - |
| | методы: `parse_bytes` | | | | | | |
| G199 | Parser | `source_source_length_probe_out_document` | `const: char@ source, size_t source_length, c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `parse_bytes_observed` | | | | | | |
| G200 | Parser | `source_start_limit_index_out_offset_out_column` | `const: char@ source, size_t start, size_t limit_index, size_t@ out_offset, size_t@ out_column` | — | 1 | 2 | - |
| | методы: `scan_indent_column` | | | | | | |
| G201 | Parser | `source_start_limit_index_to_int` | `const: char@ source, size_t start, size_t limit_index` | `int` | 1 | 2,4a | - |
| | методы: `line_rest_is_horizontal_space` | | | | | | |
| G202 | Parser | `source_start_limit_index_to_size_t` | `const: char@ source, size_t start, size_t limit_index` | `size_t` | 2 | 2,4a | - |
| | методы: `visual_column_between`, `count_line_breaks` | | | | | | |
| G203 | Parser | `stack_event_level` | `c.LmP0Stack@ stack, size_t event_level` | `size_t` | 1 | 2 | - |
| | методы: `stack_collapse_soft_to_event` | | | | | | |
| G204 | Parser | `stack_frame_ref_LmP0DumpFrame_to_int` | `c.LmOwnPtrStack@ stack, c.LmP0DumpFrame@ frame` | `int` | 1 | 2,4a,4b | - |
| | методы: `dump_push_frame` | | | | | | |
| G205 | Parser | `stack_frame_ref_LmP0PostprocessFrame_to_int` | `c.LmOwnPtrStack@ stack, c.LmP0PostprocessFrame@ frame` | `int` | 1 | 2,4a,4b | - |
| | методы: `postprocess_push_frame` | | | | | | |
| G206 | Parser | `stack_level` | `c.LmP0Stack@ stack, size_t level` | — | 1 | 2 | - |
| | методы: `stack_truncate_deeper` | | | | | | |
| G207 | Parser | `stack_level_to_int` | `const: c.LmP0Stack@ stack, size_t level` | `int` | 1 | 2,4a | - |
| | методы: `stack_level_is_trailer_body` | | | | | | |
| G208 | Parser | `stack_p0_node` | `c.LmOwnPtrStack@ stack, c.LmP0Node@ p0_node` | `int` | 2 | 2 | - |
| | методы: `postprocess_push_node`, `postprocess_push_frame_wrap` | | | | | | |
| G209 | Parser | `stack_p0_node_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Node@ p0_node, size_t indent` | `int` | 1 | 2 | - |
| | методы: `dump_push_node` | | | | | | |
| G210 | Parser | `stack_pending` | `const: c.LmP0Stack@ stack, const: c.LmP0PendingDelimiter@ pending` | `size_t` | 1 | 2 | - |
| | методы: `stream_block_string_level` | | | | | | |
| G211 | Parser | `stack_ref_LmOwnPtrStack` | `c.LmOwnPtrStack@ stack` | — | 1 | 2,4b | - |
| | методы: `field_parse_loop_stack_delete` | | | | | | |
| G212 | Parser | `stack_ref_LmP0IndentStack` | `c.LmP0IndentStack@ stack` | — | 2 | 2,4b | - |
| | методы: `indent_stack_free`, `indent_stack_delete` | | | | | | |
| G213 | Parser | `stack_ref_LmP0Stack` | `c.LmP0Stack@ stack` | — | 2 | 2,4b | - |
| | методы: `stack_free`, `stack_delete` | | | | | | |
| G214 | Parser | `stack_ref_ref_LmOwnPtrStack` | `c.LmOwnPtrStack@@ stack` | — | 2 | 2,4b | - |
| | методы: `postprocess_stack_delete`, `dump_stack_delete` | | | | | | |
| G215 | Parser | `stack_structure` | `c.LmOwnPtrStack@ stack, c.LmP0Structure@ structure` | `int` | 1 | 2 | - |
| | методы: `postprocess_push_structure` | | | | | | |
| G216 | Parser | `stack_structure_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Structure@ structure, size_t indent` | `int` | 1 | 2 | - |
| | методы: `dump_push_structure` | | | | | | |
| G217 | Parser | `stack_to_size_t` | `const: c.LmP0Stack@ stack` | `size_t` | 1 | 2,4a | - |
| | методы: `stack_top_level` | | | | | | |
| G218 | Parser | `stack_trailer` | `c.LmOwnPtrStack@ stack, c.LmP0Trailer@ trailer` | `int` | 1 | 2 | - |
| | методы: `postprocess_push_trailer` | | | | | | |
| G219 | Parser | `stack_trailer_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Trailer@ trailer, size_t indent` | `int` | 1 | 2 | - |
| | методы: `dump_push_trailer` | | | | | | |
| G220 | Parser | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `c.LmP0StreamState@ state, size_t@ offset, size_t@ line, c.LmP0IndentStack@@ indent_stack, c.LmP0Stack@@ stack, c.LmP0PendingDelimiter@@ pending, c.LmP0PendingMix@@ pending_mix, c.LmP0StreamEvent@@ event, int@ has_last_physical_level, int@ group_base_set, size_t@ last_physical_level` | — | 1 | 2 | - |
| | методы: `parse_stream_load` | | | | | | |
| G221 | Parser | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level_answer` | `c.LmP0StreamState@ state, size_t offset, size_t line, c.LmP0IndentStack@ indent_stack, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, c.LmP0PendingMix@ pending_mix, c.LmP0StreamEvent@ event, int has_last_physical_level, int group_base_set, size_t last_physical_level, int answer` | `int` | 1 | 2 | - |
| | методы: `parse_stream_leave` | | | | | | |
| G222 | Parser | `state_ref_LmP0DisabledState` | `c.LmP0DisabledState@ state` | — | 1 | 2,4b | - |
| | методы: `disabled_state_delete` | | | | | | |
| G223 | Parser | `state_ref_LmP0StreamState` | `c.LmP0StreamState@ state` | — | 1 | 2,4b | - |
| | методы: `stream_state_delete` | | | | | | |
| G224 | Parser | `structure` | `c.LmP0Structure@ structure` | — | 3 | 2 | - |
| | методы: `mark_document_fields`, `structure_recount`, `close_empty_by_end_in_structure` | | | | | | |
| G225 | Parser | `structure_after_read` | `c.LmP0Structure@ structure, c.LmP0Field@ after, c.LmP0Structure@ read` | `int` | 1 | 2 | - |
| | методы: `lower_types_splice` | | | | | | |
| G226 | Parser | `structure_field` | `c.LmP0Structure@ structure, c.LmP0Field@ field` | — | 1 | 2 | - |
| | методы: `link_field` | | | | | | |
| G227 | Parser | `structure_to_const_ref_LmP0Trailer` | `const: c.LmP0Structure@ structure` | `const: c.LmP0Trailer@` | 1 | 2,4a | - |
| | методы: `structure_trailer` | | | | | | |
| G228 | Parser | `structure_to_int` | `c.LmP0Structure@ structure` | `int` | 1 | 2,4a | - |
| | методы: `pending_conditionals` | | | | | | |
| G229 | Parser | `structure_to_ref_LmP0Node` | `c.LmP0Structure@ structure` | `c.LmP0Node@` | 1 | 2,4a | - |
| | методы: `structure_last_colon_frame` | | | | | | |
| G230 | Parser | `target` | `const: c.LmP0Node@ target` | `int` | 2 | 2 | - |
| | методы: `head_is_call`, `return_closes_declaration` | | | | | | |
| G231 | Parser | `text` | `c.LmP0Text@ text` | — | 1 | 2 | - |
| | методы: `text_ref_delete` | | | | | | |
| G232 | Parser | `text_byte_count` | `const: char@@ text, size_t@ byte_count` | — | 2 | 2 | - |
| | методы: `trim_right`, `trim_trailing_line_comment` | | | | | | |
| G233 | Parser | `text_byte_count_index_base_line_base_column_out_line_out_column` | `const: char@ text, size_t byte_count, size_t index, size_t base_line, size_t base_column, size_t@ out_line, size_t@ out_column` | — | 1 | 2 | - |
| | методы: `position_in_slice` | | | | | | |
| G234 | Parser | `text_byte_count_index_to_int` | `const: char@ text, size_t byte_count, size_t index` | `int` | 2 | 2,4a | - |
| | методы: `dot_operator_at`, `dot_boundary_at` | | | | | | |
| G235 | Parser | `text_byte_count_index_to_size_t` | `const: char@ text, size_t byte_count, size_t index` | `size_t` | 1 | 2,4a | - |
| | методы: `mark_skip_protected` | | | | | | |
| G236 | Parser | `text_byte_count_known` | `const: char@ text, size_t byte_count, size_t known` | `size_t` | 1 | 2 | - |
| | методы: `single_line_known` | | | | | | |
| G237 | Parser | `text_byte_count_line_column` | `const: char@ text, size_t byte_count, size_t line, size_t column` | `size_t` | 1 | 2 | - |
| | методы: `offset_from_line_column` | | | | | | |
| G238 | Parser | `text_byte_count_name_allow_bare` | `const: char@ text, size_t byte_count, const: char@ name, int allow_bare` | `int` | 1 | 2 | - |
| | методы: `text_has_prefix_name` | | | | | | |
| G239 | Parser | `text_byte_count_open_index_close_index_single_line_from` | `const: char@ text, size_t byte_count, size_t open_index, size_t close_index, size_t@ single_line_from` | `int` | 1 | 2 | - |
| | методы: `body_spans_lines` | | | | | | |
| G240 | Parser | `text_byte_count_out_dash_count` | `const: char@ text, size_t byte_count, size_t@ out_dash_count` | `c.LmP0DashFenceStatus` | 2 | 2 | - |
| | методы: `dash_fence_status`, `dash_fence_status_after_comment_trim` | | | | | | |
| G241 | Parser | `text_byte_count_start` | `const: char@ text, size_t byte_count, size_t start` | `size_t` | 1 | 2 | - |
| | методы: `skip_python_string_unchecked` | | | | | | |
| G242 | Parser | `text_byte_count_start_closed` | `const: char@ text, size_t byte_count, size_t start, int@ closed` | `size_t` | 1 | 2 | - |
| | методы: `scan_brace_mark_unchecked` | | | | | | |
| G243 | Parser | `text_byte_count_start_fence_char` | `const: char@ text, size_t byte_count, size_t start, char fence_char` | `size_t` | 1 | 2 | - |
| | методы: `skip_fence_block_unchecked` | | | | | | |
| G244 | Parser | `text_byte_count_start_index` | `const: char@ text, size_t byte_count, size_t start, size_t index` | `int` | 2 | 2 | - |
| | методы: `dot_ends_piece`, `depth_stop_at` | | | | | | |
| G245 | Parser | `text_byte_count_start_out_end` | `const: char@ text, size_t byte_count, size_t start, size_t@ out_end` | `int` | 1 | 2 | - |
| | методы: `find_python_string_end` | | | | | | |
| G246 | Parser | `text_byte_count_to_LmP0TrailerRole` | `const: char@ text, size_t byte_count` | `c.LmP0TrailerRole` | 2 | 2,4a | - |
| | методы: `trailer_role`, `legacy_trailer_role` | | | | | | |
| G247 | Parser | `text_byte_count_to_size_t` | `const: char@ text, size_t byte_count` | `size_t` | 1 | 2,4a | - |
| | методы: `count_characters` | | | | | | |
| G248 | Parser | `text_end_index_index` | `const: char@ text, size_t end_index, size_t index` | `int` | 1 | 2 | - |
| | методы: `level_dot_at` | | | | | | |
| G249 | Parser | `text_end_index_pos` | `const: char@ text, size_t end_index, size_t pos` | `int` | 1 | 2 | - |
| | методы: `type_base_follows` | | | | | | |
| G250 | Parser | `text_end_index_start_after` | `const: char@ text, size_t end_index, size_t start, size_t@ after` | `int` | 3 | 2 | - |
| | методы: `skip_exact`, `skip_bounded`, `empty_square_at` | | | | | | |
| G251 | Parser | `text_end_index_start_count` | `const: char@ text, size_t end_index, size_t start, size_t@ count` | `size_t` | 1 | 2 | - |
| | методы: `scan_suffix_run` | | | | | | |
| G252 | Parser | `text_head_size` | `const: char@ text, size_t head_size` | `int` | 1 | 2 | - |
| | методы: `head_is_simple_word` | | | | | | |
| G253 | Parser | `text_head_size_base_end_base_kind` | `const: char@ text, size_t head_size, size_t@ base_end, int@ base_kind` | `int` | 1 | 2 | - |
| | методы: `lower_types_head` | | | | | | |
| G254 | Parser | `text_head_size_base_end_count_kind` | `const: char@ text, size_t head_size, size_t@ base_end, size_t@ count, int@ kind` | `int` | 1 | 2 | - |
| | методы: `head_split` | | | | | | |
| G255 | Parser | `text_head_size_base_end_kind` | `const: char@ text, size_t head_size, size_t@ base_end, int@ kind` | `int` | 1 | 2 | - |
| | методы: `split_base` | | | | | | |
| G256 | Parser | `text_index` | `const: char@ text, size_t index` | `int` | 1 | 2 | - |
| | методы: `index_is_line_start` | | | | | | |
| G257 | Parser | `text_open_index_close_index` | `const: char@ text, size_t open_index, size_t close_index` | `int` | 1 | 2 | - |
| | методы: `index_has_deeper_event` | | | | | | |
| G258 | Parser | `text_pos_byte_count` | `const: char@ text, size_t pos, size_t byte_count` | `size_t` | 1 | 2 | - |
| | методы: `quote_run` | | | | | | |
| G259 | Parser | `text_start_head_end` | `const: char@ text, size_t start, size_t head_end` | `int` | 1 | 2 | - |
| | методы: `head_ends_operator` | | | | | | |
| G260 | Parser | `trailer_to_const_ref_LmP0Structure` | `const: c.LmP0Trailer@ trailer` | `const: c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `trailer_body` | | | | | | |
| G261 | Parser | `trailer_to_const_ref_LmP0Text` | `const: c.LmP0Trailer@ trailer` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `trailer_spelling` | | | | | | |
| G262 | Parser | `trailer_to_int` | `const: c.LmP0Trailer@ trailer` | `int` | 1 | 2,4a | - |
| | методы: `colon_trailer_empty` | | | | | | |
| G263 | Parser | `value_char_to_int` | `char value` | `int` | 4 | 2,4a,4b | - |
| | методы: `is_word_byte`, `byte_ends_operand`, `is_depth_operator_byte`, `is_word_start_byte` | | | | | | |
| G264 | Parser | `value_ref_LmP0Node_to_int` | `c.LmP0Node@ value` | `int` | 1 | 2,4a,4b | - |
| | методы: `segment_standalone` | | | | | | |
| G265 | Scan | `character` | `char character` | `int` | 3 | 2 | - |
| | методы: `is_bare_identifier_start`, `is_bare_identifier_rest`, `is_hex_digit` | | | | | | |
| G266 | Scan | `text_end_index_quote_index` | `const: char@ text, size_t end_index, size_t quote_index` | `size_t` | 1 | 2 | - |
| | методы: `scan_c_quoted_token` | | | | | | |
| G267 | Scan | `text_end_index_start_out_end` | `const: char@ text, size_t end_index, size_t start, size_t@ out_end` | `int` | 1 | 2 | - |
| | методы: `scan_number_token` | | | | | | |
| G268 | Scan | `text_end_index_start_to_int` | `const: char@ text, size_t end_index, size_t start` | `int` | 3 | 2,4a | - |
| | методы: `starts_c_prefixed_quote`, `starts_c_surface_atom`, `surface_tail_is_empty` | | | | | | |
| G269 | Scan | `text_end_index_start_to_size_t` | `const: char@ text, size_t end_index, size_t start` | `size_t` | 7 | 2,4a | - |
| | методы: `scan_registry_compact_atom_piece`, `scan_c_char_token`, `scan_c_prefixed_quote_token`, `surface_prefix_length`, `scan_c_surface_atom`, `scan_c_surface_piece`, `scan_compact_atom_piece` | | | | | | |
| G270 | Scan | `value` | `char value` | `int` | 1 | 2 | - |
| | методы: `is_c_surface_top_boundary` | | | | | | |
| G271 | Text | `atom_out_payload` | `const: c.LmP0Text@ atom, c.LmP0Text@ out_payload` | `int` | 1 | 2 | - |
| | методы: `identifier_payload` | | | | | | |
| G272 | Text | `source_byte_count` | `const: char@ source, size_t byte_count` | `char@` | 1 | 2 | - |
| | методы: `copy_bytes` | | | | | | |
| G273 | Text | `source_byte_count_index` | `const: char@ source, size_t byte_count, size_t index` | `size_t` | 1 | 2 | - |
| | методы: `line_break_width_at` | | | | | | |
| G274 | Text | `text` | `c.LmP0Text@ text` | — | 1 | 2 | - |
| | методы: `text_view_delete` | | | | | | |
| G275 | Text | `text_byte_count_index` | `const: char@ text, size_t byte_count, size_t index` | `int` | 1 | 2 | - |
| | методы: `starts_python_string` | | | | | | |
| G276 | Text | `text_to_ref_LmP0Text` | `const: char@ text` | `c.LmP0Text@` | 2 | 2,4a | - |
| | методы: `text_view_new_cstr`, `text_from_cstr` | | | | | | |
| G277 | Text | `text_value` | `const: c.LmP0Text@ text, const: char@ value` | `int` | 1 | 2 | - |
| | методы: `text_equals` | | | | | | |
| G278 | Text | `value` | `char value` | `int` | 7 | 2 | - |
| | методы: `is_horizontal_space`, `is_line_break`, `is_field_space`, `is_field_separator`, `is_short_form_separator`, `is_quoted_token_boundary`, `is_decimal_digit` | | | | | | |
| G279 | Arena | `arena` | `c.LmOwnArena@ arena` | — | 2 | 2 | - |
| | методы: `arena_destroy`, `arena_freeze` | | | | | | |
| G280 | Arena | `arena_old_block_old_size_new_size` | `c.LmOwnArena@ arena, @ old_block, size_t old_size, size_t new_size` | `char@` | 1 | 2 | - |
| | методы: `arena_grow_bytes` | | | | | | |
| G281 | Arena | `arena_size` | `c.LmOwnArena@ arena, size_t size` | `@` | 1 | 2 | - |
| | методы: `arena_new_zero` | | | | | | |
| G282 | Arena | `arena_source_byte_count` | `c.LmOwnArena@ arena, const: char@ source, size_t byte_count` | `char@` | 1 | 2 | - |
| | методы: `arena_copy_bytes` | | | | | | |
| G283 | Arena | `arena_to_int` | `c.LmOwnArena@ arena` | `int` | 2 | 2,4a | - |
| | методы: `arena_init`, `tree_cut` | | | | | | |
| G284 | Arena | `target_source` | `c.LmOwnArena@ target, c.LmOwnArena@ source` | `int` | 1 | 2 | - |
| | методы: `arena_absorb` | | | | | | |
| G285 | Arena | `target_source_source_ptr_size_patch_slot` | `c.LmOwnArena@ target, c.LmOwnArena@ source, const: @ source_ptr, size_t size, const: @@ patch_slot` | `int` | 1 | 2 | - |
| | методы: `arena_add_lazy_edge` | | | | | | |
| G286 | Memory | `delete_item` | `c.LmOwnDelete delete_item` | `c.LmOwnPtrStack@` | 1 | 2 | - |
| | методы: `ptr_stack_new` | | | | | | |
| G287 | Memory | `int` | — | `int` | 1 | 5 | - |
| | методы: `should_fail` | | | | | | |
| G288 | Memory | `items_count_delete_item` | `@@ items, size_t count, c.LmOwnDelete delete_item` | — | 1 | 2 | - |
| | методы: `pointer_array_delete` | | | | | | |
| G289 | Memory | `object` | `@ object` | — | 1 | 2 | - |
| | методы: `delete_plain` | | | | | | |
| G290 | Memory | `object_destroy_fields` | `@ object, c.LmOwnDestroyFields destroy_fields` | — | 1 | 2 | - |
| | методы: `delete` | | | | | | |
| G291 | Memory | `object_size` | `@ object, size_t size` | `@` | 1 | 2 | - |
| | методы: `resize` | | | | | | |
| G292 | Memory | `size` | `size_t size` | `@` | 1 | 2 | - |
| | методы: `new_zero` | | | | | | |
| G293 | Memory | `source_byte_count` | `const: char@ source, size_t byte_count` | `char@` | 1 | 2 | - |
| | методы: `copy_bytes` | | | | | | |
| G294 | Memory | `stack` | `c.LmOwnPtrStack@ stack` | — | 2 | 2 | - |
| | методы: `ptr_stack_destroy`, `ptr_stack_delete` | | | | | | |
| G295 | Memory | `stack_const_ref_LmOwnPtrStack_to_ref` | `const: c.LmOwnPtrStack@ stack` | `@` | 1 | 2,4a,4b | - |
| | методы: `ptr_stack_top` | | | | | | |
| G296 | Memory | `stack_count` | `c.LmOwnPtrStack@ stack, size_t count` | — | 1 | 2 | - |
| | методы: `ptr_stack_truncate` | | | | | | |
| G297 | Memory | `stack_delete_item` | `c.LmOwnPtrStack@ stack, c.LmOwnDelete delete_item` | — | 1 | 2 | - |
| | методы: `ptr_stack_init` | | | | | | |
| G298 | Memory | `stack_index` | `const: c.LmOwnPtrStack@ stack, size_t index` | `@` | 1 | 2 | - |
| | методы: `ptr_stack_at` | | | | | | |
| G299 | Memory | `stack_item` | `c.LmOwnPtrStack@ stack, @ item` | `int` | 1 | 2 | - |
| | методы: `ptr_stack_push` | | | | | | |
| G300 | Memory | `stack_ref_LmOwnPtrStack_to_ref` | `c.LmOwnPtrStack@ stack` | `@` | 1 | 2,4a,4b | - |
| | методы: `ptr_stack_pop` | | | | | | |

## 7. Таблица определений (374)

Столбцы: файл (`p0_*`), строка (начало определения), конец (строка `end:` или строка, на которой закрывает отступ), вид, имя (как в файле), группа и шаг (P0-SCOPE, раздел 3), метка (`carried` — переносится, `rewritten` — переписывается, `deleted` — удаляется; у удаляемого определения шага нет, `-`), строка описи (строка пункта в [P0-SCOPE](../../sonnet/parser-port/P0-SCOPE.md)). Та же таблица — [definitions.tsv](definitions.tsv).

| файл | строка | конец | вид | имя | группа | шаг | метка | строка описи |
|---|---|---|---|---|---|---|---|---|
| p0_parser | 12 | 40 | fn | `lm_p0_document_init_owners` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 43 | 45 | fn | `lm_p0_document_owners_belong_to_actor` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 48 | 66 | sub | `lm_p0_document_destroy_owners` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 69 | 75 | sub | `lm_p0_document_freeze_tree` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 78 | 82 | fn | `lm_p0_trailer_role` | 3.8. Trailer'ы | 3 | rewritten | 194 |
| p0_parser | 85 | 95 | fn | `lm_p0_node_kind_class_name` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 98 | 103 | sub | `lm_p0_indent_stack_free` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 106 | 110 | sub | `lm_p0_indent_stack_free_any` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 113 | 133 | fn | `lm_p0_indent_stack_push` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 136 | 139 | fn | `lm_p0_indent_stack_init` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 142 | 144 | fn | `lm_p0_indent_stack_new_empty` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 147 | 157 | fn | `lm_p0_indent_stack_new` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 160 | 162 | sub | `lm_p0_indent_stack_delete` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 165 | 184 | fn | `lm_p0_indent_stack_copy` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 187 | 197 | fn | `lm_p0_indent_stack_clone` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 200 | 202 | fn | `lm_p0_indent_tab_column` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 205 | 221 | sub | `lm_p0_scan_indent_column` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 224 | 249 | fn | `lm_p0_visual_column_between` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 252 | 267 | fn | `lm_p0_count_line_breaks` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 274 | 282 | fn | `lm_p0_single_line_from` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 286 | 289 | fn | `lm_p0_single_line_known` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 295 | 299 | fn | `lm_p0_body_spans_lines` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 302 | 325 | sub | `lm_p0_position_in_slice` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 328 | 341 | sub | `lm_p0_advance_layout_line` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 344 | 348 | fn | `lm_p0_index_is_line_start` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 351 | 360 | fn | `lm_p0_line_rest_is_horizontal_space` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 363 | 370 | fn | `lm_p0_find_physical_line_end` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 373 | 385 | fn | `lm_p0_text_has_prefix_name` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 388 | 396 | fn | `lm_p0_legacy_trailer_role` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 399 | 401 | fn | `lm_p0_trailer_role_is_tail_cutter` | 3.8. Trailer'ы | 3 | rewritten | 194 |
| p0_parser | 404 | 410 | fn | `lm_p0_node_head_is` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 422 | 425 | fn | `lm_p0_is_word_byte` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 429 | 430 | fn | `lm_p0_byte_ends_operand` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 433 | 444 | fn | `lm_p0_skip_exact` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 447 | 479 | fn | `lm_p0_skip_bounded` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 482 | 499 | fn | `lm_p0_empty_square_at` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 502 | 516 | fn | `lm_p0_scan_suffix_run` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 519 | 570 | fn | `lm_p0_split_base` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 573 | 579 | fn | `lm_p0_head_split` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 583 | 589 | fn | `lm_p0_head_is_simple_word` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 595 | 603 | fn | `lm_p0_head_is_call` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 608 | 618 | fn | `lm_p0_return_closes_declaration` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 621 | 637 | fn | `lm_p0_trailer_role_accepts_target` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 640 | 644 | fn | `lm_p0_node_structure` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 647 | 651 | fn | `lm_p0_node_frame` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 654 | 658 | fn | `lm_p0_node_atom` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 661 | 665 | fn | `lm_p0_structure_trailer` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 668 | 672 | fn | `lm_p0_frame_head` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 675 | 679 | fn | `lm_p0_frame_body` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 682 | 686 | fn | `lm_p0_frame_trailer` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 689 | 693 | fn | `lm_p0_trailer_spelling` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 696 | 700 | fn | `lm_p0_trailer_body` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 703 | 705 | fn | `lm_p0_stream_event_is_tail_cutter` | 3.8. Trailer'ы | 3 | rewritten | 194 |
| p0_parser | 709 | 716 | fn | `lm_p0_quote_run` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 719 | 747 | fn | `lm_p0_find_python_string_end` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 750 | 755 | fn | `lm_p0_skip_python_string_unchecked` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 759 | 765 | fn | `lm_p0_level_dot_at` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 776 | 830 | fn | `lm_p0_prefix_scan_step` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 835 | 844 | fn | `lm_p0_layout_scan_prefix` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 848 | 861 | sub | `lm_p0_scan_layout_prefix` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 865 | 869 | fn | `lm_p0_break_provisional` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 872 | 876 | fn | `lm_p0_layout_prefix_is_deeper` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 879 | 911 | fn | `lm_p0_dash_fence_status` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 914 | 924 | fn | `lm_p0_validate_dash_fence_line` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 927 | 946 | fn | `lm_p0_match_block_string_fence_line` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 949 | 962 | fn | `lm_p0_match_raw_comment_fence_line` | 3.5. Комментарии, `%` и Mix | 3 | carried | 143 |
| p0_parser | 965 | 978 | sub | `lm_p0_dump_append_size` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 981 | 985 | sub | `lm_p0_dump_append_field_count_line` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 988 | 990 | fn | `lm_p0_text_ref_new_empty` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 993 | 995 | sub | `lm_p0_text_ref_delete` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 998 | 1010 | fn | `lm_p0_document_register_lazy_text` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 1013 | 1032 | fn | `lm_p0_new_text` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 1035 | 1042 | fn | `lm_p0_new_structure` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 1045 | 1058 | fn | `lm_p0_new_frame` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 1061 | 1074 | fn | `lm_p0_new_trailer` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 1077 | 1087 | sub | `lm_p0_set_diagnostic` | 3.9. Вход, поток и диагностика | 2 | carried | 206 |
| p0_parser | 1090 | 1094 | sub | `lm_p0_trim_right` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 1097 | 1160 | sub | `lm_p0_trim_trailing_line_comment` | 3.5. Комментарии, `%` и Mix | 3 | rewritten | 147 |
| p0_parser | 1163 | 1182 | fn | `lm_p0_indent_level_from_column` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 1185 | 1236 | fn | `lm_p0_skip_fence_block_unchecked` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 1239 | 1241 | fn | `lm_p0_find_layout_line_end` | 3.3. Скобки | - | deleted | 116 |
| p0_parser | 1251 | 1276 | sub | `lm_p0_layout_scan_start` | 3.3. Скобки | 3 | carried | 106 |
| p0_parser | 1281 | 1290 | sub | `lm_p0_layout_c_quoted_ends` | 3.3. Скобки | 3 | carried | 106 |
| p0_parser | 1312 | 1717 | fn | `lm_p0_layout_scan_run` | 3.3. Скобки | 3 | rewritten | 112 |
| p0_parser | 1725 | 1732 | fn | `lm_p0_find_layout_line_end_from` | 3.3. Скобки | 3 | carried | 106 |
| p0_parser | 1739 | 1794 | fn | `lm_p0_mark_skip_protected` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1797 | 1825 | fn | `lm_p0_scan_brace_mark_unchecked` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1828 | 1846 | fn | `lm_p0_skip_brace_mark_ex` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1849 | 1851 | fn | `lm_p0_skip_brace_mark` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1854 | 1856 | fn | `lm_p0_consume_brace_mark` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1859 | 1871 | fn | `lm_p0_skip_leading_brace_marks_ex` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1874 | 1876 | fn | `lm_p0_skip_leading_brace_marks` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1879 | 1905 | fn | `lm_p0_line_is_standalone_mix_run` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1908 | 1947 | fn | `lm_p0_scan_leading_mix_prefix` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 1950 | 1957 | fn | `lm_p0_dash_fence_status_after_comment_trim` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 1969 | 1978 | sub | `lm_p0_fence_scan_start` | 3.5. Комментарии, `%` и Mix | 3 | rewritten | 147 |
| p0_parser | 1980 | 2095 | fn | `lm_p0_fence_scan_run` | 3.5. Комментарии, `%` и Mix | 3 | rewritten | 147 |
| p0_parser | 2104 | 2114 | fn | `lm_p0_scan_raw_comment_block` | 3.5. Комментарии, `%` и Mix | 3 | rewritten | 147 |
| p0_parser | 2121 | 2131 | fn | `lm_p0_scan_block_string_event` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 2134 | 2169 | fn | `lm_p0_new_node` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 2171 | 2179 | sub | `lm_p0_link_field` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 2182 | 2203 | fn | `lm_p0_append_field` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 2207 | 2212 | fn | `lm_p0_segment_standalone` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 2216 | 2286 | fn | `lm_p0_group_segments` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 2289 | 2300 | fn | `lm_p0_pointer_source_offset` | 3.9. Вход, поток и диагностика | 2 | carried | 206 |
| p0_parser | 2303 | 2329 | fn | `lm_p0_offset_from_line_column` | 3.9. Вход, поток и диагностика | 2 | carried | 206 |
| p0_parser | 2332 | 2339 | sub | `lm_p0_copy_payload_diagnostic` | 3.9. Вход, поток и диагностика | 2 | carried | 206 |
| p0_parser | 2347 | 2374 | sub | `lm_p0_adjust_node_span_to_document` | 3.3. Скобки | - | deleted | 116 |
| p0_parser | 2377 | 2383 | sub | `lm_p0_adjust_structure_spans_to_document` | 3.3. Скобки | - | deleted | 116 |
| p0_parser | 2389 | 2398 | sub | `lm_p0_mark_document_fields` | 3.3. Скобки | 5 | rewritten | 114 |
| p0_parser | 2402 | 2427 | fn | `lm_p0_nested_chain` | 3.3. Скобки | 5 | rewritten | 114 |
| p0_parser | 2439 | 2484 | fn | `lm_p0_parse_nested` | 3.3. Скобки | 5 | rewritten | 114 |
| p0_parser | 2490 | 2506 | sub | `lm_p0_group_open_prefix` | 3.3. Скобки | 4 | carried | 108 |
| p0_parser | 2514 | 2522 | fn | `lm_p0_parse_group` | 3.3. Скобки | 5 | carried | 110 |
| p0_parser | 2525 | 2552 | fn | `lm_p0_record_mix_mark` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 2556 | 2567 | fn | `lm_p0_count_characters` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 2576 | 2605 | fn | `lm_p0_record_string_mark` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 2608 | 2625 | fn | `lm_p0_positions_push` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 2646 | 2723 | fn | `lm_p0_scan_string_marks` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 2732 | 2784 | sub | `lm_p0_block_atom_body_span` | 3.1. Лексер | 3 | carried | 66 |
| p0_parser | 2790 | 2811 | fn | `lm_p0_scan_quoted_atom_marks` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 2814 | 2825 | fn | `lm_p0_scan_c_char` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 2828 | 2839 | fn | `lm_p0_scan_c_prefixed_quote` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 2842 | 2856 | fn | `lm_p0_append_atom_slice` | 3.6. Имена и записи | 2 | rewritten | 159 |
| p0_parser | 2859 | 2872 | fn | `lm_p0_append_positional_skip` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 2878 | 2884 | fn | `lm_p0_surface_tail_refused` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 2888 | 2896 | fn | `lm_p0_compact_piece` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 2902 | 2942 | fn | `lm_p0_index_has_deeper_event` | 3.4. Квадратные мини-подпарсеры | 4 | carried | 127 |
| p0_parser | 2945 | 2955 | sub | `lm_p0_append_field_chain` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 2959 | 3009 | fn | `lm_p0_finish_segments` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 3016 | 3114 | fn | `lm_p0_index_content` | 3.4. Квадратные мини-подпарсеры | 4 | rewritten | 129 |
| p0_parser | 3117 | 3137 | fn | `lm_p0_append_prefix_group` | 3.4. Квадратные мини-подпарсеры | 4 | rewritten | 129 |
| p0_parser | 3140 | 3148 | fn | `lm_p0_type_base_follows` | 3.4. Квадратные мини-подпарсеры | 4 | carried | 127 |
| p0_parser | 3150 | 3256 | fn | `lm_p0_append_compact_atom_pieces` | 3.4. Квадратные мини-подпарсеры | 4 | rewritten | 129 |
| p0_parser | 3263 | 3278 | fn | `lm_p0_type_adjacent` | 3.4. Квадратные мини-подпарсеры | - | deleted | 131 |
| p0_parser | 3281 | 3283 | fn | `lm_p0_type_group` | 3.4. Квадратные мини-подпарсеры | - | deleted | 131 |
| p0_parser | 3286 | 3298 | fn | `lm_p0_type_square_empty` | 3.4. Квадратные мини-подпарсеры | - | deleted | 131 |
| p0_parser | 3306 | 3369 | fn | `lm_p0_type_level` | 3.4. Квадратные мини-подпарсеры | - | deleted | 131 |
| p0_parser | 3372 | 3374 | sub | `lm_p0_free_node` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 3377 | 3420 | fn | `lm_p0_relaxed_level_from_column` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 3423 | 3459 | fn | `lm_p0_source_level_after_line_break` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 3462 | 3497 | fn | `lm_p0_skip_field_space` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 3500 | 3518 | fn | `lm_p0_scan_python_string` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3521 | 3570 | fn | `lm_p0_scan_quoted` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3573 | 3581 | fn | `lm_p0_require_quoted_token_boundary` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3584 | 3635 | fn | `lm_p0_find_matching_paren` | 3.3. Скобки | 4 | carried | 108 |
| p0_parser | 3638 | 3698 | fn | `lm_p0_find_matching_bracket` | 3.3. Скобки | 4 | carried | 108 |
| p0_parser | 3701 | 3771 | fn | `lm_p0_find_colon` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 3775 | 3781 | fn | `lm_p0_dot_operator_at` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3785 | 3787 | fn | `lm_p0_is_depth_operator_byte` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3792 | 3796 | fn | `lm_p0_head_ends_operator` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3804 | 3818 | fn | `lm_p0_dot_boundary_at` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3821 | 3832 | fn | `lm_p0_active_node` | 3.2. Строчные и блочные формы | 4 | rewritten | 94 |
| p0_parser | 3835 | 3843 | fn | `lm_p0_node_is_mark` | 3.2. Строчные и блочные формы | 4 | rewritten | 94 |
| p0_parser | 3848 | 3870 | fn | `lm_p0_pending_conditionals` | 3.2. Строчные и блочные формы | 4 | rewritten | 94 |
| p0_parser | 3873 | 3875 | fn | `lm_p0_is_word_start_byte` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3880 | 3900 | fn | `lm_p0_dot_ends_piece` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3905 | 3911 | fn | `lm_p0_depth_stop_at` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3917 | 3926 | fn | `lm_p0_joined_dot_refused` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3931 | 3983 | fn | `lm_p0_depth_designator` | 3.1. Лексер | 4 | carried | 68 |
| p0_parser | 3993 | 4027 | fn | `lm_p0_counter_after` | 3.4. Квадратные мини-подпарсеры | 4 | carried | 127 |
| p0_parser | 4032 | 4139 | fn | `lm_p0_scan_head` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 4141 | 4162 | fn | `lm_p0_field_start_looks_explicit_frame` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 4165 | 4174 | sub | `lm_p0_field_parse_loop_frame_delete_any` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 4177 | 4185 | fn | `lm_p0_field_parse_loop_stack_new` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 4188 | 4193 | sub | `lm_p0_field_parse_loop_stack_delete` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 4196 | 4229 | fn | `lm_p0_field_parse_loop_push` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 4232 | 4243 | fn | `lm_p0_field_parse_fail` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 4246 | 4257 | fn | `lm_p0_parse_append_node_and_update` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 4261 | 4265 | fn | `lm_p0_field_expects_next` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 4268 | 5246 | fn | `lm_p0_parse_fields_until_with_layout` | 3.2. Строчные и блочные формы | 4 | rewritten | 94 |
| p0_parser | 5249 | 5259 | fn | `lm_p0_parse_fields_until` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 5262 | 5266 | fn | `lm_p0_parse_fields_into` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 5271 | 5277 | fn | `lm_p0_parse_item_fields_into` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 5282 | 5291 | fn | `lm_p0_stream_dot_level` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5297 | 5313 | fn | `lm_p0_stream_indent_level` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5316 | 5361 | fn | `lm_p0_stack_ensure` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5364 | 5375 | sub | `lm_p0_stack_truncate_deeper` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5378 | 5388 | fn | `lm_p0_stack_top_level` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5391 | 5403 | fn | `lm_p0_stack_level_is_trailer_body` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 5406 | 5414 | fn | `lm_p0_stack_collapse_soft_to_event` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5417 | 5425 | sub | `lm_p0_stack_free` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 5428 | 5430 | sub | `lm_p0_stack_free_any` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 5433 | 5435 | fn | `lm_p0_stack_new` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5438 | 5440 | sub | `lm_p0_stack_delete` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 5443 | 5445 | fn | `lm_p0_pending_delimiter_new` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5448 | 5450 | fn | `lm_p0_stream_event_new` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5453 | 5462 | fn | `lm_p0_stream_event_new_copy` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5465 | 5467 | sub | `lm_p0_stream_event_delete` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 5470 | 5476 | sub | `lm_p0_pending_delimiter_clear` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5479 | 5501 | fn | `lm_p0_pending_delimiter_set` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 5504 | 5509 | sub | `lm_p0_pending_delimiter_delete` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 5512 | 5514 | fn | `lm_p0_pending_mix_new` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 5517 | 5524 | sub | `lm_p0_pending_mix_free` | 3.5. Комментарии, `%` и Mix | - | deleted | 151 |
| p0_parser | 5527 | 5529 | sub | `lm_p0_pending_mix_free_any` | 3.5. Комментарии, `%` и Mix | - | deleted | 151 |
| p0_parser | 5532 | 5534 | sub | `lm_p0_pending_mix_delete` | 3.5. Комментарии, `%` и Mix | - | deleted | 151 |
| p0_parser | 5537 | 5558 | fn | `lm_p0_pending_mix_push` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 5561 | 5571 | fn | `lm_p0_disabled_state_new` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 5574 | 5576 | sub | `lm_p0_disabled_state_delete` | 3.5. Комментарии, `%` и Mix | - | deleted | 151 |
| p0_parser | 5579 | 5583 | fn | `lm_p0_node_keeps_source_child_level` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5586 | 5592 | fn | `lm_p0_node_child_structure` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5595 | 5603 | fn | `lm_p0_structure_last_colon_frame` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5606 | 5640 | fn | `lm_p0_stack_install_node_lineage` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5643 | 5652 | fn | `lm_p0_stack_ensure_root_level_alias` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5655 | 5679 | fn | `lm_p0_stack_open_implicit_anonymous` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5682 | 5688 | fn | `lm_p0_node_trailer_slot` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 5691 | 5707 | fn | `lm_p0_attach_trailer` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 5710 | 5771 | fn | `lm_p0_parse_trailer_item` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 5774 | 5849 | fn | `lm_p0_stream_resolve_pending_delimiter` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5852 | 5980 | fn | `lm_p0_stream_apply_item_event` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 5983 | 6026 | fn | `lm_p0_stream_apply_mix_event` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6029 | 6044 | fn | `lm_p0_stream_apply_event` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 6047 | 6073 | fn | `lm_p0_pending_mix_flush` | 3.5. Комментарии, `%` и Mix | 5 | carried | 145 |
| p0_parser | 6076 | 6087 | fn | `lm_p0_stream_block_string_level` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 6090 | 6173 | fn | `lm_p0_validate_disabled_item_text` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6183 | 6352 | fn | `lm_p0_disabled_scan_next` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6355 | 6359 | fn | `lm_p0_disabled_event_is_tail_cutter` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6362 | 6425 | fn | `lm_p0_disabled_state_accept_event` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6432 | 6479 | fn | `lm_p0_disabled_scan_run` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6487 | 6527 | fn | `lm_p0_disabled_scan_open` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6531 | 6545 | sub | `lm_p0_disabled_scan_close` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6551 | 6562 | fn | `lm_p0_stream_apply_blank` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 6566 | 6597 | sub | `lm_p0_blank_after_open_pair` | 3.2. Строчные и блочные формы | 3 | carried | 88 |
| p0_parser | 6605 | 6616 | sub | `lm_p0_parse_stream_load` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 6619 | 6631 | fn | `lm_p0_parse_stream_leave` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 6633 | 6723 | fn | `lm_p0_stream_state_new` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 6725 | 6749 | sub | `lm_p0_stream_state_delete` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 6754 | 6780 | fn | `lm_p0_stream_fence_finish` | 3.5. Комментарии, `%` и Mix | 3 | rewritten | 147 |
| p0_parser | 6784 | 6797 | fn | `lm_p0_stream_disabled_open` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6805 | 6834 | fn | `lm_p0_stream_disabled_finish` | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 149 |
| p0_parser | 6840 | 7115 | fn | `lm_p0_parse_stream_step` | 3.9. Вход, поток и диагностика | 3 | rewritten | 210 |
| p0_parser | 7121 | 7146 | fn | `lm_p0_parse_stream_state` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 7153 | 7162 | fn | `lm_p0_parse_stream` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 7165 | 7175 | sub | `lm_p0_structure_recount` | 3.6. Имена и записи | - | deleted | 161 |
| p0_parser | 7178 | 7185 | fn | `lm_p0_postprocess_frame_new` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 7188 | 7196 | fn | `lm_p0_postprocess_push_frame` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 7199 | 7208 | fn | `lm_p0_postprocess_push_node` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 7211 | 7221 | fn | `lm_p0_postprocess_push_structure` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 7224 | 7233 | fn | `lm_p0_postprocess_push_trailer` | 3.7. Разделители | - | deleted | 174 |
| p0_parser | 7236 | 7245 | fn | `lm_p0_postprocess_push_frame_wrap` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 7248 | 7255 | fn | `lm_p0_postprocess_stack_new` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 7258 | 7264 | sub | `lm_p0_postprocess_stack_delete` | 3.7. Разделители | - | deleted | 174 |
| p0_parser | 7267 | 7333 | fn | `lm_p0_postprocess_run` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 7336 | 7347 | fn | `lm_p0_postprocess_node` | 3.7. Разделители | 4 | rewritten | 172 |
| p0_parser | 7350 | 7397 | fn | `lm_p0_wrap_fields_from_line` | 3.2. Строчные и блочные формы | 3 | rewritten | 92 |
| p0_parser | 7400 | 7410 | fn | `lm_p0_colon_frame_empty` | 3.2. Строчные и блочные формы | - | deleted | 96 |
| p0_parser | 7413 | 7421 | fn | `lm_p0_colon_trailer_empty` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 7425 | 7440 | fn | `lm_p0_atom_names` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 7443 | 7463 | fn | `lm_p0_end_closes_empty_colon` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 7466 | 7488 | sub | `lm_p0_close_empty_by_end_in_node` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 7491 | 7500 | sub | `lm_p0_close_empty_by_end_in_structure` | 3.8. Trailer'ы | - | deleted | 196 |
| p0_parser | 7504 | 7514 | fn | `lm_p0_source_has_question` | 3.2. Строчные и блочные формы | 4 | carried | 90 |
| p0_parser | 7520 | 7582 | fn | `lm_p0_check_conditionals_structure` | 3.2. Строчные и блочные формы | 4 | rewritten | 94 |
| p0_parser | 7585 | 7607 | fn | `lm_p0_check_conditionals_node` | 3.2. Строчные и блочные формы | 4 | rewritten | 94 |
| p0_parser | 7620 | 7625 | fn | `lm_p0_probe_root_offset` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7630 | 7662 | fn | `lm_p0_probe_row` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7665 | 7682 | sub | `lm_p0_probe_resume` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7686 | 7688 | fn | `lm_p0_probe_form` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7693 | 7696 | fn | `lm_p0_probe_body` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7699 | 7701 | sub | `lm_p0_probe_return` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7707 | 7708 | fn | `lm_p0_probe_returned_open` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7712 | 7725 | sub | `lm_p0_probe_returned` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7730 | 7755 | sub | `lm_p0_probe_mark` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7759 | 7778 | sub | `lm_p0_probe_anchor` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7782 | 7792 | fn | `lm_p0_document_new` | 3.9. Вход, поток и диагностика | 3 | rewritten | 210 |
| p0_parser | 7796 | 7819 | fn | `lm_p0_parse_end` | 3.9. Вход, поток и диагностика | 3 | rewritten | 210 |
| p0_parser | 7823 | 7827 | fn | `lm_p0_parse_read` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 7829 | 7831 | fn | `lm_p0_parse_bytes` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 7836 | 7859 | fn | `lm_p0_parse_bytes_observed` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 7864 | 7904 | fn | `lm_p0_type_head` | 3.4. Квадратные мини-подпарсеры | 4 | rewritten | 129 |
| p0_parser | 7916 | 7941 | fn | `lm_p0_parse_begin` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 7948 | 7982 | fn | `lm_p0_parse_append` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 7986 | 7996 | fn | `lm_p0_parse_finish` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 8003 | 8019 | fn | `lm_p0_parse_continue` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 8027 | 8038 | fn | `lm_p0_stream_wait_place` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 8041 | 8046 | fn | `lm_p0_parse_string` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 8049 | 8051 | fn | `lm_p0_parse_file` | 3.9. Вход, поток и диагностика | 3 | rewritten | 210 |
| p0_parser | 8055 | 8090 | fn | `lm_p0_parse_file_observed` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 8093 | 8120 | fn | `lm_p0_path_has_extension` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 8124 | 8136 | sub | `lm_p0_document_destroy` | 3.9. Вход, поток и диагностика | 3 | rewritten | 210 |
| p0_parser | 8139 | 8143 | fn | `lm_p0_document_root` | 3.9. Вход, поток и диагностика | 3 | rewritten | 210 |
| p0_parser | 8146 | 8150 | fn | `lm_p0_document_mutable_root` | 3.9. Вход, поток и диагностика | 3 | rewritten | 210 |
| p0_parser | 8162 | 8165 | fn | `lm_p0_lower_types_live` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8168 | 8173 | fn | `lm_p0_lower_types_field_live` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8176 | 8180 | fn | `lm_p0_lower_types_first_live` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8184 | 8203 | fn | `lm_p0_lower_types_head` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8206 | 8215 | fn | `lm_p0_lower_types_part` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8218 | 8236 | fn | `lm_p0_lower_types_atom` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8239 | 8262 | fn | `lm_p0_lower_types_reference` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8265 | 8281 | fn | `lm_p0_lower_types_insert` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8284 | 8302 | fn | `lm_p0_lower_types_splice` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8306 | 8330 | fn | `lm_p0_lower_types_base` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8335 | 8403 | fn | `lm_p0_lower_types_frame` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8407 | 8492 | fn | `lm_p0_lower_types_structure` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8495 | 8544 | fn | `lm_p0_lower_types_node` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8547 | 8556 | fn | `lm_p0_lower_types` | 3.11. Понижение типов | - | deleted | 229 |
| p0_parser | 8559 | 8563 | fn | `lm_p0_document_diagnostic` | 3.9. Вход, поток и диагностика | 3 | carried | 208 |
| p0_parser | 8566 | 8568 | sub | `lm_p0_free` | 3.9. Вход, поток и диагностика | - | deleted | 212 |
| p0_parser | 8571 | 8593 | fn | `lm_p0_dump_reserve` | 3.10. Печать | 2 | carried | 219 |
| p0_parser | 8596 | 8602 | sub | `lm_p0_dump_append` | 3.10. Печать | 2 | carried | 219 |
| p0_parser | 8605 | 8607 | sub | `lm_p0_dump_append_cstr` | 3.10. Печать | 2 | carried | 219 |
| p0_parser | 8610 | 8617 | sub | `lm_p0_dump_indent` | 3.10. Печать | 2 | carried | 219 |
| p0_parser | 8620 | 8626 | sub | `lm_p0_dump_text` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8629 | 8637 | fn | `lm_p0_dump_frame_new` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8640 | 8648 | fn | `lm_p0_dump_push_frame` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8651 | 8660 | fn | `lm_p0_dump_push_node` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8663 | 8673 | fn | `lm_p0_dump_push_structure` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8676 | 8685 | fn | `lm_p0_dump_push_trailer` | 3.10. Печать | - | deleted | 223 |
| p0_parser | 8688 | 8695 | fn | `lm_p0_dump_stack_new` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8698 | 8704 | sub | `lm_p0_dump_stack_delete` | 3.10. Печать | - | deleted | 223 |
| p0_parser | 8707 | 8827 | sub | `lm_p0_dump_run` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8830 | 8844 | sub | `lm_p0_dump_node` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8847 | 8849 | fn | `lm_p0_dump_new` | 3.10. Печать | 2 | carried | 219 |
| p0_parser | 8852 | 8861 | fn | `lm_p0_dump_take_data` | 3.10. Печать | 2 | carried | 219 |
| p0_parser | 8864 | 8869 | sub | `lm_p0_dump_delete` | 3.10. Печать | - | deleted | 223 |
| p0_parser | 8872 | 8890 | fn | `lm_p0_dump_alloc` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8895 | 8908 | fn | `lm_p0_dump_alloc_struct` | 3.10. Печать | 2 | rewritten | 221 |
| p0_parser | 8911 | 8913 | sub | `lm_p0_dump_free_struct` | 3.10. Печать | 2 | rewritten | 221 |
| p0_scan | 6 | 57 | fn | `lm_p0_scan_registry_compact_atom_piece` | 3.1. Лексер | 1 | rewritten | 70 |
| p0_scan | 59 | 61 | fn | `lm_p0_is_bare_identifier_start` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 63 | 65 | fn | `lm_p0_is_bare_identifier_rest` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 67 | 69 | fn | `lm_p0_is_hex_digit` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 71 | 136 | fn | `lm_p0_scan_number_token` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 138 | 161 | fn | `lm_p0_scan_c_quoted_token` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 163 | 165 | fn | `lm_p0_starts_c_prefixed_quote` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 167 | 171 | fn | `lm_p0_scan_c_char_token` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 173 | 181 | fn | `lm_p0_scan_c_prefixed_quote_token` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 187 | 195 | fn | `lm_p0_surface_prefix_length` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 197 | 199 | fn | `lm_p0_starts_c_surface_atom` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 205 | 215 | fn | `lm_p0_surface_tail_is_empty` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 217 | 219 | fn | `lm_p0_is_c_surface_top_boundary` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 221 | 242 | fn | `lm_p0_scan_c_surface_atom` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 246 | 265 | fn | `lm_p0_scan_c_surface_piece` | 3.1. Лексер | 1 | carried | 64 |
| p0_scan | 267 | 306 | fn | `lm_p0_scan_compact_atom_piece` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 7 | 13 | fn | `lm_p0_text_equals` | 3.1. Лексер | - | deleted | 72 |
| p0_text | 15 | 24 | fn | `lm_p0_identifier_payload` | 3.1. Лексер | - | deleted | 72 |
| p0_text | 26 | 28 | fn | `lm_p0_is_horizontal_space` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 30 | 32 | fn | `lm_p0_is_line_break` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 34 | 44 | fn | `lm_p0_line_break_width_at` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 46 | 48 | fn | `lm_p0_is_field_space` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 50 | 52 | fn | `lm_p0_is_field_separator` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 54 | 56 | fn | `lm_p0_is_short_form_separator` | 3.1. Лексер | - | deleted | 72 |
| p0_text | 58 | 60 | fn | `lm_p0_is_quoted_token_boundary` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 66 | 81 | fn | `lm_p0_starts_python_string` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 83 | 85 | fn | `lm_p0_is_decimal_digit` | 3.1. Лексер | 1 | carried | 64 |
| p0_text | 87 | 89 | fn | `lm_p0_copy_bytes` | 3.1. Лексер | - | deleted | 72 |
| p0_text | 91 | 101 | fn | `lm_p0_text_view_new_cstr` | 3.1. Лексер | - | deleted | 72 |
| p0_text | 103 | 105 | sub | `lm_p0_text_view_delete` | 3.1. Лексер | - | deleted | 72 |
| p0_text | 107 | 109 | fn | `lm_p0_text_from_cstr` | 3.1. Лексер | - | deleted | 72 |
| p0_own | 7 | 18 | fn | `lm_own_should_fail` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 20 | 24 | fn | `lm_own_new_zero` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 26 | 33 | fn | `lm_own_resize` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 35 | 46 | fn | `lm_own_copy_bytes` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 48 | 55 | sub | `lm_own_delete` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 57 | 59 | sub | `lm_own_delete_plain` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 61 | 75 | sub | `lm_own_pointer_array_delete` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 77 | 84 | sub | `lm_own_ptr_stack_init` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 86 | 95 | sub | `lm_own_ptr_stack_destroy` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 97 | 103 | fn | `lm_own_ptr_stack_new` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 105 | 110 | sub | `lm_own_ptr_stack_delete` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 112 | 133 | fn | `lm_own_ptr_stack_push` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 135 | 143 | fn | `lm_own_ptr_stack_pop` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 145 | 149 | fn | `lm_own_ptr_stack_at` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 151 | 155 | fn | `lm_own_ptr_stack_top` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 157 | 168 | sub | `lm_own_ptr_stack_truncate` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 170 | 178 | fn | `lm_own_arena_init` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 180 | 195 | sub | `lm_own_arena_destroy` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 197 | 201 | sub | `lm_own_arena_freeze` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 203 | 214 | fn | `lm_own_arena_new_zero` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 216 | 224 | fn | `lm_own_arena_copy_bytes` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 226 | 238 | fn | `lm_own_arena_add_lazy_edge` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 240 | 244 | fn | `lm_own_tree_cut` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 246 | 291 | fn | `lm_own_arena_absorb` | 3.12. Память (`p0_own`) | - | deleted | 237 |
| p0_own | 298 | 321 | fn | `lm_own_arena_grow_bytes` | 3.12. Память (`p0_own`) | - | deleted | 237 |

## 8. Файлы

- `groups.tsv` — группы H22 замороженного набора (300); колонка `members` — места методов `файл:строка`, ключ к `definitions.tsv`.
- `definitions.tsv` — машинная таблица 374 определений: группа и шаг из P0-SCOPE; совпадает с разделом 7.
- `groups_p0.py` — скрипт версии 3. Читает четыре замороженных файла, слова правила 8 и [P0-SCOPE](../../sonnet/parser-port/P0-SCOPE.md), раздел 3; пишет `definitions.tsv` и `groups.tsv` в папку. Прерывается, если соединение с P0-SCOPE не взаимно-однозначное, конец определения не совпадает с P0-SCOPE или итоги не равны итогу P0-SCOPE. Запуск: `python -I -B groups_p0.py <папка>`; ключ `--ignore-const` — вариант без квалификатора, которого решения Опуса не принимают.
- `run-default.log` — вывод прогона по умолчанию (версия 3).
