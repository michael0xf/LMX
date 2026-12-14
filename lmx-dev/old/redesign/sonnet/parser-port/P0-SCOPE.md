# Объём переноса P0 по замороженным файлам (этап 2)

Заметка Sonnet по заданию Opus, 7 декабря 2026 года. Только отчёт, кода нет. Шаги те же, что в [STEPS](STEPS.md);
здесь они посчитаны по точным файлам.

## Итог

- В четырёх замороженных файлах 374 определения: **переносится 153**, **переписывается 95**, **удаляется 126**.
- Источник порта — замороженный набор, а не `selfbuild/`, который называет [PORT](../../../../design/stage-2-parser/PORT.md)
  (решение 1). `p0_parser` из `selfbuild/` старее.
- Переприсваиваний `const`-имён 37, из них 33 в переносимом коде.
- Шаг 1 (лексер) можно начинать сразу. Записи форм решены в PORT; открыт постфиксный `@` (у автора), нужен шагу 4.

## 1. Источник

| Файл | Слой заморозки | sha256 | Строк | Определений | Против `selfbuild/` |
|---|---|---|---|---|---|
| `p0_parser.lm2` | [pf/sonnet](../../../../dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2) | `7a17e118…` | 8913 | 318 (254 `fn`, 64 `sub`) | другой: `selfbuild/` старее |
| `p0_scan.lm2` | [s5/sonnet](../../../../dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2) | `839afdd8…` | 306 | 16 | другой |
| `p0_text.lm2` | [tree1c](../../../../dev/leaf_writer/opus/l1/tree1c/src/l2src/p0_text.lm2) | `b9271091…` | 109 | 15 | тот же |
| `p0_own.lm2` | [selfbuild](../../../../selfbuild/src/l2src/p0_own.lm2) | `9b7f4c8b…` | 321 | 25 | тот же |

Хэши сверены с [FREEZE-FILES](../../haiku/stage-0/FREEZE-FILES.tsv). Исходник бинаря `win-s5-19`, которым проверяются
деревья, побайтно равен этому `p0_parser`.

Таблица групп Haiku ([definitions.tsv](../../haiku/parser-port/definitions.tsv)) снята с `selfbuild/`. В замороженном
парсере есть 11 определений, которых в ней нет: `quote_run`, `block_atom_body_span`, `finish_segments`,
`type_adjacent`, `type_group`, `type_square_empty`, `type_level`, `head_ends_operator`, `type_head`,
`dump_alloc_struct`, `dump_free_struct`. И нет четырёх из неё: `group_index_fields`, `lower_types_slot`,
`lower_types_bare`, `lower_cast_pointer`. Таблицу и номера строк описей нужно обновить до шага 1.

## 2. Метки и шаги

- **Переносится**: логика та же, меняется только запись по разделу 4.2 (метод в группе, префиксные типы, без `c.`).
- **Переписывается**: меняется, что код делает или что строит.
- **Удаляется**: в новом парсере нет такого действия.

| Шаг | Содержание | Определений писать | Строк в прежнем коде |
|---|---|---|---|
| 1 | `text.lm2`, `scan.lm2`: знаки и токены | 24 | 321 |
| 2 | Ядро выхода: Structures, записи, имена, диагностика, печать графа | 33 | 540 |
| 3 | Строки и уровни: отступы, заборы, пустая строка, комментарии, поток и чтение по частям | 99 | 2562 |
| 4 | Поля: головы, цикл полей, скобки, квадраты, `;`, проверка `?:` | 59 | 2462 |
| 5 | Вложенные документы, Mix, марки в строках, `%` | 33 | 1050 |
| 6 | `sys\toLmx` и круг `sys\fromLmx` | пишется заново | — |

Строки в таблице — прежний объём определений, а не оценка нового кода.

**Построение графа** (как в STEPS): длина Structure задаётся при создании, поэтому поля открытого тела копятся во
временном списке, а Structure создаётся при его закрытии. Признаки «чем кончилось поле» (`,`, `;`, пустая строка,
«закрыто своей `;`») и «открыто ли тело строками глубже» живут только в этом списке и умирают с разбором. В граф и рядом
с ним они не идут. Так же живут позиции (решение 6).

## 3. Группы

Номера строк — из замороженных файлов; без префикса — `p0_parser`.

