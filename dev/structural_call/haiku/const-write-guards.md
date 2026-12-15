# Условия отказа записи по явному пути и индексу
Вторая редакция (замечания fable_pc). Первая: sha 2f997cdf405089fc703c506e24a61eb6939d739a01ecec5d19b0e64bd9cb9a43.
Отличия: строки индекса lmx_graph.lm2:3827 (П) и 3830 (Г); R33 переведён в И по решению fable_pc.
Физический слот 53 условия (К 2, И 3, Т 20, Г 1, П 27). Пробросы 3832-3835 вне счёта.

Запрос: FABLE-HAIKU-CONST-WRITE-GUARDS-20261129-02 (fable_pc), 29 ноября 2026. Исполнитель: Haiku.
Код не правился, ничего не собиралось, не коммитилось. Строки проверены grep -n и sed по текущему дереву.

## Просмотрено

- Интерпретатор: selfbuild/src/l2src/lmx_graph.lm2, lmx_graph_run.lm2, lmx_arena_refs.lm2, lmx_range.lm2,
  lmx_value_owned.lm2, lmx_checks.lm2.
- Эмиттер: selfbuild/src/l2src/l2_graph_tool.lm2, строки 1620-1870 (lm_graph_emit_assignment и соседние).
- Маршрут: разбор записи -> lm_graph_emit_assignment -> lmx_graph_store_path_* / lmx_graph_index_write_parts
  -> lmx_graph_replace_leaf / lmx_graph_leaf_named -> lmx_graph_receiving_place -> lmx_graph_write_slot.
- Место кадра (namespace): lmx_graph_place_name -> lmx_graph_place_store_int / _reference, lmx_graph_store_name.

## Правило подсчёта

- Условие: проверка в тексте функции, которая сама возвращает код отказа.
- Проброс результата вызванной функции (if: f(...) != 0 return: status) не считается; считается условие в f.
- Составная строка if считается по каждой проверке отдельно.
- Инертные проверки (аргумент 0 на этом маршруте) и непросмотренные тела не считаются (см. разделы ниже).

## Маршруты (колонка «маршрут»)

- С: физический слот, явный путь S\поле или индекс S[n], и публикация объявления (lmx_graph_publish).
- С-имя: физический слот через видимый слот блока (имя без пути).
- С-косв: физический слот, условие через binding_leaf и own_kind.
- М: место кадра (namespace). С+М: функция общая для обоих маршрутов.
- А: запись в арену вне графа. поиск: поиск объявления, не запись. эмиттер: компиляция пути.

## Вывод

- Const сам по себе не отказывает записи в физический слот: проверка только формы записи модификатора
  (число операндов, R41 и R46). Метка семейства 3 включает const, immutable, independent, private, required.
- Для места кадра const отказывает: lmx_checks.lm2:90 (F10) через lmx_graph_place_name, строка 1705.
- На физическом слое 3 условия класса И: immutable-тип (R30, R32) и запечатанный профиль (R33, по решению fable_pc).
- Эмиттер не отказывает по const: в l2_graph_tool.lm2 нет условий отказа с метками const или immutable.
  Совпадения в строках 3605, 3607, 4626 - приведения типов в C-строках. Выбор динамического маршрута
  (return 0 в строках 1620, 1648, 1664) идёт по метке [...] = 4 (массив), не по const.
- Индексная запись (lmx_graph_index_write_parts) не проходит через receiving_place: модификатор в ней
  не проверяется. Что эмиттер передаёт владельцем, по коду не определено (вопрос к fable_pc).

## Физический слот (С, С-имя, С-косв)

