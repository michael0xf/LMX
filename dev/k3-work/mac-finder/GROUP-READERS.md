# Читатели группы типа (`int: a := 1, b`, `@char: x y`, `T: a b`, `[]int: …`) в ядре

Запрос: examples (по поручению opus). Файл лежит в моей папке, а не в `dev/k3-work/examples/`: правило папок не даёт писать в чужую. Не коммитил и не публиковал (`k3_share` не вызывал), как просили.

Снимок: main (`git pull` — «Already up to date»), `lmx-dev/kernel-3/kernel/*.lm2`. Метод: grep по признакам группы (`declaring`, `declared`, `coloned`, `head`, `headed`, `block_declares`, `named`, `declarers`, `colon_headed`, `is_data`), затем чтение предикатов ключевых методов. Строки в таблице — первая строка метода в списке совпадений; «× N» — число совпадений в этом методе.

Ограничения: `query_catalogue` не запускал (раньше он отвечал `no producer`; mac-sonnet сообщил о работе после `catalogue_build` — не проверено). Таблица по методам, не по каждой строке. Всего методов со срабатываниями — 159 (`/private/tmp/claude-501/s/794817755843/scratchpad/methods.json`).

## 1. Предикаты, которые определяют группу (что они принимают за данность)

| файл:строка | метод | что проверяет | что принимает за данность |
|---|---|---|---|
| builder.lm2:1013 | `arena_name_to_int\coloned` | имя — `:`-начатые символы (но не `::`, не `:=`) или Structure, чья первая часть — такое имя | группа записывается ведущим двоеточием: `int:` / `:int` |
| builder.lm2:942 | `arena_slot_to_int\declaring` | слот — Structure, и её имя `coloned` | голова группы — отдельное поле (Frame) с именем, в котором есть двоеточие |
| builder.lm2:1055 | `arena_name_to_ref_lmx\head` | TYPE — хвост имени после двоеточия (`int:` → `int`) | имя головы несёт тип; у `[]int:` тип — `[]int` |
| builder.lm2:1006 | `arena_name_to_int` | разбор имени | имя — либо символьная строка, либо Structure из частей |
| walk.lm2:2642 | `declaring` (walk) | поднимается по цепочке одноэлементных Frame, пока ячейка — Frame с этим именем; возвращает TYPE головы | группа вложена в одноэлементный Frame; поднимаясь, находим голову |
| walk.lm2:4355 | `block_declares` (walk) | то же подъём, и говорит, объявляет ли блок | тот же подъём |
| walk.lm2:3416 | `headed` (walk) | то же подъём через `Graph\cell_asked` (имя и вид ячейки) | вид ячейки: Frame; поле `asked\name` совпадает с адресом |
| walk.lm2:7336 | `declaring` (walk, для метки) | `classify` метки даёт описание TYPE; дальше проходит ячейки Frame | ячейки Frame — объявленные имена, их TYPE берётся из описания |
| unit.lm2:1513 | `declaring` (unit) | то же подъём, что walk.lm2:2642 | тот же подъём |
| unit.lm2:983 | `declares` (unit) | имя в списке ключевых слов (`return const required dynamic immutable independent uninit import`) или `classify` головы | ключевые слова не являются группой TYPE |
| graph.lm2:92, 118 | `cell_asked` | `head_known` по `arena_place_named_declared` → вид `Printer\field\declaration` | ячейка с объявленным именем — declaration |
| reader.lm2:1267, 1638 | `state_level_first_to_int`, `state_at_stop_to_int` | флаг `declared` у открытого списка тела | после двоеточия в тексте идёт тело группы |

## 2. Читатели по файлам