### 3.1. Лексер

Меняется одно: оператор `==` отвергается. Сейчас реестр (`scan` 6–57) не знает его и делит на `=` `=` (проба `a == b`
даёт четыре атома). Три вызова `c.isalpha`, `c.isalnum`, `c.isxdigit` уходят внутрь переиспользуемых методов. Числа
читаются как раньше; запись `{typeDecimal}` или `{typeHex}` делает выходной слой.

**Переносится**, шаг 1 (23): `is_horizontal_space` text:26–28 · `is_line_break` text:30–32 · `line_break_width_at` text:34–44 · `is_field_space` text:46–48 · `is_field_separator` text:50–52 · `is_quoted_token_boundary` text:58–60 · `starts_python_string` text:66–81 · `is_decimal_digit` text:83–85 · `is_bare_identifier_start` scan:59–61 · `is_bare_identifier_rest` scan:63–65 · `is_hex_digit` scan:67–69 · `scan_number_token` scan:71–136 · `scan_c_quoted_token` scan:138–161 · `starts_c_prefixed_quote` scan:163–165 · `scan_c_char_token` scan:167–171 · `scan_c_prefixed_quote_token` scan:173–181 · `surface_prefix_length` scan:187–195 · `starts_c_surface_atom` scan:197–199 · `surface_tail_is_empty` scan:205–215 · `is_c_surface_top_boundary` scan:217–219 · `scan_c_surface_atom` scan:221–242 · `scan_c_surface_piece` scan:246–265 · `scan_compact_atom_piece` scan:267–306.

**Переносится**, шаг 3 (19): `count_line_breaks` 252–267 · `single_line_from` 274–282 · `single_line_known` 286–289 · `body_spans_lines` 295–299 · `position_in_slice` 302–325 · `advance_layout_line` 328–341 · `index_is_line_start` 344–348 · `line_rest_is_horizontal_space` 351–360 · `find_physical_line_end` 363–370 · `is_word_byte` 422–425 · `byte_ends_operand` 429–430 · `quote_run` 709–716 · `find_python_string_end` 719–747 · `skip_python_string_unchecked` 750–755 · `match_block_string_fence_line` 927–946 · `trim_right` 1090–1094 · `skip_fence_block_unchecked` 1185–1236 · `scan_block_string_event` 2121–2131 · `block_atom_body_span` 2732–2784.

**Переносится**, шаг 4 (16): `scan_c_char` 2814–2825 · `scan_c_prefixed_quote` 2828–2839 · `surface_tail_refused` 2878–2884 · `compact_piece` 2888–2896 · `scan_python_string` 3500–3518 · `scan_quoted` 3521–3570 · `require_quoted_token_boundary` 3573–3581 · `dot_operator_at` 3775–3781 · `is_depth_operator_byte` 3785–3787 · `head_ends_operator` 3792–3796 · `dot_boundary_at` 3804–3818 · `is_word_start_byte` 3873–3875 · `dot_ends_piece` 3880–3900 · `depth_stop_at` 3905–3911 · `joined_dot_refused` 3917–3926 · `depth_designator` 3931–3983.

**Переписывается**, шаг 1 (1): `scan_registry_compact_atom_piece` scan:6–57.

**Удаляется** (7): `text_equals` text:7–13 · `identifier_payload` text:15–24 · `is_short_form_separator` text:54–56 · `copy_bytes` text:87–89 · `text_view_new_cstr` text:91–101 · `text_view_delete` text:103–105 · `text_from_cstr` text:107–109.

### 3.2. Строчные и блочные формы

- Уровни переносятся: dedent на любое число уровней уже работает (`indent_level_from_column`,
  `relaxed_level_from_column`). Отказы о спаде через уровень удаляются: 7082–7084 в потоке (проверка подъёма
  7080–7081 остаётся), 6407–6409 в отключённом блоке, и отказ 22 «unterminated disabled block» в конце файла
  (6455–6460).
- `---` и пустая строка закрывают, как раньше, и записей не оставляют. Метка `DELIMITER_CLOSED` (5801–5807), которую
  никто не читает, удаляется вместе с проверкой пустого тела для неё.
- Узлы стека уровней — Structures графа. Читаемые из прежнего дерева признаки (`COLON`, `SEPARATOR_CLOSED`) становятся
  состоянием разбора.
