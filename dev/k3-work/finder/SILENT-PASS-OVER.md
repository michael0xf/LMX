# Места, где строка программы или тела пропускается без текста, отказа и заметки

Запрос opus (после ошибки walk.lm2:6100: строка корня принята за объявление и пропущена без слова). База: `lmx-dev/kernel-3/kernel/` на main 515365346 (HEAD a583ee042 у меня; файлы не менялись). Только чтение, ничего не запускал.

## Охват

- `continue` в walk.lm2 (42), unit.lm2 (6), interpreter.lm2 (4), interpreter_post.lm2 (0): **52** строки (см. `scratchpad/continues.txt`).
- Тихие `return: 0` в обходе корня и операторов: walk.lm2 в диапазоне 6040–6112 (корневой оператор) и около `state_slot_indent_text_to_int\statement_once` — разобрал 6040–6112 полностью; остальные `return: 0` в walk.lm2 (их сотни) **не просмотрены**, их классы описаны в разделе 3.
- Чтение по строке: условие — ближайший `if:` выше. Где условие не выделилось, помечено «не judged».

Вердикты: **D** — сюда попадают только объявления, комментарии, импорт, модификаторы и служебные ячейки; **S** — сюда может попасть оператор (statement); **?** — не judged, и указано, какая форма покажет.

## 1. `continue` (52)

| файл | строка | метод (группа\метод) | условие / что попадает | вердикт |
| --- | ---: | --- | --- | --- |
| walk | 844 | `state_modified_to_int\groups_only` | `kind` = comment, skip, disabled_group, disabled_square… | D (комментарий, отключённый) |
| walk | 851 | `state_modified_to_int\groups_only` | `label` = `end`, `include`, `import`, `os` | D (служебные слова тела) |
| walk | 2045, 2063 | `state_many_text_to_int\assigned` | условия не выделились | ? — форма: массив входов группы с `i`-счётчиком |
| walk | 2298 | `state_many_slot_to_int\unfolded` | comment, skip, disabled | D |
| walk | 2784 | `state_default_text_to_int\prologue` | `needed_value = 0` или `index > 63` — вход без значения | D (объявленный вход) |
| walk | 2862, 2865, 2904, 2907, 2937 | `state_own_inputs_text_to_int\taken`, `state_array_inputs_text_to_int\copies` | вход пуст, не в списке входов, не массив | D (входы группы) |
| walk | 4771 | `state_places_names_collect\collect` | `state_asked_to_int\disabled` | D (отключённая ячейка) |
| walk | 5777, 5787, 5809 | `array_local`, `array_block` | элемент записи/строки/метка строки (`by_record`, `string_mark`, `comment`) | D (элементы массива, не операторы) |
| walk | 6986 | `state_holder_text_to_int\own` | `array_of` — массив-вход | D |
| walk | 7667, 7680 | `state_table_to_int\scan` | конец имени, символ не-слово | не строка программы (разбор имени) |
| walk | 9035, 11474, 12389, 12626, 13865 | `state_slot_out_to_int`, `state_slot_text_to_int\…`, `bind_write` | аргумент — mark / string_mark / comment | D (аргументы вызова, не операторы) |
| walk | 9697 | `state_holder_name_to_ref_lmx\level` | `other = 0` | ? — форма: имя, найденное в двух уровнях |
| walk | 9801 | `state_holder_at_to_int\import_cell` | `one = 0` | D (импорт, если подтверждено) |
| walk | 10789, 10796, 10803 | `state_text_to_int_cells\local_cells` | `leaving`, `joined`, `cell_name` = 0 | ? |
| walk | 11514 | `advance` (`square`) | цель — квадратная скобка | не оператор (скобки Array) |
| walk | 12422 | `plain` (`door_word`) | дверь `c.`-имени | не оператор (вызов двери) |
| walk | 12449, 13320, 13588, 13960 | `state_slot_text_to_int\plain` и `hidden`, `path`, `bind_write` | условия не выделились | ? — форма: вызов с операндами-путями |
| walk | 13040 | `state_slot_text_to_int\…` | `at >= length(node)` | конец узла (не строка) |
| walk | 13233, 13259, 13263 | `state_slot_text_to_int\hidden` | скрытые места владельца, `want_name` | D (скрытые формалы) |
| walk | 14731, 14739 | `state_value_call_to_int\whole` | группа; `?:` с 3 элементами | не оператор (выражения) |
| walk | 15694 | `state_slot_indent_text_to_int_faults\caught` | comment, skip, declaration, record | D (объявления и записи) |
| walk | 16052 | `state_slot_serial_answer_indent_text_to_int\row` | литерал в массиве | D (литерал строки) |
| unit | 667 | `state_root_key_to_int\from` | условие не выделилось | ? |
| unit | 1055, 1060 | `state_text_to_int\native_names` | `protos` / `top = 0` | D (узлы группы, не операторы) |
| unit | 1137, 1146, 1161 | `state_text_head_to_int\fill` | метка `\001`, `H` | не строка программы (разметка текста) |
| interpreter | 1732 | `state_slot_to_int\called` | `state_slot_to_int\disabled` | D |
| interpreter | 2437 | `state_structure_to_int\statements` | comment, skip, mark, string_mark, disabled_mark… (список в строке обрезан в моём выводе) | D (комментарий, метка, отключённая) |
| interpreter | 2442 | `state_structure_to_int\statements` | `walking` и `state_slot_to_int\disabled` — имя начинается с `#` | **S** — отключённый оператор (см. п. 2.2) |
| interpreter | 3652 | `arena_service_letter\answer` | условие не выделилось | ? |

