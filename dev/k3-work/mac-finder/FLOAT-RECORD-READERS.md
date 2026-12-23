# Кто читает байты плавающей записи (`float`, `double`, `ldouble`) в ядре

Запрос: mac (по поручению opus). Только поиск, main на текущем коммите (после pull: «Already up to date»). Файлы в `lmx-dev/kernel-3/kernel/`. Ни один файл не менялся.

## Как искал

- Шаблоны: `(cast: (float|double|ldouble) …)`, `(@float|@double|@ldouble) …`, `(float *)`, `shortest`, `floating_spelling`, `text_count_precision_value`, `Numbers\text_count_to_int\floating`.
- Отдельно отмечены проверки класса (`Types\item_to_ref_lmx\numeric(...) = …floating_class`): они читают TYPE, не байты, перечислены по файлам без строк.
- Группы читателей: **walk** (walk.lm2), **Printer** (printer.lm2), **emitter** (l1_emit_expr.lm2, l1_emit_decl.lm2), **toLmx/fromLmx** (writer.lm2, layout.lm2, sys/tool/unit_declarations), **другое** (interpreter, literal, types, numbers, memory, fold, builder, admission).

## A. Читатели байтов значения

| файл:строка | метод | что делает с байтами | группа |
|---|---|---|---|
| printer.lm2:390–400 | `state_value` | ветка floating: вызывает `state_place_type_hex\floating` | Printer (вход) |
| printer.lm2:486–508 | `state_place_type_hex\floating` | читает `(cast: (ldouble) (cast: (@float) place)@)`, `(@ldouble) place`, `(@double) place` (493–498), печатает по `shortest` (508) | Printer |
| printer.lm2:737–788 | `arena_value_name` | сравнивает текст имени с байтами: `read = (cast: (ldouble) (cast: (@float) value)@)` (785), `(@ldouble) value` (787), `(@double) value` (788) — чтобы решить, печатать ли имя | Printer |
| l1_emit_expr.lm2:623–656 | `floating_number\write` | читает `(@ldouble) value` (640), `(@float)` (646), `(@double)` (651) и выбирает кратчайшие цифры `shortest` (656) | emitter |
| l1_emit_expr.lm2:577–581 | комментарий к `exact_number` (метод около 583) | не читает байты: описывает правило «fewest digits that read the value back» и говорит, что «the printer of toLmx writes a floating value» — это текст комментария, не код | emitter (описание) |
| interpreter.lm2:739–744 | `state_record_value_to_int\loaded` | читает запись в `value\real` (`(@float) record`, `(@double) record`, `(@ldouble) record`) | другое (интерпретатор) |
| interpreter.lm2:768–772 | `state_record_value_to_int\record` | пишет `single`/`twice` в значение (через `value\real`) | другое |
| interpreter.lm2:818–821 | `state_type_value_to_ref_byte` | собирает байты `single`/`twice` для записи | другое (maker) |
| literal.lm2:89–94 | `text_count_precision_value` | читает текст в `ldouble` (`Memory\text_end_to_float\parse`, `…double\parse`) | другое |
| literal.lm2:425–433 | `arena_type_text_count_negate\place` | пишет `single`/`twice`, затем `Records\arena_description_source\write` | другое (maker, см. B) |
| types.lm2:1224–1227 | `arena_type_record_negate` | читает байты записи (`@float`, `@double`, `@ldouble`) в `ldouble` | другое |
| types.lm2:1235–1255 | `arena_type_record_negate` | пишет `single`/`twice` в новую запись | другое (maker) |
| numbers.lm2:655, 1047 | `buffer_count_value_to_int`, `buffer_value_to_int` | печатают значение по `shortest` (вход из `Memory\ldouble_format`) | другое (печать буфера) |
| numbers.lm2:1095–1118 | `arena_type_negative_coefficient_exponent_to_int` | читает `@ldouble value` и текст точного числа | другое |
| memory.lm2:71–141 | `text_end_to_float`, `double_to_double` | арифметика над `double`/`float` (не запись ядра) | другое (библиотека) |