- `parse_fields_until_with_layout` (4268–5246, 979 строк) — ядро; в нём ветка `:=` (4764–4808) удаляется, комментарии
  становятся полями, квадраты — структурами с головой.
- `?:`-проверка ходит по графу и не считает поля `#` и `%`.

**Переносится**, шаг 3 (35): `indent_stack_push` 113–133 · `indent_stack_init` 136–139 · `indent_stack_new_empty` 142–144 · `indent_stack_new` 147–157 · `indent_stack_copy` 165–184 · `indent_stack_clone` 187–197 · `indent_tab_column` 200–202 · `scan_indent_column` 205–221 · `visual_column_between` 224–249 · `level_dot_at` 759–765 · `prefix_scan_step` 776–830 · `layout_scan_prefix` 835–844 · `scan_layout_prefix` 848–861 · `break_provisional` 865–869 · `layout_prefix_is_deeper` 872–876 · `dash_fence_status` 879–911 · `validate_dash_fence_line` 914–924 · `indent_level_from_column` 1163–1182 · `dash_fence_status_after_comment_trim` 1950–1957 · `relaxed_level_from_column` 3377–3420 · `source_level_after_line_break` 3423–3459 · `stream_dot_level` 5282–5291 · `stream_indent_level` 5297–5313 · `stack_truncate_deeper` 5364–5375 · `stack_top_level` 5378–5388 · `stack_collapse_soft_to_event` 5406–5414 · `stack_new` 5433–5435 · `pending_delimiter_new` 5443–5445 · `stream_event_new` 5448–5450 · `stream_event_new_copy` 5453–5462 · `pending_delimiter_clear` 5470–5476 · `pending_delimiter_set` 5479–5501 · `stream_apply_event` 6029–6044 · `stream_apply_blank` 6551–6562 · `blank_after_open_pair` 6566–6597.

**Переносится**, шаг 4 (12): `empty_square_at` 482–499 · `scan_suffix_run` 502–516 · `find_colon` 3701–3771 · `scan_head` 4032–4139 · `field_start_looks_explicit_frame` 4141–4162 · `field_parse_loop_stack_new` 4177–4185 · `field_parse_loop_push` 4196–4229 · `field_parse_fail` 4232–4243 · `parse_fields_until` 5249–5259 · `parse_fields_into` 5262–5266 · `parse_item_fields_into` 5271–5277 · `source_has_question` 7504–7514.

**Переписывается**, шаг 3 (12): `skip_field_space` 3462–3497 · `stack_ensure` 5316–5361 · `node_keeps_source_child_level` 5579–5583 · `node_child_structure` 5586–5592 · `structure_last_colon_frame` 5595–5603 · `stack_install_node_lineage` 5606–5640 · `stack_ensure_root_level_alias` 5643–5652 · `stack_open_implicit_anonymous` 5655–5679 · `stream_resolve_pending_delimiter` 5774–5849 · `stream_apply_item_event` 5852–5980 · `stream_block_string_level` 6076–6087 · `wrap_fields_from_line` 7350–7397.

**Переписывается**, шаг 4 (6): `active_node` 3821–3832 · `node_is_mark` 3835–3843 · `pending_conditionals` 3848–3870 · `parse_fields_until_with_layout` 4268–5246 · `check_conditionals_structure` 7520–7582 · `check_conditionals_node` 7585–7607.

**Удаляется** (11): `indent_stack_free` 98–103 · `indent_stack_free_any` 106–110 · `indent_stack_delete` 160–162 · `field_parse_loop_frame_delete_any` 4165–4174 · `field_parse_loop_stack_delete` 4188–4193 · `stack_free` 5417–5425 · `stack_free_any` 5428–5430 · `stack_delete` 5438–5440 · `stream_event_delete` 5465–5467 · `pending_delimiter_delete` 5504–5509 · `colon_frame_empty` 7400–7410.

### 3.3. Скобки

- Парные скобки и склейка строк внутри них переносятся.
- Потолок `LM_P0_LAYOUT_DELIMITER_STACK_LIMIT` (256; 1669–1688) снимается: стек растёт, несовпадение получает
  диагностику на любой глубине.
- Вложенный документ (многострочная группа) разбирается тем же кодом и пишет прямо в граф: переноса дерева и сдвига
  позиций (`adjust_*`) нет.

