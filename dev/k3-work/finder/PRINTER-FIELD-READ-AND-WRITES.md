# Printer\arena_place\field: что он читает, кто его вызывает, что меняет то, от чего он зависит

Запрос speed (для половины страницы Опусу, INTERPRETER-SPEED). Только указатели. База: `lmx-dev/kernel-3/kernel/` (рабочая копия = main, на момент запроса). Таблицы — в TSV рядом.

## 1. Что читает метод

- `printer.lm2:847` — `field:` (тело `printer.lm2:848–850`): `Graph\cell_asked\fill(arena place @asked)` (849), возвращает `asked\kind` (850).
- `graph.lm2:75` — `cell_asked` ; `fill:` (`graph.lm2:76–93`) читает: ячейку `place` (`value := (byte) place`), имя `Names\arena_slot\lookup(arena place)` (78), тип `Records\value\type_of(value)` (78), семейство `Types\value_to_ref_lmx\family(value)` (79), голову `Builder\arena_place_named_declared_to_ref_lmx\head_known` (87–88, только если тип — Structure и имя есть).
- `graph.lm2:95+` — `kind:` выбирает вид по: тип-имя (`Types\arena_to_ref_lmx\name`, → atom), семейство (`…\structure`, иначе record/literal/skip/comment), имя (`0` → group/skip/literal), сравнение значения с именем (composite), голову (`asked\head != 0` → declaration), `Printer\arena_name\composite(name)` (frame), символы имени (`[`, `{`, `#`, `.` → square/mark/string_mark/disabled_*/depth), иначе frame.
- Итог: вид зависит от 7 входов ячейки: значение (`value`), тип (`type_of`), семейство, имя (`Names\arena_slot\lookup`), голова (`Builder`), и вид имени (символы), и `Admission\arena_value\number`.

## 2. Кто вызывает `Printer\arena_place\field`

- Всего: **532** места. Полный список — `dev/k3-work/finder/PRINTER-FIELD-CALLERS.tsv` (файл, строка, текст).
- По файлам: walk.lm2 — 379; interpreter.lm2 — 50; writer.lm2 — 28; unit.lm2 — 21; builder.lm2 — 13; interpreter_post.lm2 — 11; walk_text.lm2 — 8; exchange.lm2 — 6; unit_declarations.lm2 — 3; printer.lm2 — 3; door.lm2 — 3; tool.lm2 — 2; modifiers.lm2 — 2; l1_graph.lm2 — 2; l1_emit_expr.lm2 — 1.
- Прямых вызовов `Graph\cell_asked\fill` (без `field`) — 21: builder.lm2 747, 754; graph_walk.lm2 162; printer.lm2 849; walk.lm2 1064, 1966, 2337, 4916, 4934, 4983, 4992, 5277, 5282, 7112, 8618, 10616, 11345, 11362, 11369 (+ 8388 — комментарий).

## 3. Что меняет то, от чего зависит ответ

Полный список — `dev/k3-work/finder/PRINTER-FIELD-MUTATIONS.tsv` (колонки: файл, строка, вид, текст), 136 строк + ячейки:
- **name-bind** (связывание адрес→имя, переименование): 51 строка (`arena_slot_record\rename`, `\bind`, `arena_address_record\bind` и вызовы). Пример: `names.lm2:56–70` (`bind`), `builder.lm2:74, 250, 317, 1509` (`rename`).
- **parent** (смена родителя): 61 строка (`\parent :=`, `sys.changeParent`).
- **length** (смена длины): 21 строка (`\length :=`).
- **type** (записи через `type_of`): 2 строки (`type_of … :=`).
- **cell-value** (запись в ячейку-элемент): 134 строки (`cells[i] :=`, `slots[i] :=`, `@slots[i] :=`) — это запись значения ячейки, от которого зависит `asked\value`, а через него вид.

## 4. Оговорки

- Списки — грепом по `lmx-dev/kernel-3/kernel/*.lm2`, без комментариев и без анализа, какие из записей достигают именно этой ячейки.
- Полный разбор «какая запись меняет вид именно этой ячейки» не делал (указатели, без выводов).
