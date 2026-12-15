# Расписка Haiku: строки 41–43 (последние три) (SONNET-HAIKU-TESTMIG-20261129-71)

| строка | партия | база | попытка | значения | класс | маршрут / вопрос |
| --- | --- | --- | --- | --- | --- | --- |
| path_context_rhs_call_once.lm2 | g2 | PASS (ok) | run/exit 0 PASS | не сравнивались (отказ 5 в run) | B | код 5 (run) при Observed\seen := bump_case\bump(); без этой строки PASS; причина присваивания результата вызова, который пишет Counter (-71) |
| path_write.lm3 | g2 | PASS (ok) | run/exit 0 PASS | Observed: v1 7, t 42, h 16, v2 42 совпали; Box hits 16 и Inner v 42 при .expected 0 и 1 | B | правило 48: публикация рабочего значения в DATA Box (main_case\Box) при записи путём; .expected показывает объявленные 0 и 1; Observed совпал (-71) |
| path_write_double_field.lm3 | g2 | exit 1 ans4 | run 4 | не сравнивались (отказ 4) | B | код 4 как у базы при вердикте успеха (exit 1); запись double-поля Values\d := 2.5 не локализована (-71) |

Классы: B 3

## Попытки (SHA-256)

- 2cf51e39ba1ae7f1c261e2bcd6c8160b305c3a23b098d91b59686168838d0bb7  part6/attempts/g2/path_context_rhs_call_once.lm2
- c71be9995e9b2b6d159d5883f073610c0795998993519365ccfd2aef974e1e19  part6/attempts/g2/path_write.lm3
- fcd0097111697c81fe78dc87626aa0e0473e5b548c87e9f3a8ea5a6255c8a825  part6/attempts/g2/path_write_double_field.lm3
