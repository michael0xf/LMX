# `state\wanted` в walk.lm2: кто читает каждую запись (группа D, второй шаг)

Запрос: mac-opus (texts), по снимку `dd00a5076:dev/k3-work/texts/kernel-3/kernel/walk.lm2` (12168 строк, 154 записи `state\wanted :=`). Только чтение. Другие файлы не менялись.

## Как считалось (важно для доверия к таблице)

- Скрипт (не ручной разбор): для каждой записи — метод (восьмипробельный заголовок) и блок (вложенный заголовок с отступом ≥ 12), записанное значение и чтения **после** неё до следующей записи `state\wanted :=` или до конца метода.
- **F**: строка с `find(state)`. `state_to_int\find` вызывает `state_into_to_int\find(state @met)` (walk.lm2:199–203), который читает имя.
- **N**: строка с `note(state` или `refuse(state`. Эти методы читают имя через `state\form_name := state\wanted` (walk.lm2:2015, 2027). Сканирование после первой такой строки останавливается, потому что она обычно выходит через `return`.
- **O**: вызов `Walk\метод\блок(...)`, чей блок читает `state\wanted` (набор читателей — 27 блоков, построен по тексту). Вызовы `note`/`refuse` сюда не относятся, они в N. Вложенные вызовы не разворачивались.
- **R**: значение `kept_wanted`, `saved_wanted`, `saved`, `wanted`, `place_wanted`, `left_wanted`, `wanted_of`. Пара сохранения — ближайшая предыдущая строка `имя :@… state\wanted` в том же методе.
- **?** нет: скрипт не выставил ни одной неясной записи. Это не значит, что все классы верны: строки, где запись стоит перед `return` в другой ветке, помечены N по первому отказу в тексте метода, даже если путь не совпадает с ветвью записи. Ручная проверка выборки из 6 строк совпала с кодом (строки 1068/1072 — F; 1076 — R с сохранением на 1064; 4556 — N; 1870 — R).
- Значение «уже стояло» проверено по парам: если между сохранением и отдачей нет записей, отданное значение совпадает с сохранённым.

Граница: блоки вне отступа ≥ 12 объединены с методом; ветви `if` внутри одного блока считаются одной линией чтения.

Всего записей `state\wanted :=`: 154 (проверено: grep по dd00a5076, 154 строки).

Счётчики (запись может нести несколько букв):

| буква | значение | записей |
|---|---|---|
| F | поиск по имени (find(state) → state_into_to_int\find читает имя) | 28 |
| N | отказ или заметка (note/refuse копируют имя в state\form_name) | 109 |
| O | другой метод читает (назван) | 15 |
| R | отдача сохранённого (kept_/saved_/wanted) | 20 |
| ? | неясно | 0 |
| — | без чтения до конца метода или следующей записи | 5 |

## Таблица

