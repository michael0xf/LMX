# Проверки «это указатель?» в ядре: вызовы и сравнения с корнем pointer

Каталог по запросу mac-numbers (условие opus по bigint). Только чтение. Снимок: HEAD `43c521636` (после `git pull --ff-only`: `Already up to date`), файлы `lmx-dev/kernel-3/kernel/*.lm2`. Тесты и библиотеки не смотрел.

## Что считалось

- **(a) Вызовы** `arena_type_to_int\pointer`. Все 82 живых вызова — `Walk\arena_type_to_int\pointer` (другого префикса в ядре нет). Определение метода (`walk.lm2:4273`) в таблицу не входит.
- **(b) Сравнения семейства с корнем указателя**: `family = / != Types\arena_to_ref_lmx\pointer(…)`, `roots\pointer`, `base != roots\pointer`, `item = roots\pointer`. Не входят `lmx_pointer`, `thread_pointer`, `message_pointer`, `absent_pointer`; исключение — `walk.lm2:3569`, где `thread_pointer`/`message_pointer` стоят рядом, а сравнивается корень указателя.
- **Копии корня в переменную, которую потом сравнивают или передают в допуск**: 5 мест (раздел «Копии»).
- Построения (`arena_item\pointer`, `Types\arena_to_ref_lmx\pointer` внутри `intern`, `write`, `cast`), которые ничего не сравнивают, в таблицу не входят; 10 из них перечислены в разделе «Не проверки» для полноты.

Итого: **147** мест (82 вызова + 65 сравнений). Классы: FORM 111, MOVE 22, ? 14.

Классы: **FORM** — решает форму языка (индекс, длина, адрес, сравнение, 0 как NULL, допуск или конверсия, операция). **MOVE** — только копирует, держит, собирает, переносит или печатает ячейку. **?** — по чтению не видно; в строке сказано, чего не хватает.

## Таблица: вызовы и сравнения