**Переносится**, шаг 3 (3): `layout_scan_start` 1251–1276 · `layout_c_quoted_ends` 1281–1290 · `find_layout_line_end_from` 1725–1732.

**Переносится**, шаг 4 (3): `group_open_prefix` 2490–2506 · `find_matching_paren` 3584–3635 · `find_matching_bracket` 3638–3698.

**Переносится**, шаг 5 (1): `parse_group` 2514–2522.

**Переписывается**, шаг 3 (1): `layout_scan_run` 1312–1717.

**Переписывается**, шаг 5 (3): `mark_document_fields` 2389–2398 · `nested_chain` 2402–2427 · `parse_nested` 2439–2484.

**Удаляется** (3): `find_layout_line_end` 1239–1241 · `adjust_node_span_to_document` 2347–2374 · `adjust_structure_spans_to_document` 2377–2383.

### 3.4. Квадратные мини-подпарсеры

- Квадратная область — Structure с головой `[`, компактная операция — с головой `[op`. Сейчас индекс без среза и вопроса
  развёртывается плоско: `a[1] b` даёт атомы `a [ 1 ] b`, `A[*]B` — `A [ * ] B` (пробы). Это `index_content`
  (3016–3114) и склейка частей головы.
- Срезы и отсутствующее поле среза ждут раздела о записи форм.
- Части головы строит P0 (PORT, `4e53bb9a1`): чтение `type_head` остаётся, без второго разбора текста головы. Прочие
  `type_*` толкуют уровни TYPE для транслятора и уходят в этап 3; для `{type value}` P0 знает конечное примитивное имя.

**Переносится**, шаг 4 (3): `index_has_deeper_event` 2902–2942 · `type_base_follows` 3140–3148 · `counter_after` 3993–4027.

**Переписывается**, шаг 4 (4): `index_content` 3016–3114 · `append_prefix_group` 3117–3137 · `append_compact_atom_pieces` 3150–3256 · `type_head` 7864–7904.

**Удаляется** (4): `type_adjacent` 3263–3278 · `type_group` 3281–3283 · `type_square_empty` 3286–3298 · `type_level` 3306–3369.

### 3.5. Комментарии, `%` и Mix

- **Комментарий** сейчас пропадает: `a b # note`, строка `# own line`, `c` дают атомы `a b c` (проба). Нужно поле —
  массив символов с именем `#`. Знак `#` проверяется 26 раз в 19 определениях. Из них поле создают только места чтения:
  `parse_fields_until_with_layout` (4), `skip_field_space`, `parse_stream_step` (3), `disabled_scan_next` (2) и сырые
  блоки (`fence_scan_run`, `stream_fence_finish`). Прочие проходят комментарий насквозь и переносятся.
- **`%`** сейчас даёт узел `Inactive disabled "Draft:"` без содержимого (проба). Нужна структура с именем `%Draft`:
  сканеры отключённого блока, которые только проверяют текст, переписываются в разбор.
- **Mix** и марки в строках — по документам (опись H31). Проход марок переносится, их представление переписывается.

**Переносится**, шаг 3 (1): `match_raw_comment_fence_line` 949–962.

**Переносится**, шаг 5 (14): `mark_skip_protected` 1739–1794 · `scan_brace_mark_unchecked` 1797–1825 · `skip_brace_mark_ex` 1828–1846 · `skip_brace_mark` 1849–1851 · `consume_brace_mark` 1854–1856 · `skip_leading_brace_marks_ex` 1859–1871 · `skip_leading_brace_marks` 1874–1876 · `line_is_standalone_mix_run` 1879–1905 · `scan_leading_mix_prefix` 1908–1947 · `count_characters` 2556–2567 · `positions_push` 2608–2625 · `pending_mix_new` 5512–5514 · `pending_mix_push` 5537–5558 · `pending_mix_flush` 6047–6073.

**Переписывается**, шаг 3 (5): `trim_trailing_line_comment` 1097–1160 · `fence_scan_start` 1969–1978 · `fence_scan_run` 1980–2095 · `scan_raw_comment_block` 2104–2114 · `stream_fence_finish` 6754–6780.

