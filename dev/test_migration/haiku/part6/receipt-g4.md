# Расписка Haiku: part 6, партия g4 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 1, B 16, C 3; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| received_field_read_refused.lm3 | run 4 | run answered 4 | control PASS exit 0 | C | control received_field_read_refused.control.lm3 (field read replaced by literal) exits 0; cause: read line 21 | line 21: int: observed length(Holder p) (read of field p, declared by call touch()) |
| received_structure_values.lm3 | run 5 | run 3 | нет .expected | B | расширенное правило 48 (-60) не применено: нет образца, перевод не сделан; прежняя причина: правило 18: Own\data\held, call(D; Code) — DATA вызова и group-роли; значения ра | call(D; Code) |
| receiver_actual_order.lm3 | run 5 | run answered 5 | after rule 16: run answered 5 | B | rule 16 applied; правила 1–3 (fn: не переписан) | line 23: fn: f bad_case\bad() int later_code_case\later_code() |
| receiver_args_refused.lm3 | run 3 | run 3 | нет .expected | B | правила 1–3 (fn: не переписан) | строка 5: fn: f missing_args() int (return: 7) |
| receiver_code_refused.lm3 | run 3 | run 3 |  | C | фрагмент сохранён: неизвестный код missing_code() в теле f; вызов f_case\f() добавлен, иначе код не вычисляется; отказ 3 сохранён; контроль (return: 7) PASS (-54) | тело f: missing_code() (attempts/g4/receiver_code_refused.lm3) |
| receiver_colon_refused.lm3 | run 3 | run 3 | нет .expected | B | правила 1–3 (fn: не переписан) | строка 2: fn: name: old; args: (); return: int; code: (return: 7) |
| receiver_data_refused.lm3 | run 3 | PASS |  | B | ограничение: неизвестное именованное значение в DATA области не вычисляется (PASS); корневой вариант отказывает 3, но фрагмент другой (-54) | int: d missing_data() в DATA области f_case: PASS (d54/v_data2.lm3); база 3 |
| receiver_forms.lm3 | PASS | PASS | значения совпали | B | правила 1–3 (fn: не переписан) | строка 7: fn: name := direct; args := (int: x); return := int; data := (int: bias 7); code := (retur |
| receiver_inert_group.lm3 | PASS | PASS | значения совпали | B | правила 1–3 (fn: не переписан) | строка 7: fn: name := f; args := (); return := int; code := (missing_code()) |
| receiver_name_refused.lm3 | run 5 | run 5 | нет .expected | B | правила 1–3 (fn: не переписан) | строка 6: fn: name := (missing_name: 7); args := held_args; return := int; code := (return: 7) |
| receiving_bare_read.lm3 | run 3 | run answered 5 | after rule 16: run answered 5 | B | rule 16 applied; code changed: base run 3, attempt run answered 5 | not localized after rule 16 |
| receiving_group_roles.lm2 | run 3 | run answered 3 | answer 5 after duplicate removed, base 3 | B | rule 16: name effects taken twice (Observed field and root counter); without duplicate answer 5 differs from base 3 | line 7: int: effects 0 (duplicate after rule 16) |
| receiving_names.lm2 | PASS | PASS | значения расходятся | B | код/фаза/значения: база PASS, попытка PASS; значения расходятся | не локализован (старые формы не найдены) |
| receiving_unknown_door.lm2 | PASS | PASS | control (call from root) refuses 3; declaration pair not kept | B | pair: c.Custom: p (prior local p) changed to c.Custom: p_case p (other declaration); no observation | line 4: c.Custom: p_case p |
| receiving_whole_read.lm3 | run 3 | run answered 4 | after rule 16: run answered 4 | B | rule 16 applied; code changed: base run 3, attempt run answered 4 | not localized after rule 16 |
| receiving_whole_read_list.lm3 | run 5 | run answered 4 | after rule 16: run answered 4 | B | rule 16 applied; code changed: base run 5, attempt run answered 4 | not localized after rule 16 |
| reference_alias.lm3 | PASS | PASS | значения совпали со значениями из -60: r1 21, r2 33, c1 3, c2 3, m_a 7 (.expected без разбираемых записей) | A | - | - |
| reference_int_work.lm3 | run 3 | run 4 | нет .expected | B | расширенное правило 48 (-60) не применено: нет образца, перевод не сделан; прежняя причина: правило 18: @(data\x) — DATA sub как место ссылки; база 3, попытка 4 (-59) | q := @(data\y) |
| reference_model_refused.lm3 | run 5 | run 3 | нет .expected | B | правило 18: call(data; F) — DATA вызова как фактический аргумент; база 5, попытка 3 (-59) | call(data; F) |
| reference_number_refused.lm3 | run 2 | run answered 2 | control PASS exit 0 | C | control reference_number_refused.control.lm3 (merge replaced by plain call) exits 0; cause: merge in numeric context | line 10: dest := merge(A; tap_case tap()) |

## Классы A в batches

- 959089c241520a0af3add794dedad74ba2d812d1820435e8ae96f93ac1f39ce3  batches/g4/selfbuild/tests/graph/reference_alias.lm3

## Контроли класса C

- received_field_read_refused.lm3: received_field_read_refused.control.lm3 (см. маршрут)
- receiver_code_refused.lm3: receiver_code_refused.control.lm3 (см. маршрут)
- reference_number_refused.lm3: reference_number_refused.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- 2cbcde5ba8a3b06207c47f76a7240ea01b23cca3a0234d3931a1d44fce5e130b  part6/attempts/g4/received_field_read_refused.lm3  (класс C)
- d294ff5e4ce781f0f00efe5cda8ea174d0a376e2ee7ff49511f958813f42a206  part6/attempts/g4/received_structure_values.lm3  (класс B)
- 67fcfa49fa0dc7462cfe5b88908dea6ca90a55501da1b1b8ae46a7f9c26994ed  part6/attempts/g4/receiver_actual_order.lm3  (класс B)
- dc8fdb46956b0fe9beacd80483003e431d0d662d4aded7ba93d3527e60ebd826  part6/attempts/g4/receiver_args_refused.lm3  (класс B)
- b5fff9f77ef2c6b3ea96e21b7a705df10aa4f37de43352303756281ec5c22970  part6/attempts/g4/receiver_code_refused.lm3  (класс C)
- 02423f7a1353440e6469b41dd82b098b39d5eac62f17d944f08952f1e30d905b  part6/attempts/g4/receiver_colon_refused.lm3  (класс B)
- a550173d6b3f0dd4898d418b72223fd2cdf5b29774605fb96ba7b267d9bbece4  part6/attempts/g4/receiver_data_refused.lm3  (класс B)
- 430e5d7a231d22be77c4293e8a7acc71169d4cc02bf9a733b5391fa1762877a6  part6/attempts/g4/receiver_forms.lm3  (класс B)
- 04ae28d2a7c388d8cea07a68f8210a99d6228fb3fbd185c244ceec3b9d14bb44  part6/attempts/g4/receiver_inert_group.lm3  (класс B)
- 50268981c462f893311e307f96953c348b996c295b9d9c345f1dd757d88a40dc  part6/attempts/g4/receiver_name_refused.lm3  (класс B)
- 67abc4a98fc30579f490658f8983af95ebdffa2583eb6eb431d25ca6152e19fd  part6/attempts/g4/receiving_bare_read.lm3  (класс B)
- 09c3eb745fbfe0233245acee308e8b5b7b0314244600722ba63d2580f918065f  part6/attempts/g4/receiving_group_roles.lm2  (класс B)
- 6f8ba0b87fc543606ee9005cee3f816f77675f5256fe90a420ef98efac98548d  part6/attempts/g4/receiving_names.lm2  (класс B)
- 3cb53cfe4b948ed6514dc49ad1136a2fc8a24e3121eb046f0f53c0344b7333e3  part6/attempts/g4/receiving_unknown_door.lm2  (класс B)
- 645eb77aa4b46bcfd971248a83bbca0747032dae43141989f43a1b1585919e16  part6/attempts/g4/receiving_whole_read.lm3  (класс B)
- 486166b85036d6c7343dd845b25dd8963b4169a00f6a2edb06e54f654288d43d  part6/attempts/g4/receiving_whole_read_list.lm3  (класс B)
- 959089c241520a0af3add794dedad74ba2d812d1820435e8ae96f93ac1f39ce3  part6/attempts/g4/reference_alias.lm3  (класс A)
- 246cd22307fa1a12f69502ca1aa47aa1c480adf6568b826046b58c131c81f78b  part6/attempts/g4/reference_int_work.lm3  (класс B)
- 3ba82c528dd91ae8967e364a7c9d309291b0d0e3de003f39c382b11f9f03254a  part6/attempts/g4/reference_model_refused.lm3  (класс B)
- d3162444001e68f56a2e88f5698c2e66237b73c56336ab20556fb651269c0718  part6/attempts/g4/reference_number_refused.lm3  (класс C)
- 4ad0401c386dbc538f7bee069dd12c7ce0e14c7d99feb8ac560586f11459f4b7  part6/attempts/g4/decision.tsv