| № | файл:строка | метод | класс | что делает ветка |
|---|---|---|---|---|
| 0 | `lmx-dev/kernel-3/kernel/admission.lm2:20` | `arena_type_literal_negate\record` | ? | флаг pointer, его использование ниже по методу; ниже не разбиралось |
| 1 | `lmx-dev/kernel-3/kernel/admission.lm2:126` | `arena_type_written_number\record` | FORM | отрицание записанного числа: указатель не даёт литералу допуска отрицания |
| 2 | `lmx-dev/kernel-3/kernel/admission.lm2:142` | `record\else` | FORM | отрицание записи-указателя: при отрицательном знаке отказ (return 0) |
| 3 | `lmx-dev/kernel-3/kernel/admission.lm2:624` | `admitted\int` | FORM | адрес в int/size_t: указатель и числовой вход — допуск адреса в число |
| 4 | `lmx-dev/kernel-3/kernel/admission.lm2:626` | `admitted\int` | FORM | указатель на символы, цель сравнивается со структурой: допуск назначения |
| 5 | `lmx-dev/kernel-3/kernel/admission.lm2:631` | `admitted\int` | FORM | два указателя: сравнение целей (aimed, given_aim) через same |
| 6 | `lmx-dev/kernel-3/kernel/admission.lm2:683` | `arena_left_right_to_int\same` | FORM | сравнение двух указателей по целям (same) в арифметике ядра |
| 7 | `lmx-dev/kernel-3/kernel/arrays.lm2:81` | `arena_description\dense` | FORM | описание плотного Array: цель указателя возвращается как элемент, иначе 0 |
| 12 | `lmx-dev/kernel-3/kernel/builder.lm2:1147` | `arena_type_written_number\record` | FORM | отрицание записанного числа (builder): то же, что admission 126 |
| 13 | `lmx-dev/kernel-3/kernel/builder.lm2:1163` | `record\else` | FORM | отрицание записи-указателя (builder): то же, что admission 142 |
| 14 | `lmx-dev/kernel-3/kernel/builder.lm2:1239` | `arena_slot_to_int\dense_group` | FORM | плотная группа Array: не-Array или указатель дают 0 (раскладка элементов) |
| 15 | `lmx-dev/kernel-3/kernel/collection.lm2:651` | `state_item_family\scan` | MOVE | собирает флаг pointers для элемента коллекции (сбор структуры, без допуска) |
| 16 | `lmx-dev/kernel-3/kernel/collection.lm2:722` | `state_value_ref_byte_to_int\scan` | MOVE | значение-указатель переносится в дом арены при сканировании коллекции |
| 17 | `lmx-dev/kernel-3/kernel/deliver.lm2:110` | `record_to_ref_lmx\thread` | FORM | запись к потоку: не-указатель или чужой target дают 0 (допуск адресата) |
| 18 | `lmx-dev/kernel-3/kernel/executor_mail.lm2:219` | `arena_graph_sender\exit` | FORM | отправитель письма должен быть указателем на message, иначе 0 (допуск) |
| 19 | `lmx-dev/kernel-3/kernel/graph_tool.lm2:113` | `arena_item\kind` | MOVE | код вида 35 для печати графа: указатель печатается как узел графа |
| 20 | `lmx-dev/kernel-3/kernel/graph_transfer.lm2:484` | `copy\else` | MOVE | копирование элемента графа: указатель копируется с новым адресом |
| 21 | `lmx-dev/kernel-3/kernel/graph_transfer.lm2:510` | `copy\else` | MOVE | копирование указателя при переносе графа (after@ := copy) |
| 22 | `lmx-dev/kernel-3/kernel/graph_transfer.lm2:653` | `env\pointers` | MOVE | указатели источника передаются в ремонт назначения (transfer) |
| 23 | `lmx-dev/kernel-3/kernel/graph_transfer.lm2:666` | `env\pointers` | MOVE | указатель элемента переносится между источником и приёмником |
| 24 | `lmx-dev/kernel-3/kernel/interpreter.lm2:775` | `state_type_to_int\pointered` | FORM | предикат pointered: сообщает, что TYPE — указатель (допуск place/given в interpreter) |
| 25 | `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:744` | `else\else` | MOVE | печать значения указателя как байтов литерала (prints) |
| 26 | `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:886` | `L1EmitExpr\literal_text` | MOVE | печать литерала указателя (строка символов) |
| 27 | `lmx-dev/kernel-3/kernel/l1_graph.lm2:383` | `type_pointer_depth\steps` | FORM | глубина указателей: число @ в записи TYPE (форма записи) |
| 28 | `lmx-dev/kernel-3/kernel/l1_graph.lm2:398` | `type_base\steps` | FORM | база типа через указатели: снятие @ до базового TYPE |
| 30 | `lmx-dev/kernel-3/kernel/operations.lm2:302` | `else\else` | FORM | ++/-- над указателем допустимо: moved/moves дают операцию |
| 31 | `lmx-dev/kernel-3/kernel/operations.lm2:303` | `else\else` | FORM | ++/-- на указателе: если нет операнда-указателя, отказ |
| 32 | `lmx-dev/kernel-3/kernel/operations.lm2:349` | `arena_name_kind_use_left_right_answer_to_int\prefixed` | FORM | ! требует скаляр: указатель — не скаляр, ответ отказом |
| 33 | `lmx-dev/kernel-3/kernel/operations.lm2:360` | `arena_name_kind_use_left_right_answer_to_int\prefixed` | FORM | ++/-- требует real или указатель (C99 6.5.3.1) |
| 34 | `lmx-dev/kernel-3/kernel/operations.lm2:389` | `arena_name_kind_use_left_right_answer_to_int\suffixed` | FORM | suffix ++/-- требует real или указатель (C99 6.5.2.4) |
| 35 | `lmx-dev/kernel-3/kernel/operations.lm2:417` | `conditional\else` | FORM | ?: указатель и голый @ дают условный TYPE голого @ |
| 36 | `lmx-dev/kernel-3/kernel/ownership.lm2:284` | `destination_source_scratch_plan_value_to_int\record` | ? | владение элементом указателя по плану переноса (не разобрано до конца) |
| 37 | `lmx-dev/kernel-3/kernel/ownership.lm2:290` | `destination_source_scratch_plan_value_to_int\record` | MOVE | указатель-элемент входит в план переноса (сбор) |
| 38 | `lmx-dev/kernel-3/kernel/printer.lm2:307` | `state_value\type` | MOVE | печать указателя: пишет `@` для записи значения |
| 39 | `lmx-dev/kernel-3/kernel/printer.lm2:466` | `state_place_type\scalar` | MOVE | печать адреса указателя в скаляре места (prints) |
| 40 | `lmx-dev/kernel-3/kernel/printer.lm2:897` | `arena_type\callable` | ? | обход указателей до вызываемой цели; признак вызова не разобран |
| 41 | `lmx-dev/kernel-3/kernel/reparent.lm2:283` | `context_subject\scan` | MOVE | переназначение родителя: значение указателя переносится в новое место |
| 42 | `lmx-dev/kernel-3/kernel/reparent.lm2:304` | `context_subject\scan` | MOVE | проход по слотам при переносе родителя (сбор указателей) |
| 43 | `lmx-dev/kernel-3/kernel/retention.lm2:165` | `scratch_owner_branch\collect` | MOVE | указатель собирается в сбор хранения (retention) |
| 44 | `lmx-dev/kernel-3/kernel/retention.lm2:203` | `collect\else` | MOVE | элемент-указатель собирается в сбор хранения |
| 45 | `lmx-dev/kernel-3/kernel/static.lm2:207` | `arena_type_to_int\scalar` | FORM | скаляр: указатель — скаляр (admission операций над TYPE) |
| 50 | `lmx-dev/kernel-3/kernel/types.lm2:782` | `arena_type_to_ref_lmx\internal_name` | ? | цепочка указателей при поиске внутреннего имени TYPE; интернирование не разобрано |
| 51 | `lmx-dev/kernel-3/kernel/types.lm2:784` | `arena_type_to_ref_lmx\internal_name` | ? | цепочка указателей при поиске внутреннего имени TYPE |
| 52 | `lmx-dev/kernel-3/kernel/types.lm2:803` | `arena_type_to_ref_lmx\internal_name` | ? | поиск строки указателей: at_fields — указатель канонического TYPE |
| 53 | `lmx-dev/kernel-3/kernel/types.lm2:808` | `arena_type_to_ref_lmx\internal_name` | ? | поиск строки указателей: break при не-указателе |
| 54 | `lmx-dev/kernel-3/kernel/types.lm2:1025` | `arena_type_to_int\scalar` | FORM | скаляр: указатель не считается скаляром (admission) |
| 55 | `lmx-dev/kernel-3/kernel/types.lm2:1860` | `canonical\intern` | FORM | строка TYPE: требования только для указателя; при ином семействе отказ (intern) |
| 56 | `lmx-dev/kernel-3/kernel/types.lm2:1865` | `canonical\intern` | FORM | строка TYPE: отказ при размере/выравнивании указателя не того вида (intern) |
| 57 | `lmx-dev/kernel-3/kernel/types.lm2:1874` | `canonical\intern` | FORM | строка указателя: размер и выравнивание должны быть sizeof(@) (intern) |
| 58 | `lmx-dev/kernel-3/kernel/types.lm2:1885` | `canonical\intern` | FORM | цель не скаляр и не указатель: отказ строки TYPE (intern) |
| 59 | `lmx-dev/kernel-3/kernel/walk.lm2:746` | `state_type_to_int\bare` | FORM | снятие указателей до базового TYPE (bare): форма адреса |
| 60 | `lmx-dev/kernel-3/kernel/walk.lm2:1084` | `state_model_to_ref_lmx\of_type` | FORM | модель типа цели: указатель на указатель не модель элемента |
| 61 | `lmx-dev/kernel-3/kernel/walk.lm2:1087` | `state_model_to_ref_lmx\of_type` | FORM | допуск модели: указатель цели дает 0 |
| 62 | `lmx-dev/kernel-3/kernel/walk.lm2:1135` | `state_element_to_ref_lmx\model` | FORM | модель элемента Array: структура не-указатель |
| 63 | `lmx-dev/kernel-3/kernel/walk.lm2:1279` | `state_array_lengths_to_int\admits` | FORM | допуск длин Array: указатели элементов обходятся |
| 64 | `lmx-dev/kernel-3/kernel/walk.lm2:1283` | `state_array_lengths_to_int\admits` | FORM | длины Array: указатель элемента даёт ответ 3 |
| 65 | `lmx-dev/kernel-3/kernel/walk.lm2:1402` | `state_array_convert_to_int\converts` | FORM | конверсия Array: указатель элемента дает 0 (отказ) |
| 66 | `lmx-dev/kernel-3/kernel/walk.lm2:1573` | `state_array_list_to_int\assigned` | FORM | назначение списка в Array: указатель элемента — отказ |
| 67 | `lmx-dev/kernel-3/kernel/walk.lm2:1652` | `state_array_fill_to_int\held` | FORM | заполнение Array: указатель элемента — отказ |
| 68 | `lmx-dev/kernel-3/kernel/walk.lm2:1707` | `state_array_scalar_to_int\written` | FORM | скалярное значение Array: не Array и не указатель (допуск записи) |
| 69 | `lmx-dev/kernel-3/kernel/walk.lm2:1735` | `state_array_scalar_to_int\valued` | FORM | значение скаляра Array: не Array и не указатель (допуск) |
| 70 | `lmx-dev/kernel-3/kernel/walk.lm2:1759` | `state_array_text_to_int\copied` | FORM | копирование Array: слева не указатель, допуск присваивания |
| 71 | `lmx-dev/kernel-3/kernel/walk.lm2:1761` | `state_array_text_to_int\copied` | FORM | копирование Array: та же проверка слева (допуск) |
| 72 | `lmx-dev/kernel-3/kernel/walk.lm2:1776` | `state_array_text_to_int\copied` | FORM | назначение в Array: указатель в приёмнике, элемент от правого |
| 73 | `lmx-dev/kernel-3/kernel/walk.lm2:1778` | `state_array_text_to_int\copied` | FORM | цель приёмника-указателя: целевой TYPE элемента |
| 74 | `lmx-dev/kernel-3/kernel/walk.lm2:1782` | `state_array_text_to_int\copied` | FORM | приёмник указателя: отказ (-1) |
| 75 | `lmx-dev/kernel-3/kernel/walk.lm2:1788` | `state_array_text_to_int\copied` | FORM | допуск длин элементов структуры не-указатель |
| 76 | `lmx-dev/kernel-3/kernel/walk.lm2:1869` | `state_through_text_to_int\written` | FORM | запись через указатель: модель цели (of_type) |
| 77 | `lmx-dev/kernel-3/kernel/walk.lm2:1916` | `state_through_fields_text_to_int\written` | FORM | запись через указатель в полях: модель цели |
| 78 | `lmx-dev/kernel-3/kernel/walk.lm2:1980` | `state_through_to_int\pointer` | FORM | through: указатель без поиска дает 1 (доступ через адрес) |
| 79 | `lmx-dev/kernel-3/kernel/walk.lm2:2166` | `state_many_size_text_to_int\held` | FORM | групповой размер: элемент структуры не-указатель |
| 80 | `lmx-dev/kernel-3/kernel/walk.lm2:2169` | `state_many_size_text_to_int\held` | FORM | групповое место: возврат note для элемента |
| 81 | `lmx-dev/kernel-3/kernel/walk.lm2:2272` | `state_many_size_text_to_int\held` | FORM | размер через указатели: снятие уровней |
| 82 | `lmx-dev/kernel-3/kernel/walk.lm2:2553` | `state_default_to_ref\value` | FORM | значение по умолчанию Array: не указатель, иначе 0 |
| 83 | `lmx-dev/kernel-3/kernel/walk.lm2:2941` | `state_array_inputs_text_to_int\copies` | FORM | входы Array: копируемые входы не указатели |
| 84 | `lmx-dev/kernel-3/kernel/walk.lm2:3256` | `state_unset_to_int\arrayed` | FORM | unset: Array не-указатель — признак arrayed |
| 85 | `lmx-dev/kernel-3/kernel/walk.lm2:3343` | `state_array_of_to_ref_lmx\of` | FORM | элемент Array: указатель не Array |
| 86 | `lmx-dev/kernel-3/kernel/walk.lm2:3353` | `state_array_of_to_ref_lmx\result` | FORM | описание элемента Array (result) |
| 87 | `lmx-dev/kernel-3/kernel/walk.lm2:3463` | `state_view_to_ref_lmx\classify` | FORM | вид представления: цель указателя головы |
| 88 | `lmx-dev/kernel-3/kernel/walk.lm2:3511` | `state_route_into_to_int\filling` | FORM | route_into: указатель приёмника дает 0 (допуск) |
| 89 | `lmx-dev/kernel-3/kernel/walk.lm2:3563` | `state_route_into_to_int\routed_into` | FORM | запись числа в место: числовое или указатель (допуск) |
| 90 | `lmx-dev/kernel-3/kernel/walk.lm2:3569` | `state_route_into_to_int\routed_into` | FORM | указатель к указателю: thread/message цели (допуск) |
| 91 | `lmx-dev/kernel-3/kernel/walk.lm2:3580` | `state_route_into_to_int\routed_into` | FORM | требуемый указатель дает допуск адреса |
| 92 | `lmx-dev/kernel-3/kernel/walk.lm2:3588` | `state_route_into_to_int\routed_into` | FORM | указатель и from model: допуск адреса |
| 93 | `lmx-dev/kernel-3/kernel/walk.lm2:3602` | `state_route_into_to_int\routed_into` | FORM | цель указателя-источника для адреса |
| 94 | `lmx-dev/kernel-3/kernel/walk.lm2:3610` | `state_route_into_to_int\routed_into` | FORM | символы к указателю: цель приёмника (допуск) |
| 95 | `lmx-dev/kernel-3/kernel/walk.lm2:3618` | `state_route_into_to_int\routed_into` | FORM | символы к указателю: элемент по приёмнику |
| 96 | `lmx-dev/kernel-3/kernel/walk.lm2:3631` | `state_route_into_to_int\routed_into` | FORM | указатель приёмника и число: bare_pointer для допуска |
| 97 | `lmx-dev/kernel-3/kernel/walk.lm2:3731` | `state_into_value_text_to_int\opening` | FORM | число в значение: не указатель и не магнитуда 0 — отказ |
| 98 | `lmx-dev/kernel-3/kernel/walk.lm2:3737` | `state_into_value_text_to_int\opening` | FORM | адрес в число: указатель приёмника и числовой источник |
| 99 | `lmx-dev/kernel-3/kernel/walk.lm2:3738` | `state_into_value_text_to_int\opening` | FORM | адрес в число: указатель приёмника (числовой) |
| 100 | `lmx-dev/kernel-3/kernel/walk.lm2:3739` | `state_into_value_text_to_int\opening` | FORM | два указателя: проверка совпадения моделей (alike) |
| 101 | `lmx-dev/kernel-3/kernel/walk.lm2:3782` | `state_model_text_to_int\spelled` | MOVE | печать модели: счёт @ при записи текста |
| 102 | `lmx-dev/kernel-3/kernel/walk.lm2:4139` | `state_node_text_to_int\variant` | ? | вариант узла: элемент-указатель; назначение не разобрано |
| 104 | `lmx-dev/kernel-3/kernel/walk.lm2:4309` | `arena_type_to_ref_lmx\target` | FORM | цель указателя (target): указатель даёт свою цель; иначе 0 |
| 105 | `lmx-dev/kernel-3/kernel/walk.lm2:4343` | `arena_left_right_to_int\comparable` | FORM | сравнимость: два указателя сравнимы |
| 106 | `lmx-dev/kernel-3/kernel/walk.lm2:4348` | `arena_left_right_to_int\scalars` | FORM | скаляры слева: не число и не указатель → 0 |
| 107 | `lmx-dev/kernel-3/kernel/walk.lm2:4350` | `arena_left_right_to_int\scalars` | FORM | скаляры справа: число или указатель |
| 108 | `lmx-dev/kernel-3/kernel/walk.lm2:4413` | `state_cell_pointer_to_int\takes` | FORM | указатель берётся по адресу: отказ при не-указателе |
| 109 | `lmx-dev/kernel-3/kernel/walk.lm2:4457` | `state_left_right_to_int\placed` | FORM | размещение слева-указатель: тип размера для арифметики |
| 110 | `lmx-dev/kernel-3/kernel/walk.lm2:5506` | `state_slot_indent_text_to_int\array_local` | FORM | локальный Array: цепочка указателей базы |
| 111 | `lmx-dev/kernel-3/kernel/walk.lm2:5508` | `state_slot_indent_text_to_int\array_local` | FORM | локальный Array: break при не-указателе |
| 112 | `lmx-dev/kernel-3/kernel/walk.lm2:5516` | `state_slot_indent_text_to_int\array_local` | FORM | локальный Array: смещение length при базе не-указателе |
| 113 | `lmx-dev/kernel-3/kernel/walk.lm2:6137` | `state_slot_indent_text_to_int\statement_once` | ? | указатели внутри оператора; назначение не разобрано |
| 114 | `lmx-dev/kernel-3/kernel/walk.lm2:6550` | `statement_once\else` | ? | оператор: указатель в месте; назначение не разобрано |
| 115 | `lmx-dev/kernel-3/kernel/walk.lm2:7122` | `state_text_to_int\written_type` | ? | записанный TYPE: цепочка указателей (глубина) |
| 116 | `lmx-dev/kernel-3/kernel/walk.lm2:7254` | `state_holder_text_to_int\own` | MOVE | текст владельца (печать lm_in_) |
| 117 | `lmx-dev/kernel-3/kernel/walk.lm2:7386` | `own\else` | FORM | массив владельца: не указатель |
| 118 | `lmx-dev/kernel-3/kernel/walk.lm2:7502` | `aliases\else` | FORM | псевдоним Array: не указатель → 2 |
| 119 | `lmx-dev/kernel-3/kernel/walk.lm2:9255` | `state_slot_out_to_int\index` | FORM | индекс через указатель: структура не-указатель по значению |
| 120 | `lmx-dev/kernel-3/kernel/walk.lm2:9258` | `state_slot_out_to_int\index` | FORM | индекс через указатель: правило о цели указателя |
| 121 | `lmx-dev/kernel-3/kernel/walk.lm2:9301` | `state_slot_out_to_int\indexed` | FORM | indexed: указатель на цель элемента |
| 122 | `lmx-dev/kernel-3/kernel/walk.lm2:9344` | `state_slot_out_to_int\described` | FORM | описание значения: не Array — отказ |
| 123 | `lmx-dev/kernel-3/kernel/walk.lm2:9399` | `state_slot_out_to_int\foreign` | FORM | Array не указатель на элемент: отказ |
| 124 | `lmx-dev/kernel-3/kernel/walk.lm2:9672` | `state_slot_out_to_int\infix` | FORM | сравнение: указатель с другой стороны |
| 125 | `lmx-dev/kernel-3/kernel/walk.lm2:9712` | `else\else` | FORM | составное присваивание: указатель-результат, левое не указатель → отказ |
| 127 | `lmx-dev/kernel-3/kernel/walk.lm2:9811` | `state_slot_out_to_int\conditional` | FORM | ?: первый операнд — скаляр; указатель отказ |
| 128 | `lmx-dev/kernel-3/kernel/walk.lm2:9845` | `state_type_name_to_ref_lmx\member` | FORM | член через указатель: снятие до имени контейнера |
| 129 | `lmx-dev/kernel-3/kernel/walk.lm2:10340` | `names\else` | FORM | имя куска Array (не указатель) |
| 130 | `lmx-dev/kernel-3/kernel/walk.lm2:10755` | `state_auto_to_ref_lmx\spelling` | MOVE | имя auto: снятие указателей при записи имени |
| 131 | `lmx-dev/kernel-3/kernel/walk.lm2:10809` | `state_auto_common_to_ref_lmx\merged` | FORM | общий TYPE: указатель held или given |
| 132 | `lmx-dev/kernel-3/kernel/walk.lm2:11599` | `state_leaving_to_int\leaves` | FORM | leaves: указатель с целью — переход |
| 133 | `lmx-dev/kernel-3/kernel/walk.lm2:11616` | `state_leaving_to_ref_lmx\system_name` | ? | системное имя через указатель |
| 134 | `lmx-dev/kernel-3/kernel/walk.lm2:11633` | `state_leaving_to_size_t\levels` | FORM | уровни указателей: счёт |
| 135 | `lmx-dev/kernel-3/kernel/walk.lm2:11684` | `state_slot_indent_text_to_int_cells\returned` | FORM | возврат слота: не указатель или нет цели → -1 |
| 136 | `lmx-dev/kernel-3/kernel/walk.lm2:12516` | `else\else` | FORM | форма массива: цепочка указателя |
| 137 | `lmx-dev/kernel-3/kernel/walk.lm2:12571` | `else\else` | FORM | аргумент Array не указатель (допуск) |
| 138 | `lmx-dev/kernel-3/kernel/walk.lm2:12597` | `else\else` | FORM | вход типа @T требует указатель (отказ) |
| 139 | `lmx-dev/kernel-3/kernel/walk.lm2:12703` | `state_step_out_to_int\indexed` | FORM | индекс через указатель: элемент цели |
| 140 | `lmx-dev/kernel-3/kernel/walk.lm2:12723` | `indexed\else` | FORM | индекс структуры не-указатель по значению |
| 141 | `lmx-dev/kernel-3/kernel/walk.lm2:12826` | `state_slot_origin_to_ref_lmx\asked` | FORM | origin: цель указателя (адрес) |
| 142 | `lmx-dev/kernel-3/kernel/walk.lm2:12947` | `state_root_places_to_int\opened` | FORM | открытие места по адресу: указатель меты |
| 143 | `lmx-dev/kernel-3/kernel/walk.lm2:12954` | `state_root_places_to_int\opened` | MOVE | печать меты: lm_w_ (метка) |
| 144 | `lmx-dev/kernel-3/kernel/walk.lm2:13003` | `state_met_text_to_int\spot` | FORM | место по указателю: spot 2 |
| 145 | `lmx-dev/kernel-3/kernel/walk.lm2:13283` | `state_slot_text_to_int\square` | FORM | элемент Array структур: не указатель (note) |
| 146 | `lmx-dev/kernel-3/kernel/walk.lm2:13642` | `state_slot_text_to_int\framed` | MOVE | печать приведения (cast) к указателю |
| 147 | `lmx-dev/kernel-3/kernel/walk.lm2:13709` | `state_slot_text_to_int\through_call` | FORM | форма через вызов: цепочка указателей формы |
| 148 | `lmx-dev/kernel-3/kernel/walk.lm2:13917` | `state_slot_text_to_int\array_size` | FORM | sizeof Array: не указатель |
| 149 | `lmx-dev/kernel-3/kernel/walk.lm2:13947` | `array_size\else` | FORM | sizeof Array: held = shown (не указатель) |
| 150 | `lmx-dev/kernel-3/kernel/walk.lm2:13976` | `array_size\else` | FORM | sizeof указателя на Array: отказ |
| 151 | `lmx-dev/kernel-3/kernel/walk.lm2:13988` | `array_size\else` | FORM | sizeof Array структур: отказ |
| 152 | `lmx-dev/kernel-3/kernel/walk.lm2:14604` | `state_slot_text_to_int\path` | FORM | путь через элемент структуры (не указатель) |
| 153 | `lmx-dev/kernel-3/kernel/walk.lm2:15366` | `bind_write\else` | FORM | привязка записи: Array не указатель (допуск аргумента) |
| 154 | `lmx-dev/kernel-3/kernel/walk.lm2:15493` | `bind_write\else` | FORM | формальный Array не указатель (допуск) |
| 155 | `lmx-dev/kernel-3/kernel/walk.lm2:17521` | `state_slot_serial_answer_indent_text_to_int\row` | ? | строка ответа: графический признак не разобран |
| 156 | `lmx-dev/kernel-3/kernel/walk_text.lm2:123` | `arena_type_text_to_int\spelled` | MOVE | печать @ в тексте TYPE |
| 157 | `lmx-dev/kernel-3/kernel/writer.lm2:576` | `state_slot\valued` | ? | запись значения структуры-указателя; назначение не разобрано |