**Переписывается**, шаг 5 (15): `record_mix_mark` 2525–2552 · `record_string_mark` 2576–2605 · `scan_string_marks` 2646–2723 · `scan_quoted_atom_marks` 2790–2811 · `disabled_state_new` 5561–5571 · `stream_apply_mix_event` 5983–6026 · `validate_disabled_item_text` 6090–6173 · `disabled_scan_next` 6183–6352 · `disabled_event_is_tail_cutter` 6355–6359 · `disabled_state_accept_event` 6362–6425 · `disabled_scan_run` 6432–6479 · `disabled_scan_open` 6487–6527 · `disabled_scan_close` 6531–6545 · `stream_disabled_open` 6784–6797 · `stream_disabled_finish` 6805–6834.

**Удаляется** (4): `pending_mix_free` 5517–5524 · `pending_mix_free_any` 5527–5529 · `pending_mix_delete` 5532–5534 · `disabled_state_delete` 5574–5576.

### 3.6. Имена и записи

Дерева `LmP0Node`/`Structure`/`Field`/`Frame`/`Text` нет. Прежние конструкторы заменяют вызовы `Graph`, `Records`,
`Names`, `Tables`. Ленивые рёбра текста (`document_register_lazy_text`, 10 вызовов) удаляются: имя интернируется.
Позиции (`span`, 199 обращений в 29 определениях) становятся состоянием разбора и в граф не идут.

**Переписывается**, шаг 2 (9): `document_init_owners` 12–40 · `document_destroy_owners` 48–66 · `new_text` 1013–1032 · `new_structure` 1035–1042 · `new_frame` 1045–1058 · `new_node` 2134–2169 · `link_field` 2171–2179 · `append_field` 2182–2203 · `append_atom_slice` 2842–2856.

**Удаляется** (12): `document_owners_belong_to_actor` 43–45 · `document_freeze_tree` 69–75 · `node_structure` 640–644 · `node_frame` 647–651 · `node_atom` 654–658 · `frame_head` 668–672 · `frame_body` 675–679 · `text_ref_new_empty` 988–990 · `text_ref_delete` 993–995 · `document_register_lazy_text` 998–1010 · `free_node` 3372–3374 · `structure_recount` 7165–7175.

### 3.7. Разделители

- Правило то же ([SEMICOLON-TAIL](SEMICOLON-TAIL.md)): `;`, не закрывшая короткую форму, делит тело; на строке безголовый
  хвост после закрытой формы тоже становится структурой; пустая строка ограничивает деление.
- Запятая в граф не идёт. Как граф различает `f(a, -b)` и `f(a -b)`, решает автор. Сейчас они отличаются только
  признаком `[SEP]` (проба).
- Пропущенная позиция (`f(a,,c)`) — поле с записью отсутствия без имени (сейчас узел `PositionalSkip`).
- Постобработка становится действиями при закрытии тела.

**Переписывается**, шаг 4 (15): `segment_standalone` 2207–2212 · `group_segments` 2216–2286 · `append_positional_skip` 2859–2872 · `append_field_chain` 2945–2955 · `finish_segments` 2959–3009 · `parse_append_node_and_update` 4246–4257 · `field_expects_next` 4261–4265 · `postprocess_frame_new` 7178–7185 · `postprocess_push_frame` 7188–7196 · `postprocess_push_node` 7199–7208 · `postprocess_push_structure` 7211–7221 · `postprocess_push_frame_wrap` 7236–7245 · `postprocess_stack_new` 7248–7255 · `postprocess_run` 7267–7333 · `postprocess_node` 7336–7347.

**Удаляется** (2): `postprocess_push_trailer` 7224–7233 · `postprocess_stack_delete` 7258–7264.

### 3.8. Trailer'ы

`end`, `return`, `until` — обычные узлы (сейчас `until: y` даёт `Tail cutter trailer`). Остаётся только `---`.
55 мест Haiku ([trailer-sites](../../haiku/parser-port/trailer-sites.md)) в номерах замороженного файла:

| Пункты Haiku | Строки замороженного файла |
|---|---|
| [1], [2], [22] классификатор слов | 388–396 |
| [3]–[7], [23] приёмка и «это вызов» | 398–401, 412–415, 582–636, 702–705 |
| [8], [35] поток: прикрепление trailer'а | 5864–5898 |
| [9]–[12] создание, слот, постобработка, печать | 661–700, 1061–1074, 5391–5403, 5682–5771, 7224–7233, 7288–7293, 8814–8820 |
| [24], [33], [34] отключённый блок | 6392–6394, 6407–6409, 6455–6460 |
| [25]–[29] закрытие по `end` | 2410, 7437–7500, 7803 |
| [32] отказ о спаде на два уровня | 7082–7084 |
| [38] потолок скобок | 1669–1688 |