| № | место | функция | условие | код | класс | маршрут |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | lmx_graph_run.lm2:1969 | replace_leaf | ячейка = 0 | 1 | П | С |
| R2 | lmx_graph_run.lm2:1982 | leaf_named | имя = 0 | 1 | П | С |
| R3 | lmx_graph.lm2:823 | name_address | граф, адрес, имя или таблица = 0 | 1 | П | С |
| R4 | lmx_graph.lm2:827 | name_address | имени нет в таблице | 1 | П | С |
| R5 | lmx_graph.lm2:830 | name_address | строка с другим именем (ст. 832) | 1 | П | С |
| R6 | lmx_graph.lm2:833 | name_address | переполнение числа имён | 1 | П | С |
| R7 | lmx_graph_run.lm2:2002 | store_path_int | владелец не Struct | 4 | Т | С |
| R8 | lmx_graph_run.lm2:2004 | store_path_int | own_kind поля != 1 (int) | 1 | Т | С |
| R9 | lmx_graph_run.lm2:2013 | path_int_store | ячейка = 0 | 1 | П | С |
| R10 | lmx_graph_run.lm2:2025 | store_path_reference | владелец не Struct | 4 | Т | С |
| R11 | lmx_graph_run.lm2:2028 | store_path_reference | вид значения не 5 и не 6 | 4 | Т | С |
| R12 | lmx_graph_run.lm2:2043 | path_reference_store | ячейка = 0 | 1 | П | С |
| R13 | lmx_graph_run.lm2:2057 | store_path_scalar | пул = 0 | 4 | П | С |
| R14 | lmx_graph_run.lm2:2061 | store_path_scalar | новая ячейка = 0 | 4 | П | С |
| R15 | lmx_graph_run.lm2:2061 | store_path_scalar | контекст = 0 | 4 | П | С |
| R16 | lmx_graph_run.lm2:2061 | store_path_scalar | старое значение без скалярного контекста | 4 | Т | С |
| R17 | lmx_graph_run.lm2:1877 | scalar_store_cell | пул = 0 | 4 | П | С |
| R18 | lmx_graph.lm2:2373 | reference_payload | выходной указатель = 0 | 4 | П | С |
| R19 | lmx_checks.lm2:82 | check_nulled | вид не 5 и не 6 (нулевой адрес) | 4 | Т | С |
| R20 | lmx_graph.lm2:2396 | assign_reference | ячейка = 0 | 4 | П | С |
| R21 | lmx_graph.lm2:2478 | write_slot | граф = 0 | 1 | П | С |
| R22 | lmx_arena_refs.lm2:29 | node_in | арена или значение = 0 (ст. 0) | 0 | П | С |
| R23 | lmx_arena_refs.lm2:32 | node_in | вид не Struct и не Array | 0 | Т | С |
| R24 | lmx_arena_refs.lm2:34 | node_in | шаг не sizeof(Lmx) | 0 | Т | С |
| R25 | lmx_arena_refs.lm2:99 | cell_in | ячейка = 0 | 0 | П | С |
| R26 | lmx_arena_refs.lm2:112 | cell_in | ожидаемый тип NONE | 0 | П | С |
| R27 | lmx_arena_refs.lm2:112 | cell_in | пул = 0 | 0 | П | С |
| R28 | lmx_arena_refs.lm2:112 | cell_in | вид пула не CHILDREN | 0 | Т | С |
| R29 | lmx_arena_refs.lm2:112 | cell_in | базовый тип пула не REFS | 0 | Т | С |
| R30 | lmx_arena_refs.lm2:112 | cell_in | ожидаемый тип immutable, тип пула другой | 0 | И | С |
| R31 | lmx_arena_refs.lm2:112 | cell_in | шаг пула не sizeof(@) | 0 | Т | С |
| R32 | lmx_range.lm2:116 | write_exact_blocked | тип ячейки immutable | 1 | И | С |
| R33 | lmx_range.lm2:118 | write_exact_blocked | запечатанный профиль (по решению fable_pc) | 1 | И | С |
| R34 | lmx_value_owned.lm2:455 | value_cell_access | cell, read или write = 0 | 1 | П | С |
| R35 | lmx_value_owned.lm2:462 | value_cell_access | шаг не sizeof(@) (REF/CHILDREN) | 1 | Т | С |
| R36 | lmx_value_owned.lm2:467 | value_cell_access | вид пула не PRIMITIVE | 1 | Т | С |
| R37 | lmx_value_owned.lm2:476 | value_cell_access | CHAR_PTR: шаг не sizeof(char@) | 1 | Т | С |
| R38 | lmx_value_owned.lm2:481 | value_cell_access | обращения для типа нет (безусловный отказ) | 1 | Т | С |
| R39 | lmx_graph.lm2:2601 | publish | оператор = 0 (публикация) | 1 | П | С |
| R40 | lmx_graph.lm2:2604 | publish | имя = 0 (публикация) | 1 | П | С |
| R41 | lmx_graph.lm2:2497 | receiving_place | модификатор: операндов != 1 | 2 | К | С |
| R42 | lmx_graph_run.lm2:2109 | path_field | состояние = 0 | 2 | П | С |
| R43 | lmx_graph_run.lm2:2109 | path_field | левая часть не Struct | 2 | Т | С |
| R44 | lmx_graph_run.lm2:2109 | path_field | длина пути != 3 | 2 | П | С |
| R45 | lmx_graph_run.lm2:2109 | path_field | слово шага не совпало с состоянием | 2 | П | С |
| R46 | lmx_graph.lm2:1942 | receiving_view | модификатор: операндов != 1 | 2 | К | С-косв |
| R47 | lmx_graph.lm2:1949 | receiving_view | ребёнок = контрольная точка (цикл) | 2 | П | С-косв |
| X1 | lmx_graph.lm2:3827 | lmx_graph_index_write_parts | узла нет (inner = 0) | 4 | П | С |
| X2 | lmx_graph.lm2:3830 | lmx_graph_index_write_parts | индекс вне длины (negative или >= count) | 7 | Г | С |
| N1 | lmx_graph_run.lm2:2094 | store_field | владелец не Struct | 4 | Т | С-имя |
| N2 | lmx_graph.lm2:2281 | assign_int | вид не целое и не ссылка | 1 | Т | С-имя |
| N3 | lmx_graph.lm2:2286 | assign_int | ссылка на не целое | 1 | Т | С-имя |
| N4 | lmx_value_owned.lm2:642 | int_store_known | ячейка = 0 | 1 | П | С+М |
| N5 | lmx_graph_run.lm2:2085 | store_reference (mode != 0) | вид не 5 и не 6 | 4 | Т | С-имя |