## Копии корня в переменную

| файл:строка | метод | класс | что делает |
|---|---|---|---|
| `lmx-dev/kernel-3/kernel/admission.lm2:656` | `addressed` | FORM | bare := указатель; передаётся в admits как тип адреса |
| `lmx-dev/kernel-3/kernel/interpreter.lm2:814` | `passes` | FORM | any := указатель; place = any || given = any — допуск указателя |
| `lmx-dev/kernel-3/kernel/walk.lm2:3632` | `routed_into` | FORM | bare_pointer := указатель; передаётся в admits |
| `lmx-dev/kernel-3/kernel/reparent.lm2:293` | `context_subject\scan` | FORM | element := указатель для структуры (sizeof-ширина элемента); для символов перезаписывается dense |
| `lmx-dev/kernel-3/kernel/retention.lm2:174` | `scratch_owner_branch\collect` | FORM | element := указатель для структуры; для символов перезаписывается |

## Не проверки (построения или определение)

| файл:строка | что делает |
|---|---|
| `lmx-dev/kernel-3/kernel/arrays.lm2:638` | конструирует указатель элемента, не проверяет |
| `lmx-dev/kernel-3/kernel/arrays.lm2:665` | конструирует указатель элемента, не проверяет |
| `lmx-dev/kernel-3/kernel/builder.lm2:566` | конструирует TYPE указателя для intern |
| `lmx-dev/kernel-3/kernel/builder.lm2:819` | конструирует TYPE указателя для intern |
| `lmx-dev/kernel-3/kernel/literal.lm2:641` | конструирует указатель для literal_spelling |
| `lmx-dev/kernel-3/kernel/types.lm2:300` | конструирует корень thread_pointer |
| `lmx-dev/kernel-3/kernel/types.lm2:301` | конструирует корень message_pointer |
| `lmx-dev/kernel-3/kernel/types.lm2:303` | конструирует корень lmx_pointer |
| `lmx-dev/kernel-3/kernel/types.lm2:590` | конструирует pointer_type для записи полей |
| `lmx-dev/kernel-3/kernel/walk.lm2:9733` | конструирует указатель для префиксного выражения |
| `lmx-dev/kernel-3/kernel/walk.lm2:4273` | определение arena_type_to_int\pointer (сам предикат) |

## Для bigint

- Места класса FORM, которые решают допуск и конверсию (`admission`, `route_into`, `array_*` и `slot_*` в walk.lm2), привязаны к корню указателя напрямую: если у указателя на bigint будет свой корень или TYPE, их придётся трогать.
- Классы «?» (14 мест) не разобраны до тела. Для окончательного класса нужен разбор тела каждого из них.
- Классы даны по двум строкам после условия и по имени метода; тела длинных методов целиком не читались.