Строка `return: 1` в нулевой колонке (7422) — конец `colon_trailer_empty`, она удаляется вместе с ним.

**Переписывается**, шаг 3 (3): `trailer_role` 78–82 · `trailer_role_is_tail_cutter` 399–401 · `stream_event_is_tail_cutter` 703–705.

**Удаляется** (25): `text_has_prefix_name` 373–385 · `legacy_trailer_role` 388–396 · `node_head_is` 404–410 · `skip_exact` 433–444 · `skip_bounded` 447–479 · `split_base` 519–570 · `head_split` 573–579 · `head_is_simple_word` 583–589 · `head_is_call` 595–603 · `return_closes_declaration` 608–618 · `trailer_role_accepts_target` 621–637 · `structure_trailer` 661–665 · `frame_trailer` 682–686 · `trailer_spelling` 689–693 · `trailer_body` 696–700 · `new_trailer` 1061–1074 · `stack_level_is_trailer_body` 5391–5403 · `node_trailer_slot` 5682–5688 · `attach_trailer` 5691–5707 · `parse_trailer_item` 5710–5771 · `colon_trailer_empty` 7413–7421 · `atom_names` 7425–7440 · `end_closes_empty_colon` 7443–7463 · `close_empty_by_end_in_node` 7466–7488 · `close_empty_by_end_in_structure` 7491–7500.

### 3.9. Вход, поток и диагностика

- Поток и чтение по частям переносятся (ответ 5 PORT). Для `parse_append` нужен рост блока байтов в арене черновика
  (сейчас `lm_own_arena_grow_bytes`).
- Входы отдают корень графа, диагностика остаётся (код, строка, колонка, текст).
- Наблюдение границ (`probe_*`, режимы `bounds` и `boundaries` инструмента) не использует ни одна запись набора автора.
  Предлагаю не переносить.

**Переносится**, шаг 2 (4): `set_diagnostic` 1077–1087 · `pointer_source_offset` 2289–2300 · `offset_from_line_column` 2303–2329 · `copy_payload_diagnostic` 2332–2339.

**Переносится**, шаг 3 (13): `parse_stream_load` 6605–6616 · `parse_stream_leave` 6619–6631 · `stream_state_new` 6633–6723 · `parse_stream_state` 7121–7146 · `parse_stream` 7153–7162 · `parse_read` 7823–7827 · `parse_bytes` 7829–7831 · `parse_begin` 7916–7941 · `parse_append` 7948–7982 · `parse_finish` 7986–7996 · `parse_continue` 8003–8019 · `stream_wait_place` 8027–8038 · `document_diagnostic` 8559–8563.

**Переписывается**, шаг 3 (7): `parse_stream_step` 6840–7115 · `document_new` 7782–7792 · `parse_end` 7796–7819 · `parse_file` 8049–8051 · `document_destroy` 8124–8136 · `document_root` 8139–8143 · `document_mutable_root` 8146–8150.

**Удаляется** (16): `stream_state_delete` 6725–6749 · `probe_root_offset` 7620–7625 · `probe_row` 7630–7662 · `probe_resume` 7665–7682 · `probe_form` 7686–7688 · `probe_body` 7693–7696 · `probe_return` 7699–7701 · `probe_returned_open` 7707–7708 · `probe_returned` 7712–7725 · `probe_mark` 7730–7755 · `probe_anchor` 7759–7778 · `parse_bytes_observed` 7836–7859 · `parse_string` 8041–8046 · `parse_file_observed` 8055–8090 · `path_has_extension` 8093–8120 · `free` 8566–8568.

### 3.10. Печать

Дерево печатать нечем. Переписывается печать чистого графа в формате прежнего дампа без признаков написаний
(ответ 1 PORT). Буферы переносятся.

**Переносится**, шаг 2 (6): `dump_reserve` 8571–8593 · `dump_append` 8596–8602 · `dump_append_cstr` 8605–8607 · `dump_indent` 8610–8617 · `dump_new` 8847–8849 · `dump_take_data` 8852–8861.