| файл:строка | метод | что читает | что принимает за данность о группе |
|---|---|---|---|
| builder.lm2:156–176 | `arena_structure\settle` | цикл по слотам; для каждого имени вызывает `settled` | одиночное объявление `name :T v` превращается в ОДНУ ячейку под именем; «every other Structure, a group `int: a := 1, b`, stays in its original slot as written» — то есть группа не сворачивается |
| builder.lm2:1182 | `arena_structure_index_status_to_int\settled` | `head` из `arena_structure_index_pair_to_ref_lmx`, `classify` головы, `arena_slots_count_type\value` (1205) | один Frame, одно имя, одна запись; без записи — ветка с Structure по имени (1220–1245) |
| builder.lm2:1254–1255 | то же | `slots[index-1] := record`; `Names\arena_slot_record\rename` | имя связывается с адресом записи; группа с несколькими именами не получает такой связи |
| builder.lm2:1103, 1122, 1169 | `arena_place_declared_to_ref_lmx\head`, `arena_place_named_declared_to_ref_lmx\head_known`, `arena_structure_index_declared_to_ref_lmx` | голова места | место группы имеет один TYPE-голову на Frame |
| builder.lm2:645–711 | `arena_square`, `arena_square_refusal` | квадратная группа в литерале (decimal/floating/signed) | не группа объявления, а литерал TYPE |
| builder.lm2:882–892 | `arena_slots_count_type\value` | `count` (1 / 2 / 3) и `type` | одно значение после имени: `count = 1` или `2` (минус), больше 2 — дерево (возвращает 0) |
| walk.lm2:3052 | `state_places_names_collect` | собирает имена мест группы | имена группы — атомы в теле Frame |
| walk.lm2:3406 | `state_slot_limit_to_int` | граница имён группы (`limit`) | группа ограничена размером Frame |
| walk.lm2:3357 | `state_container_limit_to_int` | граница контейнера | тот же смысл |
| walk.lm2:9104, 9095 | `state_slot_text_to_int` | текст числа → `Literal\arena_type_text_count_negate\written` | одно число в выражении — одна запись |
| walk.lm2:79 совпадений | `state_slot_indent_text_to_int` (главный потребитель) | объявления `name :T v`, группы `T: a b`, блоки; проверки `body_cells = 3`, `declared_status`, `declared_into` (см. walk.lm2:4505–4530) | одиночное объявление имеет три ячейки (голова, имя, значение); групповая форма — отдельная ветка (не разобрал до конца) |
| walk.lm2:1823 | `state_formal` (declared) | голова формала из `arena_place_declared_to_ref_lmx\head` | формал записан как `name :T` или как Frame группы |
| walk.lm2:8930, 4713, 9120, 9276, 9725, 11003 | `declared`, `named`, `grouped`, `declares` (walk) | признаки группы в разборе; имена как атомы | имя группы — атом внутри тела Frame, значение — отдельная запись |
| interpreter.lm2:1187 | `state_slot_to_int\declared` | `head` из `arena_place_declared_to_ref_lmx`; длина ячейки = 3 или 2 | объявление записано одиночным `x :T v` или `x :T`; другие формы — отказ «a declaration of this form is not interpreted yet» (1196, 1224, 1251) |
| interpreter.lm2:345–383 | `state_slot_name_record_to_int\declare` | `frame\declarers[]` — массив объявивших слотов на кадр | одно объявление на позицию имени; группа с несколькими именами регистрирует каждое отдельно (не проверил) |
| interpreter.lm2:1700–1718 | `state_group_same_from_count_to_int` | `Builder\cells\declaration` и `state_block_to_ref_lmx\named` | группа — последовательность одинаковых по виду объявлений; имена — `named` блока |
| interpreter.lm2:1610–1620 | `state_group_label_to_size_t` | `list_place_to_int\cell == declaration`; `state_block_to_ref_lmx\named` | метка группы — имя блока, объявления которого названы |
| interpreter.lm2:1758–1883 | `state_slot_kind_same_position_from_count_to_int`, `state_slot_same_position_from_count_to_int` | `named`, `head`, `declare` | позиционное совпадение объявлений; `head` для метки |
| interpreter.lm2:1927–1946 | `state_frame_method_to_int` | `from\declarers[]` для вызова метода | объявивший слот — ячейка, значение которой вычисляется |
| interpreter.lm2:2067–2090 | `state_group_method_from_count_to_int` | `frame\declarers`, `frame\places`, `frame\unmade` | кадр группы — массив объявивших и места; ячейки без значения (`unmade`) — отдельный учёт |
| interpreter.lm2:95, 160, 219, 926 | `state_name_to_ref_ref\declared_in_graph`, `state_base_step_to_ref_lmx`, `state_from_found_to_int` | поиск по имени в графе | объявленное имя — ячейка графа; значение вычисляется позже (refuse, если названо до вычисления) |
| printer.lm2:324–335 | `state_value\declared` | тип значения — Array символов | печать массива символов группы идёт по элементам, как строка |
| printer.lm2:68 | `arena_record_part_to_ref_lmx` | `state_value\declared` | часть записи печатается как объявление |
| writer.lm2:300, 304–312 | `state` (запись) | `colon_headed(cells + at-1)` и роль `declaration` / `assigned` | пишет объявление с двоеточием; значение идёт за именем |
| writer.lm2:436, 460, 664 | `state_form_at_to_ref_char`, `arena_slot_to_int\colon_headed` | ячейка с двоеточием | то же; `colon_headed` — признак, что перед ячейкой голова группы |
| writer.lm2:558, 571 | `state_slot` | `Printer\state_value\declared` | печать значения объявления |
| writer.lm2:620–736 | `state_form`, `form` | роль `declaration` для родителя | объявление — дочерний элемент списка с номером значения |
| writer.lm2:1153, 1231 | `state_cell` | роль `declaration` / `assigned` | одиночные записи печатаются по роли |
| unit_declarations.lm2:82–101 | `arena_holder_out_to_int` | `kind = Printer\field\declaration`; `scalar` | вывод держателя: объявление — отдельная строка |
| unit_declarations.lm2:320–382 | `arena_holder_to_int`, `arena_holder_to_ref_lmx` | `is_method`, `is_prototype_line` | строки модуля; группа — строка с двоеточием |
| unit_declarations.lm2:411–443 | `arena_slot_to_int` | `is_data(cells+at)` | DATA-ячейка — объявление (`is_data`); группы в DATA учитываются как поле |
| unit.lm2:1134 | `groups` (unit) | список групп | группы модуля |
| unit.lm2:1344, 1533 | `declared` (unit) | объявленные имена модуля | имена — атомы |
| unit.lm2:983–1015 | `declares`, `state_holder_key_to_int` и т.д. | ключевые слова и голова | — |
| modifiers.lm2:122–123 | `arena_owner_types_count_found_to_int` | `Types\arena_spelling\system(...)` для имени владельца | TYPE группы — системное имя (`int`, `char`) |
| l1_emit_stmt.lm2:392, 416 | `declared_head`, `declaration_head` | голова объявления для L1 | группа печатается как объявление с головой |
| l1_graph.lm2:230, 246, 346 | `declaration_type`, `declaration_head`, `declaration_name` | тип, голова и имя объявления | одно имя на объявление; группа — несколько имён на голову |
| l1_emit_decl.lm2:220, 683 | `declaration`, `declaration_text` | печать объявления | — |
| l1_headers.lm2:159 | `declared` | объявленные заголовки | — |
| records.lm2:233 | `place_declared_to_ref` | место объявления | — |
| layout.lm2 (`BuilderStep`, `InterpreterFrame`, `ReadList`) | поля | `declarers`, `declared` | поля кадра и списка, не читатели |
| tool.lm2 (7 совпадений) | `arena_recipe_sources_program_product` | рецепт сборки | не читатель группы; совпадение по слову |
| parser_service.lm2:176 | `headed` | заголовок службы | не группа TYPE; совпадение по слову |

