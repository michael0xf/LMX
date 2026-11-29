# Расписка Haiku: первые десять строк: три группы g3–g9 (SONNET-HAIKU-TESTMIG-20261129-71)

| строка | партия | база | попытка | значения | класс | маршрут / вопрос |
| --- | --- | --- | --- | --- | --- | --- |
| private_binding.lm3 | g3 | PASS | run/exit 0 PASS | 2110, 2110, 10, 2010 совпали с .expected | A | правило 13/20: обёртка private снята, действующая часть перенесена в области (значения совпали) |
| received_assignment_preflight_refused.lm3 | g3 | exit 1 FAIL ans3 | run 3 | не сравнивались (отказ 3) | B | код 3: присваивание p := (missing) при предварительной проверке; контроль с p := 1 PASS (причина локализована); вердикт exit 1 — тест ждёт успех (-71) |
| receiver_actual_order.lm3 | g4 | PASS (exit 0 ans5) | run/exit 0 PASS | не сравнивались | B | вопрос: заголовок ресивера fn: f bad() int later_code() (порядок актуальных вызовов, отказ 5 по замыслу) не переводится правилами 1–3; минимальный пример: fn: f bad() int later_code() |
| receiver_args_refused.lm3 | g4 | PASS (exit 0 ans3) | run/exit 0 PASS | не сравнивались | B | вопрос: ресивер с необъявленным аргументом (отказ 3 по замыслу) в новой форме не имеет заголовка; минимальный пример: fn: f missing_args() int (return: 7) |
| receiver_colon_refused.lm3 | g4 | PASS (exit 0 ans3) | run/exit 0 PASS | не сравнивались | B | вопрос: описание callable двоеточием (name: old; args: ()) не переводится правилами 1–3 (отказ 3 по замыслу); минимальный пример: fn: name: old; args: (); return: int; code: (return: 7) |
| receiver_forms.lm3 | g4 | PASS (ok) | PASS | direct_result 12, wrapped_result 12 совпали с .expected | D | история: сравнение двух снятых форм объявления fn (name :=/descriptor) не переносится; значения 12 и 12 сохранены в переводе (правило 41/1–3) |
| receiver_inert_group.lm3 | g4 | PASS (ok) | PASS | after 2 и fields 1 (длина кода f_case\f) совпали с .expected | A | правило 1–3: group code := (missing_code()) стала телом f_case\f; наблюдение length(f\code) заменено на length(f_case\f) с тем же значением 1 |
| receiver_name_refused.lm3 | g4 | PASS (exit 0 ans5) | run/exit 0 PASS | не сравнивались | B | вопрос: неизвестное поле дескриптора name := (missing_name: 7) (отказ 5 по замыслу) в новой форме не имеет поля; минимальный пример: fn: name := (missing_name: 7); args := held_args; return := int; code := (return: 7) |
| root_computed_early_refused.lm3 | g5 | exit 0 PASS ans3 | PASS | не сравнивались (отказа нет) | B | вопрос: ранний вызов в корне с вычисленным аргументом (int: early future(touch()), отказ 3 у дескриптора Prepared) в области отказа не даёт; минимальный пример: @: Prepared (name: future; args: (int: a); return: int; code: (return: a)) и int: early future(touch()) |
| sc_nested_emitted_body.lm3 | g5 | PASS (ok) | run 5 | не сравнивались (отказ 5) | B | код 5: присваивание структуры, которую вернул метод D_case\C() (return: D_case\Box), в типизированное место @: result Box; без этой строки PASS (-71) |

Классы: A 2, B 7, D 1

## Попытки (SHA-256)

- 39f7ff515d4bbb12bf37bdd5689638240fd1ac3b614f74d969196bcbf7038d2c  part6/attempts/g3/private_binding.lm3
- df1aee3cbf3c2a0ab7a0718743d08e4e02eb7a8d023b17a8dcd0b30fc77ecb52  part6/attempts/g3/received_assignment_preflight_refused.lm3
- a22389c71af3c5645b3567aff0bc9bd4c8c1cff03a8b3f26d20a6ce8e2cba452  part6/attempts/g4/receiver_actual_order.lm3
- 6a9d5db7801a5125f1d13754e61ac6260b9ac4c3aa898c194e1c25b03e62731d  part6/attempts/g4/receiver_args_refused.lm3
- 0daa8e4347ff289d64ee1ee79b723191aad422a124de55083cbc6380f4c0eb20  part6/attempts/g4/receiver_colon_refused.lm3
- ecbeeae1b8ed212d479cc31d52bbc1928a3a9d87cc3dc1945ef0b4756e740a72  part6/attempts/g4/receiver_forms.lm3
- 4cc0de96ed15364845f28ac792459044e30af705ec48daf97abaef5491aaa5fd  part6/attempts/g4/receiver_inert_group.lm3
- e450ec0757eedca90bc2c7eb4d8d917d44737d4be25a2ac2a092d051c1467898  part6/attempts/g4/receiver_name_refused.lm3
- 60099e97095827aef2de4264b9416387e7ad91728c3840f131a5cb122f38f473  part6/attempts/g5/root_computed_early_refused.lm3
- 0f05a58fcedef98c07913407ff9868170bd31c7f7093e744a2a656b2955a5af3  part6/attempts/g5/sc_nested_emitted_body.lm3
