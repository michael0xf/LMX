# TYPE `lmx` (описание Structure): места, которые меняются при переходе на указатель

Запрос mac (сообщение mac, `main be50a6b6c`, `lmx-dev/kernel-3/kernel/`). Только чтение: файлы взяты `git show be50a6b6c:…`, рабочее дерево не менялось. Номера строк — по этому коммиту.

Что там: `types.lm2:383` `spelled_description\put("lmx" roots\structure)` — слово `lmx` сейчас есть описание Structure. Цель перехода — указатель, чей целевой тип — это описание. Поэтому всё, что сравнивает TYPE с `Types\arena_to_ref_lmx\structure(arena)` (или `roots\structure`), делится на классы:

- **A** — «эта ячейка (значение) — Structure»: `Records\value\type_of(x) = …structure(arena)` и `family` значения (`Types\value_to_ref_lmx\family(x)`). Остаётся. Не перечислено, только счёт по файлам.
- **B** — «это место / объявленный TYPE / слово типа — TYPE `lmx`», либо описание кладётся как TYPE нового места или записи. Должно меняться. Перечислено.
- **D** — сомнительно: сравнивается `family` записи TYPE (вид), а не значение. Ответ зависит от того, как новый указатель отвечает на `family`. Перечислено отдельно.
- **X** — другие методы с тем же именем (`Walk\state_name_to_ref_lmx\structure`, `GraphTool\…\structure`, `arena_item_count\structure`): не TYPE `lmx`, не перечислены, счёт: 37.

## 1. Класс A по файлам (остаётся)

| файл | A |
|---|---|
| builder.lm2 | 19 |
| l1_headers.lm2 | 17 |
| l1_emit_stmt.lm2 | 12 |
| walk.lm2 | 11 |
| l1_emit_expr.lm2 | 9 |
| unit_declarations.lm2 | 9 |
| l1_emit_decl.lm2 | 8 |
| fold.lm2 | 6 |
| l1_graph.lm2 | 6 |
| interpreter.lm2 | 5 |
| l1_unit.lm2 | 5 |
| admission.lm2 | 3 |
| l1_emit_fn.lm2 | 3 |
| reader.lm2 | 3 |
| l1_emit_header.lm2 | 2 |
| l1_state.lm2 | 2 |
| writer.lm2 | 2 |
| graph.lm2 | 1 |
| graph_put.lm2 | 1 |
| graph_tool.lm2 | 1 |
| graph_transfer.lm2 | 1 |
| native_rows.lm2 | 1 |
| printer.lm2 | 1 |
| square_parts.lm2 | 1 |
| thread.lm2 | 1 |
| tool.lm2 | 1 |
| **всего** | **131** |

## 2. Класс B (должно меняться)