**Переписывается**, шаг 2 (14): `node_kind_class_name` 85–95 · `dump_append_size` 965–978 · `dump_append_field_count_line` 981–985 · `dump_text` 8620–8626 · `dump_frame_new` 8629–8637 · `dump_push_frame` 8640–8648 · `dump_push_node` 8651–8660 · `dump_push_structure` 8663–8673 · `dump_stack_new` 8688–8695 · `dump_run` 8707–8827 · `dump_node` 8830–8844 · `dump_alloc` 8872–8890 · `dump_alloc_struct` 8895–8908 · `dump_free_struct` 8911–8913.

**Удаляется** (3): `dump_push_trailer` 8676–8685 · `dump_stack_delete` 8698–8704 · `dump_delete` 8864–8869.

### 3.11. Понижение типов

Удаляется целиком (ответ 4 PORT): 14 определений и 11 записей набора, ожидания которых выводятся заново.

**Удаляется** (14): `lower_types_live` 8162–8165 · `lower_types_field_live` 8168–8173 · `lower_types_first_live` 8176–8180 · `lower_types_head` 8184–8203 · `lower_types_part` 8206–8215 · `lower_types_atom` 8218–8236 · `lower_types_reference` 8239–8262 · `lower_types_insert` 8265–8281 · `lower_types_splice` 8284–8302 · `lower_types_base` 8306–8330 · `lower_types_frame` 8335–8403 · `lower_types_structure` 8407–8492 · `lower_types_node` 8495–8544 · `lower_types` 8547–8556.

### 3.12. Память (`p0_own`)

Удаляется целиком: её заменяют `Arena`, `Memory` и `Arrays` черновика. `should_fail` (открытый пункт PORT) — тестовая
имитация отказа выделения на глобальных счётчиках `lm_own_alloc_fails` и `lm_own_ok_left` (у `arena_absorb` — ещё
`lm_own_absorb_fails`). Если тесты отказов нужны, им место в `Memory`.

**Удаляется** (25): `own_should_fail` own:7–18 · `own_new_zero` own:20–24 · `own_resize` own:26–33 · `own_copy_bytes` own:35–46 · `own_delete` own:48–55 · `own_delete_plain` own:57–59 · `own_pointer_array_delete` own:61–75 · `own_ptr_stack_init` own:77–84 · `own_ptr_stack_destroy` own:86–95 · `own_ptr_stack_new` own:97–103 · `own_ptr_stack_delete` own:105–110 · `own_ptr_stack_push` own:112–133 · `own_ptr_stack_pop` own:135–143 · `own_ptr_stack_at` own:145–149 · `own_ptr_stack_top` own:151–155 · `own_ptr_stack_truncate` own:157–168 · `own_arena_init` own:170–178 · `own_arena_destroy` own:180–195 · `own_arena_freeze` own:197–201 · `own_arena_new_zero` own:203–214 · `own_arena_copy_bytes` own:216–224 · `own_arena_add_lazy_edge` own:226–238 · `own_tree_cut` own:240–244 · `own_arena_absorb` own:246–291 · `own_arena_grow_bytes` own:298–321.

## 4. Правила, изменённые после заморозки

### 4.1. Что читает парсер

| Правило | Прежний P0 (проба) | Где менять |
|---|---|---|
| `:=` не открывает короткую форму | `f(a := 1 b := 2)` — вложенные формы `{ASSIGN}` | 4764–4808, `LM_P0_FRAME_ASSIGN` |
| `end`, `return`, `until` без trailer'ов | `until: y` — `Tail cutter trailer` | раздел 3.8 |
| спад на любое число уровней | отказ | 7082–7084, 6407–6409, 6455–6460, 5879–5881 |
| `==` — не оператор | атомы `=` `=` | `scan` 6–57 |
| комментарий — поле `#` | пропадает | раздел 3.5 |
| `%` — структура `%head` | `Inactive disabled` | раздел 3.5 |
| квадраты — структуры с головой | плоские атомы `[ … ]` | раздел 3.4 |
| написания не хранятся | признаки `COMPACT`, `COLON`, `INLINE`, `SEP` на узлах | состояние разбора |
| нет фиксированных потолков | 256 открытых скобок | 1669–1688 |
| `lower_types` снят | режим дампа | раздел 3.11 |

