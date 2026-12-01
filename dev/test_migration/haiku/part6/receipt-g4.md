# Расписка Haiku: part 6, партия g4 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 2, B 14, C 3; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| received_field_read_refused.lm3 | run 4 | run answered 4 | control PASS exit 0 | C | control received_field_read_refused.control.lm3 (field read replaced by literal) exits 0; cause: read line 21 | line 21: int: observed length(Holder p) (read of field p, declared by call touch()) |
| received_structure_values.lm3 | run 5 | run 3 | нет .expected | B | расширенное правило 48 (-60) не применено: нет образца, перевод не сделан; прежняя причина: правило 18: Own\data\held, call(D; Code) — DATA вызова и group-роли; значения ра | call(D; Code) |
| receiver_actual_order.lm3 | run 5 | run/exit 0 PASS | не сравнивались | B | вопрос: заголовок ресивера fn: f bad() int later_code() (порядок актуальных вызовов, отказ 5 по замыслу) не переводится правилами 1–3; минимальный пример: fn: f bad() int later_code() | fn: f bad() int later_code() |
| receiver_args_refused.lm3 | run 3 | run/exit 0 PASS | не сравнивались | B | вопрос: ресивер с необъявленным аргументом (отказ 3 по замыслу) в новой форме не имеет заголовка; минимальный пример: fn: f missing_args() int (return: 7) | fn: f missing_args() int (return: 7) |
| receiver_code_refused.lm3 | run 3 | run 3 |  | C | фрагмент сохранён: неизвестный код missing_code() в теле f; вызов f_case\f() добавлен, иначе код не вычисляется; отказ 3 сохранён; контроль (return: 7) PASS (-54) | тело f: missing_code() (attempts/g4/receiver_code_refused.lm3) |
| receiver_colon_refused.lm3 | run 3 | run/exit 0 PASS | не сравнивались | B | вопрос: описание callable двоеточием (name: old; args: ()) не переводится правилами 1–3 (отказ 3 по замыслу); минимальный пример: fn: name: old; args: (); return: int; code: (return: 7) | fn: name: old; args: (); return: int; code: (return: 7) |
| receiver_data_refused.lm3 | run 3 | PASS |  | B | ограничение: неизвестное именованное значение в DATA области не вычисляется (PASS); корневой вариант отказывает 3, но фрагмент другой (-54) | int: d missing_data() в DATA области f_case: PASS (d54/v_data2.lm3); база 3 |
| receiver_forms.lm3 | PASS | PASS | direct_result 12, wrapped_result 12 совпали с .expected | D | история: сравнение двух снятых форм объявления fn (name :=/descriptor) не переносится; значения 12 и 12 сохранены в переводе (правило 41/1–3) | - |
| receiver_inert_group.lm3 | PASS | PASS | after 2 и fields 1 (длина кода f_case\f) совпали с .expected | A | правило 1–3: group code := (missing_code()) стала телом f_case\f; наблюдение length(f\code) заменено на length(f_case\f) с тем же значением 1 | length(f_case\f) = 1 |
| receiver_name_refused.lm3 | run 5 | run/exit 0 PASS | не сравнивались | B | вопрос: неизвестное поле дескриптора name := (missing_name: 7) (отказ 5 по замыслу) в новой форме не имеет поля; минимальный пример: fn: name := (missing_name: 7); args := held_args; return := int; code := (return: 7) | fn: name := (missing_name: 7); args := held_args; return := int; code := (return: 7) |
| receiving_bare_read.lm3 | run 3 | run answered 5 | after rule 16: run answered 5 | B | rule 16 applied; code changed: base run 3, attempt run answered 5 | not localized after rule 16 |
| receiving_group_roles.lm2 | run 3 | run answered 3 | answer 5 after duplicate removed, base 3 | B | rule 16: name effects taken twice (Observed field and root counter); without duplicate answer 5 differs from base 3 | line 7: int: effects 0 (duplicate after rule 16) |
| receiving_names.lm2 | PASS | PASS | значения расходятся | B | код/фаза/значения: база PASS, попытка PASS; значения расходятся | не локализован (старые формы не найдены) |
| receiving_unknown_door.lm2 | PASS | PASS | control (call from root) refuses 3; declaration pair not kept | B | pair: c.Custom: p (prior local p) changed to c.Custom: p_case p (other declaration); no observation | line 4: c.Custom: p_case p |
| receiving_whole_read.lm3 | run 3 | run answered 4 | after rule 16: run answered 4 | B | rule 16 applied; code changed: base run 3, attempt run answered 4 | not localized after rule 16 |
| receiving_whole_read_list.lm3 | run 5 | run answered 4 | after rule 16: run answered 4 | B | rule 16 applied; code changed: base run 5, attempt run answered 4 | not localized after rule 16 |
| reference_alias.lm3 | PASS | PASS | значения совпали со значениями из -60: r1 21, r2 33, c1 3, c2 3, m_a 7 (.expected без разбираемых записей) | A | - | - |
| reference_int_work.lm3 | run 3 | run 3 | не сравнивались | B | по образцу reference_work (-63): ответ 3, вердикт exit 1 (успех); две пробы (объявления @int: q 0; без q, r) не локализовали отказ (-63) | @int: q @x в DATA main_case |
| reference_model_refused.lm3 | run 5 | run 3 | нет .expected | B | правило 18: call(data; F) — DATA вызова как фактический аргумент; база 5, попытка 3 (-59) | call(data; F) |
| reference_number_refused.lm3 | run 2 | run answered 2 | control PASS exit 0 | C | control reference_number_refused.control.lm3 (merge replaced by plain call) exits 0; cause: merge in numeric context | line 10: dest := merge(A; tap_case tap()) |

