# Расписка Haiku: -59, строки 42-списка, первые десять (SONNET-HAIKU-TESTMIG-20261129-59)

Порядок: попытка (текущая, с дампом), наблюдаемые значения против .expected, затем класс и причина. Дампы: d59/*.dump.txt.

| строка | база | попытка | значения против .expected | класс | причина |
| --- | --- | --- | --- | --- | --- |
| received_structure_values (g4) | 5 | 3 | расходятся (SAME 1, DIFF 1) | B | правило 18: Own\data\..., call(D; Code) — DATA вызова |
| reference_alias (g4) | PASS | 3 | нет сравниваемых записей | B | правило 18: f1\data\calls, h\data\calls |
| reference_int_work (g4) | 3 | 4 | нет сравниваемых записей | B | правило 18: @(data\x) — DATA sub как место ссылки |
| reference_model_refused (g4) | 5 | 3 | нет сравниваемых записей | B | правило 18: call(data; F) — DATA как фактический аргумент |
| reference_state_in_frame (g5) | PASS | build 2 | не сравнивались | B | правило 9/22: прежние записи Box:, sub: build в корне |
| reference_work (g5) | 3 | 3 | нет сравниваемых записей | B | правило 18: main\data\pending := main\data\A из sub |
| requirement_at_use_ok (g5) | PASS | 3 | нет сравниваемых записей | B | правило 18: C(data\entered := 1; ...) — DATA вызова пишется из тела |
| requirement_at_use_refused (g5) | 4 | 4 | нет сравниваемых записей | B | правило 18: то же |
| root_computed_namespace (g5) | PASS | PASS | совпали (SAME 2) | B | PASS и совпадение, но старые формы: name:, args:, data:, code:, make\data\calls — не A |
| root_occurrence_index (g5) | PASS | 3 | расходятся (DIFF 2) | B | правило 18: @: shared data[0], data\[1]x |

Итог: A 0, C 0, B 10. Строка с PASS и совпадением (root_computed_namespace) не A: остаются старые формы. Остальные — подстановка DATA вызова (правило 18) или прежняя запись (правило 9/22).
