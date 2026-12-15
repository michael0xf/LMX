# Расписка Haiku: проверка A по вердиктам и оставшиеся строки -53 (SONNET-HAIKU-TESTMIG-20261129-54, -55)

Проверка A (ожидаемый отказ только при `exit 0` и `interp=PASS` с `interp:ansN`, -55): у всех моих A во всех партиях (g3–g10) вердикт либо `ok`, либо `exit 1`. Единственные три с ожидаемым отказом: receiver_code_refused, receiver_data_refused, struct_launch_literal (последний — `exit 1`, успех, A сохранён).

| строка | вердикт набора | база | попытка | класс | наблюдение |
| --- | --- | --- | --- | --- | --- |
| receiver_code_refused (g4) | exit 0 PASS, ans3 | 3 | 3 | C | фрагмент missing_code() сохранён в теле f; вызов f_case\f() добавлен; контроль (return: 7) PASS (d54/v_code.lm3, v_code_control.lm3) |
| receiver_data_refused (g4) | exit 0 PASS, ans3 | 3 | PASS | B | неизвестное именованное значение в DATA области не вычисляется; корневой вариант даёт 3, но фрагмент другой (d54/v_data2.lm3, v_data4.lm3) |
| struct_launch_literal (g8) | exit 1 FAIL, ans3 | 3 | PASS | A | успех с .expected (seen 8, after 12) |
| select_required_hidden (g7) | exit 0 PASS, ok | 3 | PASS | A | повтор f_case переименован в f2_case (правило 29); seen 5 = .expected |
| physical_reference_int_refused (g3) | exit 1 FAIL, ans3 | 3 | 4 | B | вопрос: комментарий базы задаёт 4 (проверка типа ссылки); дамп = .expected (before 1, after 0, calls 0) |
| physical_reference_structure_refused (g3) | exit 1 FAIL, ans3 | 3 | 3 | B | вопрос: дамп = .expected (before 1, after 0, touches 1, p_checked 1, s 99) при отказе 3 |
| receiving_names (g4) | exit 1, ok | PASS | PASS | B | значения расходятся с .expected (не локализовано) |
| select_named_whole (g6) | exit 0 PASS, ok | PASS | 4 | B | повторный f_case (правило 29); переименование даёт 5 |
| select_nested_carried (g6) | exit 0 PASS, ok | PASS | 5 | B | повторные k_case, h_case, g_case |
| select_nested_inner_ambiguous (g6) | exit 0 PASS, ans3 | PASS | 5 | B | повторные h_case, g_case; ожидается отказ 3 |
| select_opened_name_field (g6) | exit 0 PASS, ans3 | PASS | 4 | B | ожидается отказ 3; не локализовано |
| select_opened_value_field (g6) | exit 0 PASS, ok | PASS | 4 | B | повторный f_case; переименование даёт 4 |
| select_receiver_sole_ref (g7) | exit 1 FAIL, ans3 | 3 | 5 | B | успех ожидается с .expected; не локализовано |
| select_receiver_two_ref (g7) | exit 0 PASS, ok | PASS | 5 | B | не локализовано |
| select_required_none (g7) | exit 0 PASS, ans5 | 5 | PASS | B | ожидается отказ 5; не локализовано |
| select_w_e_two_decls (g7) | exit 0 PASS, ans3 | 3 | PASS | B | повторный f_case; ожидается отказ 3 |
| select_whole_w (g7) | exit 0 PASS, ok | PASS | 5 | B | не локализовано |
| selector_collision (g7) | exit 0 PASS, ok | PASS | 3 | B | не локализовано |
| trailer_return_fn_structure_type (g9) | exit 0 PASS, ok | PASS | 5 | B | не локализовано |

Итог: A 1 новая (select_required_hidden) + struct_launch_literal сохранена; C 1 (receiver_code_refused); B 14 (из них 5 — повторные имена областей, переименование одного не решает).
Вопрос набору: для физических строк (ответ 4 против 3) и для строк с повторными именами нужно решение, какой выбор вызова ожидается.
