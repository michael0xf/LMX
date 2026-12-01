# Расписка Haiku: -57, строки «старый путь data\ не переписан», первые десять (SONNET-HAIKU-TESTMIG-20261129-57)

Метод: правило 23 — int-поля DATA main, которые корень читает как main\data\NAME, переносятся в @: Observed (инструмент d57/rule23.py); явный путь к полю именованной записи (State\data\k -> State\k); правило 18 — строки, где DATA вызова подставляется фактическим аргументом.

| строка (g3) | база | попытка | класс | наблюдение |
| --- | --- | --- | --- | --- |
| physical_reference_records | run 3 | run 4 | B | правило 18/23: DATA вызова читается в теле (\(data\ip)); не локализовано |
| place_missing_selector_reached | run 3 | run 3 | B | правило 18: named-актуал v := data\other (подстановка DATA родителя) — тест проверяет её |
| place_reference_launch | PASS | run 3 | B | правило 23 (seen, model_v, d_v в Observed): ответ 3 против PASS базы и вердикта ok; не локализовано (d57/place_reference_launch.r23.lm3) |
| place_reference_unknown | run 3 | run 3 | B | правило 18: named-актуал v := data\other |
| point_fields | PASS | run 5 | B | правило 23 (3 поля): ответ 5 против PASS и вердикта ok (point_fields.r23.lm3) |
| point_missing | run 4 | run 5 | B | правило 23 (r): ответ 5 против базы 4 (point_missing.r23.lm3) |
| point_required | run 5 | run 4 | B | правило 23 (r): ответ 4 против базы 5 (point_required.r23.lm3) |
| point_take | PASS | run 5 | B | правило 23 (r): ответ 5 против PASS и вердикта ok (point_take.r23.lm3) |
| post_loop | build 5 | build 2 | B | правило 18: condition\data\calls и RepeatOwn\data\x — DATA вызова как значение |
| received_assignment_snapshots | PASS | run 5 | B | State\data\k -> State\k: ответ 5 против PASS и вердикта ok (rasn_named.lm3) |

Итог: B 10, A 0, C 0. Ни одно преобразование не дало ответа базы или вердикта; правило 23 и явный путь не меняют отказ, причины не локализованы.