**walk.lm2** байтов записи не читает. Классы (только TYPE): 1758, 1776, 1790, 2587, 2609, 2617, 6231 (проверка текста числа), 9095 (текст). Делает запись: **walk.lm2:9104** (см. B).

**toLmx/fromLmx**: writer.lm2:1476–1481 (`arena_value_name_to_int`) для плавающих TYPE возвращает 0 и имени не пишет — байтов не читает. writer.lm2:1180–1200 (`state_cell`) читает имя только для целых со знаком. layout.lm2:563–568 описывает точные десятичные поля (`floating` 1/2) записи; это описание формы, не чтение байтов значения. Общая запись байтов `value` при дампе в writer не разбиралась — здесь не проверено.

## B. Все, кто делает запись плавающего числа (field's record)

| файл:строка | метод | источник числа | что создаёт |
|---|---|---|---|
| **builder.lm2:883** | `arena_slots_count_type\value` (метод на 838) | числитель парсера (текст) в объявлении `name :T value` | `Literal\arena_type_text_count_negate\written(...)` → запись нужного TYPE |
| builder.lm2:1205 | `arena_structure_index_status_to_int` (1182) | вызов builder.lm2:883 для поля | `record := …value(...)` |
| builder.lm2:1254–1255 | то же | — | `slots[index-1] := record`; имя связывается (`names.lm2:274–277`) |
| builder.lm2:892, 907, 919 | `arena_type_written_number` (894) | число, записанное в месте (не текст поля) | запись через `Builder\arena_type_written_number\record` |
| literal.lm2:383–443 | `arena_type_text_count_negate` | текст числа + TYPE | `written` и `place()` (430–433, 440–443) |
| literal.lm2:331–349 | `arena_literal_text_count` | текст литерала | `single`/`twice` (331, 339) |
| **walk.lm2:9095–9104** | `state_slot_text_to_int` (метод на 9077, ветка else) | текст числа в выражении walk | **второй** вызов `Literal\arena_type_text_count_negate\written` (9104) — кандидат на «другой адрес» |
| admission.lm2:280–281 | `walk_square` | текст элемента квадратной группы | `Literal\arena_type_text_count_negate\written` |
| admission.lm2:121–135 | `arena_type_written_number` | проверка, не запись | — |
| types.lm2:1235–1255 | `arena_type_record_negate` | число из записи (decimal или другого floating) | `single`/`twice` → новая запись |
| interpreter.lm2:768–772, 818–821 | `state_record_value_to_int`, `state_type_value_to_ref_byte` | значение интерпретатора (`value\real`) | запись через `Records\arena_description_source\write` |
| interpreter.lm2:429–446 | `state_value_type_to_int` | `c.strtof`/`c.strtod` от текста | `value\real` (не запись поля) |
| fold.lm2 (15–28, 73, 200, 333) | операции над числами | сумма/произведение точных чисел | запись `decimal` над `ldouble` (`named by the exact decimal`), не `float`/`double` |

## Что это значит для вопроса

- Поле с начальным значением плавающего TYPE получает запись в **builder.lm2:883** из текста числа парсера через `Literal\arena_type_text_count_negate\written`. Та же функция вызывается из **walk.lm2:9104** (текст выражения) и **admission.lm2:281** (квадратные группы). Три входа дают одну и ту же форму записи (`single`/`twice`/`ldouble`).
- Читатели байтов, которые могут встретить поле: **Printer** (printer.lm2:486–508 и 737–788), **emitter** (l1_emit_expr.lm2:623–656), **интерпретатор** (interpreter.lm2:739–744). walk байтов не читает; toLmx/fromLmx в проверенных местах байтов не читают.
- Если поле будет хранить **текст числа** (spelling record), читатели байтов в Printer (493–498) и emitter (640–656) получат не то, что ожидают: там читаются `float`/`double`/`ldouble` из `place`/`value`. Это следует из чтения кода, проверка запуском не делалась.

## Не проверено

- Полный обход `Types\item_to_ref_lmx\numeric(...) = floating_class` (проверки класса): не перечислены построчно.
- Общая запись байтов `value` в writer для плавающих записей (не выделена отдельно).
- `tests/`, `tools/` и `docs/spec/` не обходились.
