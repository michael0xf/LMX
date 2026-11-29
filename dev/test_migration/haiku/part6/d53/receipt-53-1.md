# Расписка Haiku: строки B «код не локализован», первые десять (SONNET-HAIKU-TESTMIG-20261129-53)

Метод: делением текста (вариантами с одним удалённым оператором или объявлением) и прогоном каждой программы; старая форма — база с тем же фрагментом (PASS или код базы).

| строка | база | попытка | минимальная программа | класс и наблюдение |
| --- | --- | --- | --- | --- |
| path_write_native_level2 (g3) | PASS | 3 | loc/m1.lm3: Source\p := @(Target\y) в main при @int: p 0 | B, ограничение: присваивание адреса в ссылочное поле через путь; объявление @int: p @Target\y в записи проходит (ref_decl_record.min.lm3) |
| receiver_code_refused (g4) | 3 | PASS | — | A: значения совпали с .expected; база 3 — старая форма |
| receiver_data_refused (g4) | 3 | PASS | — | A: значения совпали с .expected |
| root_callable_before_line (g5) | PASS | 3 | int: got P_case\P() выше @: P_case | B, раннее обращение из R0 (-51); при переносе области выше вызова PASS (root_callable_above.check.lm3) |
| saved_address (g5) | PASS | 3 | @int: p 0 в корне | B, ограничение: корневое ссылочное место @int: p; в записи R PASS (ref_decl_root.min.lm3, ref_decl_record.min.lm3) |
| scan_callable_below_call (g5) | PASS | 3 | a later_case\later() выше @: later_case в main | B, раннее обращение внутри тела (-51); при переносе выше PASS (scan_callable_above.check.lm3) |
| scan_free_name_address_assigned (g5) | PASS | 4 | @int: p в CODE функции | B, ограничение: ссылочное место в CODE (как saved_address) |
| scan_free_name_address_first_use (g5) | PASS | 3 | @int: p @x в CODE функции | B, ограничение: то же |
| select_both_one_decl (g6) | 3 | 5 | — | B, не локализован: правило 12 переведено (S(@A: s; @B: t)); код 5 остаётся |
| select_both_one_field (g6) | 3 | 5 | — | B, не локализован: правило 12 переведено (S(@A: s)); код 5 остаётся |

Классы: A 2, B 8 (из них 6 с минимальной программой, 2 не локализованы). Исправления перевода: правило 12 в select_both_one_decl и select_both_one_field (попытки обновлены).
Файлы: d53/*.min.lm3, d53/*.check.lm3, d53/loc/*.lm3.
