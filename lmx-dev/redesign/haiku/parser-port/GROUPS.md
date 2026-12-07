# Группы порта парсера P0 (H22)

Запрос: H22 от Опуса. Таблица групп для порта парсера по образцу H7 для ядра ([group-names-table-20261206.md](../group-names-table-20261206.md)). Правила: [GROUP-NAMES.md](../../../../design/plan-first-item/GROUP-NAMES.md), правила 1–9 и решения H7 и v2.

- Базовая версия: `a0e09ba37`. Файл `selfbuild/src/l2src/p0_parser.lm2` в ней совпадает с разобранным в H21 (тот же blob, что в `fc2c790a3`).
- Только чтение: исходник и правила не менялись.
- Область: 311 определений `p0_parser.lm2` (249 `fn`, 62 `sub`), как в задании (раздел 2.6).
- Файлы: этот документ; [groups.tsv](groups.tsv) (259 групп); [definitions.tsv](definitions.tsv) (311 определений); [groups_p0.py](groups_p0.py) — скрипт, который строит оба TSV (`python -I -B groups_p0.py <папка>`); [run-default.log](run-default.log) — вывод прогона.

## 1. Итоги

| показатель | значение |
|---|---|
| определений (все — методы, правило 9) | 311: 249 `fn`, 62 `sub`; у всех 311 в теле есть CODE |
| групп | 259 |
| групп со слиянием (правило 3, два метода и больше) | 36; крупнейшая `document_p0_node`, 5 методов |
| групп, названных по входам (правило 2) | 251 |
| групп без входов, названных по результату (правило 5) | 8 |
| групп, переименованных правилом 4 | 64: суффикс `_to_` у 41; суффикс и типы входов у 13; только типы входов у 10 (это `sub`, у них суффикса нет) |
| групп, переименованных правилом 8 | 0 |
| открытых групп | 8, в них 15 определений (раздел 2.1) |

## 2. Открытые строки (решает Опус)

### 2.1 Квалификатор `const:`: 8 групп, 15 определений

Восемь групп различаются только квалификатором `const:` на входе или на результате: тот же тип, те же имена, тот же порядок. Правило 4 их не разводит, потому что имена пар совпадают.

Почему правило не решает: [LMX_semantics.en.md:1183](../../../../docs/spec/LMX_semantics.en.md) говорит, что композиция `const`, `immutable` и `independent` «устанавливает квалифицированный тип результата». Значит `const:` входит в тип, и группы с `const` и без него различаются (правило 3 их не сливает). Но правило 4 задаёт форму имени только для указателя (`ref_T`), указателя без цели (`ref`) и двери (префикс опускается). Для квалификатора формы нет.

Открытые группы (в скобках — строки исходника):

