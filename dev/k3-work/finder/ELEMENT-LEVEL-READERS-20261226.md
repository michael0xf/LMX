# ELEMENT-LEVEL-READERS-20261226 (finder, для coder, 222)

Опись читателей элемента Array на join221 (worktree C:/Nyasha_Planet/worktrees/join221/lmx-dev/kernel-3/kernel): arrays.lm2, interpreter.lm2, walk.lm2, unit.lm2, writer.lm2, admission.lm2, graph_transfer.lm2, native_rows.lm2, l1_emit_expr.lm2 (satisfies и native_thunks в копии нет или без совпадений).

**Статус: это указатель-список кандидатов, не проверенная классификация.** Каждая строка — совпадение с одним из искомых имён (поиск по тексту), метод определён по отступам (группа и подблок). Колонка «что делает» — сама строка кода, а не разбор тела метода. Колонка «увидит ли разницу» — «не знаю» везде, пока тело метода не прочитано. Слово `levels` в 114 строках чаще всего относится к уровням построителя графа, а не к уровню указателя элемента; такие строки помечены «шум вероятен».

Категории «что читает» назначены по имени, которое совпало: `pointer test` = Walk\arena_type_to_int\pointer (уровень указателя TYPE); `element TYPE` = state_type_to_ref_lmx\element; `item bytes` = Types\item\bytes (размер); `Types item pointer` = Types\arena_item\pointer; `Arrays dense` = Arrays\arena_description\dense; `structure test` = Walk\arena_type_to_int\structure; `instances` / `levels_axes` / `instances_axes` — экземпляры и оси структуры; `held by value` — текст «held by value».

