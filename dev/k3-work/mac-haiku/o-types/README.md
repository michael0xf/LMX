# Именованный Array без `@` на входе `@[]T`: интерпретатор (mac-haiku, 25 декабря 2026)

Поручение opus: отказ интерпретатора той же фразой, что у транслятора, поверх 218 как apply-патч с точными строками; он
ляжет и на 219 (219 меняет `walk`, `builder`, `interpreter`, `reader`, `layout`, `arrays`, но не `admission.lm2`).

## Что было (тихий сбой)

Книга 0229, 01a (`OPERATORS-218.tsv`, строка 52): транслятор отказывает кодом 11 с фразой «the conversion table has no route
from the TYPE of the actual to the TYPE of the input data»; интерпретатор отдаёт 99, то есть отдаёт входу `@[]int` сам массив
`source` и пишет через него. Проверено на чистой 218 (`check_roads.py`, корень LETTER из `books/check.py`): 01a —
`letter: 99`; ot03 (фиксированный `[3]int` без `@`) — `letter: 99`; ot05 (`@[]char` от `[4]char` без `@`) — `letter: 1`.

## Патч

`apply_interpreter.py <папка ядра>` — две вставки в `kernel/interpreter.lm2`, якоря должны встречаться по одному разу:

1. `state_bare_array_to_int` (перед блоком «THE END OF THE C STACK»): 1, где вход — указатель на Array (`behind`), а
   фактический — имя, чей объявленный TYPE в кадре вызывающего — Array (`element`). Иначе 0.
2. В `state_callee_actuals_labels_to_int`, цикл `handed`, перед `if: flow = … widened`: при 1 — отказ
   «the conversion table has no route from the TYPE of the actual to the TYPE of the input».

Почему тип места, а не значение: значение именованного фактического одинаково у голого Array и у именованного указателя
(`reference :@[]int @source`); первая версия (проверка значения в `filled`) отказывала и `reference` — ложный отказ, который
транслятор не делает (99). Версия 2 смотрит тип места в кадре (`state_name_to_ref_ref\visible`), как `state_slot_name_value_to_int`.

Отличие от транслятора: интерпретатор печатает фразу без имени входа; транслятор печатает имя входа после неё.

Не покрыто (осталось тихим): фактический, который не имя (путь `m\xs`, `xs[0:2]`), и литерал Array (транслятор отвечает
своей фразой, код 15, «an Array actual that is no named Array»).

## Строки

`ROADS-ROWS.tsv` — семь программ по двум путям (`check_roads.py`): direct = транслятор, letter = интерпретатор в
собранной программе. Программы: `ot01a` и `ot01b` (книга 0229), `ot02` (значение `[]int` от `@source`), `ot03`, `ot04`,
`ot05`, `ot06` (именованный указатель без `@`).

## Файлы

- `apply_interpreter.py` — патч (v2; v1 не годится, см. выше).
- `run_roads.py`, `check_roads.py` — запуск обоими путями через функции `books/check.py`; ROADS-ROWS.tsv.
- `ot*.lm2` — программы.
