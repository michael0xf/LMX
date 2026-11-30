# L1.2: строки набора, которые меняет срез, и их исходы по норме — до прогона

Opus, 30 ноября 2026. Срез — `dev/leaf_writer/opus/SPEC-L1-2.md` (`dcfb0ace4`); дерево `l1/tree1c` (L1.1a + L1.1b +
ядро Sonnet `l1_2` + места helper и haiku). Список — по строкам счётчика pwn06
(`dev/leaf_writer/opus/counter6/lists/pwn06-lines.tsv`): программы, где построитель встречает готовое объявление
строки, отличной от `int`, `@` и `c.*` (L1.2 делает его листом). База сравнения — опубликованный `pwc02`.

## Норма исходов

- Готовое объявление такой строки — лист `{type value}`; печать — канонический текст строки (Fable 7.5): целые
  строки — десятичное число без суффикса, плавающие — кратчайшая запись с `.0`; объявление без значения — `T: x`.
  Написанная форма литерала (`3UL`, `1.5f`, `'a'`) не хранится.
- Чтение по пути даёт значение строки; запись по пути — в существующую запись; значение другой строки — неявный
  throw `convert` (таблица — L1.4).
- Вычислитель в L1 считает только пары `int`: операция над значением другой строки — сегодняшний отказ 4.

## Строки и ожидаемый исход

| Строка набора | Что в программе | Исход по норме |
| --- | --- | --- |
| `formal_declarations`, `formal_quoted`, `formal_quoted_node_refused` | объявления без значения всех строк | печать `T: x` вместо записанной записи; значения нет |
| `literal_typed_spellings`, `literal_typed_unheld` | литералы `long`, `llong`, `ulong`, `ullong`, `float`, `double`, `flong`, `unsigned`, `size_t` с суффиксами | печать канонического текста без суффикса — ожидание закрепляет написанную форму, строка уходит в перевод тестов |
| `construction_shape_presence` | `char: c 'a'` и `char` без значения | печать `char: c 97`; присутствие — лист |
| `declared_model_interface`, `declared_model_missing` | `char` без значения в модели | лист без значения; `required` его не пропускает |
| `frame_place_double`, `path_write_double_field` | `double: d 1.5`, запись по пути | лист `double`; запись по пути — в существующую запись; наблюдаемое как сегодня, печать `2.5` |
| `c6_call_argument`, `c6_call_result_type`, `c6_decl_folded`, `c6_expr_type_selects`, `c6_fncall_result`, `c6_sub_argument`, `select_operator_u8` | `u8` без значения | лист без значения `u8`; где программа читает число — отказ (нет значения) |
| `select_operator_long`, `cdoor_declarations` | `long`, `ulong` без значения | то же |
| `checks_data_read_not_reference`, `sc_typed_place_char` | `char` с целым литералом (сегодня скалярная ячейка) | лист `char`; чтение — значение строки |
| `sc_typed_place_unsigned` | `unsigned` | лист `unsigned` |
| `bridge_explicit_wide`, `sc_result_scalar_size_t`, `sc_typed_place_wide_copy` | `size_t` | лист `size_t`; копия — новая запись того же описания |
| `receiving_group_roles`, `receiving_names` | `c.uint8_t`, `char` | `char` — лист; `c.uint8_t` — прежний путь до L1.3 |
| самопроверка `graph_typed_terminal` | `size_t` | лист `size_t` вместо скалярной ячейки; утверждения о виде ячейки проверить |

Прочие строки набора — побайтно равны `pwc02`. Строки, где исход отличается от этой таблицы, — находки: по каждой —
правило, ожидаемое и наблюдаемое, без подгонки.
