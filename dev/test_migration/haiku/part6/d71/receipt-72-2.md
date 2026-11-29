# Расписка Haiku: -72: псевдоним цепочки, occurrence, own_effects, p0_method_data, история receiver и private (SONNET-HAIKU-TESTMIG-20261129-71)

| строка | партия | база | попытка | значения | класс | маршрут / вопрос |
| --- | --- | --- | --- | --- | --- | --- |
| path_context_alias_chain.lm2 | g2 | PASS (ok) | run/exit 0 PASS (явный путь без псевдонима) | значения совпали у варианта без псевдонима | B | псевдоним корня top = shared не выражается без именованного корня; вариант с явными путями (без псевдонима) проходит (-72) |
| occurrence_index.lm3 | g2 | PASS (ok) | run/exit 0 PASS | seen 3, seen_in_code 3 совпали с .expected | A | правило 9/36: Holder в main_case; seen читается из корня путём main_case\Holder\[1]Model (-72) |
| own_effects.lm3 | g2 | PASS (ok) | run/exit 0 PASS | совпали: first 36, after_first 1, second 36, after_second 2, altered 7, preserved 5 | A | правило 9/11: mytest(a: 5) -> mytest(a := a_case\a(5)), имя формала a сохранено (-72) |
| p0_method_data.lm3 | g2 | PASS (ok) | run/exit 0 PASS | result 6, stored 6 совпали с .expected | A | вертикальная запись Outer: / Inner: с end: Inner и end: Outer сохранена; data\result -> main_case\result |
| private_binding.lm3 | g3 | PASS (ok) | run/exit 0 PASS (вариант) | значения варианта совпали, но маркер private снят | D | история (правило 20): дубль варианта private в историю; действующий вариант — лексическая привязка и явное чтение, имя по привязке (-72) |
| receiver_args_refused.lm3 | g4 | PASS (exit 0 ans3) | run/exit 0 PASS | не сравнивались | D | история: форма дескриптора ресивера fn: f missing_args() (отказ 3) в новой записи нет (-72) |
| receiver_colon_refused.lm3 | g4 | PASS (exit 0 ans3) | run/exit 0 PASS | не сравнивались | D | история: описание name:/args:/code: (отказ 3) в новой записи нет (-72) |
| receiver_name_refused.lm3 | g4 | PASS (exit 0 ans5) | run/exit 0 PASS | не сравнивались | D | история: дескриптор name := (missing_name: 7) (отказ 5) в новой записи нет (-72) |
| receiver_actual_order.lm3 | g4 | PASS (exit 0 ans5) | run/exit 0 PASS | не сравнивались | D | история: заголовок ресивера с актуальными вызовами (отказ 5) в новой записи нет (-72) |
| receiver_inert_group.lm3 | g4 | PASS (ok) | run/exit 0 PASS | after 2 совпало; fields (длина дескриптора) не имеет формы в новой записи | D | история: дескриптор code := (...) и length(f\code) в новой записи нет (-72) |

Классы: A 3, B 1, D 6

## Попытки (SHA-256)

- 4bf9954a7536b5fb821255bd8f25f2388c5060ef8cd60d45fa6b2891b45849ed  part6/attempts/g2/path_context_alias_chain.lm2
- 26b6c87810473cf1880aa5f9c4aaa6a9045acfe263b1189141303efcab69fd84  part6/attempts/g2/occurrence_index.lm3
- f043ba861e31a39b246af6b06eeef7367bd347526360b62cbb8485bf22dd7c0c  part6/attempts/g2/own_effects.lm3
- ddd9ed999df7cf3e96f876a6437d73805ef6d4a970aef0d718ea313fc35a5fda  part6/attempts/g2/p0_method_data.lm3
- 39f7ff515d4bbb12bf37bdd5689638240fd1ac3b614f74d969196bcbf7038d2c  part6/attempts/g3/private_binding.lm3
- 6a9d5db7801a5125f1d13754e61ac6260b9ac4c3aa898c194e1c25b03e62731d  part6/attempts/g4/receiver_args_refused.lm3
- 0daa8e4347ff289d64ee1ee79b723191aad422a124de55083cbc6380f4c0eb20  part6/attempts/g4/receiver_colon_refused.lm3
- e450ec0757eedca90bc2c7eb4d8d917d44737d4be25a2ac2a092d051c1467898  part6/attempts/g4/receiver_name_refused.lm3
- a22389c71af3c5645b3567aff0bc9bd4c8c1cff03a8b3f26d20a6ce8e2cba452  part6/attempts/g4/receiver_actual_order.lm3
- 4cc0de96ed15364845f28ac792459044e30af705ec48daf97abaef5491aaa5fd  part6/attempts/g4/receiver_inert_group.lm3