| файл:строка | метод | что сравнивается или кладётся | почему |
|---|---|---|---|
| `admission.lm2:628` | `int<admitted` | `if: place_aim = 0 \|\| place_aim = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `admission.lm2:635` | `int<admitted` | `if: aimed = Types\arena_to_ref_lmx\structure(arena) \|\| given_aim = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `arrays.lm2:292` | `put<arena_item_capacity_count` | `row := Records\arena_description_parent_count\create(arena, Types\arena_to_ref_lmx\structure(arena), arena\root, sizeof(KernelReserveFields) / sizeof(` | the description is PUT as the TYPE argument of a new record or description |
| `arrays.lm2:418` | `else<copy` | `if: kind = Types\arena_to_ref_lmx\structure(arena) && target != held` | a TYPE of a place, field, kind or declaration is compared with the description |
| `arrays.lm2:457` | `else<made` | `if: kind = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `arrays.lm2:633` | `array<structure_levels_axes_count_to_ref_lmx` | `element :@KernelLmx Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\intern(arena Types\arena_to_ref_lmx\structure(arena) si` | the description is PUT as the TYPE argument of a new record or description |
| `builder.lm2:238` | `owed<arena_structure_at_to_int` | `row :@KernelLmx Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\intern(arena Types\arena_to_ref_lmx\structure(arena) sizeof` | the description is PUT as the TYPE argument of a new record or description |
| `builder.lm2:1095` | `dense_group<arena_slot_to_int` | `if: kind = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `conversion_index.lm2:18` | `add<arena_head_index_key_value` | `row :@KernelLmx Records\arena_description_parent_count\create(arena, Types\arena_to_ref_lmx\structure(arena), arena\root, sizeof(KernelIndexedAssociat` | the description is PUT as the TYPE argument of a new record or description |
| `conversion_index.lm2:115` | `fill<arena_head_index_count` | `buckets :@KernelLmx Records\arena_description_parent_count\create(arena Types\arena_to_ref_lmx\structure(arena) arena\root count)` | the description is PUT as the TYPE argument of a new record or description |
| `conversion_table.lm2:48` | `stored<arena_source_target_forbidden_to_int` | `record :@KernelLmx Records\arena_description_parent_count\create(arena Types\arena_to_ref_lmx\structure(arena) arena\root sizeof(KernelConversionField` | the description is PUT as the TYPE argument of a new record or description |
| `door.lm2:274` | `else<else` | `if: (cast: (@KernelLmx) (pointed\target)@) = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `graph.lm2:14` | `create<arena_parent_count` | `result :@KernelLmx Records\arena_description_parent_count\create(arena Types\arena_to_ref_lmx\structure(arena) parent count)` | the description is PUT as the TYPE argument of a new record or description |
| `graph.lm2:58` | `copy_slots<arena_source_source_index_destination_destination_index_count` | `structure_type :@KernelLmx Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `graph_put.lm2:126` | `type<arena_held_index` | `return: Types\arena_to_ref_lmx\structure(arena)` | the description is returned as a TYPE |
| `graph_put.lm2:331` | `open<put_count_name` | `made :@KernelLmx GraphPut\put_type_count_parent\make(put Types\arena_to_ref_lmx\structure(put\arena) count parent)` | the description is PUT as the TYPE argument of a new record or description |
| `graph_put.lm2:346` | `kept<put_count_name` | `made :@KernelLmx GraphPut\put_type_count_parent\make(put Types\arena_to_ref_lmx\structure(put\arena) count parent)` | the description is PUT as the TYPE argument of a new record or description |
| `graph_put.lm2:429` | `words<put_name_text` | `made :@KernelLmx GraphPut\put_type_count_parent\make(put Types\arena_to_ref_lmx\structure(put\arena) count parent)` | the description is PUT as the TYPE argument of a new record or description |
| `graph_tool.lm2:109` | `kind<arena_item` | `if: item = roots\structure` | the description itself, stored in or read from the arena roots |
| `graph_tool.lm2:1232` | `number<structure_kind` | `return: GraphTool\arena_item\kind(arena Types\arena_to_ref_lmx\structure(arena))` | the description is PUT as the TYPE argument of a new record or description |
| `graph_walk.lm2:28` | `open<arena_structure` | `walk\structure := Types\arena_to_ref_lmx\structure(arena)` | the description is assigned to a variable used as a TYPE |
| `interpreter.lm2:797` | `passes<state_type_type_to_int` | `structure :@KernelLmx Types\arena_to_ref_lmx\structure(state\arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `interpreter.lm2:818` | `typed<state_word_to_ref_lmx` | `return: Builder\arena_type_count\pointers(state\arena Types\arena_to_ref_lmx\structure(state\arena) 1U 0)` | the description is PUT as the TYPE argument of a new record or description |
| `l1_graph.lm2:238` | `record<declaration_type` | `if: Admission\arena_value\number(arena, (cast: (@byte) value)) != 0 \|\| Types\arena_to_ref_lmx\structure(arena) = type \|\| Types\arena_to_ref_lmx\ch` | a TYPE of a place, field, kind or declaration is compared with the description |
| `modifiers.lm2:25` | `add<arena_head_address` | `row :@KernelLmx Records\arena_description_parent_count\create(arena Types\arena_to_ref_lmx\structure(arena) arena\root sizeof(KernelAssociationFields)` | the description is PUT as the TYPE argument of a new record or description |
| `names.lm2:72` | `bind<arena_address_record` | `row := Records\arena_description_parent_count\create(arena Types\arena_to_ref_lmx\structure(arena) arena\root sizeof(KernelAssociationFields) / sizeof` | the description is PUT as the TYPE argument of a new record or description |
| `names.lm2:293` | `find<arena_structure` | `kind :@KernelLmx Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `operations.lm2:55` | `open<arena_signs_count_to_ref_list` | `list\structure := Types\arena_to_ref_lmx\structure(arena)` | the description is assigned to a variable used as a TYPE |
| `records.lm2:306` | `position<arena_list_child_to_size_t` | `structure_type :@KernelLmx Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `runtime_records.lm2:15` | `create_shape<arena_parent_count` | `item := Records\arena_description_parent_count\create(arena Types\arena_to_ref_lmx\structure(arena) parent count)` | the description is PUT as the TYPE argument of a new record or description |
| `tables.lm2:108` | `install<head` | `row := Records\arena_description_parent_count\create(arena, Types\arena_to_ref_lmx\structure(arena), arena\root, sizeof(KernelAssociationFields) / siz` | the description is PUT as the TYPE argument of a new record or description |
| `types.lm2:73` | `build<arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size` | `roots\structure := structure` | the description itself, stored in or read from the arena roots |
| `types.lm2:383` | `system<arena_to_int` | `spelled_description\put("lmx" roots\structure)` | binds the spelling `lmx` to the description: the entry changes meaning |
| `types.lm2:606` | `link<arena_item_family_bytes_alignment_target_axes` | `row :@KernelLmx Records\arena_description_parent_count\create(arena, Types\arena_to_ref_lmx\structure(arena), arena\root, sizeof(KernelLinkFields) / s` | the description is PUT as the TYPE argument of a new record or description |
| `types.lm2:716` | `test<arena_word_lmx_to_int` | `return: (cast: (int) (system_type = Types\arena_to_ref_lmx\structure(arena)))` | the description is returned as a TYPE |
| `types.lm2:1415` | `structure<arena_to_ref_lmx` | `return: roots\structure` | the description itself, stored in or read from the arena roots |
| `types.lm2:1756` | `preserve<arena_source_parent` | `result := Records\arena_description_parent_count\create(local_arena arena_to_ref_lmx\structure(local_arena) parent length(local_source))` | the description is PUT as the TYPE argument of a new record or description |
| `walk.lm2:692` | `bare<state_type_to_int` | `if: depth = 0U \|\| current = 0 \|\| Walk\arena_type_to_int\structure(arena current) = 0` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:1078` | `model<state_element_to_ref_lmx` | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_one) = 0` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:1228` | `admits<state_array_lengths_to_int` | `if: Walk\arena_type_to_int\structure(arena to_element) != 0 && Walk\arena_type_to_int\structure(arena from_element) != 0` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:1345` | `converts<state_array_convert_to_int` | `if: to_element = 0 \|\| from_element = 0 \|\| Walk\arena_type_to_int\pointer(arena to_element) != 0 \|\| Walk\arena_type_to_int\pointer(arena from_ele` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:1516` | `assigned<state_array_list_to_int` | `if: element = 0 \|\| shape = 0 \|\| Walk\arena_type_to_int\pointer(arena element) != 0 \|\| Walk\arena_type_to_int\structure(arena element) != 0 \|\| ` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:1593` | `held<state_array_fill_to_int` | `if: element = 0 \|\| Walk\arena_type_to_int\pointer(arena element) != 0 \|\| Walk\arena_type_to_int\structure(arena element) != 0 \|\| Types\arena_typ` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:1729` | `copied<state_array_text_to_int` | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_one) = 0` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:1957` | `held<state_many_size_text_to_int` | `if: element != 0 && Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(arena element) = 0` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:2063` | `held<state_many_size_text_to_int` | `if: word = 0 && levels = 0U && base != Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:3232` | `routed_into<state_route_into_to_int` | `if: by_name != 0 && element_of != 0 && element_of != Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:3372` | `spelled<state_model_text_to_int` | `if: under != 0 && under = Types\arena_to_ref_lmx\structure(state\arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:3830` | `link<arena_type_to_int` | `return: (cast: (int) (type != 0 && type = Types\arena_to_ref_lmx\structure(arena)))` | the description is returned as a TYPE |
| `walk.lm2:3833` | `structure<arena_type_to_int` | `if: type = 0 \|\| type = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:8429` | `index<state_slot_out_to_int` | `state\byvalue := (cast: (int) (Walk\arena_type_to_int\structure(arena out\type) != 0 && Walk\arena_type_to_int\pointer(arena out\type) = 0))` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:8752` | `path<state_slot_out_to_int` | `if: outcome = 0 && state\flow = 0 && current != 0 && (Walk\arena_type_to_int\structure(arena current) != 0 \|\| Walk\arena_type_to_int\structure(arena` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:8798` | `else<infix` | `both_lmx :@KernelLmx Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:8956` | `member<state_type_name_to_ref_lmx` | `if: container = 0 \|\| Walk\arena_type_to_int\structure(arena container) = 0` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:9278` | `second<state_auto_to_ref_lmx` | `if: kind = Printer\field\record && WalkText\arena_slot_to_lmx\recorded(arena cells + at) = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:9304` | `of_group<state_auto_to_ref_lmx` | `if: kind = Printer\field\record && WalkText\arena_slot_to_lmx\recorded(arena cells + at) = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:9480` | `opens<state_auto_holder_to_int` | `if: kind = Printer\field\record && WalkText\arena_slot_to_lmx\recorded(arena cells + at) = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:10396` | `described<state_owner_to_ref_lmx` | `return: Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\intern(arena Types\arena_to_ref_lmx\structure(arena) sizeof(KernelL` | the description is PUT as the TYPE argument of a new record or description |
| `walk.lm2:10882` | `else<else` | `if: taken = Types\arena_to_ref_lmx\structure(arena)` | a TYPE of a place, field, kind or declaration is compared with the description |
| `walk.lm2:10963` | `indexed<state_step_out_to_int` | `state\byvalue := (cast: (int) (Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(arena element) = 0))` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:11415` | `square<state_slot_text_to_int` | `if: held_element != 0 && Walk\arena_type_to_int\structure(arena held_element) != 0 && Walk\arena_type_to_int\pointer(arena held_element) = 0 && ((cast` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:11718` | `framed<state_slot_text_to_int` | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_one) = 0 && ((cast: (@KernelTy` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |
| `walk.lm2:12559` | `path<state_slot_text_to_int` | `if: element_model = 0 && element_type != 0 && Walk\arena_type_to_int\structure(arena element_type) != 0 && Walk\arena_type_to_int\pointer(arena elemen` | TYPE test: the TYPE is a declared, field or element TYPE; the test asks whether it is the description |

## 3. Класс D (сомнительно)

| файл:строка | метод | что сравнивается | почему |
|---|---|---|---|
| `builder.lm2:159` | `continued<arena_root_bytes_count_refusal` | `if: fields\family = Types\arena_to_ref_lmx\structure(arena) \|\| fields\family = Types\arena_to_ref_lmx\characters(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `builder.lm2:1417` | `settled<arena_structure_index_status_to_int` | `if: made_fields\family = Types\arena_to_ref_lmx\structure(arena) \|\| made_fields\family = Types\arena_to_ref_lmx\characters(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `builder.lm2:1442` | `literal_value<arena_value_name_negate` | `if: type_fields\family != Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `collection.lm2:587` | `scan<state_item_family` | `if: element\family = Types\arena_to_ref_lmx\structure(arena) \|\| element\family = Types\arena_to_ref_lmx\meta(arena) \|\| element\family = Types\aren` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `collection.lm2:678` | `scan<state_value_ref_byte_to_int` | `if: family = Types\arena_to_ref_lmx\structure(arena) \|\| family = Types\arena_to_ref_lmx\meta(arena) \|\| family = Types\arena_to_ref_lmx\characters(` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `collection.lm2:698` | `valid<state_item_width` | `if: shape\family != Types\arena_to_ref_lmx\structure(arena) \|\| length(item) != width / sizeof(@)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `executor_mail.lm2:192` | `structure<arena_item_count` | `if: fields\family != Types\arena_to_ref_lmx\structure(arena) \|\| length(item) < count \|\| length(item) > (cast: (size_t) -1) / sizeof(@)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `graph.lm2:91` | `fill<cell_asked` | `if: type = Types\arena_to_ref_lmx\structure(arena) && family = Types\arena_to_ref_lmx\structure(arena) && name != 0 && (cast: (@byte) name) != value` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `graph.lm2:102` | `kind<cell_asked` | `if: family != Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `graph_transfer.lm2:235` | `localize<context_description` | `if: own\family = Types\arena_to_ref_lmx\structure(source)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `graph_transfer.lm2:437` | `copy<context_value` | `if: family = Types\arena_to_ref_lmx\structure(source_arena) \|\| family = Types\arena_to_ref_lmx\characters(source_arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `graph_transfer.lm2:469` | `copy<context_value` | `if: family = Types\arena_to_ref_lmx\structure(source_arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `graph_transfer.lm2:481` | `else<copy` | `if: element_fields\family = Types\arena_to_ref_lmx\structure(source_arena) \|\| element_fields\family = Types\arena_to_ref_lmx\characters(source_arena` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `graph_transfer.lm2:657` | `pointers<env` | `if: family = Types\arena_to_ref_lmx\structure(source) \|\| family = Types\arena_to_ref_lmx\characters(source)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `message.lm2:58` | `graph<arena_item_view` | `if: fields\family != Types\arena_to_ref_lmx\structure(arena) && fields\family != Types\arena_to_ref_lmx\characters(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `modifiers.lm2:107` | `branch<arena_owner_types_count_found_to_int` | `if: fields\family = Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `ownership.lm2:284` | `record<destination_source_scratch_plan_value_to_int` | `held :int (cast: (int) (family = Types\arena_to_ref_lmx\structure(source) \|\| family = Types\arena_to_ref_lmx\meta(source)))` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `printer.lm2:311` | `type<state_value` | `if: fields\family = Types\arena_to_ref_lmx\structure(arena) && fields\target != 0` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `reader.lm2:759` | `else<part` | `if: type_fields\family = Types\arena_to_ref_lmx\structure(arena) \|\| type_fields\family = Types\arena_to_ref_lmx\characters(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `reader.lm2:808` | `made<state_list_to_ref_lmx` | `if: type_fields\family = Types\arena_to_ref_lmx\structure(arena) \|\| type_fields\family = Types\arena_to_ref_lmx\characters(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `records.lm2:140` | `else<create` | `if: fields\family != Types\arena_to_ref_lmx\structure(arena) && fields\family != Types\arena_to_ref_lmx\meta(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `reparent.lm2:288` | `scan<context_subject` | `if: type\family = Types\arena_to_ref_lmx\structure(home) \|\| type\family = Types\arena_to_ref_lmx\characters(home)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `reparent.lm2:304` | `scan<context_subject` | `if: type\family = Types\arena_to_ref_lmx\structure(home) \|\| element_fields\family = Types\arena_to_ref_lmx\pointer(home)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `retention.lm2:170` | `collect<scratch_owner_branch` | `if: type\family = Types\arena_to_ref_lmx\structure(owner) \|\| type\family = Types\arena_to_ref_lmx\characters(owner)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `retention.lm2:198` | `collect<scratch_owner_branch` | `if: type\family = Types\arena_to_ref_lmx\structure(owner)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `thread_mail.lm2:120` | `select<arena_item_model_admit_result` | `if: type\family = Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `types.lm2:1018` | `scalar<arena_type_to_int` | `return: fields\family = type && (fields\bytes)@ != 0U && type != Types\arena_to_ref_lmx\meta(arena) && type != Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `types.lm2:1855` | `intern<canonical` | `if: literal = 0 && family != arena_to_ref_lmx\pointer(arena) && family != arena_to_ref_lmx\characters(arena) && family != arena_to_ref_lmx\absent_size` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `types.lm2:1858` | `intern<canonical` | `if: family = arena_to_ref_lmx\structure(arena) && (target = 0 \|\| shape != 0 \|\| bytes != sizeof(KernelLmx) \|\| alignment != sys.alignof(KernelLmx)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `types.lm2:1875` | `intern<canonical` | `if: Types\arena_type_to_int\scalar(arena target) = 0 && target_fields\family != arena_to_ref_lmx\pointer(arena) && target_fields\family != arena_to_re` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `walk.lm2:3192` | `routed_into<state_route_into_to_int` | `if: pointee_fields\family = Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `walk.lm2:3222` | `routed_into<state_route_into_to_int` | `if: headed_fields\family = Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `walk.lm2:3836` | `structure<arena_type_to_int` | `return: (cast: (int) (fields\family = Types\arena_to_ref_lmx\structure(arena) && fields\target != 0 && (fields\target)@ != 0))` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `walk.lm2:5051` | `array_local<state_slot_indent_text_to_int` | `if: base_fields\family != Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `walk.lm2:10769` | `else<else` | `if: shape_fields\family = Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `walk.lm2:11787` | `through_call<state_slot_text_to_int` | `if: shape = 0 \|\| (cast: (@KernelTypeFields) shape\storage)\family != Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |
| `walk_text.lm2:73` | `spelled<arena_type_text_to_int` | `if: fields\family = Types\arena_to_ref_lmx\structure(arena)` | compares the family of a TYPE record with the description family; whether the pointer keeps family Structure decides |

Отдельно: `walk.lm2:4608, 4854, 10376, 10384, 11050` и `interpreter.lm2:827` вызывают `Walk\state_head_to_ref_lmx\structure(head)` (класс X по имени метода). Этот метод возвращает TYPE головы: для user Structure сама Structure служит описанием (`walk.lm2:10300–10302`). Если голова — `lmx`, результат меняется; для user Structure — нет. В B не включены, потому что они не сравнивают TYPE `lmx` напрямую.

## 4. Слово `lmx` как слово типа и как написание

| файл:строка | что делает | класс |
|---|---|---|
| `types.lm2:383` | `spelled_description\put("lmx" roots\structure)` — связывает слово с описанием | B |
| `types.lm2:517` | `return: "lmx"` — написание для индекса 32 таблицы системных TYPE | B |
| `types.lm2:541–557` | `spelled_description\put(spelled, …)` — записи по написанию; `lmx` идёт через `spelled_other` | B (косвенно) |
| `interpreter.lm2:817` | `Printer\arena_name_word\equals(arena word "lmx")` — слово типа из текста программы | B |
| `walk.lm2:9281, 9307, 9485` | `typed` = слово `lmx` у объявления: `held_lmx := 1` | B |
| `walk.lm2:8788, 8851, 8909` | `note(state "lmx")` — отказ при арифметике над TYPE `link` (связан с `lmx`) | D |
| `l1_text.lm2:130–131` | `words\equals(name "lmx")` → `"Lmx"` — C-написание типа | C-написание, не TYPE |
| `l1_emit_decl.lm2:377–378` | `struct_name`: `lmx` → `Lmx` — то же C-написание для `typedef struct Lmx …` | C-написание, не TYPE |
| `walk.lm2:9556` | комментарий: `lmx` в голове TYPE как C — `@KernelLmx` под тем же `@` | C-написание |
| `interpreter.lm2:1374, walk.lm2:3197, 3377` | `"KernelLmx"`, `"@KernelLmx"` — C-написание, не слово LMX | C-написание |

Замечание: `lmx` → `Lmx` (`l1_text.lm2:130–131`, `l1_emit_decl.lm2:377–378`) — C-имя структуры описания в выходном C. Если описание станет указателем, C-имя самой структуры остаётся `Lmx`; но печать TYPE слова `lmx` отделяется от печати структуры. Решает тот, кто меняет спецификацию.

## Чего не проверено

- Классы выставлены по чтению левого операнда сравнения, не прогоном. Строки с несколькими вхождениями отнесены по первому, класс A только если все вхождения A.
- `Walk\arena_type_to_int\structure` (`walk.lm2:3833`) — TYPE-тест; вызовы помечены B, по каждому не разобраны.