Уже совпадают с действующими правилами и переносятся: одиночный `\` (`\ @ \ p` — четыре поля, `\: 1` — Frame),
отказ на `item.length`, разбиение по `;`.

### 4.2. Как пишется перенесённый код

Счёт по переносимым и переписываемым определениям (248), по токенам.

| Правило | Мест | Что делать |
|---|---|---|
| нет `fn`/`sub` | 216 `fn`, 32 `sub` | метод в группе по аргументам ([инструкция 0.2](../../../../docs/spec/L2_L3_CODING_INSTRUCTION.md#uniform-argument-groups)) |
| тип пишется префиксом | 902 постфиксных `@` | `@T: p`, `(cast: (@T) v)` |
| LMX-тип без `c.` и без `Lm` | 615 мест, 32 типа | записи раскладки |
| константы — записи | 352 места, 76 констант `c.LM_P0_*` | раздел констант группы-владельца |
| `c.*` только внутри переиспользуемых методов | 20 вызовов 7 функций C: `memset` 11, `memcpy` 3, `snprintf` 2, `strlen`, `isalpha`, `isalnum`, `isxdigit` | методы `Memory`, `Text` |
| имена P0 без двери | 275 вызовов `c.lm_p0_*`, `c.lm_own_*` | обычные пути; `lm_own_*` — `Arena`, `Memory`, `Arrays` |
| `sizeof` без `c.` | 51 | `sizeof(T)` |
| `const` защищает только привязку | 139 `const`-входов-указателей, 17 `const`-локалей; **33 переприсваивания** | локаль-копия; защита цели — `immutable`, черновик ядра его не пишет |
| тело не присваивает вход (0.4) | 80: 78 в `parse_fields_until_with_layout`, по одному в `position_in_slice` и `dump_append_size` | локали |
| вход, нужный после повторного входа в группу (0.4) | до 84 вызовов в 39 определениях (верхняя оценка по [группам](../../haiku/parser-port/GROUPS.md)); самые крупные `parse_fields_until_with_layout` 18, `parse_stream_step` 12 | локаль до вызова; ядро разбора — один цикл рекурсии из 43 определений |
| `unsigned` нет среди типов | 19 | `uint` |
| нет рукописных заголовков | 11 `predef:` | объявления из записей LMX |

Нулевые счётчики: точечных путей без двери нет, вызовов с `;` между фактическими нет, фактических, входящих в группу
вызываемого, нет. Строки `end: name` (341) в методах групп не нужны: тело закрывает отступ.

**33 переприсваивания `const`** (имя и сколько раз): `parse_fields_until_with_layout` `text` 8; `disabled_scan_next`
`text` 4, `source`; `parse_stream_step` `text` 3, `source`; `dump_run` `p0_node` 2, `structure` 2, `structure_name`,
`trailer`; `pointer_source_offset` `begin`, `end_index`; `stream_disabled_finish` `source`, `text`; по одному
`set_diagnostic` `message`, `dash_fence_status_after_comment_trim` `trimmed_text`, `stream_resolve_pending_delimiter`
`event`, `pending_mix_flush` `source`, `stream_fence_finish` `source`, `parse_end` `source`.

## 5. Вопросы к Opus до шагов 3–5

Ответы записаны в PORT (`5e78cc903`, `4e53bb9a1`); открыт только постфиксный `@`.

1. **Где стоит поле `#`.** Норма говорит только, что комментарии остаются в графе. Предлагаю: поле того тела, которому
   принадлежит строка комментария (не внутрь открытой короткой формы), внутри скобок — на своём месте. Все, кто считает
   поля (фактические, `?:`, деление по `;`), поля `#` пропускают.
2. **Постфиксный `@` и приставленные части.** `p@` и `p @x` различаются сейчас только признаком `POSTFIX`; в графе
   без признаков нужна запись.
3. **Содержимое `%`**: разбирать обычной структурой (предлагаю) или хранить байтами?
4. **Раздел «Запись форм в графе»**: место головы Frame нужно уже шагу 2; срезы и пропущенная позиция — шагу 4;
   `.(E)op` (`FRAME_DEPTH`) — шагу 4; Mix и марки в строках — шагу 5.