## 3. Что принимается за данность (по всем читателям)

1. **Голова группы — Frame, имя которого содержит двоеточие** (`coloned`). Имена членов — атомы в теле Frame (walk.lm2:3052 `state_places_names_collect`).
2. **Группа — один Frame с головой; члены — его ячейки.** Подъём через одноэлементные Frame (`declaring`, `block_declares`, `headed`, `declaring` в unit) находит голову, если блок содержит ровно одну ячейку (`length(block) = 1`).
3. **Одиночное объявление `name :T v` — три ячейки** (голова, имя, значение). Интерпретатор (interpreter.lm2:1187) и walk (walk.lm2:4505–4530) проверяют длину 3 или 2.
4. **Группа не сворачивается в одну ячейку.** builder.lm2:156–160 прямо говорит: «a group `int: a := 1, b`, stays in its original slot as written». Значит, читатели групп должны понимать несколько имён в одной ячейке Frame.
5. **Значения — отдельные записи**, каждая с собственным адресом. Имя связывается с адресом записи (builder.lm2:1255 `arena_slot_record\rename` → names.lm2:274–277). Для групп этого связывания нет — имена группы идут через `address → name` (interpreter.lm2:1718, 1758 `named`).
6. **Каждое имя — отдельное место** (interpreter.lm2:345 `declare`, `frame\declarers[]` — массив на кадр по позициям).
7. **Ведущее двоеточие — признак группы в тексте** (writer.lm2:300, 436, 460 `colon_headed`). Печать использует тот же признак.

## 4. Чего не покрыл

- Не разобрал построчно `state_slot_indent_text_to_int` (79 совпадений в walk) и `state_slot_out_to_int` (17), `state_slot_text_to_int` (17), `state_owner_leaf_text_to_int` (10): там много разных веток.
- Не разбирал `reader.lm2` внутри `state_at_stop_to_int` (19) — это разбор текста, не группа TYPE в ядре.
- `query_catalogue` (callers/callees) не проверял; список — по grep, поэтому косвенные вызовы через другие имена могли выпасть.
- `tests/`, `tools/` и `docs/spec/` не обходил.
- `graph_tool.lm2`, `graph_transfer.lm2`, `ownership.lm2`, `lower_text.lm2`, `types.lm2`: по словам `declar|coloned|headed` совпадения есть только в комментариях (`graph_tool.lm2:2030, 2062`; `lower_text.lm2:4`; `types.lm2:583, 1193, 1784, 1806`), читателей группы в коде нет. `graph_transfer.lm2` и `ownership.lm2` таких слов не содержат.