## 2. Сначала — те, куда может попасть оператор (по одной маленькой программе, не запускал)

### 2.1 Корневой оператор, принятый за объявление: walk.lm2:6091–6112

Цепочка для строки корня (`state\r0 != 0 && state\list = state\method && state\method = state\code_root && name != 0 && said != return`):
- 6092–6095: `include end import os` (return 0); `layout tls prototype` без методов (return 0); `sys.c` реестры (return 0); группы под модификатором (`groups_only`, return 0).
- 6096–6099: `name :: description` (return 0).
- **6100–6112**: `declared_cell := Walk\state_holder_name_to_ref_lmx\level(state state\method name)`; если `state\named = 1 && declared_cell = body && name != "\\" && dotted_line = 0` — `return: 0` (тихо).

Вердикт: **S**. Строка-оператор попадает сюда, когда имя строки находит её же уровень (в корне мало строк), то есть `level` возвращает саму строку. Для точной формы: имя — голое слово без точки и без `\`, в корне нет другого объявления с этим именем.

Маленькая программа (не запускалась):
```
Probe:
    import: @layout
    return: int
    run:
        lonely
        return: 0
```
Ожидаемое по коду: строка `lonely` в корне (или в теле `run`, если корень — `run:` тела) — путь 6100–6112 даёт `return 0`, и оператор молча не записан. Вариант для проверки «не записан»: `lonely()` (вызов без аргументов) и `lonely` (голое имя) — сравнить вывод.

### 2.2 Отключённый оператор: interpreter.lm2:2442

Строка, имя которой начинается с `#`, пропускается (`at := at + 1U; continue`). Это намеренно (закомментированная строка), но это оператор, а не текст.

Маленькая программа:
```
Probe:
    x :int 1
    #x := 5
    return: x
```
Ожидаемое: `#x := 5` пропускается; `return: x` даёт 1. Если нужна проверка «отключённая строка не выполняется, но и не отказ» — сравнить с `x := 5` без `#`.

## 3. Тихие `return: 0` (не `continue`), которые я не просмотрел

- В walk.lm2 их много (сотни); в диапазоне 6040–6112 — 8 штук, все описаны в п. 2.1.
- Класс, который стоит проверить следующим: `return: 0` в `state_slot_indent_text_to_int\statement_once` (6040–6200) и в `state_root_slot_unsure_indent_text_to_int` (около 14815–14840): там `statement_calls` возвращает `taken_out(...)` для `:=`-пар и для `declaration`, а для фрейма по умолчанию — `taken_out(state slot slot …)` (14840). Если `taken_out` возвращает 0 без записи — строка пропущена молча. Не проверено.

## 4. Не judged (нужна форма)

- walk 2045, 2063, 9697, 10789, 10796, 10803, 12449, 13320, 13588, 13960 — не выделилось условие.
- unit 667 — не выделилось.
- interpreter 3652 — не выделилось.
Форма, которая покажет каждую: программа с одной строкой каждого вида (объявление, комментарий, импорт, модификатор, оператор, вызов с операндом-путём) и сравнение результата с ожидаемым.