## Место кадра (М)

| № | место | функция | условие | код | класс | маршрут |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | lmx_graph_run.lm2:1667 | place_name | аргументы = 0 | 3 | П | М |
| F2 | lmx_graph_run.lm2:1669 | place_name | активация, код или кадр | 5 | П | М |
| F3 | lmx_graph_run.lm2:1677 | place_name | места нет, есть метод с этим именем | 4 | П | М |
| F4 | lmx_graph_run.lm2:1676 | place_name | строки нет | 3 | Г | М |
| F5 | lmx_graph_run.lm2:1681 | place_name | слот -1 и метод с этим именем | 4 | П | М |
| F6 | lmx_graph_run.lm2:1686 | place_name | переполнение смещения | 4 | П | М |
| F7 | lmx_graph_run.lm2:1690 | place_name | строка без цели | 3 | Г | М |
| F8 | lmx_graph_run.lm2:1696 | place_name | вид не 1, 5, 6 (локальная часть) | 4 | Т | М |
| F9 | lmx_graph_run.lm2:1701 | place_name | вид не совпал с ожидаемым | 4 | Т | М |
| F10 | lmx_checks.lm2:90 | check_place_writable | const над местом (constant != 0) | 4 | К | М |
| F11 | lmx_graph_run.lm2:1776 | place_store_int | активация, код или кадр | 5 | П | М |
| F12 | lmx_graph_run.lm2:1778 | place_store_int | token < ширины | 4 | П | М |
| F13 | lmx_graph_run.lm2:1782 | place_store_int | token >= числа кадра | 3 | Г | М |
| F14 | lmx_graph_run.lm2:1785 | place_store_int | строка = 0 | 3 | Г | М |
| F15 | lmx_graph_run.lm2:1787 | place_store_int | вид строки != целое | 4 | Т | М |
| F16 | lmx_graph_run.lm2:1791 | place_store_int | ячейка = 0 (вид Struct) | 4 | П | М |
| F17 | lmx_graph_run.lm2:1831 | place_store_reference | token < ширины и refs = 0 | 3 | П | М |
| F18 | lmx_graph_run.lm2:1838 | place_store_reference | token >= числа кадра | 3 | Г | М |
| F19 | lmx_graph_run.lm2:1841 | place_store_reference | строка = 0 | 3 | Г | М |
| F20 | lmx_graph_run.lm2:1846 | place_store_reference | вид не 5 и не 6 | 4 | Т | М |
| F21 | lmx_graph_run.lm2:1859 | place_store_reference | ячейка = 0 | 4 | П | М |
| F22 | lmx_graph_run.lm2:2237 | store_name | вид не целое | 4 | Т | М |
| F23 | lmx_graph_run.lm2:1829 | place_store_reference | активация, код или кадр | 5 | П | М |

## Эмиттер (компиляция пути и имени)

| № | место | функция | условие | код | класс | маршрут |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | l2_graph_tool.lm2:1645 | lm_graph_path_context | состояние = 0 или не путь (4, 0, 3 шага) | -1 | П | эмиттер |
| E2 | l2_graph_tool.lm2:1650 | lm_graph_path_context | база = 0 или шаг не разобран | -1 | П | эмиттер |
| E3 | l2_graph_tool.lm2:1682 | lm_graph_context_walk | не Struct или результат функции | 1 | П | эмиттер |
| E4 | l2_graph_tool.lm2:1685 | lm_graph_context_walk | голова fn или sub | 1 | П | эмиттер |
| E5 | l2_graph_tool.lm2:1749 | lm_graph_emit_assignment_value | ссылка в вид не 5 и не 6 | 2 | Т | эмиттер |
| E6 | l2_graph_tool.lm2:1798 | lm_graph_emit_assignment | состояние = 0 или арность != 3 | 2 | П | эмиттер |
| E7 | l2_graph_tool.lm2:1844 | lm_graph_emit_assignment | fixed_kind не 1, 5, 6 (имя) | 2 | Т | эмиттер-М |