| группа | имя | входы | результат | методы (строка) |
|---|---|---|---|---|
| G001 | `document_to_int` | `c.LmP0Document@ document` | `int` | `lm_p0_document_init_owners` (12); `lm_p0_parse_stream` (6858); `lm_p0_parse_read` (7526); `lm_p0_parse_continue` (7661); `lm_p0_lower_types` (8362) |
| G002 | `document_to_int` | `const: c.LmP0Document@ document` | `int` | `lm_p0_document_owners_belong_to_actor` (43) |
| G230 | `document_to_ref_LmP0Node` | `const: c.LmP0Document@ document` | `const: c.LmP0Node@` | `lm_p0_document_root` (7797) |
| G231 | `document_to_ref_LmP0Node` | `c.LmP0Document@ document` | `c.LmP0Node@` | `lm_p0_document_mutable_root` (7804) |
| G129 | `p0_node_to_int` | `c.LmP0Node@ p0_node` | `int` | `lm_p0_active_node` (3546); `lm_p0_node_keeps_source_child_level` (5300) |
| G143 | `p0_node_to_int` | `const: c.LmP0Node@ p0_node` | `int` | `lm_p0_field_expects_next` (3989); `lm_p0_lower_types_live` (7820); `lm_p0_lower_types_part` (7866) |
| G036 | `p0_node_to_ref_LmP0Structure` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Structure@` | `lm_p0_node_structure` (640) |
| G168 | `p0_node_to_ref_LmP0Structure` | `c.LmP0Node@ p0_node` | `c.LmP0Structure@` | `lm_p0_node_child_structure` (5307) |

Варианты решения:

- **(a)** задать форму имени для квалификатора (расширение правила 4). Группы сохраняются; меняются имена этих восьми групп.
- **(b)** считать `const:` модификатором, а не частью типа. Тогда правило 3 сливает пары: 15 определений дают 4 группы с уникальными именами. Прогон варианта (`groups_p0.py --ignore-const`): 255 групп, 37 слитых, открытых нет. Вариант (b) противоречит цитате выше, если читать её как определение типа.

### 2.2 Порядок шага 4b

Правило 4: «если имена всё ещё совпадают, после имён входов добавляются типы тех входов, которыми группы различаются». Я читаю это так: типы входов вставляются сразу после имён входов, до суффикса `_to_<тип результата>`, например `document_pending_event_ref_LmP0PendingDelimiter_to_int`. Так затронуто 13 групп с результатом (шаги 4a и 4b вместе). Если суффикс должен идти раньше типов, поменяются только имена этих 13 групп.

### 2.3 Имена методов

Правила 1–9 задают имена групп, но не имена методов. Методы оставлены под своими именами из исходника, с префиксом `lm_p0_`: например, `P0Parser\document_to_int\lm_p0_document_init_owners`. Решение одно для всех 311 строк: снимать префикс (тогда `document_init_owners`) или оставлять.

### 2.4 Имя модульной группы `P0Parser`

Правило 1: группа модуля назвается по владельцу данных, то есть по подсистеме. Выбрано имя файла в CamelCase, как в черновике (`memory.lm2` → `Memory`, `arena.lm2` → `Arena`): `p0_parser.lm2` → `P0Parser`. Подтвердить или назвать подсистему иначе.

### 2.5 Слово `node`

Правило 8 приводит `node` как языковое имя. В `lmx_language_words.lm2` (списки declaring и receiver words, 49 слов, строки 10–20) `node` нет, `length` есть. Ни одна группа порта не названа `node` или `length`, поэтому таблица от этого не зависит. Согласовать список слов языка с правилом 8.

### 2.6 Область

Таблица построена по 311 определениям `p0_parser.lm2`, как в задании. Определения `p0_own.lm2` (25), `p0_scan.lm2` (16) и `p0_text.lm2` (15), всего 56, не вошли. Тот же метод применим, если их тоже нужно разложить.

### 2.7 Вложения (правило 0.3) не применены

По решению H7 и v2 вложения берутся только из каталога разобранного дерева. Для старого синтаксиса каталога нет, а текстовые кандидаты по решению H7 не применяются. Вложения ждут каталога порта.

### 2.8 Правила 6 и 7 не применяются

В `p0_parser.lm2` нет структур без методов и таблиц API: поиск `API` даёт 0 совпадений. Верхний уровень файла содержит только `predef`, `include` и строку 7125 (см. H21).

## 3. Как применены правила

- **Правило 9.** Каждое определение — метод. У всех 311 в теле есть CODE (проверено скриптом). Вложенных определений нет: все 311 стоят в колонке 0.
- **DATA группы** — упорядоченные входы `(квалификатор, тип, имя)` и результат, как записаны в заголовке. Одинаковая DATA — одна группа (**правило 3**). Квалификатор `const:` входит в DATA (раздел 2.1).
- **Правило 2.** Имя группы с входами — имена входов в написанном порядке через `_`. Пример: входы `c.LmP0Document@ document, int code, size_t line, size_t column, const: char@ message` дают имя `document_code_line_column_message`.
- **Правило 5.** Группа без входов с результатом названа типом результата: `c.LmP0Text@` → `ref_LmP0Text`.
- **Правило 4, шаг 4a.** Если у групп одного родителя имена входов совпадают, а тип или результат различаются, каждой группе с объявленным результатом добавляется `_to_<тип результата>`. Группы без результата (`sub`) суффикса не получают.
- **Правило 4, шаг 4b.** Если имена всё ещё совпадают, добавляются типы входов, в которых группы различаются (раздел 2.2).
- **Запись типа в имени** (правило 4): указатель `T@` → `ref_T` (`char@` → `ref_char`, `size_t@` → `ref_size_t`); `T@@` → `ref_ref_T` (`c.LmP0Trailer@@` → `ref_ref_LmP0Trailer`); дверь `c.` опускается (`c.LmP0Node@` → `ref_LmP0Node`).
- **Правило 8.** Проверено: ни одно имя группы не совпало со словом языка (набор `lmx_language_words.lm2`), с именем метода (у методов префикс `lm_p0_`) или с DATA родителя (верхнего уровня DATA в файле нет). Срабатываний 0.
- **Правило 1.** Имя группы верхнего уровня — `P0Parser` (раздел 2.4).

## 4. Таблица групп (259)

Строка группы: идентификатор, имя, входы, результат, число методов, правила (2 или 5 — основа имени; 4a и 4b — переименование; 3 — слияние), открыто. Под строкой группы — её методы.

| группа | имя группы | входы (квалификатор тип имя) | результат | методов | правила | открыто |
|---|---|---|---|---|---|---|
| G166 | `base_level` | `size_t base_level` | `c.LmP0DisabledState@` | 1 | 2 | - |
| | методы: `lm_p0_disabled_state_new` | | | | | |
| G014 | `column` | `size_t column` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_indent_tab_column` | | | | | |
| G115 | `destination_source` | `c.LmP0Structure@ destination, c.LmP0Structure@ source` | — | 1 | 2 | - |
| | методы: `lm_p0_append_field_chain` | | | | | |
| G003 | `document` | `c.LmP0Document@ document` | — | 3 | 2 | - |
| | методы: `lm_p0_document_destroy_owners`, `lm_p0_document_freeze_tree`, `lm_p0_document_destroy` | | | | | |
| G217 | `document_anchor_pointer` | `c.LmP0Document@ document, const: char@ anchor_pointer` | — | 1 | 2 | - |
| | методы: `lm_p0_probe_anchor` | | | | | |
| G108 | `document_atom_node_text_byte_count_start_end_index` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t byte_count, size_t start, size_t end_index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_scan_quoted_atom_marks` | | | | | |
| G107 | `document_atom_node_text_content_start_content_end_atom_start_atom_line_atom_column` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t content_start, size_t content_end, size_t atom_start, size_t atom_line, size_t atom_column` | `int` | 1 | 2 | - |
| | методы: `lm_p0_scan_string_marks` | | | | | |
| G105 | `document_atom_node_text_start_limit_index_span_line_span_column_atom_char` | `c.LmP0Document@ document, c.LmP0Node@ atom_node, const: char@ text, size_t start, size_t limit_index, size_t span_line, size_t span_column, size_t atom_char` | `int` | 1 | 2 | - |
| | методы: `lm_p0_record_string_mark` | | | | | |
| G241 | `document_body` | `c.LmP0Document@ document, c.LmP0Structure@ body` | `int` | 1 | 2 | - |
| | методы: `lm_p0_lower_cast_pointer` | | | | | |
| G101 | `document_bracket_out_indent_out_dots` | `c.LmP0Document@ document, const: char@ bracket, size_t@ out_indent, size_t@ out_dots` | — | 1 | 2 | - |
| | методы: `lm_p0_group_open_prefix` | | | | | |
| G223 | `document_bytes_count_complete` | `c.LmP0Document@ document, const: char@ bytes, size_t count, int complete` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_append` | | | | | |
| G067 | `document_code_line_column_message` | `c.LmP0Document@ document, int code, size_t line, size_t column, const: char@ message` | — | 1 | 2 | - |
| | методы: `lm_p0_set_diagnostic` | | | | | |
| G148 | `document_dots_line_source_column_out_level` | `c.LmP0Document@ document, size_t dots, size_t line, size_t source_column, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stream_dot_level` | | | | | |
| G149 | `document_indent_stack_group_tail_base_set_indent_column_line_source_column_out_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ indent_stack, int group_tail, int@ base_set, size_t indent_column, size_t line, size_t source_column, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stream_indent_level` | | | | | |
| G123 | `document_indent_stack_structure_text_byte_count_index_line_column_flags_short_source_level_layout_base_level_current_source_level_stopped_by_source_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ indent_stack, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column, unsigned flags, size_t short_source_level, size_t layout_base_level, size_t@ current_source_level, int@ stopped_by_source_level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_skip_field_space` | | | | | |
| G144 | `document_indent_stack_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_layout_base_level_index` | `c.LmP0Document@ document, c.LmP0IndentStack@ indent_stack, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, size_t short_source_level, size_t initial_source_level, size_t layout_base_level, size_t@ index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_fields_until_with_layout` | | | | | |
| G122 | `document_indent_stack_text_byte_count_index_line_column_base_level_content_index_out_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ indent_stack, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column, size_t base_level, size_t@ content_index, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_source_level_after_line_break` | | | | | |
| G088 | `document_kind` | `c.LmP0Document@ document, c.LmP0NodeKind kind` | `c.LmP0Node@` | 1 | 2 | - |
| | методы: `lm_p0_new_node` | | | | | |
| G209 | `document_kind_route_how_open_at_close_at_token_at` | `c.LmP0Document@ document, int kind, int route, int how, size_t open_at, size_t close_at, size_t token_at` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_probe_row` | | | | | |
| G211 | `document_kind_route_open_pointer_close_pointer_token_pointer` | `c.LmP0Document@ document, int kind, int route, const: char@ open_pointer, const: char@ close_pointer, const: char@ token_pointer` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_probe_form` | | | | | |
| G212 | `document_kind_spans_lines_open_pointer_close_pointer` | `c.LmP0Document@ document, int kind, int spans_lines, const: char@ open_pointer, const: char@ close_pointer` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_probe_body` | | | | | |
| G138 | `document_line_column_to_ref_LmOwnPtrStack` | `c.LmP0Document@ document, size_t line, size_t column` | `c.LmOwnPtrStack@` | 1 | 2,4a | - |
| | методы: `lm_p0_field_parse_loop_stack_new` | | | | | |
| G065 | `document_line_column_to_ref_LmP0Frame` | `c.LmP0Document@ document, size_t line, size_t column` | `c.LmP0Frame@` | 1 | 2,4a | - |
| | методы: `lm_p0_new_frame` | | | | | |
| G064 | `document_line_column_to_ref_LmP0Structure` | `c.LmP0Document@ document, size_t line, size_t column` | `c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `lm_p0_new_structure` | | | | | |
| G182 | `document_m` | `c.LmP0Document@ document, c.LmP0DisabledScan@ m` | `int` | 1 | 2 | - |
| | методы: `lm_p0_disabled_scan_run` | | | | | |
| G180 | `document_m_has_event` | `c.LmP0Document@ document, c.LmP0DisabledScan@ m, int@ has_event` | `int` | 1 | 2 | - |
| | методы: `lm_p0_disabled_scan_next` | | | | | |
| G183 | `document_m_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags_layout_fence` | `c.LmP0Document@ document, c.LmP0DisabledScan@ m, c.LmP0IndentStack@ indent_stack, int group_base_set, size_t first_next_offset, size_t first_next_line, size_t base_level, size_t header_line, size_t header_column, size_t header_offset, size_t header_length, unsigned node_flags, c.LmP0LayoutScan@ layout, c.LmP0FenceScan@ fence` | `int` | 1 | 2 | - |
| | методы: `lm_p0_disabled_scan_open` | | | | | |
| G099 | `document_nested_base_offset_base_line_base_column_quiet_out_structure` | `c.LmP0Document@ document, c.LmP0Document@ nested, size_t base_offset, size_t base_line, size_t base_column, int quiet, c.LmP0Structure@@ out_structure` | `int` | 1 | 2 | - |
| | методы: `lm_p0_nested_chain` | | | | | |
| G225 | `document_offset_line_phase` | `c.LmP0Document@ document, size_t@ offset, size_t@ line, int@ phase` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stream_wait_place` | | | | | |
| G216 | `document_open_pointer_after_pointer_route` | `c.LmP0Document@ document, const: char@ open_pointer, const: char@ after_pointer, int route` | — | 1 | 2 | - |
| | методы: `lm_p0_probe_mark` | | | | | |
| G202 | `document_p0_node` | `c.LmP0Document@ document, c.LmP0Node@ p0_node` | `int` | 5 | 2 | - |
| | методы: `lm_p0_postprocess_node`, `lm_p0_check_conditionals_node`, `lm_p0_lower_types_bare`, `lm_p0_lower_types_frame`, `lm_p0_lower_types_node` | | | | | |
| G096 | `document_p0_node_base_offset_at_offset_at_line_at_column` | `c.LmP0Document@ document, c.LmP0Node@ p0_node, size_t base_offset, size_t@ at_offset, size_t@ at_line, size_t@ at_column` | — | 1 | 2 | - |
| | методы: `lm_p0_adjust_node_span_to_document` | | | | | |
| G173 | `document_p0_node_spelling_spelling_length_flags_line_column` | `c.LmP0Document@ document, c.LmP0Node@ p0_node, const: char@ spelling, size_t spelling_length, unsigned flags, size_t line, size_t column` | `c.LmP0Trailer@` | 1 | 2 | - |
| | методы: `lm_p0_attach_trailer` | | | | | |
| G095 | `document_payload_document_payload_offset` | `c.LmP0Document@ document, const: c.LmP0Document@ payload_document, size_t payload_offset` | — | 1 | 2 | - |
| | методы: `lm_p0_copy_payload_diagnostic` | | | | | |
| G162 | `document_pending_event_ref_LmP0PendingDelimiter_to_int` | `c.LmP0Document@ document, c.LmP0PendingDelimiter@ pending, const: c.LmP0StreamEvent@ event` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_pending_delimiter_set` | | | | | |
| G165 | `document_pending_event_ref_LmP0PendingMix_to_int` | `c.LmP0Document@ document, c.LmP0PendingMix@ pending, const: c.LmP0StreamEvent@ event` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_pending_mix_push` | | | | | |
| G208 | `document_pointer` | `c.LmP0Document@ document, const: char@ pointer` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_probe_root_offset` | | | | | |
| G093 | `document_pointer_out_offset` | `const: c.LmP0Document@ document, const: char@ pointer, size_t@ out_offset` | `int` | 1 | 2 | - |
| | методы: `lm_p0_pointer_source_offset` | | | | | |
| G215 | `document_probe_row_close_pointer_token_pointer_next_pointer` | `c.LmP0Document@ document, size_t probe_row, const: char@ close_pointer, const: char@ token_pointer, const: char@ next_pointer` | — | 1 | 2 | - |
| | методы: `lm_p0_probe_returned` | | | | | |
| G219 | `document_read` | `c.LmP0Document@ document, int read` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_end` | | | | | |
| G214 | `document_route_open_pointer` | `c.LmP0Document@ document, int route, const: char@ open_pointer` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_probe_returned_open` | | | | | |
| G236 | `document_run_run_size_operand_at_span_length` | `c.LmP0Document@ document, const: char@ run, size_t run_size, c.LmP0Node@ operand, const: c.LmP0Node@ at, size_t span_length` | `c.LmP0Node@` | 1 | 2 | - |
| | методы: `lm_p0_lower_types_reference` | | | | | |
| G063 | `document_source_byte_count_line_column` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, size_t line, size_t column` | `c.LmP0Text@` | 1 | 2 | - |
| | методы: `lm_p0_new_text` | | | | | |
| G186 | `document_source_byte_count_line_line_start_line_end` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, size_t line, size_t line_start, size_t line_end` | — | 1 | 2 | - |
| | методы: `lm_p0_blank_after_open_pair` | | | | | |
| G087 | `document_source_byte_count_line_start_line_event_next_offset_next_line` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, size_t line_start, size_t line, c.LmP0StreamEvent@ event, size_t@ next_offset, size_t@ next_line` | `int` | 1 | 2 | - |
| | методы: `lm_p0_scan_block_string_event` | | | | | |
| G086 | `document_source_byte_count_line_start_line_next_offset_next_line` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, size_t line_start, size_t line, size_t@ next_offset, size_t@ next_line` | `int` | 1 | 2 | - |
| | методы: `lm_p0_scan_raw_comment_block` | | | | | |
| G062 | `document_source_byte_count_patch_slot_line_column` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, const: char@@ patch_slot, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `lm_p0_document_register_lazy_text` | | | | | |
| G073 | `document_source_byte_count_scan` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, c.LmP0LayoutScan@ scan` | `int` | 1 | 2 | - |
| | методы: `lm_p0_layout_scan_run` | | | | | |
| G085 | `document_source_byte_count_scan_next_offset_next_line_event` | `c.LmP0Document@ document, const: char@ source, size_t byte_count, c.LmP0FenceScan@ scan, size_t@ next_offset, size_t@ next_line, c.LmP0StreamEvent@ event` | `int` | 1 | 2 | - |
| | методы: `lm_p0_fence_scan_run` | | | | | |
| G235 | `document_source_count_at` | `c.LmP0Document@ document, const: char@ source, size_t count, const: c.LmP0Node@ at` | `c.LmP0Node@` | 1 | 2 | - |
| | методы: `lm_p0_lower_types_atom` | | | | | |
| G013 | `document_source_line_column` | `c.LmP0Document@ document, const: c.LmP0IndentStack@ source, size_t line, size_t column` | `c.LmP0IndentStack@` | 1 | 2 | - |
| | методы: `lm_p0_indent_stack_clone` | | | | | |
| G066 | `document_spelling_spelling_length_line_column` | `c.LmP0Document@ document, const: char@ spelling, size_t spelling_length, size_t line, size_t column` | `c.LmP0Trailer@` | 1 | 2 | - |
| | методы: `lm_p0_new_trailer` | | | | | |
| G170 | `document_stack_base_level_p0_node` | `c.LmP0Document@ document, c.LmP0Stack@ stack, size_t base_level, c.LmP0Node@ p0_node` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stack_install_node_lineage` | | | | | |
| G121 | `document_stack_column_base_level_line_source_column_out_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ stack, size_t column, size_t base_level, size_t line, size_t source_column, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_relaxed_level_from_column` | | | | | |
| G008 | `document_stack_column_line_source_column` | `c.LmP0Document@ document, c.LmP0IndentStack@ stack, size_t column, size_t line, size_t source_column` | `int` | 1 | 2 | - |
| | методы: `lm_p0_indent_stack_push` | | | | | |
| G069 | `document_stack_column_line_source_column_out_level` | `c.LmP0Document@ document, c.LmP0IndentStack@ stack, size_t column, size_t line, size_t source_column, size_t@ out_level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_indent_level_from_column` | | | | | |
| G176 | `document_stack_event` | `c.LmP0Document@ document, c.LmP0Stack@ stack, const: c.LmP0StreamEvent@ event` | `int` | 2 | 2 | - |
| | методы: `lm_p0_stream_apply_item_event`, `lm_p0_stream_apply_mix_event` | | | | | |
| G140 | `document_stack_indent_stack_indent_stack_owned_structure_text_byte_count_line_column_offset_flags_short_source_level_layout_base_level_i_current_source_level_allow_empty_fields_expect_field_headless_group_after_separator_continuation_p0_node_start_close_index_single_line_from_probe_row` | `c.LmP0Document@ document, c.LmOwnPtrStack@ stack, c.LmP0IndentStack@ indent_stack, int indent_stack_owned, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, size_t short_source_level, size_t layout_base_level, size_t i, size_t current_source_level, int allow_empty_fields, int expect_field, int headless_group_after_separator, c.LmP0FieldParseLoopContinuation continuation, c.LmP0Node@ p0_node, size_t start, size_t close_index, size_t single_line_from, size_t probe_row` | `int` | 1 | 2 | - |
| | методы: `lm_p0_field_parse_loop_push` | | | | | |
| G150 | `document_stack_level` | `c.LmP0Document@ document, c.LmP0Stack@ stack, size_t level` | `int` | 2 | 2 | - |
| | методы: `lm_p0_stack_ensure`, `lm_p0_stack_ensure_root_level_alias` | | | | | |
| G171 | `document_stack_parent_level_line_column_offset` | `c.LmP0Document@ document, c.LmP0Stack@ stack, size_t parent_level, size_t line, size_t column, size_t offset` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stack_open_implicit_anonymous` | | | | | |
| G178 | `document_stack_pending_delimiter_pending_mix_level` | `c.LmP0Document@ document, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending_delimiter, c.LmP0PendingMix@ pending_mix, size_t level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_pending_mix_flush` | | | | | |
| G177 | `document_stack_pending_event` | `c.LmP0Document@ document, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, const: c.LmP0StreamEvent@ event` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stream_apply_event` | | | | | |
| G175 | `document_stack_pending_next_level` | `c.LmP0Document@ document, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, size_t next_level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stream_resolve_pending_delimiter` | | | | | |
| G185 | `document_stack_pending_pending_mix_indent_stack` | `c.LmP0Document@ document, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, c.LmP0PendingMix@ pending_mix, c.LmP0IndentStack@ indent_stack` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stream_apply_blank` | | | | | |
| G201 | `document_stack_ref_LmOwnPtrStack_to_int` | `c.LmP0Document@ document, c.LmOwnPtrStack@ stack` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_postprocess_run` | | | | | |
| G009 | `document_stack_ref_LmP0IndentStack_to_int` | `c.LmP0Document@ document, c.LmP0IndentStack@ stack` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_indent_stack_init` | | | | | |
| G193 | `document_state` | `c.LmP0Document@ document, c.LmP0StreamState@ state` | `int` | 2 | 2 | - |
| | методы: `lm_p0_parse_stream_step`, `lm_p0_parse_stream_state` | | | | | |
| G181 | `document_state_event_done_after_event_done_before_event` | `c.LmP0Document@ document, c.LmP0DisabledState@ state, c.LmP0StreamEvent@ event, int@ done_after_event, int@ done_before_event` | `int` | 1 | 2 | - |
| | методы: `lm_p0_disabled_state_accept_event` | | | | | |
| G192 | `document_state_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags` | `c.LmP0Document@ document, c.LmP0StreamState@ state, c.LmP0IndentStack@ indent_stack, int group_base_set, size_t first_next_offset, size_t first_next_line, size_t base_level, size_t header_line, size_t header_column, size_t header_offset, size_t header_length, unsigned node_flags` | `int` | 1 | 2 | - |
| | методы: `lm_p0_stream_disabled_open` | | | | | |
| G191 | `document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `c.LmP0Document@ document, c.LmP0StreamState@ state, size_t offset, size_t line, c.LmP0IndentStack@ indent_stack, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, c.LmP0PendingMix@ pending_mix, c.LmP0StreamEvent@ event, int has_last_physical_level, int group_base_set, size_t last_physical_level` | `int` | 2 | 2 | - |
| | методы: `lm_p0_stream_fence_finish`, `lm_p0_stream_disabled_finish` | | | | | |
| G224 | `document_status` | `c.LmP0Document@ document, int status` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_finish` | | | | | |
| G092 | `document_structure` | `c.LmP0Document@ document, c.LmP0Structure@ structure` | `int` | 3 | 2 | - |
| | методы: `lm_p0_group_segments`, `lm_p0_check_conditionals_structure`, `lm_p0_lower_types_structure` | | | | | |
| G237 | `document_structure_after_made` | `c.LmP0Document@ document, c.LmP0Structure@ structure, c.LmP0Field@ after, c.LmP0Node@ made` | `int` | 1 | 2 | - |
| | методы: `lm_p0_lower_types_insert` | | | | | |
| G239 | `document_structure_after_text_size_at_base_offset` | `c.LmP0Document@ document, c.LmP0Structure@ structure, c.LmP0Field@ after, const: char@ text, size_t size, const: c.LmP0Node@ at, size_t base_offset` | `int` | 1 | 2 | - |
| | методы: `lm_p0_lower_types_base` | | | | | |
| G097 | `document_structure_base_offset_at_offset_at_line_at_column` | `c.LmP0Document@ document, c.LmP0Structure@ structure, size_t base_offset, size_t@ at_offset, size_t@ at_line, size_t@ at_column` | — | 1 | 2 | - |
| | методы: `lm_p0_adjust_structure_spans_to_document` | | | | | |
| G203 | `document_structure_head_line_inline_event_end_offset` | `c.LmP0Document@ document, c.LmP0Structure@ structure, size_t head_line, size_t inline_event_end_offset` | `int` | 1 | 2 | - |
| | методы: `lm_p0_wrap_fields_from_line` | | | | | |
| G090 | `document_structure_p0_node` | `c.LmP0Document@ document, c.LmP0Structure@ structure, c.LmP0Node@ p0_node` | `int` | 1 | 2 | - |
| | методы: `lm_p0_append_field` | | | | | |
| G142 | `document_structure_p0_node_flags_allow_empty_fields_expect_field_headless_group_after_separator` | `c.LmP0Document@ document, c.LmP0Structure@ structure, c.LmP0Node@ p0_node, unsigned flags, int allow_empty_fields, int@ expect_field, int@ headless_group_after_separator` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_append_node_and_update` | | | | | |
| G116 | `document_structure_separators` | `c.LmP0Document@ document, c.LmP0Structure@ structure, size_t separators` | `int` | 1 | 2 | - |
| | методы: `lm_p0_group_index_fields` | | | | | |
| G079 | `document_structure_text_byte_count_index_line_column` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `lm_p0_consume_brace_mark` | | | | | |
| G077 | `document_structure_text_byte_count_index_line_column_record` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column, int record` | `int` | 1 | 2 | - |
| | методы: `lm_p0_skip_brace_mark_ex` | | | | | |
| G146 | `document_structure_text_byte_count_line_column_offset` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_fields_into` | | | | | |
| G145 | `document_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, size_t short_source_level, size_t initial_source_level, size_t@ index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_fields_until` | | | | | |
| G111 | `document_structure_text_byte_count_line_column_offset_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_append_positional_skip` | | | | | |
| G147 | `document_structure_text_byte_count_line_column_offset_level` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_item_fields_into` | | | | | |
| G117 | `document_structure_text_byte_count_line_column_offset_open_index_close_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t open_index, size_t close_index` | `int` | 2 | 2 | - |
| | методы: `lm_p0_index_content`, `lm_p0_append_prefix_group` | | | | | |
| G110 | `document_structure_text_byte_count_line_column_offset_start_end_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t start, size_t end_index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_append_atom_slice` | | | | | |
| G119 | `document_structure_text_byte_count_line_column_offset_start_end_index_implicit_address_base` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, size_t start, size_t end_index, int implicit_address_base` | `int` | 1 | 2 | - |
| | методы: `lm_p0_append_compact_atom_pieces` | | | | | |
| G103 | `document_structure_text_byte_count_line_column_start_limit_index` | `c.LmP0Document@ document, c.LmP0Structure@ structure, const: char@ text, size_t byte_count, size_t line, size_t column, size_t start, size_t limit_index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_record_mix_mark` | | | | | |
| G012 | `document_target_source_line_column` | `c.LmP0Document@ document, c.LmP0IndentStack@ target, const: c.LmP0IndentStack@ source, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `lm_p0_indent_stack_copy` | | | | | |
| G174 | `document_target_text_byte_count_line_column_offset_flags_out_body` | `c.LmP0Document@ document, c.LmP0Node@ target, const: char@ text, size_t byte_count, size_t line, size_t column, size_t offset, unsigned flags, c.LmP0Structure@@ out_body` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_trailer_item` | | | | | |
| G100 | `document_text_byte_count_base_line_base_column_group_group_item_flags_group_indent_group_dots_quiet_out_structure` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t base_line, size_t base_column, int group, unsigned group_item_flags, size_t group_indent, size_t group_dots, int quiet, c.LmP0Structure@@ out_structure` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_nested` | | | | | |
| G109 | `document_text_byte_count_index_line_base_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t base_column` | `int` | 3 | 2 | - |
| | методы: `lm_p0_scan_c_char`, `lm_p0_scan_c_prefixed_quote`, `lm_p0_scan_python_string` | | | | | |
| G137 | `document_text_byte_count_index_line_column_include_implicit_type` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column, int include_implicit_type` | `int` | 1 | 2 | - |
| | методы: `lm_p0_field_start_looks_explicit_frame` | | | | | |
| G134 | `document_text_byte_count_index_line_column_out_end_out_canonical` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column, size_t@ out_end, int@ out_canonical` | `int` | 1 | 2 | - |
| | методы: `lm_p0_depth_designator` | | | | | |
| G136 | `document_text_byte_count_index_line_column_quoted_head_implicit_address_base` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column, int@ quoted_head, int@ implicit_address_base` | `int` | 1 | 2 | - |
| | методы: `lm_p0_scan_head` | | | | | |
| G078 | `document_text_byte_count_index_line_column_ref_size_t_to_int` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, size_t line, size_t column` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_skip_brace_mark` | | | | | |
| G125 | `document_text_byte_count_index_line_column_size_t_to_int` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t index, size_t line, size_t column` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_require_quoted_token_boundary` | | | | | |
| G124 | `document_text_byte_count_index_quote_line_base_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t@ index, char quote, size_t line, size_t base_column` | `int` | 1 | 2 | - |
| | методы: `lm_p0_scan_quoted` | | | | | |
| G055 | `document_text_byte_count_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column` | `int` | 2 | 2 | - |
| | методы: `lm_p0_validate_dash_fence_line`, `lm_p0_validate_disabled_item_text` | | | | | |
| G127 | `document_text_byte_count_line_column_colon_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ colon_index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_find_colon` | | | | | |
| G081 | `document_text_byte_count_line_column_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_skip_leading_brace_marks` | | | | | |
| G080 | `document_text_byte_count_line_column_index_record` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ index, int record` | `int` | 1 | 2 | - |
| | методы: `lm_p0_skip_leading_brace_marks_ex` | | | | | |
| G102 | `document_text_byte_count_line_column_open_index_close_index_item_flags_out_structure` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t open_index, size_t close_index, unsigned item_flags, c.LmP0Structure@@ out_structure` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_group` | | | | | |
| G082 | `document_text_byte_count_line_column_out_is_mix` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, int@ out_is_mix` | `int` | 1 | 2 | - |
| | методы: `lm_p0_line_is_standalone_mix_run` | | | | | |
| G083 | `document_text_byte_count_line_column_out_prefix_start_out_prefix_end_out_anchor` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t line, size_t column, size_t@ out_prefix_start, size_t@ out_prefix_end, size_t@ out_anchor` | `int` | 1 | 2 | - |
| | методы: `lm_p0_scan_leading_mix_prefix` | | | | | |
| G126 | `document_text_byte_count_open_index_line_base_column_close_index` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t open_index, size_t line, size_t base_column, size_t@ close_index` | `int` | 2 | 2 | - |
| | методы: `lm_p0_find_matching_paren`, `lm_p0_find_matching_bracket` | | | | | |
| G135 | `document_text_byte_count_open_index_line_column_after_close_out` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t open_index, size_t line, size_t column, size_t@ after, size_t@ close_out` | `int` | 1 | 2 | - |
| | методы: `lm_p0_counter_after` | | | | | |
| G133 | `document_text_byte_count_start_index_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t start, size_t index, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `lm_p0_joined_dot_refused` | | | | | |
| G112 | `document_text_byte_count_start_line_column` | `c.LmP0Document@ document, const: char@ text, size_t byte_count, size_t start, size_t line, size_t column` | `int` | 1 | 2 | - |
| | методы: `lm_p0_surface_tail_refused` | | | | | |
| G113 | `document_text_end_index_start_allow_signed_number_line_column_piece_end` | `c.LmP0Document@ document, const: char@ text, size_t end_index, size_t start, int allow_signed_number, size_t line, size_t column, size_t@ piece_end` | `int` | 1 | 2 | - |
| | методы: `lm_p0_compact_piece` | | | | | |
| G001 | `document_to_int` | `c.LmP0Document@ document` | `int` | 5 | 2,4a | открыто |
| | методы: `lm_p0_document_init_owners`, `lm_p0_parse_stream`, `lm_p0_parse_read`, `lm_p0_parse_continue`, `lm_p0_lower_types` | | | | | |
| G002 | `document_to_int` | `const: c.LmP0Document@ document` | `int` | 1 | 2,4a | открыто |
| | методы: `lm_p0_document_owners_belong_to_actor` | | | | | |
| G242 | `document_to_ref_LmP0Diagnostic` | `const: c.LmP0Document@ document` | `const: c.LmP0Diagnostic@` | 1 | 2,4a | - |
| | методы: `lm_p0_document_diagnostic` | | | | | |
| G011 | `document_to_ref_LmP0IndentStack` | `c.LmP0Document@ document` | `c.LmP0IndentStack@` | 1 | 2,4a | - |
| | методы: `lm_p0_indent_stack_new` | | | | | |
| G230 | `document_to_ref_LmP0Node` | `const: c.LmP0Document@ document` | `const: c.LmP0Node@` | 1 | 2,4a | открыто |
| | методы: `lm_p0_document_root` | | | | | |
| G231 | `document_to_ref_LmP0Node` | `c.LmP0Document@ document` | `c.LmP0Node@` | 1 | 2,4a | открыто |
| | методы: `lm_p0_document_mutable_root` | | | | | |
| G189 | `document_to_ref_LmP0StreamState` | `c.LmP0Document@ document` | `c.LmP0StreamState@` | 1 | 2,4a | - |
| | методы: `lm_p0_stream_state_new` | | | | | |
| G259 | `document_to_ref_char` | `const: c.LmP0Document@ document` | `char@` | 1 | 2,4a | - |
| | методы: `lm_p0_dump_alloc` | | | | | |
| G210 | `document_token_at_next_at` | `c.LmP0Document@ document, size_t token_at, size_t next_at` | — | 1 | 2 | - |
| | методы: `lm_p0_probe_resume` | | | | | |
| G213 | `document_token_pointer_next_pointer` | `c.LmP0Document@ document, const: char@ token_pointer, const: char@ next_pointer` | — | 1 | 2 | - |
| | методы: `lm_p0_probe_return` | | | | | |
| G258 | `dump` | `c.LmP0Dump@ dump` | — | 1 | 2 | - |
| | методы: `lm_p0_dump_delete` | | | | | |
| G244 | `dump_extra` | `c.LmP0Dump@ dump, size_t extra` | `int` | 1 | 2 | - |
| | методы: `lm_p0_dump_reserve` | | | | | |
| G059 | `dump_field_count` | `c.LmP0Dump@ dump, size_t field_count` | — | 1 | 2 | - |
| | методы: `lm_p0_dump_append_field_count_line` | | | | | |
| G247 | `dump_indent` | `c.LmP0Dump@ dump, size_t indent` | — | 1 | 2 | - |
| | методы: `lm_p0_dump_indent` | | | | | |
| G255 | `dump_p0_node_indent` | `c.LmP0Dump@ dump, const: c.LmP0Node@ p0_node, size_t indent` | — | 1 | 2 | - |
| | методы: `lm_p0_dump_node` | | | | | |
| G254 | `dump_stack` | `c.LmP0Dump@ dump, c.LmOwnPtrStack@ stack` | — | 1 | 2 | - |
| | методы: `lm_p0_dump_run` | | | | | |
| G245 | `dump_text_byte_count` | `c.LmP0Dump@ dump, const: char@ text, size_t byte_count` | — | 1 | 2 | - |
| | методы: `lm_p0_dump_append` | | | | | |
| G248 | `dump_text_ref_LmP0Text` | `c.LmP0Dump@ dump, const: c.LmP0Text@ text` | — | 1 | 2,4b | - |
| | методы: `lm_p0_dump_text` | | | | | |
| G246 | `dump_text_ref_char` | `c.LmP0Dump@ dump, const: char@ text` | — | 1 | 2,4b | - |
| | методы: `lm_p0_dump_append_cstr` | | | | | |
| G257 | `dump_to_ref_char` | `c.LmP0Dump@ dump` | `char@` | 1 | 2,4a | - |
| | методы: `lm_p0_dump_take_data` | | | | | |
| G058 | `dump_value` | `c.LmP0Dump@ dump, size_t value` | — | 1 | 2 | - |
| | методы: `lm_p0_dump_append_size` | | | | | |
| G160 | `event` | `c.LmP0StreamEvent@ event` | — | 1 | 2 | - |
| | методы: `lm_p0_stream_event_delete` | | | | | |
| G045 | `event_to_int` | `const: c.LmP0StreamEvent@ event` | `int` | 2 | 2,4a | - |
| | методы: `lm_p0_stream_event_is_tail_cutter`, `lm_p0_disabled_event_is_tail_cutter` | | | | | |
| G159 | `event_to_ref_LmP0StreamEvent` | `const: c.LmP0StreamEvent@ event` | `c.LmP0StreamEvent@` | 1 | 2,4a | - |
| | методы: `lm_p0_stream_event_new_copy` | | | | | |
| G232 | `field_to_int` | `const: c.LmP0Field@ field` | `int` | 1 | 2,4a | - |
| | методы: `lm_p0_lower_types_field_live` | | | | | |
| G233 | `field_to_ref_LmP0Field` | `c.LmP0Field@ field` | `c.LmP0Field@` | 1 | 2,4a | - |
| | методы: `lm_p0_lower_types_first_live` | | | | | |
| G204 | `frame_to_int` | `const: c.LmP0Frame@ frame` | `int` | 2 | 2,4a | - |
| | методы: `lm_p0_colon_frame_empty`, `lm_p0_end_closes_empty_colon` | | | | | |
| G041 | `frame_to_ref_LmP0Structure` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `lm_p0_frame_body` | | | | | |
| G040 | `frame_to_ref_LmP0Text` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `lm_p0_frame_head` | | | | | |
| G042 | `frame_to_ref_LmP0Trailer` | `const: c.LmP0Frame@ frame` | `const: c.LmP0Trailer@` | 1 | 2,4a | - |
| | методы: `lm_p0_frame_trailer` | | | | | |
| G053 | `indent_column_dot_level_base_indent_column_base_dot_level` | `size_t indent_column, size_t dot_level, size_t base_indent_column, size_t base_dot_level` | `int` | 1 | 2 | - |
| | методы: `lm_p0_layout_prefix_is_deeper` | | | | | |
| G005 | `kind` | `c.LmP0NodeKind kind` | `const: char@` | 1 | 2 | - |
| | методы: `lm_p0_node_kind_class_name` | | | | | |
| G184 | `m` | `c.LmP0DisabledScan@ m` | — | 1 | 2 | - |
| | методы: `lm_p0_disabled_scan_close` | | | | | |
| G007 | `object` | `@ object` | — | 4 | 2 | - |
| | методы: `lm_p0_indent_stack_free_any`, `lm_p0_field_parse_loop_frame_delete_any`, `lm_p0_stack_free_any`, `lm_p0_pending_mix_free_any` | | | | | |
| G120 | `p0_node` | `c.LmP0Node@ p0_node` | — | 2 | 2 | - |
| | методы: `lm_p0_free_node`, `lm_p0_close_empty_by_end_in_node` | | | | | |
| G206 | `p0_node_name_ref_LmP0Text_to_int` | `const: c.LmP0Node@ p0_node, const: c.LmP0Text@ name` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_atom_names` | | | | | |
| G027 | `p0_node_name_ref_char_to_int` | `const: c.LmP0Node@ p0_node, const: char@ name` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_node_head_is` | | | | | |
| G129 | `p0_node_to_int` | `c.LmP0Node@ p0_node` | `int` | 2 | 2,4a | открыто |
| | методы: `lm_p0_active_node`, `lm_p0_node_keeps_source_child_level` | | | | | |
| G143 | `p0_node_to_int` | `const: c.LmP0Node@ p0_node` | `int` | 3 | 2,4a | открыто |
| | методы: `lm_p0_field_expects_next`, `lm_p0_lower_types_live`, `lm_p0_lower_types_part` | | | | | |
| G240 | `p0_node_to_ref_LmP0Field` | `const: c.LmP0Node@ p0_node` | `c.LmP0Field@` | 1 | 2,4a | - |
| | методы: `lm_p0_lower_types_slot` | | | | | |
| G037 | `p0_node_to_ref_LmP0Frame` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Frame@` | 1 | 2,4a | - |
| | методы: `lm_p0_node_frame` | | | | | |
| G036 | `p0_node_to_ref_LmP0Structure` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Structure@` | 1 | 2,4a | открыто |
| | методы: `lm_p0_node_structure` | | | | | |
| G168 | `p0_node_to_ref_LmP0Structure` | `c.LmP0Node@ p0_node` | `c.LmP0Structure@` | 1 | 2,4a | открыто |
| | методы: `lm_p0_node_child_structure` | | | | | |
| G038 | `p0_node_to_ref_LmP0Text` | `const: c.LmP0Node@ p0_node` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `lm_p0_node_atom` | | | | | |
| G172 | `p0_node_to_ref_ref_LmP0Trailer` | `c.LmP0Node@ p0_node` | `c.LmP0Trailer@@` | 1 | 2,4a | - |
| | методы: `lm_p0_node_trailer_slot` | | | | | |
| G130 | `p0_node_wanted` | `c.LmP0Node@ p0_node, char wanted` | `int` | 1 | 2 | - |
| | методы: `lm_p0_node_is_mark` | | | | | |
| G141 | `parse_stack_indent_stack_indent_stack_owned` | `c.LmOwnPtrStack@@ parse_stack, c.LmP0IndentStack@@ indent_stack, int@ indent_stack_owned` | `int` | 1 | 2 | - |
| | методы: `lm_p0_field_parse_fail` | | | | | |
| G229 | `path_extension` | `const: char@ path, const: char@ extension` | `int` | 1 | 2 | - |
| | методы: `lm_p0_path_has_extension` | | | | | |
| G227 | `path_out_document` | `const: char@ path, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_file` | | | | | |
| G228 | `path_probe_out_document` | `const: char@ path, c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_file_observed` | | | | | |
| G161 | `pending_ref_LmP0PendingDelimiter` | `c.LmP0PendingDelimiter@ pending` | — | 2 | 2,4b | - |
| | методы: `lm_p0_pending_delimiter_clear`, `lm_p0_pending_delimiter_delete` | | | | | |
| G164 | `pending_ref_LmP0PendingMix` | `c.LmP0PendingMix@ pending` | — | 2 | 2,4b | - |
| | методы: `lm_p0_pending_mix_free`, `lm_p0_pending_mix_delete` | | | | | |
| G194 | `phase` | `int phase` | `c.LmP0PostprocessFrame@` | 1 | 2 | - |
| | методы: `lm_p0_postprocess_frame_new` | | | | | |
| G249 | `phase_indent` | `int phase, size_t indent` | `c.LmP0DumpFrame@` | 1 | 2 | - |
| | методы: `lm_p0_dump_frame_new` | | | | | |
| G106 | `positions_value` | `c.LmP0IndentStack@ positions, size_t value` | `int` | 1 | 2 | - |
| | методы: `lm_p0_positions_push` | | | | | |
| G218 | `probe` | `c.LmP0BoundaryProbe@ probe` | `c.LmP0Document@` | 1 | 2 | - |
| | методы: `lm_p0_document_new` | | | | | |
| G222 | `probe_out_document` | `c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_begin` | | | | | |
| G243 | `ptr` | `@ ptr` | — | 1 | 2 | - |
| | методы: `lm_p0_free` | | | | | |
| G199 | `ref_LmOwnPtrStack` | — | `c.LmOwnPtrStack@` | 2 | 5 | - |
| | методы: `lm_p0_postprocess_stack_new`, `lm_p0_dump_stack_new` | | | | | |
| G256 | `ref_LmP0Dump` | — | `c.LmP0Dump@` | 1 | 5 | - |
| | методы: `lm_p0_dump_new` | | | | | |
| G010 | `ref_LmP0IndentStack` | — | `c.LmP0IndentStack@` | 1 | 5 | - |
| | методы: `lm_p0_indent_stack_new_empty` | | | | | |
| G157 | `ref_LmP0PendingDelimiter` | — | `c.LmP0PendingDelimiter@` | 1 | 5 | - |
| | методы: `lm_p0_pending_delimiter_new` | | | | | |
| G163 | `ref_LmP0PendingMix` | — | `c.LmP0PendingMix@` | 1 | 5 | - |
| | методы: `lm_p0_pending_mix_new` | | | | | |
| G156 | `ref_LmP0Stack` | — | `c.LmP0Stack@` | 1 | 5 | - |
| | методы: `lm_p0_stack_new` | | | | | |
| G158 | `ref_LmP0StreamEvent` | — | `c.LmP0StreamEvent@` | 1 | 5 | - |
| | методы: `lm_p0_stream_event_new` | | | | | |
| G060 | `ref_LmP0Text` | — | `c.LmP0Text@` | 1 | 5 | - |
| | методы: `lm_p0_text_ref_new_empty` | | | | | |
| G026 | `role` | `c.LmP0TrailerRole role` | `int` | 1 | 2 | - |
| | методы: `lm_p0_trailer_role_is_tail_cutter` | | | | | |
| G035 | `role_target` | `c.LmP0TrailerRole role, const: c.LmP0Node@ target` | `int` | 1 | 2 | - |
| | методы: `lm_p0_trailer_role_accepts_target` | | | | | |
| G072 | `scan` | `c.LmP0LayoutScan@ scan` | — | 1 | 2 | - |
| | методы: `lm_p0_layout_c_quoted_ends` | | | | | |
| G084 | `scan_kind_line_start_line` | `c.LmP0FenceScan@ scan, int kind, size_t line_start, size_t line` | — | 1 | 2 | - |
| | методы: `lm_p0_fence_scan_start` | | | | | |
| G017 | `source_byte_count` | `const: char@ source, size_t byte_count` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_single_line_from` | | | | | |
| G049 | `source_byte_count_incomplete_scan` | `const: char@ source, size_t byte_count, int incomplete, c.LmP0LayoutScan@ scan` | `int` | 1 | 2 | - |
| | методы: `lm_p0_prefix_scan_step` | | | | | |
| G050 | `source_byte_count_incomplete_scan_from` | `const: char@ source, size_t byte_count, int incomplete, c.LmP0LayoutScan@ scan, size_t from` | `int` | 1 | 2 | - |
| | методы: `lm_p0_layout_scan_prefix` | | | | | |
| G052 | `source_byte_count_index_incomplete` | `const: char@ source, size_t byte_count, size_t index, int incomplete` | `int` | 1 | 2 | - |
| | методы: `lm_p0_break_provisional` | | | | | |
| G021 | `source_byte_count_line_start_line_end_offset_line` | `const: char@ source, size_t byte_count, size_t line_start, size_t line_end, size_t@ offset, size_t@ line` | — | 1 | 2 | - |
| | методы: `lm_p0_advance_layout_line` | | | | | |
| G071 | `source_byte_count_scan_start_has_prefix_prefix_indent_prefix_dots` | `const: char@ source, size_t byte_count, c.LmP0LayoutScan@ scan, size_t start, int has_prefix, size_t prefix_indent, size_t prefix_dots` | — | 1 | 2 | - |
| | методы: `lm_p0_layout_scan_start` | | | | | |
| G024 | `source_byte_count_start` | `const: char@ source, size_t byte_count, size_t start` | `size_t` | 2 | 2 | - |
| | методы: `lm_p0_find_physical_line_end`, `lm_p0_find_layout_line_end` | | | | | |
| G074 | `source_byte_count_start_has_prefix_prefix_indent_prefix_dots` | `const: char@ source, size_t byte_count, size_t start, int has_prefix, size_t prefix_indent, size_t prefix_dots` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_find_layout_line_end_from` | | | | | |
| G051 | `source_byte_count_start_out_offset_out_indent_column_out_dot_level` | `const: char@ source, size_t byte_count, size_t start, size_t@ out_offset, size_t@ out_indent_column, size_t@ out_dot_level` | — | 1 | 2 | - |
| | методы: `lm_p0_scan_layout_prefix` | | | | | |
| G056 | `source_line_start_line_end_eq_count` | `const: char@ source, size_t line_start, size_t line_end, size_t eq_count` | `int` | 1 | 2 | - |
| | методы: `lm_p0_match_block_string_fence_line` | | | | | |
| G057 | `source_line_start_line_end_star_count` | `const: char@ source, size_t line_start, size_t line_end, size_t star_count` | `int` | 1 | 2 | - |
| | методы: `lm_p0_match_raw_comment_fence_line` | | | | | |
| G226 | `source_out_document` | `const: char@ source, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_string` | | | | | |
| G207 | `source_source_length` | `const: char@ source, size_t source_length` | `int` | 1 | 2 | - |
| | методы: `lm_p0_source_has_question` | | | | | |
| G220 | `source_source_length_out_document` | `const: char@ source, size_t source_length, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_bytes` | | | | | |
| G221 | `source_source_length_probe_out_document` | `const: char@ source, size_t source_length, c.LmP0BoundaryProbe@ probe, c.LmP0Document@@ out_document` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_bytes_observed` | | | | | |
| G015 | `source_start_limit_index_out_offset_out_column` | `const: char@ source, size_t start, size_t limit_index, size_t@ out_offset, size_t@ out_column` | — | 1 | 2 | - |
| | методы: `lm_p0_scan_indent_column` | | | | | |
| G023 | `source_start_limit_index_to_int` | `const: char@ source, size_t start, size_t limit_index` | `int` | 1 | 2,4a | - |
| | методы: `lm_p0_line_rest_is_horizontal_space` | | | | | |
| G016 | `source_start_limit_index_to_size_t` | `const: char@ source, size_t start, size_t limit_index` | `size_t` | 2 | 2,4a | - |
| | методы: `lm_p0_visual_column_between`, `lm_p0_count_line_breaks` | | | | | |
| G154 | `stack_event_level` | `c.LmP0Stack@ stack, size_t event_level` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_stack_collapse_soft_to_event` | | | | | |
| G250 | `stack_frame_ref_LmP0DumpFrame_to_int` | `c.LmOwnPtrStack@ stack, c.LmP0DumpFrame@ frame` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_dump_push_frame` | | | | | |
| G195 | `stack_frame_ref_LmP0PostprocessFrame_to_int` | `c.LmOwnPtrStack@ stack, c.LmP0PostprocessFrame@ frame` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_postprocess_push_frame` | | | | | |
| G151 | `stack_level` | `c.LmP0Stack@ stack, size_t level` | — | 1 | 2 | - |
| | методы: `lm_p0_stack_truncate_deeper` | | | | | |
| G153 | `stack_level_to_int` | `const: c.LmP0Stack@ stack, size_t level` | `int` | 1 | 2,4a | - |
| | методы: `lm_p0_stack_level_is_trailer_body` | | | | | |
| G196 | `stack_p0_node` | `c.LmOwnPtrStack@ stack, c.LmP0Node@ p0_node` | `int` | 2 | 2 | - |
| | методы: `lm_p0_postprocess_push_node`, `lm_p0_postprocess_push_frame_wrap` | | | | | |
| G251 | `stack_p0_node_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Node@ p0_node, size_t indent` | `int` | 1 | 2 | - |
| | методы: `lm_p0_dump_push_node` | | | | | |
| G179 | `stack_pending` | `const: c.LmP0Stack@ stack, const: c.LmP0PendingDelimiter@ pending` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_stream_block_string_level` | | | | | |
| G139 | `stack_ref_LmOwnPtrStack` | `c.LmOwnPtrStack@ stack` | — | 1 | 2,4b | - |
| | методы: `lm_p0_field_parse_loop_stack_delete` | | | | | |
| G006 | `stack_ref_LmP0IndentStack` | `c.LmP0IndentStack@ stack` | — | 2 | 2,4b | - |
| | методы: `lm_p0_indent_stack_free`, `lm_p0_indent_stack_delete` | | | | | |
| G155 | `stack_ref_LmP0Stack` | `c.LmP0Stack@ stack` | — | 2 | 2,4b | - |
| | методы: `lm_p0_stack_free`, `lm_p0_stack_delete` | | | | | |
| G152 | `stack_ref_LmP0Stack_to_size_t` | `const: c.LmP0Stack@ stack` | `size_t` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_stack_top_level` | | | | | |
| G200 | `stack_ref_ref_LmOwnPtrStack` | `c.LmOwnPtrStack@@ stack` | — | 2 | 2,4b | - |
| | методы: `lm_p0_postprocess_stack_delete`, `lm_p0_dump_stack_delete` | | | | | |
| G197 | `stack_structure` | `c.LmOwnPtrStack@ stack, c.LmP0Structure@ structure` | `int` | 1 | 2 | - |
| | методы: `lm_p0_postprocess_push_structure` | | | | | |
| G252 | `stack_structure_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Structure@ structure, size_t indent` | `int` | 1 | 2 | - |
| | методы: `lm_p0_dump_push_structure` | | | | | |
| G198 | `stack_trailer` | `c.LmOwnPtrStack@ stack, c.LmP0Trailer@ trailer` | `int` | 1 | 2 | - |
| | методы: `lm_p0_postprocess_push_trailer` | | | | | |
| G253 | `stack_trailer_indent` | `c.LmOwnPtrStack@ stack, const: c.LmP0Trailer@ trailer, size_t indent` | `int` | 1 | 2 | - |
| | методы: `lm_p0_dump_push_trailer` | | | | | |
| G187 | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `c.LmP0StreamState@ state, size_t@ offset, size_t@ line, c.LmP0IndentStack@@ indent_stack, c.LmP0Stack@@ stack, c.LmP0PendingDelimiter@@ pending, c.LmP0PendingMix@@ pending_mix, c.LmP0StreamEvent@@ event, int@ has_last_physical_level, int@ group_base_set, size_t@ last_physical_level` | — | 1 | 2 | - |
| | методы: `lm_p0_parse_stream_load` | | | | | |
| G188 | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level_answer` | `c.LmP0StreamState@ state, size_t offset, size_t line, c.LmP0IndentStack@ indent_stack, c.LmP0Stack@ stack, c.LmP0PendingDelimiter@ pending, c.LmP0PendingMix@ pending_mix, c.LmP0StreamEvent@ event, int has_last_physical_level, int group_base_set, size_t last_physical_level, int answer` | `int` | 1 | 2 | - |
| | методы: `lm_p0_parse_stream_leave` | | | | | |
| G167 | `state_ref_LmP0DisabledState` | `c.LmP0DisabledState@ state` | — | 1 | 2,4b | - |
| | методы: `lm_p0_disabled_state_delete` | | | | | |
| G190 | `state_ref_LmP0StreamState` | `c.LmP0StreamState@ state` | — | 1 | 2,4b | - |
| | методы: `lm_p0_stream_state_delete` | | | | | |
| G098 | `structure` | `c.LmP0Structure@ structure` | — | 3 | 2 | - |
| | методы: `lm_p0_mark_document_fields`, `lm_p0_structure_recount`, `lm_p0_close_empty_by_end_in_structure` | | | | | |
| G238 | `structure_after_read` | `c.LmP0Structure@ structure, c.LmP0Field@ after, c.LmP0Structure@ read` | `int` | 1 | 2 | - |
| | методы: `lm_p0_lower_types_splice` | | | | | |
| G089 | `structure_field` | `c.LmP0Structure@ structure, c.LmP0Field@ field` | — | 1 | 2 | - |
| | методы: `lm_p0_link_field` | | | | | |
| G131 | `structure_to_int` | `c.LmP0Structure@ structure` | `int` | 1 | 2,4a | - |
| | методы: `lm_p0_pending_conditionals` | | | | | |
| G169 | `structure_to_ref_LmP0Node` | `c.LmP0Structure@ structure` | `c.LmP0Node@` | 1 | 2,4a | - |
| | методы: `lm_p0_structure_last_colon_frame` | | | | | |
| G039 | `structure_to_ref_LmP0Trailer` | `const: c.LmP0Structure@ structure` | `const: c.LmP0Trailer@` | 1 | 2,4a | - |
| | методы: `lm_p0_structure_trailer` | | | | | |
| G034 | `target` | `const: c.LmP0Node@ target` | `int` | 2 | 2 | - |
| | методы: `lm_p0_head_is_call`, `lm_p0_return_closes_declaration` | | | | | |
| G061 | `text` | `c.LmP0Text@ text` | — | 1 | 2 | - |
| | методы: `lm_p0_text_ref_delete` | | | | | |
| G068 | `text_byte_count` | `const: char@@ text, size_t@ byte_count` | — | 2 | 2 | - |
| | методы: `lm_p0_trim_right`, `lm_p0_trim_trailing_line_comment` | | | | | |
| G020 | `text_byte_count_index_base_line_base_column_out_line_out_column` | `const: char@ text, size_t byte_count, size_t index, size_t base_line, size_t base_column, size_t@ out_line, size_t@ out_column` | — | 1 | 2 | - |
| | методы: `lm_p0_position_in_slice` | | | | | |
| G128 | `text_byte_count_index_to_int` | `const: char@ text, size_t byte_count, size_t index` | `int` | 2 | 2,4a | - |
| | методы: `lm_p0_dot_operator_at`, `lm_p0_dot_boundary_at` | | | | | |
| G075 | `text_byte_count_index_to_size_t` | `const: char@ text, size_t byte_count, size_t index` | `size_t` | 1 | 2,4a | - |
| | методы: `lm_p0_mark_skip_protected` | | | | | |
| G018 | `text_byte_count_known` | `const: char@ text, size_t byte_count, size_t known` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_single_line_known` | | | | | |
| G094 | `text_byte_count_line_column` | `const: char@ text, size_t byte_count, size_t line, size_t column` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_offset_from_line_column` | | | | | |
| G025 | `text_byte_count_name_allow_bare` | `const: char@ text, size_t byte_count, const: char@ name, int allow_bare` | `int` | 1 | 2 | - |
| | методы: `lm_p0_text_has_prefix_name` | | | | | |
| G019 | `text_byte_count_open_index_close_index_single_line_from` | `const: char@ text, size_t byte_count, size_t open_index, size_t close_index, size_t@ single_line_from` | `int` | 1 | 2 | - |
| | методы: `lm_p0_body_spans_lines` | | | | | |
| G054 | `text_byte_count_out_dash_count` | `const: char@ text, size_t byte_count, size_t@ out_dash_count` | `c.LmP0DashFenceStatus` | 2 | 2 | - |
| | методы: `lm_p0_dash_fence_status`, `lm_p0_dash_fence_status_after_comment_trim` | | | | | |
| G047 | `text_byte_count_start` | `const: char@ text, size_t byte_count, size_t start` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_skip_python_string_unchecked` | | | | | |
| G076 | `text_byte_count_start_closed` | `const: char@ text, size_t byte_count, size_t start, int@ closed` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_scan_brace_mark_unchecked` | | | | | |
| G070 | `text_byte_count_start_fence_char` | `const: char@ text, size_t byte_count, size_t start, char fence_char` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_skip_fence_block_unchecked` | | | | | |
| G132 | `text_byte_count_start_index` | `const: char@ text, size_t byte_count, size_t start, size_t index` | `int` | 2 | 2 | - |
| | методы: `lm_p0_dot_ends_piece`, `lm_p0_depth_stop_at` | | | | | |
| G046 | `text_byte_count_start_out_end` | `const: char@ text, size_t byte_count, size_t start, size_t@ out_end` | `int` | 1 | 2 | - |
| | методы: `lm_p0_find_python_string_end` | | | | | |
| G004 | `text_byte_count_to_LmP0TrailerRole` | `const: char@ text, size_t byte_count` | `c.LmP0TrailerRole` | 2 | 2,4a | - |
| | методы: `lm_p0_trailer_role`, `lm_p0_legacy_trailer_role` | | | | | |
| G104 | `text_byte_count_to_size_t` | `const: char@ text, size_t byte_count` | `size_t` | 1 | 2,4a | - |
| | методы: `lm_p0_count_characters` | | | | | |
| G048 | `text_end_index_index` | `const: char@ text, size_t end_index, size_t index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_level_dot_at` | | | | | |
| G118 | `text_end_index_pos` | `const: char@ text, size_t end_index, size_t pos` | `int` | 1 | 2 | - |
| | методы: `lm_p0_type_base_follows` | | | | | |
| G029 | `text_end_index_start_after` | `const: char@ text, size_t end_index, size_t start, size_t@ after` | `int` | 3 | 2 | - |
| | методы: `lm_p0_skip_exact`, `lm_p0_skip_bounded`, `lm_p0_empty_square_at` | | | | | |
| G030 | `text_end_index_start_count` | `const: char@ text, size_t end_index, size_t start, size_t@ count` | `size_t` | 1 | 2 | - |
| | методы: `lm_p0_scan_suffix_run` | | | | | |
| G033 | `text_head_size` | `const: char@ text, size_t head_size` | `int` | 1 | 2 | - |
| | методы: `lm_p0_head_is_simple_word` | | | | | |
| G234 | `text_head_size_base_end_base_kind` | `const: char@ text, size_t head_size, size_t@ base_end, int@ base_kind` | `int` | 1 | 2 | - |
| | методы: `lm_p0_lower_types_head` | | | | | |
| G032 | `text_head_size_base_end_count_kind` | `const: char@ text, size_t head_size, size_t@ base_end, size_t@ count, int@ kind` | `int` | 1 | 2 | - |
| | методы: `lm_p0_head_split` | | | | | |
| G031 | `text_head_size_base_end_kind` | `const: char@ text, size_t head_size, size_t@ base_end, int@ kind` | `int` | 1 | 2 | - |
| | методы: `lm_p0_split_base` | | | | | |
| G022 | `text_index` | `const: char@ text, size_t index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_index_is_line_start` | | | | | |
| G114 | `text_open_index_close_index` | `const: char@ text, size_t open_index, size_t close_index` | `int` | 1 | 2 | - |
| | методы: `lm_p0_index_has_deeper_event` | | | | | |
| G205 | `trailer_to_int` | `const: c.LmP0Trailer@ trailer` | `int` | 1 | 2,4a | - |
| | методы: `lm_p0_colon_trailer_empty` | | | | | |
| G044 | `trailer_to_ref_LmP0Structure` | `const: c.LmP0Trailer@ trailer` | `const: c.LmP0Structure@` | 1 | 2,4a | - |
| | методы: `lm_p0_trailer_body` | | | | | |
| G043 | `trailer_to_ref_LmP0Text` | `const: c.LmP0Trailer@ trailer` | `const: c.LmP0Text@` | 1 | 2,4a | - |
| | методы: `lm_p0_trailer_spelling` | | | | | |
| G028 | `value_char_to_int` | `char value` | `int` | 4 | 2,4a,4b | - |
| | методы: `lm_p0_is_word_byte`, `lm_p0_byte_ends_operand`, `lm_p0_is_depth_operator_byte`, `lm_p0_is_word_start_byte` | | | | | |
| G091 | `value_ref_LmP0Node_to_int` | `c.LmP0Node@ value` | `int` | 1 | 2,4a,4b | - |
| | методы: `lm_p0_segment_standalone` | | | | | |