| строка | метод (группа\метод\блок) | записанное значение | буквы | ближайшее чтение (строка, что) |
|---|---|---|---|---|
| 919 | Walk\state_element_to_ref_lmx\model | `Names\arena_bytes_count\intern(arena (cast: (@char) word\storage) leng` | F | F 921: find(state): state_into_to_int\find reads the name |
| 927 | Walk\state_element_to_ref_lmx\model | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 916); метод кончается без чтения |
| 1006 | Walk\state_source_text_to_int\written | `Names\arena_address\lookup(arena (cast: (@) model))` | N | N 1007: return: Walk\state_form_to_int\note(state "a copy into an element of an Array of Structure |
| 1068 | Walk\state_array_text_to_int\copied | `Names\arena_slot\lookup(arena cell)` | F | F 1070: find(state): state_into_to_int\find reads the name |
| 1072 | Walk\state_array_text_to_int\copied | `Names\arena_slot\lookup(arena right)` | F | F 1074: find(state): state_into_to_int\find reads the name |
| 1076 | Walk\state_array_text_to_int\copied | `kept_wanted` | NR | R: отдача ранее сохранённого (сохранено на строке 1064); N 1090: return: Walk\state_form_to_int\note(state "array_library_array") |
| 1213 | Walk\state_many_size_text_to_int\held | `wanted` | NR | R: отдача ранее сохранённого (сохранено на строке 1209); N 1217: return: Walk\state_form_to_int\note(state "group_place_type") |
| 1310 | Walk\state_many_to_ref_lmx\structure | `name` | F | F 1312: find(state): state_into_to_int\find reads the name |
| 1313 | Walk\state_many_to_ref_lmx\structure | `wanted` | R | R: отдача ранее сохранённого (сохранено на строке 1308); метод кончается без чтения |
| 1670 | Walk\state_data_to_ref_lmx\node | `first` | F | F 1672: find(state): state_into_to_int\find reads the name |
| 1674 | Walk\state_data_to_ref_lmx\node | `name` |  | метод кончается без чтения |
| 1761 | Walk\state_route_into_to_int\routed_into | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 1757); метод кончается без чтения |
| 1870 | Walk\state_into_value_text_to_int\opening | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 1866); метод кончается без чтения |
| 1967 | Walk\state_admission_to_int\admits | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 1963); перезапись на строке 1983 |
| 1983 | Walk\state_admission_to_int\admits | `Names\arena_address\lookup(arena (cast: (@) model))` | N | N 1984: Walk\state_form_to_int\note(state "test of a requirement (a check that the build-test phas |
| 1989 | Walk\state_admission_to_int\admits | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 1963); метод кончается без чтения |
| 2086 | Walk\state_word_to_int\undeclared | `word` | F | F 2088: find(state): state_into_to_int\find reads the name |
| 2099 | Walk\state_word_to_int\undeclared | `word` |  | метод кончается без чтения |
| 3592 | Walk\state_slot_indent_text_to_int\cells | `0` | N | N 3593: return: Walk\state_form_to_int\note(state "test (a check that the build-test phase would e |
| 3806 | Walk\state_slot_indent_text_to_int\array_local | `Names\arena_slot\lookup(arena given_last)` | F | F 3808: find(state): state_into_to_int\find reads the name |
| 3810 | Walk\state_slot_indent_text_to_int\array_local | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 3804); перезапись на строке 3816 |
| 3816 | Walk\state_slot_indent_text_to_int\array_local | `literal` | N | N 3818: return: Walk\state_form_to_int\note(state "the written value of a char Array is not read") |
| 3849 | Walk\state_slot_indent_text_to_int\array_local | `Names\arena_slot\lookup(arena model_cells + model_at)` | N | N 3851: return: Walk\state_form_to_int\note(state "an Array field with a written value in a Struct |
| 4113 | Walk\state_slot_indent_text_to_int\statement_once | `name` | N | N 4114: return: Walk\state_form_to_int\note(state "statement_word") |
| 4157 | Walk\state_slot_indent_text_to_int\statement_once | `name` | N | N 4159: return: Walk\state_form_to_int\note(state "statement_square") |
| 4208 | Walk\state_slot_indent_text_to_int\statement_once | `Names\arena_slot\lookup(state\arena slot)` | N | N 4209: return: Walk\state_rule_to_int\refuse(state "return: value in a method whose group describ |
| 4219 | Walk\state_slot_indent_text_to_int\statement_once | `Names\arena_slot\lookup(state\arena slot)` | N | N 4220: return: Walk\state_form_to_int\note(state "return_local_address") |
| 4314 | Walk\state_slot_indent_text_to_int\statement_once | `place_wanted` | NOR | R: отдача ранее сохранённого (сохранено на строке 4310); O 4315: state_route_into_to_int\routed_into reads it |
| 4326 | Walk\state_slot_indent_text_to_int\statement_once | `left_wanted` | NOR | R: отдача ранее сохранённого (сохранено на строке 4322); O 4329: state_admission_to_int\admits reads it |
| 4333 | Walk\state_slot_indent_text_to_int\statement_once | `target_name` | FO | F 4335: find(state): state_into_to_int\find reads the name |
| 4338 | Walk\state_slot_indent_text_to_int\statement_once | `target_name` | N | N 4339: return: Walk\state_form_to_int\note(state "a pointer place takes a target of its Model's o |
| 4358 | Walk\state_slot_indent_text_to_int\statement_once | `wanted_of` | NOR | R: отдача ранее сохранённого (сохранено на строке 4353); O 4360: state_into_value_text_to_int\opening reads it |
| 4438 | Walk\state_slot_indent_text_to_int\block_declares | `label` | N | N 4439: return: Walk\state_form_to_int\note(state "local_is_a_word") |
| 4492 | Walk\state_slot_indent_text_to_int\view | `word` | FN | F 4494: find(state): state_into_to_int\find reads the name |
| 4504 | Walk\state_slot_indent_text_to_int\view | `word` | N | N 4508: return: Walk\state_form_to_int\note(state "a view is taken of a Structure or an Array") |
| 4544 | Walk\state_slot_indent_text_to_int\declaration | `declared_name` | N | N 4545: return: Walk\state_form_to_int\note(state "a place of the TYPE of a Structure") |
| 4547 | Walk\state_slot_indent_text_to_int\declaration | `declared_name` | N | N 4548: return: Walk\state_form_to_int\note(state "local_is_a_word") |
| 4553 | Walk\state_slot_indent_text_to_int\declaration | `declared_name` | N | N 4554: return: Walk\state_form_to_int\note(state "a local that points to a Structure of the sourc |
| 4556 | Walk\state_slot_indent_text_to_int\declaration | `declared_name` | N | N 4557: return: Walk\state_form_to_int\note(state "a pointer place takes a target of its Model's o |
| 4572 | Walk\state_slot_indent_text_to_int\declaration | `declared_name` | N | N 4573: return: Walk\state_rule_to_int\refuse(state "the conversion table has no route from the TY |
| 4601 | Walk\state_slot_indent_text_to_int\declaration | `declared_name` | N | N 4602: return: Walk\state_rule_to_int\refuse(state "an Array TYPE names its element; a space afte |
| 4636 | Walk\state_slot_indent_text_to_int\declaration | `declared_name` | N | N 4637: return: Walk\state_form_to_int\note(state "array_of_structure") |
| 4672 | Walk\state_slot_indent_text_to_int\declaration | `kept_wanted` | OR | R: отдача ранее сохранённого (сохранено на строке 4663); O 4687: state_into_value_text_to_int\opening reads it |
| 4899 | Walk\state_text_to_int\written_type | `state\want_name` | N | N 4900: Walk\state_form_to_int\note(state "a place of the TYPE of a Structure") |
| 4924 | Walk\state_holder_text_to_int\signature | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 4921); перезапись на строке 4945 |
| 4945 | Walk\state_holder_text_to_int\own | `0` | N | N 4950: Walk\state_form_to_int\note(state "test (a check that the build-test phase would execute)" |
| 4964 | Walk\state_holder_text_to_int\own | `Names\arena_slot\lookup(arena inner + atom_at)` | N | N 4965: Walk\state_rule_to_int\refuse(state "context: with a name and no TYPE") |
| 4986 | Walk\state_holder_text_to_int\own | `state\want_name` | N | N 4987: Walk\state_form_to_int\note(state "local_is_a_word") |
| 4991 | Walk\state_holder_text_to_int\own | `state\want_name` | N | N 4992: Walk\state_form_to_int\note(state "two inputs of one name") |
| 5002 | Walk\state_holder_text_to_int\own | `state\want_name` | N | N 5003: Walk\state_form_to_int\note(state "a pointer to a Structure of the source in a header") |
| 5023 | Walk\state_holder_text_to_int\own | `state\want_name` | N | N 5024: Walk\state_form_to_int\note(state "a place of the TYPE of a Structure") |
| 5027 | Walk\state_holder_text_to_int\own | `state\want_name` | N | N 5028: Walk\state_form_to_int\note(state "header_type") |
| 5058 | Walk\state_holder_text_to_int\own | `state\want_name` | N | N 5059: Walk\state_form_to_int\note(state "header_type") |
| 5070 | Walk\state_holder_text_to_int\own | `state\want_name` | N | N 5071: Walk\state_form_to_int\note(state "header_type") |
| 5093 | Walk\state_holder_text_to_int\own | `Names\arena_slot\lookup(arena cells + at)` | N | N 5094: Walk\state_form_to_int\note(state "header_type") |
| 5109 | Walk\state_holder_text_to_int\own | `Names\arena_slot\lookup(arena cells + at)` | N | N 5110: Walk\state_form_to_int\note(state "header_type") |
| 5210 | Walk\state_holder_text_to_int\aliases | `state\want_name` | N | N 5211: Walk\state_form_to_int\note(state "header_type") |
| 5248 | Walk\state_holder_text_to_int\result_type | `Names\arena_slot\lookup(arena cells + at)` | N | N 5249: Walk\state_form_to_int\note(state "header_type") |
| 5361 | Walk\state_cell_size_name_to_int\context_source | `name` | FN | F 5362: find(state): state_into_to_int\find reads the name |
| 5393 | Walk\state_cell_size_name_to_int\context_source | `name` | O | O 5394: state_slot_text_to_int\named reads it |
| 5967 | Walk\state_holder_up_text_to_int\hidden | `state\want_name` | N | N 5968: Walk\state_form_to_int\note(state "context_outer_place") |
| 5977 | Walk\state_holder_up_text_to_int\hidden | `state\want_name` | N | N 5978: Walk\state_form_to_int\note(state "header_type") |
| 6079 | Walk\state_slot_to_int\frame_address | `named` | F | F 6081: find(state): state_into_to_int\find reads the name |
| 6121 | Walk\state_slot_to_int\source_names | `item_name` | F | F 6123: find(state): state_into_to_int\find reads the name |
| 6149 | Walk\state_slot_to_int\source_names | `saved_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 6107); перезапись на строке 6238 |
| 6238 | Walk\state_slot_to_int\lacking | `name` | N | N 6240: return: Walk\state_rule_to_int\refuse(state "the operation has no left operand") |
| 6470 | Walk\state_slot_out_to_int\type | `Names\arena_slot\lookup(arena slot)` | N | N 6474: return: Walk\state_form_to_int\note(state "square") |
| 6491 | Walk\state_slot_out_to_int\literal | `0` |  | перезапись на строке 6493 |
| 6493 | Walk\state_slot_out_to_int\literal | `name` | N | N 6500: return: Walk\state_form_to_int\note(state "operand_noname_untyped") |
| 6508 | Walk\state_slot_out_to_int\literal | `name` | N | N 6509: return: Walk\state_form_to_int\note(state "declaration") |
| 6556 | Walk\state_slot_out_to_int\number | `characters` | N | N 6559: return: Walk\state_form_to_int\note(state "operand_row") |
| 6597 | Walk\state_slot_out_to_int\word | `name` | FN | F 6613: find(state): state_into_to_int\find reads the name |
| 6622 | Walk\state_slot_out_to_int\word | `name` | N | N 6623: return: Walk\state_form_to_int\note(state "name_type") |
| 6713 | Walk\state_slot_out_to_int\call | `label` | N | N 6715: return: Walk\state_rule_to_int\refuse(state "the name is declared more than once at this l |
| 6739 | Walk\state_slot_out_to_int\index | `base` | FN | F 6741: find(state): state_into_to_int\find reads the name |
| 6926 | Walk\state_slot_out_to_int\start | `inner_word` | F | F 6929: find(state): state_into_to_int\find reads the name |
| 6938 | Walk\state_slot_out_to_int\start | `label` | F | F 6940: find(state): state_into_to_int\find reads the name |
| 6946 | Walk\state_slot_out_to_int\start | `label` | N | N 6947: return: Walk\state_rule_to_int\refuse(state "the name is declared more than once at this l |
| 6991 | Walk\state_slot_out_to_int\path | `Names\arena_slot\lookup(arena operands)` | N | N 6992: return: Walk\state_rule_to_int\refuse(state "a step of a path takes a physical field: the  |
| 7000 | Walk\state_slot_out_to_int\path | `Names\arena_slot\lookup(arena operands + at)` | N | N 7001: return: Walk\state_rule_to_int\refuse(state "a step of a path takes a physical field: the  |
| 7275 | Walk\state_type_name_to_ref_lmx\member | `name` | O | O 7281: state_container_limit_into_to_int\scan reads it |
| 7730 | Walk\state_name_to_ref_lmx\aliased | `name` | N | N 7731: Walk\state_rule_to_int\refuse(state "the name is declared more than once at this level; wr |
| 7952 | Walk\state_scope_to_int\scoped | `name` | F | F 7955: find(state): state_into_to_int\find reads the name |
| 8236 | Walk\state_shadow_to_int\between | `name` | O | O 8240: state_container_limit_into_to_int\scan reads it |
| 8242 | Walk\state_shadow_to_int\between | `saved` | R | R: отдача ранее сохранённого (сохранено на строке 8234); перезапись на строке 8245 |
| 8245 | Walk\state_shadow_to_int\between | `saved` | R | R: отдача ранее сохранённого (сохранено на строке 8234); метод кончается без чтения |
| 8336 | Walk\state_head_to_ref_lmx\structure | `tail` | N | N 8337: Walk\state_form_to_int\note(state "two signatures name each other") |
| 8496 | Walk\state_step_out_to_int\counted | `member` | N | N 8501: return: Walk\state_rule_to_int\refuse(state "the occurrence selects no field of that name" |
| 8533 | Walk\state_step_out_to_int\computed | `chooser_word` | N | N 8536: return: Walk\state_form_to_int\note(state "path_computed") |
| 8572 | Walk\state_step_out_to_int\computed | `chooser_word` | N | N 8574: return: Walk\state_form_to_int\note(state "choose run") |
| 8621 | Walk\state_step_out_to_int\advance | `name` | N | N 8626: return: Walk\state_rule_to_int\refuse(state "the occurrence selects no field of that name" |
| 8635 | Walk\state_step_out_to_int\advance | `name` | NO | O 8646: state_container_limit_into_to_int\scan reads it |
| 8672 | Walk\state_step_out_to_int\advance | `base` | NO | O 8676: state_container_limit_into_to_int\scan reads it |
| 8682 | Walk\state_step_out_to_int\advance | `name` |  | перезапись на строке 8700 |
| 8700 | Walk\state_step_out_to_int\advance | `name` | F | F 8702: find(state): state_into_to_int\find reads the name |
| 8705 | Walk\state_step_out_to_int\advance | `name` | N | N 8706: return: Walk\state_rule_to_int\refuse(state "the name is no method and no place that holds |
| 8720 | Walk\state_step_out_to_int\advance | `name` | F | F 8722: find(state): state_into_to_int\find reads the name |
| 8724 | Walk\state_step_out_to_int\advance | `name` | N | N 8725: return: Walk\state_rule_to_int\refuse(state "the name is no method and no place that holds |
| 8726 | Walk\state_step_out_to_int\advance | `name` | N | N 8727: return: Walk\state_form_to_int\note(state "call_callable") |
| 8846 | Walk\state_slot_group_to_int\labelled | `Names\arena_slot\lookup(arena (cast: (@@) pair\storage))` | O | O 8850: state_container_limit_into_to_int\scan reads it |
| 8960 | Walk\state_slot_origin_to_ref_lmx\declared | `name` | O | O 8964: state_container_limit_into_to_int\scan reads it |
| 8970 | Walk\state_slot_origin_to_ref_lmx\declared | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 8956); метод кончается без чтения |
| 9094 | Walk\state_slot_text_to_int\node | `Names\arena_slot\lookup(arena slot)` | N | N 9096: return: Walk\state_form_to_int\note(state "operand_square") |
| 9116 | Walk\state_slot_text_to_int\spelled | `literal_name` | N | N 9117: return: Walk\state_form_to_int\note(state "declaration") |
| 9176 | Walk\state_slot_text_to_int\word | `Names\arena_slot\lookup(arena slot)` | FN | F 9182: find(state): state_into_to_int\find reads the name |
| 9231 | Walk\state_slot_text_to_int\square | `base` | FN | F 9233: find(state): state_into_to_int\find reads the name |
| 9383 | Walk\state_slot_text_to_int\plain | `Names\arena_slot\lookup(arena (cast: (@@) wrapped\storage))` | N | N 9384: return: Walk\state_form_to_int\note(state "cast_type") |
| 9401 | Walk\state_slot_text_to_int\plain | `Names\arena_slot\lookup(arena (cast: (@@) wrapped\storage))` | N | N 9402: return: Walk\state_form_to_int\note(state "cast_type_spelling") |
| 9453 | Walk\state_slot_text_to_int\framed | `name` |  | перезапись на строке 9457 |
| 9457 | Walk\state_slot_text_to_int\framed | `name` | F | F 9459: find(state): state_into_to_int\find reads the name |
| 9469 | Walk\state_slot_text_to_int\framed | `name` | N | N 9472: return: Walk\state_form_to_int\note(state "frame_call") |
| 9480 | Walk\state_slot_text_to_int\framed | `Names\arena_bytes_count\intern(arena (cast: (@char) element_word\stora` | F | F 9482: find(state): state_into_to_int\find reads the name |
| 9512 | Walk\state_slot_text_to_int\framed | `name` | N | N 9513: return: Walk\state_form_to_int\note(state "path_use") |
| 9552 | Walk\state_slot_text_to_int\through_call | `name` | N | N 9553: return: Walk\state_form_to_int\note(state "a named actual through a reference with no sign |
| 9598 | Walk\state_slot_text_to_int\through_call | `label` | N | N 9599: outcome := Walk\state_rule_to_int\refuse(state "the call names an input the method does no |
| 9609 | Walk\state_slot_text_to_int\through_call | `(cast: (@KernelLmx) names[target])` | N | N 9610: outcome := Walk\state_rule_to_int\refuse(state "the call gives one input twice") |
| 9620 | Walk\state_slot_text_to_int\through_call | `(cast: (@KernelLmx) names[at])` | N | N 9621: outcome := Walk\state_form_to_int\note(state "an input left out of a call through a refere |
| 9984 | Walk\state_slot_text_to_int\initial | `Names\arena_slot\lookup(arena cell)` | N | N 9985: return: Walk\state_form_to_int\note(state "a declared value that names another input, to b |
| 9987 | Walk\state_slot_text_to_int\initial | `Names\arena_slot\lookup(arena cell)` | N | N 9988: return: Walk\state_form_to_int\note(state "input_source") |
| 10006 | Walk\state_slot_text_to_int\initial | `Names\arena_slot\lookup(arena cell)` | N | N 10007: return: Walk\state_form_to_int\note(state "a declared value that names another input, to b |
| 10013 | Walk\state_slot_text_to_int\initial | `Names\arena_slot\lookup(arena cell)` | N | N 10014: return: Walk\state_form_to_int\note(state "input_source") |
| 10028 | Walk\state_slot_text_to_int\door_inside | `door_name` | F | F 10030: find(state): state_into_to_int\find reads the name |
| 10032 | Walk\state_slot_text_to_int\door_inside | `saved_wanted` | OR | R: отдача ранее сохранённого (сохранено на строке 10025); O 10042: state_slot_text_to_int\door_inside reads it |
| 10101 | Walk\state_slot_text_to_int\hidden | `state\want_name` | N | N 10110: return: Walk\state_form_to_int\note(state "hidden_foreign_type") |
| 10215 | Walk\state_slot_text_to_int\constant | `first` | FNO | F 10216: find(state): state_into_to_int\find reads the name |
| 10285 | Walk\state_slot_text_to_int\path | `base_name` | F | F 10287: find(state): state_into_to_int\find reads the name |
| 10294 | Walk\state_slot_text_to_int\path | `Names\arena_bytes_count\intern(arena (cast: (@char) indexed_word\stora` | FN | F 10296: find(state): state_into_to_int\find reads the name |
| 10445 | Walk\state_slot_text_to_int\typed | `Names\arena_slot\lookup(state\arena slot)` | N | N 10447: return: Walk\state_rule_to_int\refuse(state "the name selects no place: a number or an add |
| 10607 | Walk\state_slot_binding_text_to_int\bind_write | `label` | N | N 10608: return: Walk\state_rule_to_int\refuse(state "the call names an input the method does not h |
| 10618 | Walk\state_slot_binding_text_to_int\bind_write | `Names\arena_slot\lookup(arena (cast: (@@) names[target]))` | N | N 10619: return: Walk\state_rule_to_int\refuse(state "the call gives one input twice") |
| 10634 | Walk\state_slot_binding_text_to_int\bind_write | `formal_name` | N | N 10635: return: Walk\state_rule_to_int\refuse(state "the call does not supply a required input") |
| 10639 | Walk\state_slot_binding_text_to_int\bind_write | `formal_name` | N | N 10640: return: Walk\state_form_to_int\note(state "a pointer place takes a target of its Model's o |
| 10642 | Walk\state_slot_binding_text_to_int\bind_write | `formal_name` | N | N 10643: return: Walk\state_rule_to_int\refuse(state "the conversion table has no route from the TY |
| 10656 | Walk\state_slot_binding_text_to_int\bind_write | `formal_name` | FN | F 10659: find(state): state_into_to_int\find reads the name |
| 10701 | Walk\state_slot_binding_text_to_int\bind_write | `formal_name` | N | N 10702: return: Walk\state_rule_to_int\refuse(state "the call leaves out an input that the method  |
| 10818 | Walk\state_slot_owner_text_to_int\pointed_field | `member` | O | O 10822: state_container_limit_into_to_int\scan reads it |
| 10824 | Walk\state_slot_owner_text_to_int\pointed_field | `member` | N | N 10825: return: Walk\state_form_to_int\note(state "a field with no value behind a pointer") |
| 11166 | Walk\state_method_faults_to_int\listed | `name` | N | N 11167: return: Walk\state_form_to_int\note(state "throws list (what is copied is no list and no m |
| 11182 | Walk\state_method_faults_to_int\listed | `name` | N | N 11183: return: Walk\state_form_to_int\note(state "throws list") |
| 11375 | Walk\state_slot_method_to_ref_lmx\asked | `kept_wanted` | R | R: отдача ранее сохранённого (сохранено на строке 11355); метод кончается без чтения |
| 11475 | Walk\state_group_values_to_int\gathered | `name` | N | N 11476: outcome := Walk\state_form_to_int\note(state "throws payload (one failure with values of d |
| 11672 | Walk\state_name_taker_callee_serial_indent_text_to_int\delivered | `name` | N | N 11673: outcome := Walk\state_rule_to_int\refuse(state "a failure carries more values than its cat |
| 11677 | Walk\state_name_taker_callee_serial_indent_text_to_int\delivered | `name` | N | N 11678: outcome := Walk\state_form_to_int\note(state "throws payload (a value of another TYPE than |
| 11700 | Walk\state_name_taker_callee_serial_indent_text_to_int\delivered | `left_name` | N | N 11701: outcome := Walk\state_rule_to_int\refuse(state "a handler reads a place of its catch that  |
| 11725 | Walk\state_body_ordinal_indent_text_to_int\places | `name` | N | N 11726: return: Walk\state_form_to_int\note(state "throws payload (a place of a catch whose TYPE i |
| 11757 | Walk\state_name_given_indent_text_to_int\stored | `name` | N | N 11758: outcome := Walk\state_form_to_int\note(state "throws payload (a value given by name, or on |
| 11762 | Walk\state_name_given_indent_text_to_int\stored | `name` | N | N 11763: outcome := Walk\state_form_to_int\note(state "throws payload (one failure with values of d |
| 11864 | Walk\state_root_slot_unsure_indent_text_to_int\taken_out | `called_name` | N | N 11865: return: Walk\state_form_to_int\note(state "throws expression (a call that can fail where t |
| 11912 | Walk\state_root_slot_unsure_indent_text_to_int\statement_calls | `name` | N | N 11913: return: Walk\state_form_to_int\note(state "throws expression (a call that can fail in the  |
| 11933 | Walk\state_slot_passed_text_to_int\fault | `Names\arena_address\lookup(state\arena (cast: (@) callee))` | N | N 11935: return: Walk\state_form_to_int\note(state "throws entry (a method that declares failures a |
| 12041 | Walk\state_from_value_type_indent_text_to_int\asked | `name` | N | N 12042: outcome := Walk\state_rule_to_int\refuse(state "a failure of the method called is neither  |
| 12097 | Walk\state_slot_indent_text_to_int_faults\thrown | `name` | N | N 12098: return: Walk\state_rule_to_int\refuse(state "throw: of a failure that the throws of the me |
| 12125 | Walk\state_slot_indent_text_to_int_faults\caught | `name` | N | N 12126: return: Walk\state_form_to_int\note(state "throws payload (a place of a catch for the valu |
| 12131 | Walk\state_slot_indent_text_to_int_faults\caught | `name` | N | N 12132: return: Walk\state_rule_to_int\refuse(state "a second handler of one failure at the level  |

## Методы, которые читают `state\wanted` раньше, чем записывают

- `state_element_to_ref_lmx`: первое обращение на строке 916: `kept_wanted :@KernelLmx state\wanted`
- `state_array_text_to_int`: первое обращение на строке 1064: `kept_wanted :@KernelLmx state\wanted`
- `state_many_size_text_to_int`: первое обращение на строке 1209: `wanted :@KernelLmx state\wanted`
- `state_many_to_ref_lmx`: первое обращение на строке 1308: `wanted :@KernelLmx state\wanted`
- `state_route_into_to_int`: первое обращение на строке 1757: `kept_wanted :@KernelLmx state\wanted`
- `state_into_value_text_to_int`: первое обращение на строке 1866: `kept_wanted :@KernelLmx state\wanted`
- `state_admission_to_int`: первое обращение на строке 1963: `kept_wanted :@KernelLmx state\wanted`
- `state_form_to_int`: первое обращение на строке 2015: `state\form_name := state\wanted`
- `state_rule_to_int`: первое обращение на строке 2027: `state\form_name := state\wanted`
- `state_container_cell_into_to_int`: первое обращение на строке 2689: `if: named = state\wanted || structured != 0`
- `state_container_to_ref_index`: первое обращение на строке 3296: `if: container = 0 || (kind = 0 && state\wanted = 0)`
- `state_container_limit_into_to_int`: первое обращение на строке 3385: `bucket :size_t ((cast: (size_t) (cast: (uintptr_t) state\wanted)) >> 4U) & (inde`
- `state_slot_limit_into_to_int`: первое обращение на строке 3469: `if: named = state\wanted && at < limit`
- `state_holder_text_to_int`: первое обращение на строке 4921: `kept_wanted :@KernelLmx state\wanted`
- `state_shadow_to_int`: первое обращение на строке 8234: `saved :@KernelLmx state\wanted`
- `state_slot_origin_to_ref_lmx`: первое обращение на строке 8956: `kept_wanted :@KernelLmx state\wanted`
- `state_met_text_to_int`: первое обращение на строке 9035: `if: state\wanted = 0`
- `state_slot_method_to_ref_lmx`: первое обращение на строке 11355: `kept_wanted :@KernelLmx state\wanted`

## Записи, которые никто не читает

- строка 1674 (`state_data_to_ref_lmx`): `name`; метод кончается
- строка 2099 (`state_word_to_int`): `word`; метод кончается
- строка 6491 (`state_slot_out_to_int`): `0`; перезаписано на строке 6493
- строка 8682 (`state_step_out_to_int`): `name`; перезаписано на строке 8700
- строка 9453 (`state_slot_text_to_int`): `name`; перезаписано на строке 9457

## Пары: сохранено → отдано

- `state_element_to_ref_lmx`: строка 916 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 927 отдаёт. Между ними записей `state\wanted`: 1 (строки 919)
- `state_array_text_to_int`: строка 1064 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 1076 отдаёт. Между ними записей `state\wanted`: 2 (строки 1068, 1072)
- `state_many_size_text_to_int`: строка 1209 сохраняет `wanted` (`wanted :@KernelLmx state\wanted`), строка 1213 отдаёт. Между ними записей `state\wanted`: 0
- `state_many_to_ref_lmx`: строка 1308 сохраняет `wanted` (`wanted :@KernelLmx state\wanted`), строка 1313 отдаёт. Между ними записей `state\wanted`: 1 (строки 1310)
- `state_route_into_to_int`: строка 1757 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 1761 отдаёт. Между ними записей `state\wanted`: 0
- `state_into_value_text_to_int`: строка 1866 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 1870 отдаёт. Между ними записей `state\wanted`: 0
- `state_admission_to_int`: строка 1963 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 1967 отдаёт. Между ними записей `state\wanted`: 0
- `state_admission_to_int`: строка 1963 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 1989 отдаёт. Между ними записей `state\wanted`: 2 (строки 1967, 1983)
- `state_slot_indent_text_to_int`: строка 3804 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 3810 отдаёт. Между ними записей `state\wanted`: 1 (строки 3806)
- `state_slot_indent_text_to_int`: строка 4310 сохраняет `place_wanted` (`place_wanted :@KernelLmx state\wanted`), строка 4314 отдаёт. Между ними записей `state\wanted`: 0
- `state_slot_indent_text_to_int`: строка 4322 сохраняет `left_wanted` (`left_wanted :@KernelLmx state\wanted`), строка 4326 отдаёт. Между ними записей `state\wanted`: 0
- `state_slot_indent_text_to_int`: строка 4353 сохраняет `wanted_of` (`wanted_of :@KernelLmx state\wanted`), строка 4358 отдаёт. Между ними записей `state\wanted`: 0
- `state_slot_indent_text_to_int`: строка 4663 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 4672 отдаёт. Между ними записей `state\wanted`: 0
- `state_holder_text_to_int`: строка 4921 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 4924 отдаёт. Между ними записей `state\wanted`: 0
- `state_slot_to_int`: строка 6107 сохраняет `saved_wanted` (`saved_wanted :@KernelLmx state\wanted`), строка 6149 отдаёт. Между ними записей `state\wanted`: 1 (строки 6121)
- `state_shadow_to_int`: строка 8234 сохраняет `saved` (`saved :@KernelLmx state\wanted`), строка 8242 отдаёт. Между ними записей `state\wanted`: 1 (строки 8236)
- `state_shadow_to_int`: строка 8234 сохраняет `saved` (`saved :@KernelLmx state\wanted`), строка 8245 отдаёт. Между ними записей `state\wanted`: 2 (строки 8236, 8242)
- `state_slot_origin_to_ref_lmx`: строка 8956 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 8970 отдаёт. Между ними записей `state\wanted`: 1 (строки 8960)
- `state_slot_text_to_int`: строка 10025 сохраняет `saved_wanted` (`saved_wanted :@KernelLmx state\wanted`), строка 10032 отдаёт. Между ними записей `state\wanted`: 1 (строки 10028)
- `state_slot_method_to_ref_lmx`: строка 11355 сохраняет `kept_wanted` (`kept_wanted :@KernelLmx state\wanted`), строка 11375 отдаёт. Между ними записей `state\wanted`: 0