| файл:строка | группа \ метод | что читает | что делает (строка кода) | увидит ли разницу, если элемент `[]Model` станет без уровня указателя |
|---|---|---|---|---|
| arrays.lm2:98 | arena_description_parent_count_source \ create | размер элемента в байтах | `item_size := Types\item\bytes(target)` | не знаю |
| arrays.lm2:137 | arena_destination_source \ assign | размер элемента в байтах | `item_size :size_t Types\item\bytes(target)` | не знаю |
| arrays.lm2:209 | arena_item_count \ reserve | размер элемента в байтах | `size_t: item_size := Types\item\bytes(target), old_capacity := 0U` | не знаю |
| arrays.lm2:309 | offset_levels_axes_to_ref_lmx \ - | уровни (вложенность/оси) | `offset_levels_axes_to_ref_lmx:` | не знаю (шум вероятен) |
| arrays.lm2:310 | offset_levels_axes_to_ref_lmx \ - | уровни (вложенность/оси) | `size_t: offset levels` | не знаю (шум вероятен) |
| arrays.lm2:325 | offset_levels_axes_to_ref_lmx \ computed | уровни (вложенность/оси) | `return: Arrays\offset_levels_axes_count_to_ref_lmx\array(offset levels axes count)` | не знаю (шум вероятен) |
| arrays.lm2:338 | local_cell \ - | уровни (вложенность/оси) | `levels :size_t` | не знаю (шум вероятен) |
| arrays.lm2:346 | local_cell \ new | уровни (вложенность/оси) | `if: type != 0 && levels != 0U` | не знаю (шум вероятен) |
| arrays.lm2:347 | local_cell \ new | уровни (вложенность/оси) | `type := Builder\arena_type_count\pointers(arena type levels 0)` | не знаю (шум вероятен) |
| arrays.lm2:372 | structure_instances_axes_count_to_ref_lmx \ - | экземпляры/оси структуры | `structure_instances_axes_count_to_ref_lmx:` | не знаю |
| arrays.lm2:381 | structure_instances_axes_count_to_ref_lmx \ array | уровень/оси структуры | `made :@KernelLmx Arrays\structure_levels_axes_count_to_ref_lmx\array(structure := structure, levels := 1U, axes := axes, count := count)` | не знаю |
| arrays.lm2:400 | structure_instances_axes_count_to_ref_lmx \ array | размер элемента в байтах | `if: Types\item\bytes(kind) = 0U` | не знаю |
| arrays.lm2:433 | structure_fields_destination_source_to_int \ copy | размер элемента в байтах | `bytes :size_t Types\item\bytes(kind)` | не знаю |
| arrays.lm2:510 | duplicate_fields_owner_to_ref_lmx \ made | размер элемента в байтах | `if: Types\item\bytes(kind) != 0U` | не знаю |
| arrays.lm2:666 | elements_destination_source_to_int \ - | экземпляры структуры | `instances :int` | не знаю |
| arrays.lm2:685 | elements_destination_source_to_int \ copy | экземпляры структуры | `if: instances != 0` | не знаю |
| arrays.lm2:699 | elements_destination_source_to_int \ copy | element TYPE/shape | `element :@KernelLmx Arrays\arena_description\dense(arena Records\value\type_of((cast: (@byte) destination)))` | не знаю |
| arrays.lm2:703 | elements_destination_source_to_int \ copy | размер элемента в байтах | `Memory\destination_source_count\copy((cast: (@byte) destination\storage) (cast: (@byte) source\storage) count * Types\item\bytes(element))` | не знаю |
| arrays.lm2:716 | structure_levels_axes_count_to_ref_lmx \ - | уровень/оси структуры | `structure_levels_axes_count_to_ref_lmx:` | не знаю |
| arrays.lm2:718 | structure_levels_axes_count_to_ref_lmx \ - | уровни (вложенность/оси) | `levels :size_t` | не знаю (шум вероятен) |
| arrays.lm2:733 | structure_levels_axes_count_to_ref_lmx \ array | уровни (вложенность/оси) | `while: depth < levels` | не знаю (шум вероятен) |
| arrays.lm2:734 | structure_levels_axes_count_to_ref_lmx \ array | уровень указателя элемента | `element := Types\arena_item\pointer(arena element)` | не знаю |
| arrays.lm2:743 | offset_levels_axes_count_to_ref_lmx \ - | уровни (вложенность/оси) | `offset_levels_axes_count_to_ref_lmx:` | не знаю (шум вероятен) |
| arrays.lm2:744 | offset_levels_axes_count_to_ref_lmx \ - | уровни (вложенность/оси) | `size_t: offset levels` | не знаю (шум вероятен) |
| arrays.lm2:760 | offset_levels_axes_count_to_ref_lmx \ array | уровни (вложенность/оси) | `while: depth < levels` | не знаю (шум вероятен) |
| arrays.lm2:761 | offset_levels_axes_count_to_ref_lmx \ array | уровень указателя элемента | `element := Types\arena_item\pointer(arena element)` | не знаю |
| interpreter.lm2:219 | state_position_to_int \ from_caller | TYPE элемента массива | `array :int (cast: (int) (Interpreter\state_type_to_ref_lmx\element(state type) != 0))` | не знаю |
| interpreter.lm2:300 | state_group_label_declaring_to_int \ chosen | TYPE элемента массива | `if: link\writable = 0 && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) aimed@))) != 0` | не знаю |
| interpreter.lm2:1231 | state_type_to_size_t \ spanned | размер элемента в байтах | `return: Types\item\bytes(type)` | не знаю |
| interpreter.lm2:1301 | state_owner_name_offset_type_to_int \ field | размер элемента в байтах | `bytes := Types\item\bytes(kind)` | не знаю |
| interpreter.lm2:1324 | state_entry_to_ref_lmx \ typed | уровни (вложенность/оси) | `if: kind = 0 \|\| entry\member_flag = 0 \|\| entry\levels = 0U` | не знаю (шум вероятен) |
| interpreter.lm2:1326 | state_entry_to_ref_lmx \ typed | уровни (вложенность/оси) | `return: Builder\arena_type_count\pointers(arena kind entry\levels 0)` | не знаю (шум вероятен) |
| interpreter.lm2:1756 | state_slot_type_name_to_int \ bare | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) != 0` | не знаю |
| interpreter.lm2:1777 | state_slot_type_name_to_int \ bare | экземпляры структуры | `record := (cast: (@byte) Interpreter\state_type_model_count_to_ref_lmx\instances(state type model many))` | не знаю |
| interpreter.lm2:1782 | state_slot_type_name_to_int \ bare | TYPE элемента массива | `if: record = 0 && Interpreter\state_type_to_ref_lmx\element(state type) != 0` | не знаю |
| interpreter.lm2:1816 | state_slot_name_record_to_int \ declare | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(held)) != 0` | не знаю |
| interpreter.lm2:1822 | state_slot_name_record_to_int \ declare | размер элемента в байтах | `span :size_t Types\item\bytes(Records\value\type_of(held))` | не знаю |
| interpreter.lm2:1841 | state_slot_name_record_to_int \ declare | уровни (вложенность/оси) | `levels :@int (cast: (@int) Memory\count_size\allocate(frame\used * 2U, sizeof(int)))` | не знаю (шум вероятен) |
| interpreter.lm2:1843 | state_slot_name_record_to_int \ declare | уровни (вложенность/оси) | `if: wider = 0 \|\| more = 0 \|\| marks = 0 \|\| levels = 0 \|\| opened = 0` | не знаю (шум вероятен) |
| interpreter.lm2:1847 | state_slot_name_record_to_int \ declare | уровни (вложенность/оси) | `Memory\address\free(levels)` | не знаю (шум вероятен) |
| interpreter.lm2:1855 | state_slot_name_record_to_int \ declare | уровни (вложенность/оси) | `levels[at] := frame\level[at]` | не знаю (шум вероятен) |
| interpreter.lm2:1861 | state_slot_name_record_to_int \ declare | уровни (вложенность/оси) | `frame\level := levels` | не знаю (шум вероятен) |
| interpreter.lm2:2145 | state_type_to_int \ slots | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state array) != Types\arena_to_ref_lmx\pointer(state\arena)` | не знаю |
| interpreter.lm2:2175 | state_type_to_int \ stepping | размер элемента в байтах | `return: (cast: (int) (Static\arena_type_to_int\scalar(state\arena type) != 0 && Types\item\bytes(type) != 0U))` | не знаю |
| interpreter.lm2:2263 | state_type_type_to_int \ passes | TYPE элемента массива | `if: wanted_array != 0 && given_array != 0 && Interpreter\state_type_to_ref_lmx\element(state wanted_array) = Interpreter\state_type_to_ref_lmx\elem...` | не знаю |
| interpreter.lm2:2671 | state_slot_to_ref_lmx \ of_element | TYPE элемента массива | `kind :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state place_type)` | не знаю |
| interpreter.lm2:2765 | state_type_record_value_to_int \ loaded | размер элемента в байтах | `Memory\destination_source_count\copy((cast: (@byte) (shelf + 1)) record Types\item\bytes(type))` | не знаю |
| interpreter.lm2:2783 | state_type_record_value_to_int \ stored | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\behind(state type) != 0 && Interpreter\state_type_to_ref_lmx\element(state value\type) != 0` | не знаю |
| interpreter.lm2:2847 | state_type_record_value_to_int \ stored | размер элемента в байтах | `width :size_t Types\item\bytes(type)` | не знаю |
| interpreter.lm2:2918 | state_type_slot_result_to_int \ celled | размер элемента в байтах | `if: pointee = 0 \|\| Types\item\bytes(pointee) = 0U` | не знаю |
| interpreter.lm2:2924 | state_type_slot_result_to_int \ celled | размер элемента в байтах | `base :@byte Arena\arena_count_alignment\allocate(arena before + Types\item\bytes(pointee) before)` | не знаю |
| interpreter.lm2:2927 | state_type_slot_result_to_int \ celled | размер элемента в байтах | `Memory\destination_value_count\fill(base 0 before + Types\item\bytes(pointee))` | не знаю |
| interpreter.lm2:2964 | state_type_slot_object_to_int \ given | TYPE элемента массива | `if: state\aimed_type = 0 && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(state\target)) != 0` | не знаю |
| interpreter.lm2:2973 | state_type_slot_object_to_int \ given | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state answer\type) != 0` | не знаю |
| interpreter.lm2:2976 | state_type_slot_object_to_int \ given | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) = Literal\arena_spelled\system(arena "char") && Interpreter\state_type_to_int\pointered(s...` | не знаю |
| interpreter.lm2:2983 | state_type_slot_object_to_int \ given | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(source)) != Interpreter\state_type_to_ref_lmx\element(state type)` | не знаю |
| interpreter.lm2:3036 | state_type_to_ref_lmx \ element | element TYPE/shape | `return: Arrays\arena_description\dense(state\arena type)` | не знаю |
| interpreter.lm2:3075 | state_type_model_count_to_ref_lmx \ instances | экземпляры структуры | `instances:` | не знаю |
| interpreter.lm2:3080 | state_type_model_count_to_ref_lmx \ instances | уровень указателя элемента | `pointed :@KernelLmx Types\arena_item\pointer(arena element)` | не знаю |
| interpreter.lm2:3132 | state_model_parent_to_ref_lmx \ cloned | размер элемента в байтах | `if: Types\item\bytes(kind) = 0U` | не знаю |
| interpreter.lm2:3154 | state_record_to_int \ instanced | TYPE элемента массива | `of_slot :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(record))` | не знаю |
| interpreter.lm2:3197 | state_type_source_count_to_ref_byte \ filled | TYPE элемента массива | `element :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state type)` | не знаю |
| interpreter.lm2:3209 | state_type_source_count_to_ref_byte \ filled | размер элемента в байтах | `width :size_t Types\item\bytes(element)` | не знаю |
| interpreter.lm2:3239 | state_type_slot_to_int \ listed | TYPE элемента массива | `element :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state type)` | не знаю |
| interpreter.lm2:3247 | state_type_slot_to_int \ listed | размер элемента в байтах | `width :size_t Types\item\bytes(element)` | не знаю |
| interpreter.lm2:3278 | state_type_model_slot_to_int \ listed | экземпляры структуры | `made :@KernelLmx Interpreter\state_type_model_count_to_ref_lmx\instances(state type model count)` | не знаю |
| interpreter.lm2:3377 | state_destination_source_to_int \ assigned | TYPE элемента массива | `element :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state kind)` | не знаю |
| interpreter.lm2:3378 | state_destination_source_to_int \ assigned | TYPE элемента массива | `from_element :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(source))` | не знаю |
| interpreter.lm2:3426 | state_destination_source_to_int \ assigned | размер элемента в байтах | `read :int Interpreter\state_type_record_value_to_int\loaded(state from_element taken + one * Types\item\bytes(from_element) state\answer)` | не знаю |
| interpreter.lm2:3440 | state_destination_source_to_int \ assigned | размер элемента в байтах | `stored :int Interpreter\state_type_record_value_to_int\stored(state element put_to + one * Types\item\bytes(element) state\answer)` | не знаю |
| interpreter.lm2:3446 | state_destination_source_to_int \ assigned | размер элемента в байтах | `Memory\destination_source_count\move(into\storage from\storage count * Types\item\bytes(element))` | не знаю |
| interpreter.lm2:3553 | state_type_value_to_ref_byte_handed \ place | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) = 0` | не знаю |
| interpreter.lm2:3559 | state_type_value_to_ref_byte_handed \ place | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) = Literal\arena_spelled\system(arena "char") && Interpreter\state_type_to_int\pointered(s...` | не знаю |
| interpreter.lm2:3564 | state_type_value_to_ref_byte_handed \ place | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\behind(state type) != 0 && Interpreter\state_type_to_ref_lmx\element(state value\type) != 0` | не знаю |
| interpreter.lm2:3567 | state_type_value_to_ref_byte_handed \ place | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state value\type) != 0` | не знаю |
| interpreter.lm2:3569 | state_type_value_to_ref_byte_handed \ place | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) != 0` | не знаю |
| interpreter.lm2:3570 | state_type_value_to_ref_byte_handed \ place | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) != Interpreter\state_type_to_ref_lmx\element(state value\type)` | не знаю |
| interpreter.lm2:3789 | state_slot_to_ref_byte \ arrayed | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) found@))) = 0` | не знаю |
| interpreter.lm2:4313 | state_slot_to_int \ element | TYPE элемента массива | `kind :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(record))` | не знаю |
| interpreter.lm2:4422 | state_slot_to_int \ element | размер элемента в байтах | `state\target := base + offset * Types\item\bytes(kind)` | не знаю |
| interpreter.lm2:4530 | state_slot_to_int \ statement | TYPE элемента массива | `if: its_kind != 0 && Interpreter\state_type_to_ref_lmx\element(state its_kind) != 0` | не знаю |
| interpreter.lm2:5197 | state_slot_to_int \ sized | TYPE элемента массива | `if: arrayed_type != 0 && Interpreter\state_type_to_ref_lmx\element(state arrayed_type) = 0` | не знаю |
| interpreter.lm2:5211 | state_slot_to_int \ sized | TYPE элемента массива | `kind := Interpreter\state_type_to_ref_lmx\element(state arrayed_type)` | не знаю |
| interpreter.lm2:5223 | state_slot_to_int \ sized | размер элемента в байтах | `width := Types\item\bytes(kind)` | не знаю |
| interpreter.lm2:5348 | state_slot_to_int \ sized_expression | размер элемента в байтах | `width := Types\item\bytes(taken)` | не знаю |
| interpreter.lm2:5505 | state_slot_to_int \ declared_of | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) != 0` | не знаю |
| interpreter.lm2:5556 | state_slot_to_int \ declared_of | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) != 0` | не знаю |
| interpreter.lm2:5686 | state_slot_to_int \ targeted | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state of) != 0` | не знаю |
| interpreter.lm2:6012 | state_slot_to_int \ grouped | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state of_record) != 0 && Interpreter\state_type_to_ref_lmx\element(state (held + at)\type) != 0` | не знаю |
| interpreter.lm2:6015 | state_slot_to_int \ grouped | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state of_record) != 0` | не знаю |
| interpreter.lm2:6017 | state_slot_to_int \ grouped | TYPE элемента массива | `each :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state of_record)` | не знаю |
| interpreter.lm2:6019 | state_slot_to_int \ grouped | размер элемента в байтах | `width :size_t Types\item\bytes(each)` | не знаю |
| interpreter.lm2:6106 | state_slot_to_int \ assigned | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state came_now\type) != 0` | не знаю |
| interpreter.lm2:6111 | state_slot_to_int \ assigned | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state of_record) != 0` | не знаю |
| interpreter.lm2:6128 | state_slot_to_int \ assigned | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state came\type) != 0` | не знаю |
| interpreter.lm2:6136 | state_slot_to_int \ assigned | TYPE элемента массива | `each :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state of_record)` | не знаю |
| interpreter.lm2:6138 | state_slot_to_int \ assigned | размер элемента в байтах | `width :size_t Types\item\bytes(each)` | не знаю |
| interpreter.lm2:6307 | state_slot_to_int \ eached | TYPE элемента массива | `if: declared_there != 0 && declared_there@ != 0 && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) declared_th...` | не знаю |
| interpreter.lm2:6313 | state_slot_to_int \ eached | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state state\answer\type) = 0` | не знаю |
| interpreter.lm2:6316 | state_slot_to_int \ eached | TYPE элемента массива | `each_kind :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(source))` | не знаю |
| interpreter.lm2:6333 | state_slot_to_int \ eached | размер элемента в байтах | `flow := Interpreter\state_type_record_value_to_int\loaded(state each_kind base + at * Types\item\bytes(each_kind) state\answer)` | не знаю |
| interpreter.lm2:6437 | state_slot_to_int \ answered | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) != 0` | не знаю |
| interpreter.lm2:6469 | state_slot_to_int \ answered | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\behind(state type) != 0 && Interpreter\state_type_to_ref_lmx\element(state result\type) != 0` | не знаю |
| interpreter.lm2:7159 | state_group_same_from_count_to_int \ described | TYPE элемента массива | `if: state\frame\type = 0 \|\| (Types\arena_type_to_int\bigint_cell(arena state\frame\type) = 0 && Interpreter\state_type_to_ref_lmx\element(state s...` | не знаю |
| interpreter.lm2:7376 | state_type_value_to_int_route \ none | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) != 0` | не знаю |
| interpreter.lm2:7547 | state_slot_same_position_from_count_to_int \ filled | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state type) != 0` | не знаю |
| interpreter.lm2:7934 | state_group_position_to_ref_lmx \ input_array | TYPE элемента массива | `if: type = 0 \|\| Interpreter\state_type_to_ref_lmx\element(state type) = 0` | не знаю |
| interpreter.lm2:8247 | state_group_method_to_int \ started | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state sourced_type) != 0` | не знаю |
| interpreter.lm2:8267 | state_group_method_to_int \ started | TYPE элемента массива | `if: Interpreter\state_type_to_ref_lmx\element(state of) = 0` | не знаю |
| interpreter.lm2:8271 | state_group_method_to_int \ started | TYPE элемента массива | `if: shared = 0 && Interpreter\state_type_to_ref_lmx\element(state of) = 0` | не знаю |
| interpreter.lm2:8548 | state_group_method_head_to_int \ below | TYPE элемента массива | `if: label != 0 && Printer\arena_place\field(arena cells + at) = Printer\field\record && Interpreter\state_type_to_ref_lmx\element(state Records\val...` | не знаю |
| interpreter.lm2:9129 | arena_group_method_arguments_result_rule_to_int \ run | TYPE элемента массива | `if: given@ != 0 && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) given@))) != 0` | не знаю |
| walk.lm2:142 | state_to_int \ release | уровни (вложенность/оси) | `Builder\levels_to_int\close(state\levels)` | не знаю (шум вероятен) |
| walk.lm2:694 | state_copy_source_to_int \ imported | уровни (вложенность/оси) | `if: state\levels = 0` | не знаю (шум вероятен) |
| walk.lm2:695 | state_copy_source_to_int \ imported | уровни (вложенность/оси) | `state\levels := Builder\arena_to_ref_levels\open(state\arena)` | не знаю (шум вероятен) |
| walk.lm2:697 | state_copy_source_to_int \ imported | уровни (вложенность/оси) | `source :@KernelLmx Builder\arena_operand_owner_to_ref_lmx\source(arena here given + k state\levels @told)` | не знаю (шум вероятен) |
| walk.lm2:1233 | state_holder_cell_to_int \ listed | размер элемента в байтах | `if: Printer\arena_place\field(arena given_here) = Printer\field\record && Types\item\bytes(Records\value\type_of((cast: (@byte) given_here[0]))) != 0U` | не знаю |
| walk.lm2:1393 | state_structure_name_to_ref_byte \ ready | размер элемента в байтах | `if: Types\item\bytes(Records\value\type_of(held)) != 0U` | не знаю |
| walk.lm2:1407 | state_type_to_int \ bare | уровень указателя TYPE | `while: current != 0 && Walk\arena_type_to_int\pointer(arena current) != 0` | не знаю |
| walk.lm2:1410 | state_type_to_int \ bare | TYPE элемента как Structure | `if: depth = 0U \|\| current = 0 \|\| Walk\arena_type_to_int\structure(arena current) = 0` | не знаю |
| walk.lm2:1741 | state_model_to_ref_lmx \ of_type | уровень указателя TYPE | `if: type = 0 \|\| Walk\arena_type_to_int\pointer(arena type) = 0` | не знаю |
| walk.lm2:1744 | state_model_to_ref_lmx \ of_type | уровень указателя TYPE | `if: target = 0 \|\| Walk\arena_type_to_int\pointer(arena target) != 0 \|\| Walk\state_type_to_int\bare(state type) = 0` | не знаю |
| walk.lm2:1792 | state_element_to_ref_lmx \ model | уровень указателя TYPE | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_one) = 0` | не знаю |
| walk.lm2:1872 | state_source_text_to_int \ written | вид «held by value» | `return: Walk\state_form_to_int\note(state "a copy into an element of an Array of Structures held by value takes a declared Structure or another ele...` | не знаю |
| walk.lm2:1875 | state_source_text_to_int \ written | вид «held by value» | `return: Walk\state_form_to_int\note(state "a copy into an element of an Array of Structures held by value from another Model" 0)` | не знаю |
| walk.lm2:1951 | state_array_lengths_to_int \ admits | уровень указателя TYPE | `while: to_element != 0 && from_element != 0 && Walk\arena_type_to_int\pointer(arena to_element) != 0 && Walk\arena_type_to_int\pointer(arena from_e...` | не знаю |
| walk.lm2:1955 | state_array_lengths_to_int \ admits | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena to_element) != 0 \|\| Walk\arena_type_to_int\pointer(arena from_element) != 0` | не знаю |
| walk.lm2:1957 | state_array_lengths_to_int \ admits | TYPE элемента как Structure | `if: Walk\arena_type_to_int\structure(arena to_element) != 0 && Walk\arena_type_to_int\structure(arena from_element) != 0` | не знаю |
| walk.lm2:2099 | state_array_convert_to_int \ converts | уровень указателя TYPE | `if: to_element = 0 \|\| from_element = 0 \|\| Walk\arena_type_to_int\pointer(arena to_element) != 0 \|\| Walk\arena_type_to_int\pointer(arena from_...` | не знаю |
| walk.lm2:2270 | state_array_list_to_int \ assigned | уровень указателя TYPE | `if: element = 0 \|\| shape = 0 \|\| Walk\arena_type_to_int\pointer(arena element) != 0 \|\| Walk\arena_type_to_int\structure(arena element) != 0 \|...` | не знаю |
| walk.lm2:2349 | state_array_fill_to_int \ held | уровень указателя TYPE | `if: element = 0 \|\| Walk\arena_type_to_int\pointer(arena element) != 0 \|\| Walk\arena_type_to_int\structure(arena element) != 0 \|\| Types\arena_...` | не знаю |
| walk.lm2:2404 | state_array_scalar_to_int \ written | уровень указателя TYPE | `if: Walk\arena_type_to_int\array(arena found) = 0 && Walk\arena_type_to_int\pointer(arena found) = 0 && Types\arena_type_to_ref_lmx\system_name(are...` | не знаю |
| walk.lm2:2431 | state_array_scalar_to_int \ valued | уровень указателя TYPE | `if: shown\type != 0 && Walk\arena_type_to_int\array(arena shown\type) = 0 && Walk\arena_type_to_int\pointer(arena shown\type) = 0 && Types\arena_ty...` | не знаю |
| walk.lm2:2467 | state_held_field_copy_to_int \ assigned | уровень указателя TYPE | `if: met\hits != 1 \|\| met\type = 0 \|\| Walk\arena_type_to_int\array(arena met\type) = 0 \|\| Walk\arena_type_to_int\pointer(arena met\type) != 0` | не знаю |
| walk.lm2:2553 | state_array_text_to_int \ copied | уровень указателя TYPE | `if: left_type != 0 && Walk\arena_type_to_int\array(arena left_type) != 0 && Walk\arena_type_to_int\pointer(arena left_type) = 0 && Walk\state_array...` | не знаю |
| walk.lm2:2555 | state_array_text_to_int \ copied | уровень указателя TYPE | `if: left_type != 0 && Walk\arena_type_to_int\array(arena left_type) != 0 && Walk\arena_type_to_int\pointer(arena left_type) = 0 && Printer\arena_pl...` | не знаю |
| walk.lm2:2570 | state_array_text_to_int \ copied | уровень указателя TYPE | `if: into != 0 && (Walk\arena_type_to_int\array(arena into) != 0 \|\| Walk\arena_type_to_int\pointer(arena into) != 0)` | не знаю |
| walk.lm2:2572 | state_array_text_to_int \ copied | уровень указателя TYPE | `if: into != 0 && Walk\arena_type_to_int\pointer(arena into) != 0` | не знаю |
| walk.lm2:2576 | state_array_text_to_int \ copied | уровень указателя TYPE | `if: into = 0 \|\| from = 0 \|\| Walk\arena_type_to_int\array(arena into) = 0 \|\| Walk\arena_type_to_int\array(arena from) = 0 \|\| Walk\arena_type...` | не знаю |
| walk.lm2:2581 | state_array_text_to_int \ copied | экземпляры структуры | `instances :int 0` | не знаю |
| walk.lm2:2582 | state_array_text_to_int \ copied | уровень указателя TYPE | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_one) = 0` | не знаю |
| walk.lm2:2583 | state_array_text_to_int \ copied | экземпляры структуры | `instances := 1` | не знаю |
| walk.lm2:2622 | state_array_text_to_int \ copied | экземпляры структуры | `if: instances = 0 && admitted = 0 && Walk\state_array_lengths_to_int\written(state into from) != 0` | не знаю |
| walk.lm2:2655 | state_array_text_to_int \ copied | экземпляры структуры | `if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 \|\| LowerOut\text_word_to_int\add(text "(lm_into") != 0 \|\| LowerOut\text_number_to...` | не знаю |
| walk.lm2:2675 | state_array_text_to_int \ copied | экземпляры структуры | `if: LowerOut\text_word_to_int\add(text ", ") != 0 \|\| LowerOut\text_number_to_int\write(text (cast: (size_t) instances)) != 0 \|\| LowerOut\text_w...` | не знаю |
| walk.lm2:2737 | state_through_text_to_int \ written | уровень указателя TYPE | `if: Printer\arena_place\field(arena met\cell) = Printer\field\record && Walk\arena_type_to_int\pointer(arena met\type) != 0` | не знаю |
| walk.lm2:2878 | state_through_fields_text_to_int \ written | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena met\type) != 0` | не знаю |
| walk.lm2:2944 | state_through_to_int \ pointer | уровень указателя TYPE | `if: held_type != 0 && Walk\arena_type_to_int\pointer(arena held_type) != 0 && Walk\state_to_int\find(state) = 0` | не знаю |
| walk.lm2:3294 | state_many_size_text_to_int \ held | уровень указателя TYPE | `if: Walk\arena_type_to_int\array(arena place_type) != 0 && Walk\arena_type_to_int\pointer(arena place_type) = 0` | не знаю |
| walk.lm2:3297 | state_many_size_text_to_int \ held | уровень указателя TYPE | `if: element != 0 && Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(arena element) = 0` | не знаю |
| walk.lm2:3412 | state_many_size_text_to_int \ held | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| walk.lm2:3413 | state_many_size_text_to_int \ held | уровень указателя TYPE | `while: base != 0 && Walk\arena_type_to_int\pointer(arena base) != 0` | не знаю |
| walk.lm2:3415 | state_many_size_text_to_int \ held | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| walk.lm2:3420 | state_many_size_text_to_int \ held | уровни (вложенность/оси) | `if: word = 0 && levels = 0U && base != Types\arena_to_ref_lmx\structure(arena)` | не знаю (шум вероятен) |
| walk.lm2:3430 | state_many_size_text_to_int \ held | уровни (вложенность/оси) | `while: level < levels` | не знаю (шум вероятен) |
| walk.lm2:3780 | state_default_to_ref \ value | уровень указателя TYPE | `if: listed != 0 && Walk\arena_type_to_int\array(arena listed) != 0 && Walk\arena_type_to_int\pointer(arena listed) = 0` | не знаю |
| walk.lm2:4465 | state_array_inputs_text_to_int \ copies | уровень указателя TYPE | `if: listed = 0 \|\| Walk\arena_type_to_int\array(arena listed) = 0 \|\| Walk\arena_type_to_int\pointer(arena listed) != 0` | не знаю |
| walk.lm2:4819 | state_unset_to_int \ arrayed | уровень указателя TYPE | `return: (cast: (int) (kind != 0 && status = 0 && Walk\arena_type_to_int\array(arena kind) != 0 && Walk\arena_type_to_int\pointer(arena kind) = 0))` | не знаю |
| walk.lm2:4908 | state_array_of_to_ref_lmx \ of | уровень указателя TYPE | `if: made != 0 && Walk\arena_type_to_int\array(arena made) != 0 && Walk\arena_type_to_int\pointer(arena made) = 0` | не знаю |
| walk.lm2:4918 | state_array_of_to_ref_lmx \ result | уровень указателя TYPE | `if: described != 0 && Walk\arena_type_to_int\array(arena described) != 0 && Walk\arena_type_to_int\pointer(arena described) = 0` | не знаю |
| walk.lm2:5058 | state_view_to_ref_lmx \ classify | уровень указателя TYPE | `if: read != 0 && Walk\arena_type_to_int\pointer(arena read) != 0` | не знаю |
| walk.lm2:5103 | state_route_into_to_int \ filling | уровень указателя TYPE | `if: into = 0 \|\| Walk\arena_type_to_int\array(arena into) = 0 \|\| Walk\arena_type_to_int\pointer(arena into) != 0` | не знаю |
| walk.lm2:5223 | state_route_into_to_int \ routed_into | element TYPE/shape | `if: Arrays\arena_description\dense(arena into) = Arrays\arena_description\dense(arena from)` | не знаю |
| walk.lm2:5340 | state_into_value_text_to_int \ c_taken | уровень указателя TYPE | `if: Walk\arena_type_to_int\array(arena into) != 0 && Walk\arena_type_to_int\pointer(arena into) = 0` | не знаю |
| walk.lm2:5511 | state_model_text_to_int \ spelled | уровень указателя TYPE | `while: under != 0 && under != Types\arena_to_ref_lmx\lmx_pointer(state\arena) && Walk\state_model_to_ref_lmx\of_type(state under 0) = 0 && Walk\are...` | не знаю |
| walk.lm2:5903 | state_node_text_to_int \ variant | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena pointed_type) != 0` | не знаю |
| walk.lm2:5904 | state_node_text_to_int \ variant | уровень указателя TYPE | `while: pointed_type != 0 && Walk\arena_type_to_int\pointer(arena pointed_type) != 0` | не знаю |
| walk.lm2:5918 | state_node_text_to_int \ variant | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| walk.lm2:5919 | state_node_text_to_int \ variant | уровень указателя TYPE | `while: element_word = 0 && Walk\arena_type_to_int\pointer(arena element) != 0` | не знаю |
| walk.lm2:5922 | state_node_text_to_int \ variant | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| walk.lm2:5931 | state_node_text_to_int \ variant | уровни (вложенность/оси) | `while: levels > 0U` | не знаю (шум вероятен) |
| walk.lm2:5934 | state_node_text_to_int \ variant | уровни (вложенность/оси) | `levels := levels - 1U` | не знаю (шум вероятен) |
| walk.lm2:6000 | state_group_text_to_int \ chain | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| walk.lm2:6004 | state_group_text_to_int \ chain | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| walk.lm2:6007 | state_group_text_to_int \ chain | уровни (вложенность/оси) | `chained :@@ (cast: (@@) Memory\count_size\allocate(levels + 1U sizeof(size_t)))` | не знаю (шум вероятен) |
| walk.lm2:6012 | state_group_text_to_int \ chain | уровни (вложенность/оси) | `while: filled < levels` | не знаю (шум вероятен) |
| walk.lm2:6017 | state_group_text_to_int \ chain | уровни (вложенность/оси) | `while: levels != 0U` | не знаю (шум вероятен) |
| walk.lm2:6018 | state_group_text_to_int \ chain | уровни (вложенность/оси) | `levels := levels - 1U` | не знаю (шум вероятен) |
| walk.lm2:6019 | state_group_text_to_int \ chain | уровни (вложенность/оси) | `if: Walk\state_node_text_to_int\written(state (cast: (@KernelLmx) chained[levels]) text) != 0` | не знаю (шум вероятен) |
| walk.lm2:6022 | state_group_text_to_int \ chain | уровни (вложенность/оси) | `if: levels != 0U && LowerOut\text_char_to_int\put(text '_') != 0` | не знаю (шум вероятен) |
| walk.lm2:6107 | arena_type_to_ref_lmx \ promoted | размер элемента в байтах | `bytes :size_t Types\item\bytes(type)` | не знаю |
| walk.lm2:6126 | arena_left_right_to_int \ comparable | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena left) != 0 && Walk\arena_type_to_int\pointer(arena right) != 0` | не знаю |
| walk.lm2:6131 | arena_left_right_to_int \ scalars | уровень указателя TYPE | `if: Walk\arena_type_to_int\number(arena left) = 0 && Walk\arena_type_to_int\pointer(arena left) = 0` | не знаю |
| walk.lm2:6133 | arena_left_right_to_int \ scalars | уровень указателя TYPE | `return: (cast: (int) (Walk\arena_type_to_int\number(arena right) != 0 \|\| Walk\arena_type_to_int\pointer(arena right) != 0))` | не знаю |
| walk.lm2:6196 | state_cell_pointer_to_int \ takes | уровень указателя TYPE | `if: cell\integer = 0 \|\| Walk\arena_type_to_int\pointer(arena pointer) = 0` | не знаю |
| walk.lm2:6240 | state_left_right_to_int \ placed | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena left\type) != 0` | не знаю |
| walk.lm2:6271 | state_slot_kind_to_int \ declaring | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| walk.lm2:6274 | state_slot_kind_to_int \ declaring | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| walk.lm2:6280 | state_slot_kind_to_int \ declaring | уровни (вложенность/оси) | `if: levels = 0U && Builder\word\ats(head) = 0U && Walk\lmx_text_to_int\among(head "const context required immutable independent uninit") = 0 && Wal...` | не знаю (шум вероятен) |
| walk.lm2:6284 | state_slot_kind_to_int \ declaring | уровни (вложенность/оси) | `if: levels = 0U && Modifiers\arena_name_to_int\modifier(arena head) != 0` | не знаю (шум вероятен) |
| walk.lm2:6540 | state_places_add \ - | уровни (вложенность/оси) | `levels :size_t` | не знаю (шум вероятен) |
| walk.lm2:6561 | state_places_add \ add | уровни (вложенность/оси) | `target\levels := source\levels` | не знаю (шум вероятен) |
| walk.lm2:6575 | state_places_add \ add | уровни (вложенность/оси) | `slot\levels := levels` | не знаю (шум вероятен) |
| walk.lm2:6624 | state_places_restore \ restore | уровни (вложенность/оси) | `state\want_levels := entry\levels` | не знаю (шум вероятен) |
| walk.lm2:6715 | state_places_names_collect \ collect | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| walk.lm2:6719 | state_places_names_collect \ collect | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| walk.lm2:6726 | state_places_names_collect \ collect | уровни (вложенность/оси) | `if: head != 0 && levels = 0U && Modifiers\arena_name_to_int\modifier(arena head) != 0` | не знаю (шум вероятен) |
| walk.lm2:6739 | state_places_names_collect \ collect | уровни (вложенность/оси) | `if: head != 0 && (levels != 0U \|\| Modifiers\arena_name_to_int\modifier(arena head) = 0)` | не знаю (шум вероятен) |
| walk.lm2:6740 | state_places_names_collect \ collect | уровни (вложенность/оси) | `status_gate :int Walk\state_places_names_add\add(list 2 head here container i field head levels 1 flag_required flag_const flag_context)` | не знаю (шум вероятен) |
| walk.lm2:6749 | state_places_names_collect \ collect | уровни (вложенность/оси) | `status_member :int Walk\state_places_names_add\add(list 3 named cell_at block at 0 head levels 0 flag_required flag_const flag_context)` | не знаю (шум вероятен) |
| walk.lm2:6800 | state_places_names_add \ - | уровни (вложенность/оси) | `levels :size_t` | не знаю (шум вероятен) |
| walk.lm2:6824 | state_places_names_add \ add | уровни (вложенность/оси) | `target\levels := source\levels` | не знаю (шум вероятен) |
| walk.lm2:6841 | state_places_names_add \ add | уровни (вложенность/оси) | `slot\levels := levels` | не знаю (шум вероятен) |
| walk.lm2:6851 | state_places_view_gate \ - | уровни (вложенность/оси) | `levels :size_t` | не знаю (шум вероятен) |
| walk.lm2:6859 | state_places_view_gate \ gate | уровни (вложенность/оси) | `if: levels != 0U` | не знаю (шум вероятен) |
| walk.lm2:6863 | state_places_view_gate \ gate | уровни (вложенность/оси) | `if: (type != 0 && head_status = 0) \|\| levels != 0U` | не знаю (шум вероятен) |
| walk.lm2:6892 | state_places_view_build \ build | уровни (вложенность/оси) | `gate_open := Walk\state_places_view_gate\gate(state entry\head entry\levels)` | не знаю (шум вероятен) |
| walk.lm2:6894 | state_places_view_build \ build | уровни (вложенность/оси) | `status_member :int Walk\state_places_add\add(list entry\name entry\cell entry\owner entry\head entry\flag_required entry\flag_const entry\flag_cont...` | не знаю (шум вероятен) |
| walk.lm2:7105 | state_slot_limit_into_to_int \ headed | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| walk.lm2:7110 | state_slot_limit_into_to_int \ headed | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| walk.lm2:7119 | state_slot_limit_into_to_int \ headed | уровни (вложенность/оси) | `if: levels = 0U && Builder\word\ats(head) = 0U && Walk\lmx_text_to_int\among(head "const context required immutable independent uninit") = 0 && Wal...` | не знаю (шум вероятен) |
| walk.lm2:7123 | state_slot_limit_into_to_int \ headed | уровни (вложенность/оси) | `if: levels = 0U && Modifiers\arena_name_to_int\modifier(arena head) != 0` | не знаю (шум вероятен) |
| walk.lm2:7148 | state_slot_limit_into_to_int \ headed | уровни (вложенность/оси) | `if: levels != 0U` | не знаю (шум вероятен) |
| walk.lm2:7155 | state_slot_limit_into_to_int \ headed | уровни (вложенность/оси) | `if: levels = 0U && Walk\state_door_to_ref_lmx\layout(state head) = 0 && Walk\state_block_to_int\assigned(state head block) = 0 && Walk\state_auto_h...` | не знаю (шум вероятен) |
| walk.lm2:7161 | state_slot_limit_into_to_int \ headed | уровни (вложенность/оси) | `if: levels != 0U` | не знаю (шум вероятен) |
| walk.lm2:7162 | state_slot_limit_into_to_int \ headed | уровни (вложенность/оси) | `type := Builder\arena_type_count\pointers(arena type levels 0)` | не знаю (шум вероятен) |
| walk.lm2:7380 | state_slot_indent_text_to_int \ array_local | уровни (вложенность/оси) | `size_t: levels := 0U, offset := 0U` | не знаю (шум вероятен) |
| walk.lm2:7386 | state_slot_indent_text_to_int \ array_local | уровни (вложенность/оси) | `levels += 1U` | не знаю (шум вероятен) |
| walk.lm2:7408 | state_slot_indent_text_to_int \ array_local | уровни (вложенность/оси) | `array_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "offset_levels_axes_count_to_ref_lmx")` | не знаю (шум вероятен) |
| walk.lm2:7410 | state_slot_indent_text_to_int \ array_local | уровень/оси структуры | `array_call := Walk\state_text_text_to_ref_lmx\library(state "Arrays" "structure_levels_axes_count_to_ref_lmx")` | не знаю |
| walk.lm2:7453 | state_slot_indent_text_to_int \ array_local | element TYPE/shape | `record_element :@KernelLmx Arrays\arena_description\dense(arena record_type)` | не знаю |
| walk.lm2:7478 | state_slot_indent_text_to_int \ array_local | element TYPE/shape | `if: Arrays\arena_description\dense(arena written_type) = Types\arena_to_ref_lmx\character(arena)` | не знаю |
| walk.lm2:7574 | state_slot_indent_text_to_int \ array_local | уровни (вложенность/оси) | `by_value :int (cast: (int) (structure_base != 0 && levels = 0U))` | не знаю (шум вероятен) |
| walk.lm2:7579 | state_slot_indent_text_to_int \ array_local | вид «held by value» | `return: Walk\state_form_to_int\note(state "a written list of Structures held by value" 0)` | не знаю |
| walk.lm2:7604 | state_slot_indent_text_to_int \ array_local | вид «held by value» | `return: Walk\state_form_to_int\note(state "an Array field with a written value in a Structure held by value is not filled yet" 0)` | не знаю |
| walk.lm2:7607 | state_slot_indent_text_to_int \ array_local | экземпляры/оси структуры | `array_call := Walk\state_text_text_to_ref_lmx\library(state "Arrays" "structure_instances_axes_count_to_ref_lmx")` | не знаю |
| walk.lm2:7768 | state_slot_indent_text_to_int \ array_local | уровни (вложенность/оси) | `if: LowerOut\text_word_to_int\add(text ", ") != 0 \|\| (by_value = 0 && (LowerOut\text_number_to_int\write(text levels) != 0 \|\| LowerOut\text_wor...` | не знаю (шум вероятен) |
| walk.lm2:7789 | state_slot_indent_text_to_int \ array_local | уровни (вложенность/оси) | `computed_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "offset_levels_axes_to_ref_lmx")` | не знаю (шум вероятен) |
| walk.lm2:7794 | state_slot_indent_text_to_int \ array_local | уровни (вложенность/оси) | `if: LowerOut\text_word_to_int\add(text " :@KernelLmx ") != 0 \|\| Walk\state_slot_text_to_int\named_path(state 0 text) != 0 \|\| LowerOut\text_char...` | не знаю (шум вероятен) |
| walk.lm2:7798 | state_slot_indent_text_to_int \ array_local | уровни (вложенность/оси) | `if: LowerOut\text_word_to_int\add(text " :@KernelLmx ") != 0 \|\| Walk\state_slot_text_to_int\named_path(state 0 text) != 0 \|\| LowerOut\text_char...` | не знаю (шум вероятен) |
| walk.lm2:7885 | state_slot_indent_text_to_int \ array_local | уровень указателя TYPE | `if: element != Types\arena_to_ref_lmx\lmx_pointer(arena) && Walk\arena_type_to_int\pointer(arena element) = 0` | не знаю |
| walk.lm2:8193 | state_slot_indent_text_to_int \ statement_once | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| walk.lm2:8194 | state_slot_indent_text_to_int \ statement_once | уровень указателя TYPE | `while: under != 0 && Walk\arena_type_to_int\pointer(arena under) != 0` | не знаю |
| walk.lm2:8196 | state_slot_indent_text_to_int \ statement_once | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| walk.lm2:8199 | state_slot_indent_text_to_int \ statement_once | уровни (вложенность/оси) | `if: levels != 0U && ((cast: (@byte) under) = (cast: (@byte) (thread_of\target)@) \|\| (cast: (@byte) under) = (cast: (@byte) (message_of\target)@))` | не знаю (шум вероятен) |
| walk.lm2:8204 | state_slot_indent_text_to_int \ statement_once | уровни (вложенность/оси) | `while: levels > 0U` | не знаю (шум вероятен) |
| walk.lm2:8207 | state_slot_indent_text_to_int \ statement_once | уровни (вложенность/оси) | `levels := levels - 1U` | не знаю (шум вероятен) |
| walk.lm2:8687 | state_slot_indent_text_to_int \ statement_once | уровень указателя TYPE | `if: (place_field = Printer\field\frame \|\| (place_word != 0 && Printer\arena_name\composite(state\arena place_word) != 0)) && Walk\state_data_to_r...` | не знаю |
| walk.lm2:8740 | state_slot_indent_text_to_int \ statement_once | уровень указателя TYPE | `if: place_into != 0 && Walk\arena_type_to_int\pointer(arena place_into) != 0 && Walk\state_slot_member_to_int\kernel_member(state inner) != 0` | не знаю |
| walk.lm2:8789 | state_slot_indent_text_to_int \ block_declares | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| walk.lm2:8792 | state_slot_indent_text_to_int \ block_declares | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| walk.lm2:8803 | state_slot_indent_text_to_int \ block_declares | уровни (вложенность/оси) | `levels := levels - 1U` | не знаю (шум вероятен) |
| walk.lm2:8809 | state_slot_indent_text_to_int \ block_declares | уровни (вложенность/оси) | `if: levels = 0U && (type = 0 \|\| status != 0) && Walk\state_door_to_ref_lmx\layout(state head) = 0 && Walk\state_block_to_int\assigned(state head ...` | не знаю (шум вероятен) |
| walk.lm2:8832 | state_slot_indent_text_to_int \ block_declares | уровни (вложенность/оси) | `while: stars < levels` | не знаю (шум вероятен) |
| walk.lm2:8846 | state_slot_indent_text_to_int \ block_declares | уровни (вложенность/оси) | `declared_as := Builder\arena_type_count\pointers(arena type levels 0)` | не знаю (шум вероятен) |
| walk.lm2:8967 | state_slot_indent_text_to_int \ declaration | уровень указателя TYPE | `records_listed :int (cast: (int) (Printer\arena_place\field(arena inner + 2U) = Printer\field\square && Walk\arena_type_to_int\array(arena declared...` | не знаю |
| walk.lm2:9302 | state_text_to_int \ written_type | уровни (вложенность/оси) | `while: pointer_at < state\want_levels` | не знаю (шум вероятен) |
| walk.lm2:9321 | state_text_to_int \ written_type | уровень указателя TYPE | `while: held_type != 0 && Walk\arena_type_to_int\pointer(arena held_type) != 0` | не знаю |
| walk.lm2:9469 | state_holder_text_to_int \ own | уровень указателя TYPE | `if: array_of != 0 && Walk\arena_type_to_int\array(arena array_of) != 0 && Walk\arena_type_to_int\pointer(arena array_of) = 0` | не знаю |
| walk.lm2:9603 | state_holder_text_to_int \ own | уровень указателя TYPE | `if: pointers = 0U && described_own != 0 && Walk\arena_type_to_int\array(arena described_own) != 0 && Walk\arena_type_to_int\pointer(arena described...` | не знаю |
| walk.lm2:9719 | state_holder_text_to_int \ aliases | уровень указателя TYPE | `if: array_of != 0 && Walk\arena_type_to_int\array(arena array_of) != 0 && Walk\arena_type_to_int\pointer(arena array_of) = 0` | не знаю |
| walk.lm2:9751 | state_holder_text_to_int \ result_type | уровень указателя TYPE | `if: described != 0 && Walk\arena_type_to_int\array(arena described) != 0 && Walk\arena_type_to_int\pointer(arena described) = 0` | не знаю |
| walk.lm2:9941 | state_type_line_to_int \ classed | уровень указателя TYPE | `if: Walk\arena_type_to_int\array(arena type) != 0 \|\| Walk\arena_type_to_int\pointer(arena type) != 0` | не знаю |
| walk.lm2:10107 | state_owner_to_int \ needed | уровни (вложенность/оси) | `kept_levels :size_t state\want_levels` | не знаю (шум вероятен) |
| walk.lm2:10120 | state_owner_to_int \ needed | уровни (вложенность/оси) | `state\want_levels := kept_levels` | не знаю (шум вероятен) |
| walk.lm2:10537 | state_shape_to_ref_lmx \ placed | уровень указателя TYPE | `if: type = 0 \|\| Walk\arena_type_to_int\pointer(arena type) = 0` | не знаю |
| walk.lm2:10540 | state_shape_to_ref_lmx \ placed | уровень указателя TYPE | `if: target = 0 \|\| target\storage = 0 \|\| Walk\arena_type_to_int\pointer(arena target) != 0` | не знаю |
| walk.lm2:10576 | state_holder_name_cell_to_ref_lmx \ aimed | уровень указателя TYPE | `if: its_type = 0 \|\| Walk\arena_type_to_int\pointer(arena its_type) = 0` | не знаю |
| walk.lm2:12194 | arena_place_to_int \ unwritable | размер элемента в байтах | `return: Types\item\bytes(Records\value\type_of((cast: (@byte) place@))) = 0U` | не знаю |
| walk.lm2:12246 | state_type_text_to_int_class \ written | уровень указателя TYPE | `if: Walk\arena_type_to_int\array(arena type) != 0 \|\| Walk\arena_type_to_int\pointer(arena type) != 0` | не знаю |
| walk.lm2:12408 | state_type_number_to_int \ number_kind | уровень указателя TYPE | `if: type = 0 \|\| Walk\arena_type_to_int\pointer(arena type) != 0 \|\| Walk\arena_type_to_int\link(arena type) != 0 \|\| Walk\arena_type_to_int\arr...` | не знаю |
| walk.lm2:12704 | state_slot_to_int \ kept | уровень указателя TYPE | `if: written != 0 && Walk\arena_type_to_int\pointer(arena written) != 0 && Walk\arena_type_to_int\array(arena Walk\arena_type_to_ref_lmx\target(aren...` | не знаю |
| walk.lm2:12833 | state_slot_to_int \ bare_step | уровень указателя TYPE | `if: head_outcome = 0 && head_type != 0 && Walk\arena_type_to_int\pointer(arena head_type) != 0 && Walk\arena_type_to_ref_lmx\target(arena head_type...` | не знаю |
| walk.lm2:13282 | state_slot_out_to_int \ type | уровень указателя элемента | `handed_one :@KernelLmx Types\arena_item\pointer(state\arena Types\arena_to_ref_lmx\size(state\arena))` | не знаю |
| walk.lm2:13296 | state_slot_out_to_int \ type | уровень указателя элемента | `piece_held :@KernelLmx Types\arena_item\pointer(state\arena Types\arena_to_ref_lmx\size(state\arena))` | не знаю |
| walk.lm2:13603 | state_slot_out_to_int \ grouped | уровень указателя элемента | `held :@KernelLmx Types\arena_item\pointer(state\arena Types\arena_to_ref_lmx\size(state\arena))` | не знаю |
| walk.lm2:13763 | state_slot_out_to_int \ index | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena held) != 0` | не знаю |
| walk.lm2:13766 | state_slot_out_to_int \ index | уровень указателя TYPE | `state\byvalue := (cast: (int) (Walk\arena_type_to_int\structure(arena out\type) != 0 && Walk\arena_type_to_int\pointer(arena out\type) = 0))` | не знаю |
| walk.lm2:13806 | state_slot_out_to_int \ indexed | уровень указателя TYPE | `if: deep_type != 0 && Walk\arena_type_to_int\array(arena deep_type) != 0 && Walk\arena_type_to_int\pointer(arena deep_type) = 0` | не знаю |
| walk.lm2:13836 | state_slot_out_to_int \ indexed | уровень указателя TYPE | `if: state\wanted != 0 && Walk\state_to_int\find(state) = 1 && state\found != 0 && Walk\arena_type_to_int\array(arena state\found) != 0 && Walk\aren...` | не знаю |
| walk.lm2:13856 | state_slot_out_to_int \ indexed | уровень указателя TYPE | `if: held != 0 && Walk\arena_type_to_int\array(arena held) != 0 && Walk\arena_type_to_int\pointer(arena held) = 0 && Walk\state_slot_to_int_given\ca...` | не знаю |
| walk.lm2:13869 | state_slot_out_to_int \ indexed | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena held) != 0` | не знаю |
| walk.lm2:13925 | state_slot_out_to_int \ described | уровень указателя TYPE | `if: given = 0 \|\| Walk\arena_type_to_int\array(arena given) = 0 \|\| Walk\arena_type_to_int\pointer(arena given) != 0` | не знаю |
| walk.lm2:13980 | state_slot_out_to_int \ foreign | уровень указателя TYPE | `if: state\wanted != 0 && Walk\state_to_int\find(state) = 1 && state\found != 0 && Walk\arena_type_to_int\array(arena state\found) != 0 && Walk\aren...` | не знаю |
| walk.lm2:14322 | state_slot_out_to_int \ path | TYPE элемента как Structure | `if: outcome = 0 && state\flow = 0 && current != 0 && (Walk\arena_type_to_int\structure(arena current) != 0 \|\| Walk\arena_type_to_int\structure(ar...` | не знаю |
| walk.lm2:14365 | state_slot_out_to_int \ infix | уровень указателя TYPE | `if: kind != Operations\kinds\comparison \|\| Walk\lmx_text_to_int\among(name "= !=") = 0 \|\| (nothing = 0 && Walk\arena_type_to_int\link(arena oth...` | не знаю |
| walk.lm2:14430 | state_slot_out_to_int \ infix | уровень указателя TYPE | `if: made = 0 \|\| (Walk\arena_type_to_int\pointer(arena made) != 0 && Walk\arena_type_to_int\pointer(arena left\type) = 0)` | не знаю |
| walk.lm2:14451 | state_slot_out_to_int \ prefix | уровень указателя элемента | `out\type := Types\arena_item\pointer(arena Walk\state_owner_to_ref_lmx\described(state model))` | не знаю |
| walk.lm2:14464 | state_slot_out_to_int \ prefix | уровень указателя элемента | `out\type := Types\arena_item\pointer(arena held\type)` | не знаю |
| walk.lm2:14538 | state_slot_out_to_int \ conditional | уровень указателя TYPE | `if: tested\type != 0 && Walk\arena_type_to_int\number(arena tested\type) = 0 && Walk\arena_type_to_int\pointer(arena tested\type) = 0` | не знаю |
| walk.lm2:14572 | state_type_name_to_ref_lmx \ member | уровень указателя TYPE | `while: container != 0 && Walk\arena_type_to_int\pointer(arena container) != 0` | не знаю |
| walk.lm2:14575 | state_type_name_to_ref_lmx \ member | TYPE элемента как Structure | `if: container = 0 \|\| Walk\arena_type_to_int\structure(arena container) = 0` | не знаю |
| walk.lm2:14616 | state_level_slot_name_to_ref_lmx \ exposed | уровни (вложенность/оси) | `if: state\levels = 0` | не знаю (шум вероятен) |
| walk.lm2:14617 | state_level_slot_name_to_ref_lmx \ exposed | уровни (вложенность/оси) | `state\levels := Builder\arena_to_ref_levels\open(state\arena)` | не знаю (шум вероятен) |
| walk.lm2:14619 | state_level_slot_name_to_ref_lmx \ exposed | уровни (вложенность/оси) | `owner :@KernelLmx Builder\arena_operand_owner_to_ref_lmx\source(arena level slot state\levels @told)` | не знаю (шум вероятен) |
| walk.lm2:15051 | state_slot_indent_text_to_int_each \ written | уровень указателя TYPE | `if: Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(arena element) = 0` | не знаю |
| walk.lm2:15052 | state_slot_indent_text_to_int_each \ written | вид «held by value» | `return: Walk\state_form_to_int\note(state "`each` over an Array of Structures held by value" 0)` | не знаю |
| walk.lm2:16748 | state_auto_to_ref_lmx \ spelling | уровень указателя TYPE | `while: taken != 0 && Walk\arena_type_to_int\pointer(arena taken) != 0` | не знаю |
| walk.lm2:16792 | state_auto_common_to_ref_lmx \ merged | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena held) != 0 \|\| Walk\arena_type_to_int\pointer(arena given) != 0` | не знаю |
| walk.lm2:16949 | state_type_text_to_int \ described | уровень указателя TYPE | `array :int (cast: (int) (Records\value\type_of((cast: (@byte) bound)) = Types\arena_to_ref_lmx\meta(arena) && Walk\arena_type_to_int\array(arena bo...` | не знаю |
| walk.lm2:17109 | state_auto_call_to_int \ fills | уровни (вложенность/оси) | `levels :int (cast: (int) (entry\levels))` | не знаю (шум вероятен) |
| walk.lm2:17111 | state_auto_call_to_int \ fills | уровни (вложенность/оси) | `levels := 0` | не знаю (шум вероятен) |
| walk.lm2:17122 | state_auto_call_to_int \ fills | уровни (вложенность/оси) | `return: 1 + levels + (cast: (int) (ats))` | не знаю (шум вероятен) |
| walk.lm2:17565 | state_place_to_int \ stops | уровни (вложенность/оси) | `if: state\levels = 0` | не знаю (шум вероятен) |
| walk.lm2:17566 | state_place_to_int \ stops | уровни (вложенность/оси) | `state\levels := Builder\arena_to_ref_levels\open(state\arena)` | не знаю (шум вероятен) |
| walk.lm2:17567 | state_place_to_int \ stops | уровни (вложенность/оси) | `return: Builder\arena_level_place_to_int\declares(state\arena state\levels holder name)` | не знаю (шум вероятен) |
| walk.lm2:17606 | state_name_to_ref_lmx \ c_word | уровень указателя TYPE | `while: pointed != 0 && Walk\arena_type_to_int\pointer(arena pointed) != 0` | не знаю |
| walk.lm2:17677 | state_name_to_ref_lmx \ structure | уровни (вложенность/оси) | `if: state\levels = 0` | не знаю (шум вероятен) |
| walk.lm2:17678 | state_name_to_ref_lmx \ structure | уровни (вложенность/оси) | `state\levels := Builder\arena_to_ref_levels\open(state\arena)` | не знаю (шум вероятен) |
| walk.lm2:17680 | state_name_to_ref_lmx \ structure | уровни (вложенность/оси) | `declared :@KernelLmx Builder\arena_level_name_told_to_ref_lmx\lexical(state\arena holder state\index state\levels 0 name @told)` | не знаю (шум вероятен) |
| walk.lm2:18197 | state_leaving_to_size_t \ levels | уровни (вложенность/оси) | `levels:` | не знаю (шум вероятен) |
| walk.lm2:18265 | state_slot_indent_text_to_int_cells \ returned | уровни (вложенность/оси) | `levels :size_t Walk\state_leaving_to_size_t\levels(state target)` | не знаю (шум вероятен) |
| walk.lm2:18283 | state_slot_indent_text_to_int_cells \ returned | уровни (вложенность/оси) | `if: named != 0 \|\| LowerOut\text_word_to_int\add(text "(\"") != 0 \|\| LowerOut\text_lmx_to_int\add(text spelled) != 0 \|\| LowerOut\text_word_to_...` | не знаю (шум вероятен) |
| walk.lm2:18318 | state_text_to_int_cells \ local_cells | уровни (вложенность/оси) | `levels :size_t Walk\state_leaving_to_size_t\levels(state type)` | не знаю (шум вероятен) |
| walk.lm2:18334 | state_text_to_int_cells \ local_cells | уровни (вложенность/оси) | `if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 \|\| LowerOut\text_word_to_int\add(text "(\"") != 0 \|\| LowerOut\text_lmx_to_int\add...` | не знаю (шум вероятен) |
| walk.lm2:19504 | state_step_out_to_int \ advance | уровень указателя TYPE | `while: shape_type != 0 && Walk\arena_type_to_int\pointer(arena shape_type) != 0` | не знаю |
| walk.lm2:19591 | state_step_out_to_int \ advance | уровень указателя TYPE | `if: formal_array != 0 && Walk\arena_type_to_int\array(arena formal_array) != 0 && Walk\arena_type_to_int\pointer(arena formal_array) = 0` | не знаю |
| walk.lm2:19613 | state_step_out_to_int \ advance | уровни (вложенность/оси) | `taken_levels :int Walk\state_auto_call_to_int\fills(state group formal_at 0 generic)` | не знаю (шум вероятен) |
| walk.lm2:19614 | state_step_out_to_int \ advance | уровни (вложенность/оси) | `if: taken_levels != 0` | не знаю (шум вероятен) |
| walk.lm2:19617 | state_step_out_to_int \ advance | уровни (вложенность/оси) | `while: given != 0 && taken_levels > 1` | не знаю (шум вероятен) |
| walk.lm2:19618 | state_step_out_to_int \ advance | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena given) = 0` | не знаю |
| walk.lm2:19622 | state_step_out_to_int \ advance | уровни (вложенность/оси) | `taken_levels := taken_levels - 1` | не знаю (шум вероятен) |
| walk.lm2:19741 | state_step_out_to_int \ indexed | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena held) != 0` | не знаю |
| walk.lm2:19761 | state_step_out_to_int \ indexed | уровень указателя TYPE | `state\byvalue := (cast: (int) (Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(arena element) = 0))` | не знаю |
| walk.lm2:19879 | state_slot_origin_to_ref_lmx \ asked | уровень указателя TYPE | `while: type != 0 && Walk\arena_type_to_int\pointer(arena type) != 0` | не знаю |
| walk.lm2:20045 | state_root_places_to_int \ opened | уровень указателя TYPE | `if: met\hits = 1 && met\type != 0 && Walk\arena_type_to_int\pointer(arena met\type) != 0` | не знаю |
| walk.lm2:20052 | state_root_places_to_int \ opened | уровень указателя TYPE | `if: met\hits = 1 && met\type != 0 && Walk\arena_type_to_int\pointer(arena met\type) = 0` | не знаю |
| walk.lm2:20126 | state_met_text_to_int \ spot | уровень указателя TYPE | `if: copied_place = 0 && state\root_cell = 0 && state\method != 0 && state\method\parent != 0 && state\head_places != 0 && Walk\arena_type_to_int\po...` | не знаю |
| walk.lm2:20238 | state_array_cell_to_int \ kind | уровень указателя TYPE | `if: Walk\arena_type_to_int\array(arena read) != 0 && Walk\arena_type_to_int\pointer(arena read) = 0` | не знаю |
| walk.lm2:20241 | state_array_cell_to_int \ kind | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena read) != 0 && behind != 0 && Walk\arena_type_to_int\array(arena behind) != 0` | не знаю |
| walk.lm2:20252 | state_array_pointer_to_int \ is | уровень указателя TYPE | `if: type = 0 \|\| Walk\arena_type_to_int\pointer(arena type) = 0` | не знаю |
| walk.lm2:20284 | state_pointer_value_to_int \ written | уровень указателя TYPE | `if: outcome != 0 \|\| shown\type = 0 \|\| Walk\arena_type_to_int\pointer(arena shown\type) = 0` | не знаю |
| walk.lm2:20357 | state_pointer_place_head_to_ref_lmx \ written | уровень указателя TYPE | `if: read = 0 \|\| reading != 0 \|\| Walk\arena_type_to_int\pointer(state\arena read) = 0` | не знаю |
| walk.lm2:20597 | state_type_text_to_int_structure \ pointed | уровень указателя TYPE | `if: type = 0 \|\| Walk\arena_type_to_int\pointer(arena type) = 0` | не знаю |
| walk.lm2:20600 | state_type_text_to_int_structure \ pointed | уровень указателя TYPE | `while: target != 0 && Walk\arena_type_to_int\pointer(arena target) != 0` | не знаю |
| walk.lm2:20915 | state_slot_text_to_int \ square | уровень указателя TYPE | `if: held_element != 0 && Walk\arena_type_to_int\structure(arena held_element) != 0 && Walk\arena_type_to_int\pointer(arena held_element) = 0 && ((c...` | не знаю |
| walk.lm2:20916 | state_slot_text_to_int \ square | вид «held by value» | `return: Walk\state_form_to_int\note(state "a whole element of an Array of Structures held by value" 0)` | не знаю |
| walk.lm2:21031 | state_slot_text_to_int \ indexed_text | уровень указателя TYPE | `if: whole = 0 \|\| Walk\arena_type_to_int\array(arena whole) = 0 \|\| Walk\arena_type_to_int\pointer(arena whole) != 0` | не знаю |
| walk.lm2:21198 | state_slot_text_to_int \ plain | уровень указателя TYPE | `if: Walk\arena_type_to_int\pointer(arena state\found) != 0` | не знаю |
| walk.lm2:21200 | state_slot_text_to_int \ plain | TYPE элемента как Structure | `if: length_pointed = 0 \|\| Walk\arena_type_to_int\structure(arena length_pointed) = 0` | не знаю |
| walk.lm2:21379 | state_slot_text_to_int \ plain | уровень указателя TYPE | `if: operand_told = 0 && operand_at\type != 0 && Walk\arena_type_to_int\pointer(arena operand_at\type) != 0` | не знаю |
| walk.lm2:21461 | state_slot_text_to_int \ framed | уровень указателя TYPE | `if: length(holder) = 0 && Walk\arena_type_to_int\pointer(arena state\found) != 0` | не знаю |
| walk.lm2:21494 | state_slot_text_to_int \ framed | уровень указателя TYPE | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_one) = 0 && ((cast: (@Kerne...` | не знаю |
| walk.lm2:21561 | state_slot_text_to_int \ through_call | уровень указателя TYPE | `while: shape != 0 && Walk\arena_type_to_int\pointer(arena shape) != 0` | не знаю |
| walk.lm2:21697 | state_slot_text_to_int \ call_text | уровень указателя TYPE | `if: after != 0U \|\| (want_cast != 0 && Walk\arena_type_to_int\pointer(arena Walk\state_group_to_ref_lmx\result(state Walk\method_group_to_ref_lmx\...` | не знаю |
| walk.lm2:21881 | state_slot_text_to_int \ array_size | уровень указателя TYPE | `if: held != 0 && status = 0 && Walk\arena_type_to_int\array(arena held) != 0 && Walk\arena_type_to_int\pointer(arena held) = 0` | не знаю |
| walk.lm2:21913 | state_slot_text_to_int \ array_size | уровень указателя TYPE | `if: outcome = 0 && shown\type != 0 && Walk\arena_type_to_int\array(arena shown\type) != 0 && Walk\arena_type_to_int\pointer(arena shown\type) = 0` | не знаю |
| walk.lm2:21930 | state_slot_text_to_int \ array_size | уровень указателя TYPE | `if: Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(arena element) = 0` | не знаю |
| walk.lm2:22785 | state_slot_text_to_int \ path | уровень указателя TYPE | `if: element_model = 0 && element_type != 0 && Walk\arena_type_to_int\structure(arena element_type) != 0 && Walk\arena_type_to_int\pointer(arena ele...` | не знаю |
| walk.lm2:23780 | state_slot_binding_text_to_int \ bind_write | уровень указателя TYPE | `if: wanted_array != 0 && Walk\arena_type_to_int\array(arena wanted_array) != 0 && Walk\arena_type_to_int\pointer(arena wanted_array) = 0` | не знаю |
| walk.lm2:23941 | state_slot_binding_text_to_int \ bind_write | уровень указателя TYPE | `if: formal_type != 0 && Walk\arena_type_to_int\array(arena formal_type) != 0 && Walk\arena_type_to_int\pointer(arena formal_type) = 0` | не знаю |
| walk.lm2:24004 | state_slot_member_to_int \ kernel_member | уровень указателя TYPE | `if: typed = 0 && base_type\type != 0 && Walk\arena_type_to_int\pointer(arena base_type\type) != 0` | не знаю |
| walk.lm2:24984 | state_crossed_to_int \ bare | уровень указателя TYPE | `if: met\type != 0 && Walk\arena_type_to_int\pointer(arena met\type) != 0` | не знаю |
| walk.lm2:26872 | state_slot_serial_answer_indent_text_to_int \ row | уровень указателя TYPE | `if: graphic = 0 && Walk\arena_type_to_int\pointer(arena kind) != 0` | не знаю |
| walk.lm2:26874 | state_slot_serial_answer_indent_text_to_int \ row | TYPE элемента как Structure | `graphic := (cast: (int) (Walk\arena_type_to_int\array(arena aimed) != 0 \|\| Walk\arena_type_to_int\link(arena aimed) != 0 \|\| Walk\arena_type_to_...` | не знаю |
| unit.lm2:2131 | state_slot_key_to_int \ declaring | уровни (вложенность/оси) | `levels :size_t 0U` | не знаю (шум вероятен) |
| unit.lm2:2134 | state_slot_key_to_int \ declaring | уровни (вложенность/оси) | `levels := levels + 1U` | не знаю (шум вероятен) |
| unit.lm2:2142 | state_slot_key_to_int \ declaring | уровни (вложенность/оси) | `if: levels != 0U` | не знаю (шум вероятен) |
| writer.lm2:1074 | state_form_to_int \ marked | element TYPE/shape | `Writer\page_units_count_element\string(state\page (cast: (@byte) array\storage) length(array) Arrays\arena_description\dense(arena type))` | не знаю |
| writer.lm2:1086 | page_units_count_element \ string | размер элемента в байтах | `width :size_t Types\item\bytes(element)` | не знаю |
| writer.lm2:1126 | state_node_size_to_int \ braced | element TYPE/shape | `width :size_t Types\item\bytes(Arrays\arena_description\dense(arena walk\type))` | не знаю |
| writer.lm2:1445 | state_cell \ cell | размер элемента в байтах | `width :size_t Types\item\bytes(target)` | не знаю |
| writer.lm2:1753 | arena_value_name_to_int \ digits | размер элемента в байтах | `width :size_t Types\item\bytes(target)` | не знаю |
| admission.lm2:77 | arena_type_literal_negate \ address | размер элемента в байтах | `bytes :size_t Types\item\bytes(type)` | не знаю |
| admission.lm2:88 | arena_type_literal_negate \ pointer_string | element TYPE/shape | `character := Arrays\arena_description\dense(arena written)` | не знаю |
| admission.lm2:98 | arena_type_literal_negate \ pointer_string | размер элемента в байтах | `Memory\destination_source_count\copy(made\storage, string\storage, count * Types\item\bytes(character))` | не знаю |
| admission.lm2:105 | arena_type_literal_negate \ array_string | element TYPE/shape | `if: Arrays\arena_description\dense(arena type) != Arrays\arena_description\dense(arena written) \|\| Arrays\arena_description_count\admits(arena ty...` | не знаю |
| admission.lm2:172 | arena_type_written_number \ record | размер элемента в байтах | `width :size_t Types\item\bytes(type)` | не знаю |
| admission.lm2:194 | arena_type_square \ elements | element TYPE/shape | `element :@KernelLmx Arrays\arena_description\dense(arena type)` | не знаю |
| admission.lm2:222 | arena_type_square_made \ walked | element TYPE/shape | `walk\element := Arrays\arena_description\dense(arena type)` | не знаю |
| admission.lm2:403 | walk_item_negate_count \ put | размер элемента в байтах | `bytes :size_t Types\item\bytes(walk\element)` | не знаю |
| admission.lm2:408 | walk_item_negate_count \ copied | размер элемента в байтах | `bytes :size_t Types\item\bytes(walk\element)` | не знаю |
| admission.lm2:446 | arena_type \ uninitialized | element TYPE/shape | `element :@KernelLmx Arrays\arena_description\dense(arena type)` | не знаю |
| admission.lm2:454 | arena_type \ uninitialized | размер элемента в байтах | `Memory\destination_value_count\fill(made\storage, 0, count * Types\item\bytes(element))` | не знаю |
| admission.lm2:483 | arena_type_count_storage \ defaulted | element TYPE/shape | `bytes :size_t (count * Types\item\bytes(Arrays\arena_description\dense(arena type)))` | не знаю |
| admission.lm2:513 | arena_element_count \ terminated | размер элемента в байтах | `bytes :size_t Types\item\bytes(element)` | не знаю |
| admission.lm2:579 | arena_value \ string | element TYPE/shape | `element :@KernelLmx Arrays\arena_description\dense(arena type)` | не знаю |
| graph_transfer.lm2:413 | context_value \ copy | размер элемента в байтах | `if: context_source_value_description_bytes\append(session source source description Types\item\bytes(description)) != 0` | не знаю |
| graph_transfer.lm2:431 | context_value \ copy | размер элемента в байтах | `if: Types\item\bytes(description) = 0U` | не знаю |
| graph_transfer.lm2:442 | context_value \ copy | размер элемента в байтах | `element_size := Types\item\bytes(element)` | не знаю |
| graph_transfer.lm2:510 | context_value \ copy | размер элемента в байтах | `if: copied = 0 \|\| context_source_value_description_bytes\append(session source copied description Types\item\bytes(description)) != 0` | не знаю |
| l1_emit_expr.lm2:666 | floating_number \ write | размер элемента в байтах | `width :size_t Types\item\bytes(target)` | не знаю |
| l1_emit_expr.lm2:800 | digits \ write | размер элемента в байтах | `if: Types\item\bytes(target) < sizeof(int)` | не знаю |
| l1_emit_expr.lm2:812 | digits \ write | размер элемента в байтах | `if: Types\item\bytes(target) <= sizeof(int) && Static\arena_type_to_int\rank(arena target) != 2` | не знаю |
| l1_emit_expr.lm2:827 | digits \ write | размер элемента в байтах | `width :size_t Types\item\bytes(target)` | не знаю |

Итого строк: 375; из них «levels (текст)»: 114. Категории: levels (текст) 114, pointer test 109, element TYPE 53, item bytes 50, Arrays dense (описание массива) 14, instances 10, Types item pointer 8, structure test 6, held by value (текст) 6, levels_axes 3, instances_axes 2.
