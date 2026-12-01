# Расписка Haiku: -67, перевод одиннадцати строк B, первые пять (SONNET-HAIKU-TESTMIG-20261129-67)

Порядок: DATA прежних fn и sub — в свою область (объявления из CODE в DATA), чтение путём от имени области, запись после вызова — явным путём; запуск; сверка с .expected.

| строка | база | попытка после перевода | сверка с .expected | класс и причина |
| --- | --- | --- | --- | --- |
| struct_launch_method (g8) | PASS | 3 | не сравнивалось (отказ) | B, код 3: f в DATA main_case, Observed; Own, Bump, Counter в DATA; отказ 3 (d67/struct_launch_method.v67.lm3) |
| sub_calls (g9) | 3 | 3 (не переведён) | — | B, код 3: старые формы call: и finally:, sub с DATA в скобках; перевода по образцам нет |
| typeof (g9) | PASS | 3 | не сравнивалось (отказ) | B, код 3: Box, h в DATA main_case; fn inside — область inside_case; typeof(main_case\Box) (d67/typeof.v67.lm3) |
| var_copy_nesting (g9) | 3 | 3 (не переведён) | — | B, код 3: старый хвост call: data\Box\Code и data\r := kk в записи Box; не переписано |
| whole_arguments (g9) | build 5 | 4 (не переведён) | — | B, код 4: fn: и sub: с DATA в скобках на 64 строках; не переписано |

Итог: A 0, C 0, B 5. Переведены два текста (struct_launch_method, typeof) — оба дают отказ 3 после перевода по правилу 48, причины не локализованы. Три текста (sub_calls, var_copy_nesting, whole_arguments) содержат старые формы call:, finally: и fn:/sub: с DATA в скобках, для которых в образцах и правилах 1–3 я не нашёл однозначного перевода; не переведены, класс B с текущим кодом.
