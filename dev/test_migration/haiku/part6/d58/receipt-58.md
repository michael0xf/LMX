# Расписка Haiku: -58, десять строк 57-1 по порядку образца point_fields (правило 48)

Порядок: одна запись Observed; вложенный метод объявлен в DATA области до тела; чтение main\data\X заменено путём main_case\X; формал @: p Point сохранён.

| строка (g3) | база | попытка по порядку | класс | итог |
| --- | --- | --- | --- | --- |
| point_fields | PASS | PASS (d58/point_fields.v58.lm3) | A | проверял: перестановка аргументов, значение по умолчанию, вложенный bump, формал @: p Point; осталось: значения совпали с .expected |
| point_take | PASS | PASS (d58/point_take.v58.lm3) | A | проверял: take(Point, 1) пишет r в Observed; осталось: значения совпали с .expected |
| point_missing | 4 | 4 (d58/point_missing.v58.lm3) | C | отказ 4 — нет поля y у Candidate; контроль (поле y есть) PASS (point_missing.control.lm3) |
| point_required | 5 | 5 (d58/point_required.v58.lm3) | C | отказ 5 — не передан q; контроль take(Point, 1) PASS (point_required.control.lm3) |
| place_reference_launch | PASS | 3 | B (правило 18) | q(data := D) в теле f: подстановка DATA вызова фактическим аргументом (тест проверяет её) |
| place_missing_selector_reached | 3 | 3 | B (правило 18) | p(v := data\other): named-актуал из DATA родителя |
| place_reference_unknown | 3 | 3 | B (правило 18) | p(v := data\other): то же |
| post_loop | build 5 | build 2 | B (правило 18) | condition\data\calls и RepeatOwn\data\x — DATA вызова как значение |
| physical_reference_records | 3 | 4 | B (правило 18/23) | (\(data\ip)) — DATA вызова читается в теле; не локализовано |
| received_assignment_snapshots | PASS | 5 | B (правило 18) | State\data\k: DATA вызываемой State (fn с DATA и вложенными методами); явный путь State\k не даёт PASS |

Итог: A 2, C 2, B 6. Ни одна из шести B не решена переписыванием без подстановки DATA вызова; для них причина — правило 18 и строка указана.