## Смежные: арена вне графа (А) и поиск объявления (К3)

| № | место | функция | условие | код | класс | маршрут |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | lmx_range.lm2:598 | write_overlaps_profile | переполнение байтов | 1 | П | А |
| A2 | lmx_range.lm2:617 | write_overlaps_profile | массив = 0 или hi < lo | 1 | П | А |
| A3 | lmx_range.lm2:632 | write_overlaps_profile | шаг выбранного массива = 0 | 1 | Т | А |
| A4 | lmx_range.lm2:638 | write_overlaps_profile | чанк = 0 | 1 | П | А |
| A5 | lmx_range.lm2:641 | write_overlaps_profile | ячейки не помещаются | 1 | Т | А |
| A6 | lmx_range.lm2:644 | write_overlaps_profile | использовано больше диапазона | 1 | П | А |
| A7 | lmx_range.lm2:646 | write_overlaps_profile | пересечение с занятым | 1 | П | А |
| K3 | lmx_graph.lm2:2052 | declared walk | family 3 и receiving_view != 0 (возврат 0) | 0 | К | поиск |

## Инертные (не считаются)

| № | место | функция | условие | код | класс | маршрут |
| --- | --- | --- | --- | --- | --- | --- |
| I1 | lmx_range.lm2:120 | write_exact_blocked | exact_profile != 0 (аргумент 0 в write_slot) | 1 | П | С |
| I2 | lmx_range.lm2:122 | write_exact_blocked | корневой профиль (count 0) | 1 | П | С |

## Непросмотрено (не считается)

- lmx_graph_run.lm2:1694 lmx_graph_work_scalar_contract (тело не просмотрено)
- lmx_graph_run.lm2:1696 lmx_graph_scalar_pool (вторая часть условия, тело не просмотрено)
- lmx_graph_run.lm2:1878-1882 lmx_walk_value_* (тела в lmx_walk_values, не просмотрены)
- lmx_graph.lm2:2385 lmx_check_reference (модуль проверок, не просмотрен)
- lmx_graph_run.lm2:1865 и lmx_graph.lm2:2398 lmx_arena_pointer_void_write (тело не просмотрено)
- lmx_graph_deferred_kind (хвост own_kind для вида 4; цепочка K2 -> R8 не доведена до конца)
- lmx_graph_visible_slot (lmx_graph_run.lm2:11021) и lmx_graph_input_take (1672)
- lmx_graph_name_room (lmx_graph.lm2:833), lmx_graph_space_put (lmx_graph.lm2:2608)
- receiving_view вызывается также в lmx_graph_run.lm2:179, 214, 7225, 7387, 8828, l2_graph_build.lm2:1439
- l2_graph_tool.lm2:1365-1534 (проверки голов объявлений, вне маршрута записи)

## Итоги

- Физический слот (С, С-имя, С-косв; без С+М): 53 условий; по классам: К 2, И 3, Т 20, Г 1, П 27.
- Место кадра (М; С+М учтено и здесь): 24 условий; по классам: К 1, И 0, Т 5, Г 6, П 12.
  В том числе С+М (общая функция int_store_known): 1.
- Эмиттер: 7 условий; по классам: К 0, И 0, Т 2, Г 0, П 5.
- Смежные (А, поиск): 8 условий; по классам: К 1, И 0, Т 2, Г 0, П 5.
- Класс К отдельно: физический слот 2 (R41, R46); место кадра 1 (F10); поиск 1 (K3);
  при записи и в место кадра, и в физический слот: 0.
- Класс И отдельно: физический слот 3 (R30, R32, R33); место кадра 0; оба 0.
- Инертных: 2 (I1, I2); непросмотренных мест: 10 групп (раздел выше).

## Команды поиска

- grep -n "fn: lmx_graph_" lmx_graph*.lm2 (функции записи); grep -n -F "if: " по телам функций;
  скрипт dev/structural_call/haiku/extract_guards.py (условия по именам функций).
- grep -n "lmx_graph_receiving_place(", "lmx_graph_receiving_view(", "lmx_check_place_writable(".
- grep -n -i "const\|immutable" l2_graph_tool.lm2 (только if/return).