## 5. Таблица определений (311)

Столбцы: строка исходника, вид, старое имя, группа, имя группы, новый путь (`P0Parser\<группа>\<метод>`), правила, открыто (◆ — группа из раздела 2.1). Правила для определения: 9 — метод; 2 или 5 — имя группы; 3 — слияние; 4a и 4b — переименование; 8 — не сработало.

| строка | вид | старое имя | группа | имя группы | новый путь | правила | открыто |
|---|---|---|---|---|---|---|---|
| 12 | fn | `lm_p0_document_init_owners` | G001 | `document_to_int` | `P0Parser\document_to_int\lm_p0_document_init_owners` | 9,2,4a,3 | ◆ |
| 43 | fn | `lm_p0_document_owners_belong_to_actor` | G002 | `document_to_int` | `P0Parser\document_to_int\lm_p0_document_owners_belong_to_actor` | 9,2,4a | ◆ |
| 48 | sub | `lm_p0_document_destroy_owners` | G003 | `document` | `P0Parser\document\lm_p0_document_destroy_owners` | 9,2,3 | - |
| 69 | sub | `lm_p0_document_freeze_tree` | G003 | `document` | `P0Parser\document\lm_p0_document_freeze_tree` | 9,2,3 | - |
| 78 | fn | `lm_p0_trailer_role` | G004 | `text_byte_count_to_LmP0TrailerRole` | `P0Parser\text_byte_count_to_LmP0TrailerRole\lm_p0_trailer_role` | 9,2,4a,3 | - |
| 85 | fn | `lm_p0_node_kind_class_name` | G005 | `kind` | `P0Parser\kind\lm_p0_node_kind_class_name` | 9,2 | - |
| 98 | sub | `lm_p0_indent_stack_free` | G006 | `stack_ref_LmP0IndentStack` | `P0Parser\stack_ref_LmP0IndentStack\lm_p0_indent_stack_free` | 9,2,4b,3 | - |
| 106 | sub | `lm_p0_indent_stack_free_any` | G007 | `object` | `P0Parser\object\lm_p0_indent_stack_free_any` | 9,2,3 | - |
| 113 | fn | `lm_p0_indent_stack_push` | G008 | `document_stack_column_line_source_column` | `P0Parser\document_stack_column_line_source_column\lm_p0_indent_stack_push` | 9,2 | - |
| 136 | fn | `lm_p0_indent_stack_init` | G009 | `document_stack_ref_LmP0IndentStack_to_int` | `P0Parser\document_stack_ref_LmP0IndentStack_to_int\lm_p0_indent_stack_init` | 9,2,4a,4b | - |
| 142 | fn | `lm_p0_indent_stack_new_empty` | G010 | `ref_LmP0IndentStack` | `P0Parser\ref_LmP0IndentStack\lm_p0_indent_stack_new_empty` | 9,5 | - |
| 147 | fn | `lm_p0_indent_stack_new` | G011 | `document_to_ref_LmP0IndentStack` | `P0Parser\document_to_ref_LmP0IndentStack\lm_p0_indent_stack_new` | 9,2,4a | - |
| 160 | sub | `lm_p0_indent_stack_delete` | G006 | `stack_ref_LmP0IndentStack` | `P0Parser\stack_ref_LmP0IndentStack\lm_p0_indent_stack_delete` | 9,2,4b,3 | - |
| 165 | fn | `lm_p0_indent_stack_copy` | G012 | `document_target_source_line_column` | `P0Parser\document_target_source_line_column\lm_p0_indent_stack_copy` | 9,2 | - |
| 187 | fn | `lm_p0_indent_stack_clone` | G013 | `document_source_line_column` | `P0Parser\document_source_line_column\lm_p0_indent_stack_clone` | 9,2 | - |
| 200 | fn | `lm_p0_indent_tab_column` | G014 | `column` | `P0Parser\column\lm_p0_indent_tab_column` | 9,2 | - |
| 205 | sub | `lm_p0_scan_indent_column` | G015 | `source_start_limit_index_out_offset_out_column` | `P0Parser\source_start_limit_index_out_offset_out_column\lm_p0_scan_indent_column` | 9,2 | - |
| 224 | fn | `lm_p0_visual_column_between` | G016 | `source_start_limit_index_to_size_t` | `P0Parser\source_start_limit_index_to_size_t\lm_p0_visual_column_between` | 9,2,4a,3 | - |
| 252 | fn | `lm_p0_count_line_breaks` | G016 | `source_start_limit_index_to_size_t` | `P0Parser\source_start_limit_index_to_size_t\lm_p0_count_line_breaks` | 9,2,4a,3 | - |
| 274 | fn | `lm_p0_single_line_from` | G017 | `source_byte_count` | `P0Parser\source_byte_count\lm_p0_single_line_from` | 9,2 | - |
| 286 | fn | `lm_p0_single_line_known` | G018 | `text_byte_count_known` | `P0Parser\text_byte_count_known\lm_p0_single_line_known` | 9,2 | - |
| 295 | fn | `lm_p0_body_spans_lines` | G019 | `text_byte_count_open_index_close_index_single_line_from` | `P0Parser\text_byte_count_open_index_close_index_single_line_from\lm_p0_body_spans_lines` | 9,2 | - |
| 302 | sub | `lm_p0_position_in_slice` | G020 | `text_byte_count_index_base_line_base_column_out_line_out_column` | `P0Parser\text_byte_count_index_base_line_base_column_out_line_out_column\lm_p0_position_in_slice` | 9,2 | - |
| 328 | sub | `lm_p0_advance_layout_line` | G021 | `source_byte_count_line_start_line_end_offset_line` | `P0Parser\source_byte_count_line_start_line_end_offset_line\lm_p0_advance_layout_line` | 9,2 | - |
| 344 | fn | `lm_p0_index_is_line_start` | G022 | `text_index` | `P0Parser\text_index\lm_p0_index_is_line_start` | 9,2 | - |
| 351 | fn | `lm_p0_line_rest_is_horizontal_space` | G023 | `source_start_limit_index_to_int` | `P0Parser\source_start_limit_index_to_int\lm_p0_line_rest_is_horizontal_space` | 9,2,4a | - |
| 363 | fn | `lm_p0_find_physical_line_end` | G024 | `source_byte_count_start` | `P0Parser\source_byte_count_start\lm_p0_find_physical_line_end` | 9,2,3 | - |
| 373 | fn | `lm_p0_text_has_prefix_name` | G025 | `text_byte_count_name_allow_bare` | `P0Parser\text_byte_count_name_allow_bare\lm_p0_text_has_prefix_name` | 9,2 | - |
| 388 | fn | `lm_p0_legacy_trailer_role` | G004 | `text_byte_count_to_LmP0TrailerRole` | `P0Parser\text_byte_count_to_LmP0TrailerRole\lm_p0_legacy_trailer_role` | 9,2,4a,3 | - |
| 399 | fn | `lm_p0_trailer_role_is_tail_cutter` | G026 | `role` | `P0Parser\role\lm_p0_trailer_role_is_tail_cutter` | 9,2 | - |
| 404 | fn | `lm_p0_node_head_is` | G027 | `p0_node_name_ref_char_to_int` | `P0Parser\p0_node_name_ref_char_to_int\lm_p0_node_head_is` | 9,2,4a,4b | - |
| 422 | fn | `lm_p0_is_word_byte` | G028 | `value_char_to_int` | `P0Parser\value_char_to_int\lm_p0_is_word_byte` | 9,2,4a,4b,3 | - |
| 429 | fn | `lm_p0_byte_ends_operand` | G028 | `value_char_to_int` | `P0Parser\value_char_to_int\lm_p0_byte_ends_operand` | 9,2,4a,4b,3 | - |
| 433 | fn | `lm_p0_skip_exact` | G029 | `text_end_index_start_after` | `P0Parser\text_end_index_start_after\lm_p0_skip_exact` | 9,2,3 | - |
| 447 | fn | `lm_p0_skip_bounded` | G029 | `text_end_index_start_after` | `P0Parser\text_end_index_start_after\lm_p0_skip_bounded` | 9,2,3 | - |
| 482 | fn | `lm_p0_empty_square_at` | G029 | `text_end_index_start_after` | `P0Parser\text_end_index_start_after\lm_p0_empty_square_at` | 9,2,3 | - |
| 502 | fn | `lm_p0_scan_suffix_run` | G030 | `text_end_index_start_count` | `P0Parser\text_end_index_start_count\lm_p0_scan_suffix_run` | 9,2 | - |
| 519 | fn | `lm_p0_split_base` | G031 | `text_head_size_base_end_kind` | `P0Parser\text_head_size_base_end_kind\lm_p0_split_base` | 9,2 | - |
| 573 | fn | `lm_p0_head_split` | G032 | `text_head_size_base_end_count_kind` | `P0Parser\text_head_size_base_end_count_kind\lm_p0_head_split` | 9,2 | - |
| 583 | fn | `lm_p0_head_is_simple_word` | G033 | `text_head_size` | `P0Parser\text_head_size\lm_p0_head_is_simple_word` | 9,2 | - |
| 595 | fn | `lm_p0_head_is_call` | G034 | `target` | `P0Parser\target\lm_p0_head_is_call` | 9,2,3 | - |
| 608 | fn | `lm_p0_return_closes_declaration` | G034 | `target` | `P0Parser\target\lm_p0_return_closes_declaration` | 9,2,3 | - |
| 621 | fn | `lm_p0_trailer_role_accepts_target` | G035 | `role_target` | `P0Parser\role_target\lm_p0_trailer_role_accepts_target` | 9,2 | - |
| 640 | fn | `lm_p0_node_structure` | G036 | `p0_node_to_ref_LmP0Structure` | `P0Parser\p0_node_to_ref_LmP0Structure\lm_p0_node_structure` | 9,2,4a | ◆ |
| 647 | fn | `lm_p0_node_frame` | G037 | `p0_node_to_ref_LmP0Frame` | `P0Parser\p0_node_to_ref_LmP0Frame\lm_p0_node_frame` | 9,2,4a | - |
| 654 | fn | `lm_p0_node_atom` | G038 | `p0_node_to_ref_LmP0Text` | `P0Parser\p0_node_to_ref_LmP0Text\lm_p0_node_atom` | 9,2,4a | - |
| 661 | fn | `lm_p0_structure_trailer` | G039 | `structure_to_ref_LmP0Trailer` | `P0Parser\structure_to_ref_LmP0Trailer\lm_p0_structure_trailer` | 9,2,4a | - |
| 668 | fn | `lm_p0_frame_head` | G040 | `frame_to_ref_LmP0Text` | `P0Parser\frame_to_ref_LmP0Text\lm_p0_frame_head` | 9,2,4a | - |
| 675 | fn | `lm_p0_frame_body` | G041 | `frame_to_ref_LmP0Structure` | `P0Parser\frame_to_ref_LmP0Structure\lm_p0_frame_body` | 9,2,4a | - |
| 682 | fn | `lm_p0_frame_trailer` | G042 | `frame_to_ref_LmP0Trailer` | `P0Parser\frame_to_ref_LmP0Trailer\lm_p0_frame_trailer` | 9,2,4a | - |
| 689 | fn | `lm_p0_trailer_spelling` | G043 | `trailer_to_ref_LmP0Text` | `P0Parser\trailer_to_ref_LmP0Text\lm_p0_trailer_spelling` | 9,2,4a | - |
| 696 | fn | `lm_p0_trailer_body` | G044 | `trailer_to_ref_LmP0Structure` | `P0Parser\trailer_to_ref_LmP0Structure\lm_p0_trailer_body` | 9,2,4a | - |
| 703 | fn | `lm_p0_stream_event_is_tail_cutter` | G045 | `event_to_int` | `P0Parser\event_to_int\lm_p0_stream_event_is_tail_cutter` | 9,2,4a,3 | - |
| 708 | fn | `lm_p0_find_python_string_end` | G046 | `text_byte_count_start_out_end` | `P0Parser\text_byte_count_start_out_end\lm_p0_find_python_string_end` | 9,2 | - |
| 735 | fn | `lm_p0_skip_python_string_unchecked` | G047 | `text_byte_count_start` | `P0Parser\text_byte_count_start\lm_p0_skip_python_string_unchecked` | 9,2 | - |
| 744 | fn | `lm_p0_level_dot_at` | G048 | `text_end_index_index` | `P0Parser\text_end_index_index\lm_p0_level_dot_at` | 9,2 | - |
| 761 | fn | `lm_p0_prefix_scan_step` | G049 | `source_byte_count_incomplete_scan` | `P0Parser\source_byte_count_incomplete_scan\lm_p0_prefix_scan_step` | 9,2 | - |
| 820 | fn | `lm_p0_layout_scan_prefix` | G050 | `source_byte_count_incomplete_scan_from` | `P0Parser\source_byte_count_incomplete_scan_from\lm_p0_layout_scan_prefix` | 9,2 | - |
| 833 | sub | `lm_p0_scan_layout_prefix` | G051 | `source_byte_count_start_out_offset_out_indent_column_out_dot_level` | `P0Parser\source_byte_count_start_out_offset_out_indent_column_out_dot_level\lm_p0_scan_layout_prefix` | 9,2 | - |
| 850 | fn | `lm_p0_break_provisional` | G052 | `source_byte_count_index_incomplete` | `P0Parser\source_byte_count_index_incomplete\lm_p0_break_provisional` | 9,2 | - |
| 857 | fn | `lm_p0_layout_prefix_is_deeper` | G053 | `indent_column_dot_level_base_indent_column_base_dot_level` | `P0Parser\indent_column_dot_level_base_indent_column_base_dot_level\lm_p0_layout_prefix_is_deeper` | 9,2 | - |
| 864 | fn | `lm_p0_dash_fence_status` | G054 | `text_byte_count_out_dash_count` | `P0Parser\text_byte_count_out_dash_count\lm_p0_dash_fence_status` | 9,2,3 | - |
| 899 | fn | `lm_p0_validate_dash_fence_line` | G055 | `document_text_byte_count_line_column` | `P0Parser\document_text_byte_count_line_column\lm_p0_validate_dash_fence_line` | 9,2,3 | - |
| 912 | fn | `lm_p0_match_block_string_fence_line` | G056 | `source_line_start_line_end_eq_count` | `P0Parser\source_line_start_line_end_eq_count\lm_p0_match_block_string_fence_line` | 9,2 | - |
| 934 | fn | `lm_p0_match_raw_comment_fence_line` | G057 | `source_line_start_line_end_star_count` | `P0Parser\source_line_start_line_end_star_count\lm_p0_match_raw_comment_fence_line` | 9,2 | - |
| 950 | sub | `lm_p0_dump_append_size` | G058 | `dump_value` | `P0Parser\dump_value\lm_p0_dump_append_size` | 9,2 | - |
| 966 | sub | `lm_p0_dump_append_field_count_line` | G059 | `dump_field_count` | `P0Parser\dump_field_count\lm_p0_dump_append_field_count_line` | 9,2 | - |
| 973 | fn | `lm_p0_text_ref_new_empty` | G060 | `ref_LmP0Text` | `P0Parser\ref_LmP0Text\lm_p0_text_ref_new_empty` | 9,5 | - |
| 978 | sub | `lm_p0_text_ref_delete` | G061 | `text` | `P0Parser\text\lm_p0_text_ref_delete` | 9,2 | - |
| 983 | fn | `lm_p0_document_register_lazy_text` | G062 | `document_source_byte_count_patch_slot_line_column` | `P0Parser\document_source_byte_count_patch_slot_line_column\lm_p0_document_register_lazy_text` | 9,2 | - |
| 998 | fn | `lm_p0_new_text` | G063 | `document_source_byte_count_line_column` | `P0Parser\document_source_byte_count_line_column\lm_p0_new_text` | 9,2 | - |
| 1020 | fn | `lm_p0_new_structure` | G064 | `document_line_column_to_ref_LmP0Structure` | `P0Parser\document_line_column_to_ref_LmP0Structure\lm_p0_new_structure` | 9,2,4a | - |
| 1030 | fn | `lm_p0_new_frame` | G065 | `document_line_column_to_ref_LmP0Frame` | `P0Parser\document_line_column_to_ref_LmP0Frame\lm_p0_new_frame` | 9,2,4a | - |
| 1046 | fn | `lm_p0_new_trailer` | G066 | `document_spelling_spelling_length_line_column` | `P0Parser\document_spelling_spelling_length_line_column\lm_p0_new_trailer` | 9,2 | - |
| 1062 | sub | `lm_p0_set_diagnostic` | G067 | `document_code_line_column_message` | `P0Parser\document_code_line_column_message\lm_p0_set_diagnostic` | 9,2 | - |
| 1075 | sub | `lm_p0_trim_right` | G068 | `text_byte_count` | `P0Parser\text_byte_count\lm_p0_trim_right` | 9,2,3 | - |
| 1082 | sub | `lm_p0_trim_trailing_line_comment` | G068 | `text_byte_count` | `P0Parser\text_byte_count\lm_p0_trim_trailing_line_comment` | 9,2,3 | - |
| 1148 | fn | `lm_p0_indent_level_from_column` | G069 | `document_stack_column_line_source_column_out_level` | `P0Parser\document_stack_column_line_source_column_out_level\lm_p0_indent_level_from_column` | 9,2 | - |
| 1170 | fn | `lm_p0_skip_fence_block_unchecked` | G070 | `text_byte_count_start_fence_char` | `P0Parser\text_byte_count_start_fence_char\lm_p0_skip_fence_block_unchecked` | 9,2 | - |
| 1224 | fn | `lm_p0_find_layout_line_end` | G024 | `source_byte_count_start` | `P0Parser\source_byte_count_start\lm_p0_find_layout_line_end` | 9,2,3 | - |
| 1236 | sub | `lm_p0_layout_scan_start` | G071 | `source_byte_count_scan_start_has_prefix_prefix_indent_prefix_dots` | `P0Parser\source_byte_count_scan_start_has_prefix_prefix_indent_prefix_dots\lm_p0_layout_scan_start` | 9,2 | - |
| 1266 | sub | `lm_p0_layout_c_quoted_ends` | G072 | `scan` | `P0Parser\scan\lm_p0_layout_c_quoted_ends` | 9,2 | - |
| 1294 | fn | `lm_p0_layout_scan_run` | G073 | `document_source_byte_count_scan` | `P0Parser\document_source_byte_count_scan\lm_p0_layout_scan_run` | 9,2 | - |
| 1662 | fn | `lm_p0_find_layout_line_end_from` | G074 | `source_byte_count_start_has_prefix_prefix_indent_prefix_dots` | `P0Parser\source_byte_count_start_has_prefix_prefix_indent_prefix_dots\lm_p0_find_layout_line_end_from` | 9,2 | - |
| 1676 | fn | `lm_p0_mark_skip_protected` | G075 | `text_byte_count_index_to_size_t` | `P0Parser\text_byte_count_index_to_size_t\lm_p0_mark_skip_protected` | 9,2,4a | - |
| 1734 | fn | `lm_p0_scan_brace_mark_unchecked` | G076 | `text_byte_count_start_closed` | `P0Parser\text_byte_count_start_closed\lm_p0_scan_brace_mark_unchecked` | 9,2 | - |
| 1765 | fn | `lm_p0_skip_brace_mark_ex` | G077 | `document_structure_text_byte_count_index_line_column_record` | `P0Parser\document_structure_text_byte_count_index_line_column_record\lm_p0_skip_brace_mark_ex` | 9,2 | - |
| 1786 | fn | `lm_p0_skip_brace_mark` | G078 | `document_text_byte_count_index_line_column_ref_size_t_to_int` | `P0Parser\document_text_byte_count_index_line_column_ref_size_t_to_int\lm_p0_skip_brace_mark` | 9,2,4a,4b | - |
| 1791 | fn | `lm_p0_consume_brace_mark` | G079 | `document_structure_text_byte_count_index_line_column` | `P0Parser\document_structure_text_byte_count_index_line_column\lm_p0_consume_brace_mark` | 9,2 | - |
| 1796 | fn | `lm_p0_skip_leading_brace_marks_ex` | G080 | `document_text_byte_count_line_column_index_record` | `P0Parser\document_text_byte_count_line_column_index_record\lm_p0_skip_leading_brace_marks_ex` | 9,2 | - |
| 1811 | fn | `lm_p0_skip_leading_brace_marks` | G081 | `document_text_byte_count_line_column_index` | `P0Parser\document_text_byte_count_line_column_index\lm_p0_skip_leading_brace_marks` | 9,2 | - |
| 1816 | fn | `lm_p0_line_is_standalone_mix_run` | G082 | `document_text_byte_count_line_column_out_is_mix` | `P0Parser\document_text_byte_count_line_column_out_is_mix\lm_p0_line_is_standalone_mix_run` | 9,2 | - |
| 1845 | fn | `lm_p0_scan_leading_mix_prefix` | G083 | `document_text_byte_count_line_column_out_prefix_start_out_prefix_end_out_anchor` | `P0Parser\document_text_byte_count_line_column_out_prefix_start_out_prefix_end_out_anchor\lm_p0_scan_leading_mix_prefix` | 9,2 | - |
| 1887 | fn | `lm_p0_dash_fence_status_after_comment_trim` | G054 | `text_byte_count_out_dash_count` | `P0Parser\text_byte_count_out_dash_count\lm_p0_dash_fence_status_after_comment_trim` | 9,2,3 | - |
| 1906 | sub | `lm_p0_fence_scan_start` | G084 | `scan_kind_line_start_line` | `P0Parser\scan_kind_line_start_line\lm_p0_fence_scan_start` | 9,2 | - |
| 1919 | fn | `lm_p0_fence_scan_run` | G085 | `document_source_byte_count_scan_next_offset_next_line_event` | `P0Parser\document_source_byte_count_scan_next_offset_next_line_event\lm_p0_fence_scan_run` | 9,2 | - |
| 2040 | fn | `lm_p0_scan_raw_comment_block` | G086 | `document_source_byte_count_line_start_line_next_offset_next_line` | `P0Parser\document_source_byte_count_line_start_line_next_offset_next_line\lm_p0_scan_raw_comment_block` | 9,2 | - |
| 2057 | fn | `lm_p0_scan_block_string_event` | G087 | `document_source_byte_count_line_start_line_event_next_offset_next_line` | `P0Parser\document_source_byte_count_line_start_line_event_next_offset_next_line\lm_p0_scan_block_string_event` | 9,2 | - |
| 2070 | fn | `lm_p0_new_node` | G088 | `document_kind` | `P0Parser\document_kind\lm_p0_new_node` | 9,2 | - |
| 2107 | sub | `lm_p0_link_field` | G089 | `structure_field` | `P0Parser\structure_field\lm_p0_link_field` | 9,2 | - |
| 2118 | fn | `lm_p0_append_field` | G090 | `document_structure_p0_node` | `P0Parser\document_structure_p0_node\lm_p0_append_field` | 9,2 | - |
| 2143 | fn | `lm_p0_segment_standalone` | G091 | `value_ref_LmP0Node_to_int` | `P0Parser\value_ref_LmP0Node_to_int\lm_p0_segment_standalone` | 9,2,4a,4b | - |
| 2152 | fn | `lm_p0_group_segments` | G092 | `document_structure` | `P0Parser\document_structure\lm_p0_group_segments` | 9,2,3 | - |
| 2224 | fn | `lm_p0_pointer_source_offset` | G093 | `document_pointer_out_offset` | `P0Parser\document_pointer_out_offset\lm_p0_pointer_source_offset` | 9,2 | - |
| 2238 | fn | `lm_p0_offset_from_line_column` | G094 | `text_byte_count_line_column` | `P0Parser\text_byte_count_line_column\lm_p0_offset_from_line_column` | 9,2 | - |
| 2267 | sub | `lm_p0_copy_payload_diagnostic` | G095 | `document_payload_document_payload_offset` | `P0Parser\document_payload_document_payload_offset\lm_p0_copy_payload_diagnostic` | 9,2 | - |
| 2282 | sub | `lm_p0_adjust_node_span_to_document` | G096 | `document_p0_node_base_offset_at_offset_at_line_at_column` | `P0Parser\document_p0_node_base_offset_at_offset_at_line_at_column\lm_p0_adjust_node_span_to_document` | 9,2 | - |
| 2312 | sub | `lm_p0_adjust_structure_spans_to_document` | G097 | `document_structure_base_offset_at_offset_at_line_at_column` | `P0Parser\document_structure_base_offset_at_offset_at_line_at_column\lm_p0_adjust_structure_spans_to_document` | 9,2 | - |
| 2324 | sub | `lm_p0_mark_document_fields` | G098 | `structure` | `P0Parser\structure\lm_p0_mark_document_fields` | 9,2,3 | - |
| 2337 | fn | `lm_p0_nested_chain` | G099 | `document_nested_base_offset_base_line_base_column_quiet_out_structure` | `P0Parser\document_nested_base_offset_base_line_base_column_quiet_out_structure\lm_p0_nested_chain` | 9,2 | - |
| 2374 | fn | `lm_p0_parse_nested` | G100 | `document_text_byte_count_base_line_base_column_group_group_item_flags_group_indent_group_dots_quiet_out_structure` | `P0Parser\document_text_byte_count_base_line_base_column_group_group_item_flags_group_indent_group_dots_quiet_out_structure\lm_p0_parse_nested` | 9,2 | - |
| 2425 | sub | `lm_p0_group_open_prefix` | G101 | `document_bracket_out_indent_out_dots` | `P0Parser\document_bracket_out_indent_out_dots\lm_p0_group_open_prefix` | 9,2 | - |
| 2449 | fn | `lm_p0_parse_group` | G102 | `document_text_byte_count_line_column_open_index_close_index_item_flags_out_structure` | `P0Parser\document_text_byte_count_line_column_open_index_close_index_item_flags_out_structure\lm_p0_parse_group` | 9,2 | - |
| 2460 | fn | `lm_p0_record_mix_mark` | G103 | `document_structure_text_byte_count_line_column_start_limit_index` | `P0Parser\document_structure_text_byte_count_line_column_start_limit_index\lm_p0_record_mix_mark` | 9,2 | - |
| 2491 | fn | `lm_p0_count_characters` | G104 | `text_byte_count_to_size_t` | `P0Parser\text_byte_count_to_size_t\lm_p0_count_characters` | 9,2,4a | - |
| 2511 | fn | `lm_p0_record_string_mark` | G105 | `document_atom_node_text_start_limit_index_span_line_span_column_atom_char` | `P0Parser\document_atom_node_text_start_limit_index_span_line_span_column_atom_char\lm_p0_record_string_mark` | 9,2 | - |
| 2543 | fn | `lm_p0_positions_push` | G106 | `positions_value` | `P0Parser\positions_value\lm_p0_positions_push` | 9,2 | - |
| 2581 | fn | `lm_p0_scan_string_marks` | G107 | `document_atom_node_text_content_start_content_end_atom_start_atom_line_atom_column` | `P0Parser\document_atom_node_text_content_start_content_end_atom_start_atom_line_atom_column\lm_p0_scan_string_marks` | 9,2 | - |
| 2664 | fn | `lm_p0_scan_quoted_atom_marks` | G108 | `document_atom_node_text_byte_count_start_end_index` | `P0Parser\document_atom_node_text_byte_count_start_end_index\lm_p0_scan_quoted_atom_marks` | 9,2 | - |
| 2684 | fn | `lm_p0_scan_c_char` | G109 | `document_text_byte_count_index_line_base_column` | `P0Parser\document_text_byte_count_index_line_base_column\lm_p0_scan_c_char` | 9,2,3 | - |
| 2698 | fn | `lm_p0_scan_c_prefixed_quote` | G109 | `document_text_byte_count_index_line_base_column` | `P0Parser\document_text_byte_count_index_line_base_column\lm_p0_scan_c_prefixed_quote` | 9,2,3 | - |
| 2712 | fn | `lm_p0_append_atom_slice` | G110 | `document_structure_text_byte_count_line_column_offset_start_end_index` | `P0Parser\document_structure_text_byte_count_line_column_offset_start_end_index\lm_p0_append_atom_slice` | 9,2 | - |
| 2729 | fn | `lm_p0_append_positional_skip` | G111 | `document_structure_text_byte_count_line_column_offset_index` | `P0Parser\document_structure_text_byte_count_line_column_offset_index\lm_p0_append_positional_skip` | 9,2 | - |
| 2748 | fn | `lm_p0_surface_tail_refused` | G112 | `document_text_byte_count_start_line_column` | `P0Parser\document_text_byte_count_start_line_column\lm_p0_surface_tail_refused` | 9,2 | - |
| 2758 | fn | `lm_p0_compact_piece` | G113 | `document_text_end_index_start_allow_signed_number_line_column_piece_end` | `P0Parser\document_text_end_index_start_allow_signed_number_line_column_piece_end\lm_p0_compact_piece` | 9,2 | - |
| 2772 | fn | `lm_p0_index_has_deeper_event` | G114 | `text_open_index_close_index` | `P0Parser\text_open_index_close_index\lm_p0_index_has_deeper_event` | 9,2 | - |
| 2815 | sub | `lm_p0_append_field_chain` | G115 | `destination_source` | `P0Parser\destination_source\lm_p0_append_field_chain` | 9,2 | - |
| 2828 | fn | `lm_p0_group_index_fields` | G116 | `document_structure_separators` | `P0Parser\document_structure_separators\lm_p0_group_index_fields` | 9,2 | - |
| 2865 | fn | `lm_p0_index_content` | G117 | `document_structure_text_byte_count_line_column_offset_open_index_close_index` | `P0Parser\document_structure_text_byte_count_line_column_offset_open_index_close_index\lm_p0_index_content` | 9,2,3 | - |
| 2966 | fn | `lm_p0_append_prefix_group` | G117 | `document_structure_text_byte_count_line_column_offset_open_index_close_index` | `P0Parser\document_structure_text_byte_count_line_column_offset_open_index_close_index\lm_p0_append_prefix_group` | 9,2,3 | - |
| 2989 | fn | `lm_p0_type_base_follows` | G118 | `text_end_index_pos` | `P0Parser\text_end_index_pos\lm_p0_type_base_follows` | 9,2 | - |
| 2999 | fn | `lm_p0_append_compact_atom_pieces` | G119 | `document_structure_text_byte_count_line_column_offset_start_end_index_implicit_address_base` | `P0Parser\document_structure_text_byte_count_line_column_offset_start_end_index_implicit_address_base\lm_p0_append_compact_atom_pieces` | 9,2 | - |
| 3114 | sub | `lm_p0_free_node` | G120 | `p0_node` | `P0Parser\p0_node\lm_p0_free_node` | 9,2,3 | - |
| 3119 | fn | `lm_p0_relaxed_level_from_column` | G121 | `document_stack_column_base_level_line_source_column_out_level` | `P0Parser\document_stack_column_base_level_line_source_column_out_level\lm_p0_relaxed_level_from_column` | 9,2 | - |
| 3165 | fn | `lm_p0_source_level_after_line_break` | G122 | `document_indent_stack_text_byte_count_index_line_column_base_level_content_index_out_level` | `P0Parser\document_indent_stack_text_byte_count_index_line_column_base_level_content_index_out_level\lm_p0_source_level_after_line_break` | 9,2 | - |
| 3204 | fn | `lm_p0_skip_field_space` | G123 | `document_indent_stack_structure_text_byte_count_index_line_column_flags_short_source_level_layout_base_level_current_source_level_stopped_by_source_level` | `P0Parser\document_indent_stack_structure_text_byte_count_index_line_column_flags_short_source_level_layout_base_level_current_source_level_stopped_by_source_level\lm_p0_skip_field_space` | 9,2 | - |
| 3242 | fn | `lm_p0_scan_python_string` | G109 | `document_text_byte_count_index_line_base_column` | `P0Parser\document_text_byte_count_index_line_base_column\lm_p0_scan_python_string` | 9,2,3 | - |
| 3255 | fn | `lm_p0_scan_quoted` | G124 | `document_text_byte_count_index_quote_line_base_column` | `P0Parser\document_text_byte_count_index_quote_line_base_column\lm_p0_scan_quoted` | 9,2 | - |
| 3307 | fn | `lm_p0_require_quoted_token_boundary` | G125 | `document_text_byte_count_index_line_column_size_t_to_int` | `P0Parser\document_text_byte_count_index_line_column_size_t_to_int\lm_p0_require_quoted_token_boundary` | 9,2,4a,4b | - |
| 3318 | fn | `lm_p0_find_matching_paren` | G126 | `document_text_byte_count_open_index_line_base_column_close_index` | `P0Parser\document_text_byte_count_open_index_line_base_column_close_index\lm_p0_find_matching_paren` | 9,2,3 | - |
| 3372 | fn | `lm_p0_find_matching_bracket` | G126 | `document_text_byte_count_open_index_line_base_column_close_index` | `P0Parser\document_text_byte_count_open_index_line_base_column_close_index\lm_p0_find_matching_bracket` | 9,2,3 | - |
| 3435 | fn | `lm_p0_find_colon` | G127 | `document_text_byte_count_line_column_colon_index` | `P0Parser\document_text_byte_count_line_column_colon_index\lm_p0_find_colon` | 9,2 | - |
| 3509 | fn | `lm_p0_dot_operator_at` | G128 | `text_byte_count_index_to_int` | `P0Parser\text_byte_count_index_to_int\lm_p0_dot_operator_at` | 9,2,4a,3 | - |
| 3519 | fn | `lm_p0_is_depth_operator_byte` | G028 | `value_char_to_int` | `P0Parser\value_char_to_int\lm_p0_is_depth_operator_byte` | 9,2,4a,4b,3 | - |
| 3529 | fn | `lm_p0_dot_boundary_at` | G128 | `text_byte_count_index_to_int` | `P0Parser\text_byte_count_index_to_int\lm_p0_dot_boundary_at` | 9,2,4a,3 | - |
| 3546 | fn | `lm_p0_active_node` | G129 | `p0_node_to_int` | `P0Parser\p0_node_to_int\lm_p0_active_node` | 9,2,4a,3 | ◆ |
| 3560 | fn | `lm_p0_node_is_mark` | G130 | `p0_node_wanted` | `P0Parser\p0_node_wanted\lm_p0_node_is_mark` | 9,2 | - |
| 3573 | fn | `lm_p0_pending_conditionals` | G131 | `structure_to_int` | `P0Parser\structure_to_int\lm_p0_pending_conditionals` | 9,2,4a | - |
| 3598 | fn | `lm_p0_is_word_start_byte` | G028 | `value_char_to_int` | `P0Parser\value_char_to_int\lm_p0_is_word_start_byte` | 9,2,4a,4b,3 | - |
| 3605 | fn | `lm_p0_dot_ends_piece` | G132 | `text_byte_count_start_index` | `P0Parser\text_byte_count_start_index\lm_p0_dot_ends_piece` | 9,2,3 | - |
| 3633 | fn | `lm_p0_depth_stop_at` | G132 | `text_byte_count_start_index` | `P0Parser\text_byte_count_start_index\lm_p0_depth_stop_at` | 9,2,3 | - |
| 3645 | fn | `lm_p0_joined_dot_refused` | G133 | `document_text_byte_count_start_index_line_column` | `P0Parser\document_text_byte_count_start_index_line_column\lm_p0_joined_dot_refused` | 9,2 | - |
| 3659 | fn | `lm_p0_depth_designator` | G134 | `document_text_byte_count_index_line_column_out_end_out_canonical` | `P0Parser\document_text_byte_count_index_line_column_out_end_out_canonical\lm_p0_depth_designator` | 9,2 | - |
| 3721 | fn | `lm_p0_counter_after` | G135 | `document_text_byte_count_open_index_line_column_after_close_out` | `P0Parser\document_text_byte_count_open_index_line_column_after_close_out\lm_p0_counter_after` | 9,2 | - |
| 3760 | fn | `lm_p0_scan_head` | G136 | `document_text_byte_count_index_line_column_quoted_head_implicit_address_base` | `P0Parser\document_text_byte_count_index_line_column_quoted_head_implicit_address_base\lm_p0_scan_head` | 9,2 | - |
| 3869 | fn | `lm_p0_field_start_looks_explicit_frame` | G137 | `document_text_byte_count_index_line_column_include_implicit_type` | `P0Parser\document_text_byte_count_index_line_column_include_implicit_type\lm_p0_field_start_looks_explicit_frame` | 9,2 | - |
| 3893 | sub | `lm_p0_field_parse_loop_frame_delete_any` | G007 | `object` | `P0Parser\object\lm_p0_field_parse_loop_frame_delete_any` | 9,2,3 | - |
| 3905 | fn | `lm_p0_field_parse_loop_stack_new` | G138 | `document_line_column_to_ref_LmOwnPtrStack` | `P0Parser\document_line_column_to_ref_LmOwnPtrStack\lm_p0_field_parse_loop_stack_new` | 9,2,4a | - |
| 3916 | sub | `lm_p0_field_parse_loop_stack_delete` | G139 | `stack_ref_LmOwnPtrStack` | `P0Parser\stack_ref_LmOwnPtrStack\lm_p0_field_parse_loop_stack_delete` | 9,2,4b | - |
| 3924 | fn | `lm_p0_field_parse_loop_push` | G140 | `document_stack_indent_stack_indent_stack_owned_structure_text_byte_count_line_column_offset_flags_short_source_level_layout_base_level_i_current_source_level_allow_empty_fields_expect_field_headless_group_after_separator_continuation_p0_node_start_close_index_single_line_from_probe_row` | `P0Parser\document_stack_indent_stack_indent_stack_owned_structure_text_byte_count_line_column_offset_flags_short_source_level_layout_base_level_i_current_source_level_allow_empty_fields_expect_field_headless_group_after_separator_continuation_p0_node_start_close_index_single_line_from_probe_row\lm_p0_field_parse_loop_push` | 9,2 | - |
| 3960 | fn | `lm_p0_field_parse_fail` | G141 | `parse_stack_indent_stack_indent_stack_owned` | `P0Parser\parse_stack_indent_stack_indent_stack_owned\lm_p0_field_parse_fail` | 9,2 | - |
| 3974 | fn | `lm_p0_parse_append_node_and_update` | G142 | `document_structure_p0_node_flags_allow_empty_fields_expect_field_headless_group_after_separator` | `P0Parser\document_structure_p0_node_flags_allow_empty_fields_expect_field_headless_group_after_separator\lm_p0_parse_append_node_and_update` | 9,2 | - |
| 3989 | fn | `lm_p0_field_expects_next` | G143 | `p0_node_to_int` | `P0Parser\p0_node_to_int\lm_p0_field_expects_next` | 9,2,4a,3 | ◆ |
| 3996 | fn | `lm_p0_parse_fields_until_with_layout` | G144 | `document_indent_stack_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_layout_base_level_index` | `P0Parser\document_indent_stack_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_layout_base_level_index\lm_p0_parse_fields_until_with_layout` | 9,2 | - |
| 4970 | fn | `lm_p0_parse_fields_until` | G145 | `document_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_index` | `P0Parser\document_structure_text_byte_count_line_column_offset_flags_short_source_level_initial_source_level_index\lm_p0_parse_fields_until` | 9,2 | - |
| 4983 | fn | `lm_p0_parse_fields_into` | G146 | `document_structure_text_byte_count_line_column_offset` | `P0Parser\document_structure_text_byte_count_line_column_offset\lm_p0_parse_fields_into` | 9,2 | - |
| 4992 | fn | `lm_p0_parse_item_fields_into` | G147 | `document_structure_text_byte_count_line_column_offset_level` | `P0Parser\document_structure_text_byte_count_line_column_offset_level\lm_p0_parse_item_fields_into` | 9,2 | - |
| 5003 | fn | `lm_p0_stream_dot_level` | G148 | `document_dots_line_source_column_out_level` | `P0Parser\document_dots_line_source_column_out_level\lm_p0_stream_dot_level` | 9,2 | - |
| 5018 | fn | `lm_p0_stream_indent_level` | G149 | `document_indent_stack_group_tail_base_set_indent_column_line_source_column_out_level` | `P0Parser\document_indent_stack_group_tail_base_set_indent_column_line_source_column_out_level\lm_p0_stream_indent_level` | 9,2 | - |
| 5037 | fn | `lm_p0_stack_ensure` | G150 | `document_stack_level` | `P0Parser\document_stack_level\lm_p0_stack_ensure` | 9,2,3 | - |
| 5085 | sub | `lm_p0_stack_truncate_deeper` | G151 | `stack_level` | `P0Parser\stack_level\lm_p0_stack_truncate_deeper` | 9,2 | - |
| 5099 | fn | `lm_p0_stack_top_level` | G152 | `stack_ref_LmP0Stack_to_size_t` | `P0Parser\stack_ref_LmP0Stack_to_size_t\lm_p0_stack_top_level` | 9,2,4a,4b | - |
| 5112 | fn | `lm_p0_stack_level_is_trailer_body` | G153 | `stack_level_to_int` | `P0Parser\stack_level_to_int\lm_p0_stack_level_is_trailer_body` | 9,2,4a | - |
| 5127 | fn | `lm_p0_stack_collapse_soft_to_event` | G154 | `stack_event_level` | `P0Parser\stack_event_level\lm_p0_stack_collapse_soft_to_event` | 9,2 | - |
| 5138 | sub | `lm_p0_stack_free` | G155 | `stack_ref_LmP0Stack` | `P0Parser\stack_ref_LmP0Stack\lm_p0_stack_free` | 9,2,4b,3 | - |
| 5149 | sub | `lm_p0_stack_free_any` | G007 | `object` | `P0Parser\object\lm_p0_stack_free_any` | 9,2,3 | - |
| 5154 | fn | `lm_p0_stack_new` | G156 | `ref_LmP0Stack` | `P0Parser\ref_LmP0Stack\lm_p0_stack_new` | 9,5 | - |
| 5159 | sub | `lm_p0_stack_delete` | G155 | `stack_ref_LmP0Stack` | `P0Parser\stack_ref_LmP0Stack\lm_p0_stack_delete` | 9,2,4b,3 | - |
| 5164 | fn | `lm_p0_pending_delimiter_new` | G157 | `ref_LmP0PendingDelimiter` | `P0Parser\ref_LmP0PendingDelimiter\lm_p0_pending_delimiter_new` | 9,5 | - |
| 5169 | fn | `lm_p0_stream_event_new` | G158 | `ref_LmP0StreamEvent` | `P0Parser\ref_LmP0StreamEvent\lm_p0_stream_event_new` | 9,5 | - |
| 5174 | fn | `lm_p0_stream_event_new_copy` | G159 | `event_to_ref_LmP0StreamEvent` | `P0Parser\event_to_ref_LmP0StreamEvent\lm_p0_stream_event_new_copy` | 9,2,4a | - |
| 5186 | sub | `lm_p0_stream_event_delete` | G160 | `event` | `P0Parser\event\lm_p0_stream_event_delete` | 9,2 | - |
| 5191 | sub | `lm_p0_pending_delimiter_clear` | G161 | `pending_ref_LmP0PendingDelimiter` | `P0Parser\pending_ref_LmP0PendingDelimiter\lm_p0_pending_delimiter_clear` | 9,2,4b,3 | - |
| 5200 | fn | `lm_p0_pending_delimiter_set` | G162 | `document_pending_event_ref_LmP0PendingDelimiter_to_int` | `P0Parser\document_pending_event_ref_LmP0PendingDelimiter_to_int\lm_p0_pending_delimiter_set` | 9,2,4a,4b | - |
| 5225 | sub | `lm_p0_pending_delimiter_delete` | G161 | `pending_ref_LmP0PendingDelimiter` | `P0Parser\pending_ref_LmP0PendingDelimiter\lm_p0_pending_delimiter_delete` | 9,2,4b,3 | - |
| 5233 | fn | `lm_p0_pending_mix_new` | G163 | `ref_LmP0PendingMix` | `P0Parser\ref_LmP0PendingMix\lm_p0_pending_mix_new` | 9,5 | - |
| 5238 | sub | `lm_p0_pending_mix_free` | G164 | `pending_ref_LmP0PendingMix` | `P0Parser\pending_ref_LmP0PendingMix\lm_p0_pending_mix_free` | 9,2,4b,3 | - |
| 5248 | sub | `lm_p0_pending_mix_free_any` | G007 | `object` | `P0Parser\object\lm_p0_pending_mix_free_any` | 9,2,3 | - |
| 5253 | sub | `lm_p0_pending_mix_delete` | G164 | `pending_ref_LmP0PendingMix` | `P0Parser\pending_ref_LmP0PendingMix\lm_p0_pending_mix_delete` | 9,2,4b,3 | - |
| 5258 | fn | `lm_p0_pending_mix_push` | G165 | `document_pending_event_ref_LmP0PendingMix_to_int` | `P0Parser\document_pending_event_ref_LmP0PendingMix_to_int\lm_p0_pending_mix_push` | 9,2,4a,4b | - |
| 5282 | fn | `lm_p0_disabled_state_new` | G166 | `base_level` | `P0Parser\base_level\lm_p0_disabled_state_new` | 9,2 | - |
| 5295 | sub | `lm_p0_disabled_state_delete` | G167 | `state_ref_LmP0DisabledState` | `P0Parser\state_ref_LmP0DisabledState\lm_p0_disabled_state_delete` | 9,2,4b | - |
| 5300 | fn | `lm_p0_node_keeps_source_child_level` | G129 | `p0_node_to_int` | `P0Parser\p0_node_to_int\lm_p0_node_keeps_source_child_level` | 9,2,4a,3 | ◆ |
| 5307 | fn | `lm_p0_node_child_structure` | G168 | `p0_node_to_ref_LmP0Structure` | `P0Parser\p0_node_to_ref_LmP0Structure\lm_p0_node_child_structure` | 9,2,4a | ◆ |
| 5316 | fn | `lm_p0_structure_last_colon_frame` | G169 | `structure_to_ref_LmP0Node` | `P0Parser\structure_to_ref_LmP0Node\lm_p0_structure_last_colon_frame` | 9,2,4a | - |
| 5327 | fn | `lm_p0_stack_install_node_lineage` | G170 | `document_stack_base_level_p0_node` | `P0Parser\document_stack_base_level_p0_node\lm_p0_stack_install_node_lineage` | 9,2 | - |
| 5364 | fn | `lm_p0_stack_ensure_root_level_alias` | G150 | `document_stack_level` | `P0Parser\document_stack_level\lm_p0_stack_ensure_root_level_alias` | 9,2,3 | - |
| 5376 | fn | `lm_p0_stack_open_implicit_anonymous` | G171 | `document_stack_parent_level_line_column_offset` | `P0Parser\document_stack_parent_level_line_column_offset\lm_p0_stack_open_implicit_anonymous` | 9,2 | - |
| 5403 | fn | `lm_p0_node_trailer_slot` | G172 | `p0_node_to_ref_ref_LmP0Trailer` | `P0Parser\p0_node_to_ref_ref_LmP0Trailer\lm_p0_node_trailer_slot` | 9,2,4a | - |
| 5412 | fn | `lm_p0_attach_trailer` | G173 | `document_p0_node_spelling_spelling_length_flags_line_column` | `P0Parser\document_p0_node_spelling_spelling_length_flags_line_column\lm_p0_attach_trailer` | 9,2 | - |
| 5431 | fn | `lm_p0_parse_trailer_item` | G174 | `document_target_text_byte_count_line_column_offset_flags_out_body` | `P0Parser\document_target_text_byte_count_line_column_offset_flags_out_body\lm_p0_parse_trailer_item` | 9,2 | - |
| 5495 | fn | `lm_p0_stream_resolve_pending_delimiter` | G175 | `document_stack_pending_next_level` | `P0Parser\document_stack_pending_next_level\lm_p0_stream_resolve_pending_delimiter` | 9,2 | - |
| 5573 | fn | `lm_p0_stream_apply_item_event` | G176 | `document_stack_event` | `P0Parser\document_stack_event\lm_p0_stream_apply_item_event` | 9,2,3 | - |
| 5698 | fn | `lm_p0_stream_apply_mix_event` | G176 | `document_stack_event` | `P0Parser\document_stack_event\lm_p0_stream_apply_mix_event` | 9,2,3 | - |
| 5744 | fn | `lm_p0_stream_apply_event` | G177 | `document_stack_pending_event` | `P0Parser\document_stack_pending_event\lm_p0_stream_apply_event` | 9,2 | - |
| 5762 | fn | `lm_p0_pending_mix_flush` | G178 | `document_stack_pending_delimiter_pending_mix_level` | `P0Parser\document_stack_pending_delimiter_pending_mix_level\lm_p0_pending_mix_flush` | 9,2 | - |
| 5791 | fn | `lm_p0_stream_block_string_level` | G179 | `stack_pending` | `P0Parser\stack_pending\lm_p0_stream_block_string_level` | 9,2 | - |
| 5805 | fn | `lm_p0_validate_disabled_item_text` | G055 | `document_text_byte_count_line_column` | `P0Parser\document_text_byte_count_line_column\lm_p0_validate_disabled_item_text` | 9,2,3 | - |
| 5898 | fn | `lm_p0_disabled_scan_next` | G180 | `document_m_has_event` | `P0Parser\document_m_has_event\lm_p0_disabled_scan_next` | 9,2 | - |
| 6068 | fn | `lm_p0_disabled_event_is_tail_cutter` | G045 | `event_to_int` | `P0Parser\event_to_int\lm_p0_disabled_event_is_tail_cutter` | 9,2,4a,3 | - |
| 6075 | fn | `lm_p0_disabled_state_accept_event` | G181 | `document_state_event_done_after_event_done_before_event` | `P0Parser\document_state_event_done_after_event_done_before_event\lm_p0_disabled_state_accept_event` | 9,2 | - |
| 6145 | fn | `lm_p0_disabled_scan_run` | G182 | `document_m` | `P0Parser\document_m\lm_p0_disabled_scan_run` | 9,2 | - |
| 6200 | fn | `lm_p0_disabled_scan_open` | G183 | `document_m_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags_layout_fence` | `P0Parser\document_m_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags_layout_fence\lm_p0_disabled_scan_open` | 9,2 | - |
| 6244 | sub | `lm_p0_disabled_scan_close` | G184 | `m` | `P0Parser\m\lm_p0_disabled_scan_close` | 9,2 | - |
| 6264 | fn | `lm_p0_stream_apply_blank` | G185 | `document_stack_pending_pending_mix_indent_stack` | `P0Parser\document_stack_pending_pending_mix_indent_stack\lm_p0_stream_apply_blank` | 9,2 | - |
| 6275 | sub | `lm_p0_blank_after_open_pair` | G186 | `document_source_byte_count_line_line_start_line_end` | `P0Parser\document_source_byte_count_line_line_start_line_end\lm_p0_blank_after_open_pair` | 9,2 | - |
| 6314 | sub | `lm_p0_parse_stream_load` | G187 | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `P0Parser\state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level\lm_p0_parse_stream_load` | 9,2 | - |
| 6328 | fn | `lm_p0_parse_stream_leave` | G188 | `state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level_answer` | `P0Parser\state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level_answer\lm_p0_parse_stream_leave` | 9,2 | - |
| 6342 | fn | `lm_p0_stream_state_new` | G189 | `document_to_ref_LmP0StreamState` | `P0Parser\document_to_ref_LmP0StreamState\lm_p0_stream_state_new` | 9,2,4a | - |
| 6434 | sub | `lm_p0_stream_state_delete` | G190 | `state_ref_LmP0StreamState` | `P0Parser\state_ref_LmP0StreamState\lm_p0_stream_state_delete` | 9,2,4b | - |
| 6463 | fn | `lm_p0_stream_fence_finish` | G191 | `document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `P0Parser\document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level\lm_p0_stream_fence_finish` | 9,2,3 | - |
| 6493 | fn | `lm_p0_stream_disabled_open` | G192 | `document_state_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags` | `P0Parser\document_state_indent_stack_group_base_set_first_next_offset_first_next_line_base_level_header_line_header_column_header_offset_header_length_node_flags\lm_p0_stream_disabled_open` | 9,2 | - |
| 6514 | fn | `lm_p0_stream_disabled_finish` | G191 | `document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level` | `P0Parser\document_state_offset_line_indent_stack_stack_pending_pending_mix_event_has_last_physical_level_group_base_set_last_physical_level\lm_p0_stream_disabled_finish` | 9,2,3 | - |
| 6549 | fn | `lm_p0_parse_stream_step` | G193 | `document_state` | `P0Parser\document_state\lm_p0_parse_stream_step` | 9,2,3 | - |
| 6826 | fn | `lm_p0_parse_stream_state` | G193 | `document_state` | `P0Parser\document_state\lm_p0_parse_stream_state` | 9,2,3 | - |
| 6858 | fn | `lm_p0_parse_stream` | G001 | `document_to_int` | `P0Parser\document_to_int\lm_p0_parse_stream` | 9,2,4a,3 | ◆ |
| 6870 | sub | `lm_p0_structure_recount` | G098 | `structure` | `P0Parser\structure\lm_p0_structure_recount` | 9,2,3 | - |
| 6883 | fn | `lm_p0_postprocess_frame_new` | G194 | `phase` | `P0Parser\phase\lm_p0_postprocess_frame_new` | 9,2 | - |
| 6893 | fn | `lm_p0_postprocess_push_frame` | G195 | `stack_frame_ref_LmP0PostprocessFrame_to_int` | `P0Parser\stack_frame_ref_LmP0PostprocessFrame_to_int\lm_p0_postprocess_push_frame` | 9,2,4a,4b | - |
| 6904 | fn | `lm_p0_postprocess_push_node` | G196 | `stack_p0_node` | `P0Parser\stack_p0_node\lm_p0_postprocess_push_node` | 9,2,3 | - |
| 6916 | fn | `lm_p0_postprocess_push_structure` | G197 | `stack_structure` | `P0Parser\stack_structure\lm_p0_postprocess_push_structure` | 9,2 | - |
| 6929 | fn | `lm_p0_postprocess_push_trailer` | G198 | `stack_trailer` | `P0Parser\stack_trailer\lm_p0_postprocess_push_trailer` | 9,2 | - |
| 6941 | fn | `lm_p0_postprocess_push_frame_wrap` | G196 | `stack_p0_node` | `P0Parser\stack_p0_node\lm_p0_postprocess_push_frame_wrap` | 9,2,3 | - |
| 6953 | fn | `lm_p0_postprocess_stack_new` | G199 | `ref_LmOwnPtrStack` | `P0Parser\ref_LmOwnPtrStack\lm_p0_postprocess_stack_new` | 9,5,3 | - |
| 6963 | sub | `lm_p0_postprocess_stack_delete` | G200 | `stack_ref_ref_LmOwnPtrStack` | `P0Parser\stack_ref_ref_LmOwnPtrStack\lm_p0_postprocess_stack_delete` | 9,2,4b,3 | - |
| 6972 | fn | `lm_p0_postprocess_run` | G201 | `document_stack_ref_LmOwnPtrStack_to_int` | `P0Parser\document_stack_ref_LmOwnPtrStack_to_int\lm_p0_postprocess_run` | 9,2,4a,4b | - |
| 7039 | fn | `lm_p0_postprocess_node` | G202 | `document_p0_node` | `P0Parser\document_p0_node\lm_p0_postprocess_node` | 9,2,3 | - |
| 7053 | fn | `lm_p0_wrap_fields_from_line` | G203 | `document_structure_head_line_inline_event_end_offset` | `P0Parser\document_structure_head_line_inline_event_end_offset\lm_p0_wrap_fields_from_line` | 9,2 | - |
| 7103 | fn | `lm_p0_colon_frame_empty` | G204 | `frame_to_int` | `P0Parser\frame_to_int\lm_p0_colon_frame_empty` | 9,2,4a,3 | - |
| 7116 | fn | `lm_p0_colon_trailer_empty` | G205 | `trailer_to_int` | `P0Parser\trailer_to_int\lm_p0_colon_trailer_empty` | 9,2,4a | - |
| 7128 | fn | `lm_p0_atom_names` | G206 | `p0_node_name_ref_LmP0Text_to_int` | `P0Parser\p0_node_name_ref_LmP0Text_to_int\lm_p0_atom_names` | 9,2,4a,4b | - |
| 7146 | fn | `lm_p0_end_closes_empty_colon` | G204 | `frame_to_int` | `P0Parser\frame_to_int\lm_p0_end_closes_empty_colon` | 9,2,4a,3 | - |
| 7169 | sub | `lm_p0_close_empty_by_end_in_node` | G120 | `p0_node` | `P0Parser\p0_node\lm_p0_close_empty_by_end_in_node` | 9,2,3 | - |
| 7194 | sub | `lm_p0_close_empty_by_end_in_structure` | G098 | `structure` | `P0Parser\structure\lm_p0_close_empty_by_end_in_structure` | 9,2,3 | - |
| 7207 | fn | `lm_p0_source_has_question` | G207 | `source_source_length` | `P0Parser\source_source_length\lm_p0_source_has_question` | 9,2 | - |
| 7223 | fn | `lm_p0_check_conditionals_structure` | G092 | `document_structure` | `P0Parser\document_structure\lm_p0_check_conditionals_structure` | 9,2,3 | - |
| 7288 | fn | `lm_p0_check_conditionals_node` | G202 | `document_p0_node` | `P0Parser\document_p0_node\lm_p0_check_conditionals_node` | 9,2,3 | - |
| 7323 | fn | `lm_p0_probe_root_offset` | G208 | `document_pointer` | `P0Parser\document_pointer\lm_p0_probe_root_offset` | 9,2 | - |
| 7333 | fn | `lm_p0_probe_row` | G209 | `document_kind_route_how_open_at_close_at_token_at` | `P0Parser\document_kind_route_how_open_at_close_at_token_at\lm_p0_probe_row` | 9,2 | - |
| 7368 | sub | `lm_p0_probe_resume` | G210 | `document_token_at_next_at` | `P0Parser\document_token_at_next_at\lm_p0_probe_resume` | 9,2 | - |
| 7389 | fn | `lm_p0_probe_form` | G211 | `document_kind_route_open_pointer_close_pointer_token_pointer` | `P0Parser\document_kind_route_open_pointer_close_pointer_token_pointer\lm_p0_probe_form` | 9,2 | - |
| 7396 | fn | `lm_p0_probe_body` | G212 | `document_kind_spans_lines_open_pointer_close_pointer` | `P0Parser\document_kind_spans_lines_open_pointer_close_pointer\lm_p0_probe_body` | 9,2 | - |
| 7402 | sub | `lm_p0_probe_return` | G213 | `document_token_pointer_next_pointer` | `P0Parser\document_token_pointer_next_pointer\lm_p0_probe_return` | 9,2 | - |
| 7410 | fn | `lm_p0_probe_returned_open` | G214 | `document_route_open_pointer` | `P0Parser\document_route_open_pointer\lm_p0_probe_returned_open` | 9,2 | - |
| 7415 | sub | `lm_p0_probe_returned` | G215 | `document_probe_row_close_pointer_token_pointer_next_pointer` | `P0Parser\document_probe_row_close_pointer_token_pointer_next_pointer\lm_p0_probe_returned` | 9,2 | - |
| 7433 | sub | `lm_p0_probe_mark` | G216 | `document_open_pointer_after_pointer_route` | `P0Parser\document_open_pointer_after_pointer_route\lm_p0_probe_mark` | 9,2 | - |
| 7462 | sub | `lm_p0_probe_anchor` | G217 | `document_anchor_pointer` | `P0Parser\document_anchor_pointer\lm_p0_probe_anchor` | 9,2 | - |
| 7485 | fn | `lm_p0_document_new` | G218 | `probe` | `P0Parser\probe\lm_p0_document_new` | 9,2 | - |
| 7499 | fn | `lm_p0_parse_end` | G219 | `document_read` | `P0Parser\document_read\lm_p0_parse_end` | 9,2 | - |
| 7526 | fn | `lm_p0_parse_read` | G001 | `document_to_int` | `P0Parser\document_to_int\lm_p0_parse_read` | 9,2,4a,3 | ◆ |
| 7532 | fn | `lm_p0_parse_bytes` | G220 | `source_source_length_out_document` | `P0Parser\source_source_length_out_document\lm_p0_parse_bytes` | 9,2 | - |
| 7539 | fn | `lm_p0_parse_bytes_observed` | G221 | `source_source_length_probe_out_document` | `P0Parser\source_source_length_probe_out_document\lm_p0_parse_bytes_observed` | 9,2 | - |
| 7574 | fn | `lm_p0_parse_begin` | G222 | `probe_out_document` | `P0Parser\probe_out_document\lm_p0_parse_begin` | 9,2 | - |
| 7606 | fn | `lm_p0_parse_append` | G223 | `document_bytes_count_complete` | `P0Parser\document_bytes_count_complete\lm_p0_parse_append` | 9,2 | - |
| 7644 | fn | `lm_p0_parse_finish` | G224 | `document_status` | `P0Parser\document_status\lm_p0_parse_finish` | 9,2 | - |
| 7661 | fn | `lm_p0_parse_continue` | G001 | `document_to_int` | `P0Parser\document_to_int\lm_p0_parse_continue` | 9,2,4a,3 | ◆ |
| 7685 | fn | `lm_p0_stream_wait_place` | G225 | `document_offset_line_phase` | `P0Parser\document_offset_line_phase\lm_p0_stream_wait_place` | 9,2 | - |
| 7699 | fn | `lm_p0_parse_string` | G226 | `source_out_document` | `P0Parser\source_out_document\lm_p0_parse_string` | 9,2 | - |
| 7707 | fn | `lm_p0_parse_file` | G227 | `path_out_document` | `P0Parser\path_out_document\lm_p0_parse_file` | 9,2 | - |
| 7713 | fn | `lm_p0_parse_file_observed` | G228 | `path_probe_out_document` | `P0Parser\path_probe_out_document\lm_p0_parse_file_observed` | 9,2 | - |
| 7751 | fn | `lm_p0_path_has_extension` | G229 | `path_extension` | `P0Parser\path_extension\lm_p0_path_has_extension` | 9,2 | - |
| 7782 | sub | `lm_p0_document_destroy` | G003 | `document` | `P0Parser\document\lm_p0_document_destroy` | 9,2,3 | - |
| 7797 | fn | `lm_p0_document_root` | G230 | `document_to_ref_LmP0Node` | `P0Parser\document_to_ref_LmP0Node\lm_p0_document_root` | 9,2,4a | ◆ |
| 7804 | fn | `lm_p0_document_mutable_root` | G231 | `document_to_ref_LmP0Node` | `P0Parser\document_to_ref_LmP0Node\lm_p0_document_mutable_root` | 9,2,4a | ◆ |
| 7820 | fn | `lm_p0_lower_types_live` | G143 | `p0_node_to_int` | `P0Parser\p0_node_to_int\lm_p0_lower_types_live` | 9,2,4a,3 | ◆ |
| 7826 | fn | `lm_p0_lower_types_field_live` | G232 | `field_to_int` | `P0Parser\field_to_int\lm_p0_lower_types_field_live` | 9,2,4a | - |
| 7834 | fn | `lm_p0_lower_types_first_live` | G233 | `field_to_ref_LmP0Field` | `P0Parser\field_to_ref_LmP0Field\lm_p0_lower_types_first_live` | 9,2,4a | - |
| 7842 | fn | `lm_p0_lower_types_head` | G234 | `text_head_size_base_end_base_kind` | `P0Parser\text_head_size_base_end_base_kind\lm_p0_lower_types_head` | 9,2 | - |
| 7866 | fn | `lm_p0_lower_types_part` | G143 | `p0_node_to_int` | `P0Parser\p0_node_to_int\lm_p0_lower_types_part` | 9,2,4a,3 | ◆ |
| 7878 | fn | `lm_p0_lower_types_atom` | G235 | `document_source_count_at` | `P0Parser\document_source_count_at\lm_p0_lower_types_atom` | 9,2 | - |
| 7899 | fn | `lm_p0_lower_types_reference` | G236 | `document_run_run_size_operand_at_span_length` | `P0Parser\document_run_run_size_operand_at_span_length\lm_p0_lower_types_reference` | 9,2 | - |
| 7925 | fn | `lm_p0_lower_types_insert` | G237 | `document_structure_after_made` | `P0Parser\document_structure_after_made\lm_p0_lower_types_insert` | 9,2 | - |
| 7944 | fn | `lm_p0_lower_types_splice` | G238 | `structure_after_read` | `P0Parser\structure_after_read\lm_p0_lower_types_splice` | 9,2 | - |
| 7966 | fn | `lm_p0_lower_types_base` | G239 | `document_structure_after_text_size_at_base_offset` | `P0Parser\document_structure_after_text_size_at_base_offset\lm_p0_lower_types_base` | 9,2 | - |
| 7994 | fn | `lm_p0_lower_types_slot` | G240 | `p0_node_to_ref_LmP0Field` | `P0Parser\p0_node_to_ref_LmP0Field\lm_p0_lower_types_slot` | 9,2,4a | - |
| 8031 | fn | `lm_p0_lower_types_bare` | G202 | `document_p0_node` | `P0Parser\document_p0_node\lm_p0_lower_types_bare` | 9,2,3 | - |
| 8064 | fn | `lm_p0_lower_cast_pointer` | G241 | `document_body` | `P0Parser\document_body\lm_p0_lower_cast_pointer` | 9,2 | - |
| 8120 | fn | `lm_p0_lower_types_frame` | G202 | `document_p0_node` | `P0Parser\document_p0_node\lm_p0_lower_types_frame` | 9,2,3 | - |
| 8215 | fn | `lm_p0_lower_types_structure` | G092 | `document_structure` | `P0Parser\document_structure\lm_p0_lower_types_structure` | 9,2,3 | - |
| 8303 | fn | `lm_p0_lower_types_node` | G202 | `document_p0_node` | `P0Parser\document_p0_node\lm_p0_lower_types_node` | 9,2,3 | - |
| 8362 | fn | `lm_p0_lower_types` | G001 | `document_to_int` | `P0Parser\document_to_int\lm_p0_lower_types` | 9,2,4a,3 | ◆ |
| 8374 | fn | `lm_p0_document_diagnostic` | G242 | `document_to_ref_LmP0Diagnostic` | `P0Parser\document_to_ref_LmP0Diagnostic\lm_p0_document_diagnostic` | 9,2,4a | - |
| 8381 | sub | `lm_p0_free` | G243 | `ptr` | `P0Parser\ptr\lm_p0_free` | 9,2 | - |
| 8386 | fn | `lm_p0_dump_reserve` | G244 | `dump_extra` | `P0Parser\dump_extra\lm_p0_dump_reserve` | 9,2 | - |
| 8411 | sub | `lm_p0_dump_append` | G245 | `dump_text_byte_count` | `P0Parser\dump_text_byte_count\lm_p0_dump_append` | 9,2 | - |
| 8420 | sub | `lm_p0_dump_append_cstr` | G246 | `dump_text_ref_char` | `P0Parser\dump_text_ref_char\lm_p0_dump_append_cstr` | 9,2,4b | - |
| 8425 | sub | `lm_p0_dump_indent` | G247 | `dump_indent` | `P0Parser\dump_indent\lm_p0_dump_indent` | 9,2 | - |
| 8435 | sub | `lm_p0_dump_text` | G248 | `dump_text_ref_LmP0Text` | `P0Parser\dump_text_ref_LmP0Text\lm_p0_dump_text` | 9,2,4b | - |
| 8444 | fn | `lm_p0_dump_frame_new` | G249 | `phase_indent` | `P0Parser\phase_indent\lm_p0_dump_frame_new` | 9,2 | - |
| 8455 | fn | `lm_p0_dump_push_frame` | G250 | `stack_frame_ref_LmP0DumpFrame_to_int` | `P0Parser\stack_frame_ref_LmP0DumpFrame_to_int\lm_p0_dump_push_frame` | 9,2,4a,4b | - |
| 8466 | fn | `lm_p0_dump_push_node` | G251 | `stack_p0_node_indent` | `P0Parser\stack_p0_node_indent\lm_p0_dump_push_node` | 9,2 | - |
| 8478 | fn | `lm_p0_dump_push_structure` | G252 | `stack_structure_indent` | `P0Parser\stack_structure_indent\lm_p0_dump_push_structure` | 9,2 | - |
| 8491 | fn | `lm_p0_dump_push_trailer` | G253 | `stack_trailer_indent` | `P0Parser\stack_trailer_indent\lm_p0_dump_push_trailer` | 9,2 | - |
| 8503 | fn | `lm_p0_dump_stack_new` | G199 | `ref_LmOwnPtrStack` | `P0Parser\ref_LmOwnPtrStack\lm_p0_dump_stack_new` | 9,5,3 | - |
| 8513 | sub | `lm_p0_dump_stack_delete` | G200 | `stack_ref_ref_LmOwnPtrStack` | `P0Parser\stack_ref_ref_LmOwnPtrStack\lm_p0_dump_stack_delete` | 9,2,4b,3 | - |
| 8522 | sub | `lm_p0_dump_run` | G254 | `dump_stack` | `P0Parser\dump_stack\lm_p0_dump_run` | 9,2 | - |
| 8645 | sub | `lm_p0_dump_node` | G255 | `dump_p0_node_indent` | `P0Parser\dump_p0_node_indent\lm_p0_dump_node` | 9,2 | - |
| 8662 | fn | `lm_p0_dump_new` | G256 | `ref_LmP0Dump` | `P0Parser\ref_LmP0Dump\lm_p0_dump_new` | 9,5 | - |
| 8667 | fn | `lm_p0_dump_take_data` | G257 | `dump_to_ref_char` | `P0Parser\dump_to_ref_char\lm_p0_dump_take_data` | 9,2,4a | - |
| 8679 | sub | `lm_p0_dump_delete` | G258 | `dump` | `P0Parser\dump\lm_p0_dump_delete` | 9,2 | - |
| 8687 | fn | `lm_p0_dump_alloc` | G259 | `document_to_ref_char` | `P0Parser\document_to_ref_char\lm_p0_dump_alloc` | 9,2,4a | - |

## 6. Файлы

- `groups.tsv` и `definitions.tsv` — машинные таблицы; содержание совпадает с разделами 4 и 5.
- `groups_p0.py` — скрипт. Запуск: `python -I -B groups_p0.py <папка>`; ключ `--ignore-const` — вариант раздела 2.1.
- `run-default.log` — вывод прогона по умолчанию.