## Классы A в batches

- 4cc0de96ed15364845f28ac792459044e30af705ec48daf97abaef5491aaa5fd  batches/g4/selfbuild/tests/graph/receiver_inert_group.lm3
- 959089c241520a0af3add794dedad74ba2d812d1820435e8ae96f93ac1f39ce3  batches/g4/selfbuild/tests/graph/reference_alias.lm3

## Контроли класса C

- received_field_read_refused.lm3: received_field_read_refused.control.lm3 (см. маршрут)
- receiver_code_refused.lm3: receiver_code_refused.control.lm3 (см. маршрут)
- reference_number_refused.lm3: reference_number_refused.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- 2cbcde5ba8a3b06207c47f76a7240ea01b23cca3a0234d3931a1d44fce5e130b  part6/attempts/g4/received_field_read_refused.lm3  (класс C)
- d294ff5e4ce781f0f00efe5cda8ea174d0a376e2ee7ff49511f958813f42a206  part6/attempts/g4/received_structure_values.lm3  (класс B)
- a22389c71af3c5645b3567aff0bc9bd4c8c1cff03a8b3f26d20a6ce8e2cba452  part6/attempts/g4/receiver_actual_order.lm3  (класс B)
- 6a9d5db7801a5125f1d13754e61ac6260b9ac4c3aa898c194e1c25b03e62731d  part6/attempts/g4/receiver_args_refused.lm3  (класс B)
- b5fff9f77ef2c6b3ea96e21b7a705df10aa4f37de43352303756281ec5c22970  part6/attempts/g4/receiver_code_refused.lm3  (класс C)
- 0daa8e4347ff289d64ee1ee79b723191aad422a124de55083cbc6380f4c0eb20  part6/attempts/g4/receiver_colon_refused.lm3  (класс B)
- a550173d6b3f0dd4898d418b72223fd2cdf5b29774605fb96ba7b267d9bbece4  part6/attempts/g4/receiver_data_refused.lm3  (класс B)
- ecbeeae1b8ed212d479cc31d52bbc1928a3a9d87cc3dc1945ef0b4756e740a72  part6/attempts/g4/receiver_forms.lm3  (класс D)
- 4cc0de96ed15364845f28ac792459044e30af705ec48daf97abaef5491aaa5fd  part6/attempts/g4/receiver_inert_group.lm3  (класс A)
- e450ec0757eedca90bc2c7eb4d8d917d44737d4be25a2ac2a092d051c1467898  part6/attempts/g4/receiver_name_refused.lm3  (класс B)
- 67abc4a98fc30579f490658f8983af95ebdffa2583eb6eb431d25ca6152e19fd  part6/attempts/g4/receiving_bare_read.lm3  (класс B)
- 09c3eb745fbfe0233245acee308e8b5b7b0314244600722ba63d2580f918065f  part6/attempts/g4/receiving_group_roles.lm2  (класс B)
- 6f8ba0b87fc543606ee9005cee3f816f77675f5256fe90a420ef98efac98548d  part6/attempts/g4/receiving_names.lm2  (класс B)
- 3cb53cfe4b948ed6514dc49ad1136a2fc8a24e3121eb046f0f53c0344b7333e3  part6/attempts/g4/receiving_unknown_door.lm2  (класс B)
- 645eb77aa4b46bcfd971248a83bbca0747032dae43141989f43a1b1585919e16  part6/attempts/g4/receiving_whole_read.lm3  (класс B)
- 486166b85036d6c7343dd845b25dd8963b4169a00f6a2edb06e54f654288d43d  part6/attempts/g4/receiving_whole_read_list.lm3  (класс B)
- 959089c241520a0af3add794dedad74ba2d812d1820435e8ae96f93ac1f39ce3  part6/attempts/g4/reference_alias.lm3  (класс A)
- 071826852a04e5dc9b0557791748a0a37f0038a71de2c20e5655152622e27a57  part6/attempts/g4/reference_int_work.lm3  (класс B)
- 3ba82c528dd91ae8967e364a7c9d309291b0d0e3de003f39c382b11f9f03254a  part6/attempts/g4/reference_model_refused.lm3  (класс B)
- d3162444001e68f56a2e88f5698c2e66237b73c56336ab20556fb651269c0718  part6/attempts/g4/reference_number_refused.lm3  (класс C)
- 32f11838f411f3f5306a67b84c45b504365ecba4dcffa000fda9c356f33851db  part6/attempts/g4/decision.tsv
