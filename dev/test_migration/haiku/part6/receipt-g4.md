# Расписка Haiku: part 6, партия g4 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 1, B 19, C 0; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| received_field_read_refused.lm3 | run 4 | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 11: node\calls := node\calls + 1 |
| received_structure_values.lm3 | run 5 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 25: data\held := (missing_path) |
| receiver_actual_order.lm3 | run 5 | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 9: node\effects := node\effects + 1 |
| receiver_args_refused.lm3 | run 3 | run 3 | нет .expected | B | правила 1–3 (fn: не переписан) | строка 5: fn: f missing_args() int (return: 7) |
| receiver_code_refused.lm3 | run 3 | PASS | значения совпали | B | код/фаза/значения: база run 3, попытка PASS; значения совпали | не локализован (старые формы не найдены) |
| receiver_colon_refused.lm3 | run 3 | run 3 | нет .expected | B | правила 1–3 (fn: не переписан) | строка 2: fn: name: old; args: (); return: int; code: (return: 7) |
| receiver_data_refused.lm3 | run 3 | PASS | значения совпали | B | код/фаза/значения: база run 3, попытка PASS; значения совпали | не локализован (старые формы не найдены) |
| receiver_forms.lm3 | PASS | PASS | значения совпали | B | правила 1–3 (fn: не переписан) | строка 7: fn: name := direct; args := (int: x); return := int; data := (int: bias 7); code := (retur |
| receiver_inert_group.lm3 | PASS | PASS | значения совпали | B | правила 1–3 (fn: не переписан) | строка 7: fn: name := f; args := (); return := int; code := (missing_code()) |
| receiver_name_refused.lm3 | run 5 | run 5 | нет .expected | B | правила 1–3 (fn: не переписан) | строка 6: fn: name := (missing_name: 7); args := held_args; return := int; code := (return: 7) |
| receiving_bare_read.lm3 | run 3 | run 5 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 15: node\calls := node\calls + 1 |
| receiving_group_roles.lm2 | run 3 | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 13: node\effects := node\effects + 1 |
| receiving_names.lm2 | PASS | PASS | значения расходятся | B | код/фаза/значения: база PASS, попытка PASS; значения расходятся | не локализован (старые формы не найдены) |
| receiving_unknown_door.lm2 | PASS | PASS | контроль: вызов из корня даёт run answered 3 (неизвестное имя) | A | - | - |
| receiving_whole_read.lm3 | run 3 | run 4 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 11: node\calls := node\calls + 1 |
| receiving_whole_read_list.lm3 | run 5 | run 4 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 11: node\calls := node\calls + 1 |
| reference_alias.lm3 | PASS | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 26: c1 := f1\data\calls |
| reference_int_work.lm3 | run 3 | run 4 | нет .expected | B | правило 18 (путь data\ не определён) | строка 5: @int: q @(data\x) |
| reference_model_refused.lm3 | run 5 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 17: int: seen main\data\x\v |
| reference_number_refused.lm3 | run 2 | run 2 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 6: node\calls := node\calls + 1 |

## Классы A в batches

- 3cb53cfe4b948ed6514dc49ad1136a2fc8a24e3121eb046f0f53c0344b7333e3  batches/g4/selfbuild/tests/graph/receiving_unknown_door.lm2

## Контроли класса C

Контроли к отказным текстам класса C не написаны в этом проходе: нужен контроль
(та же программа с исправленной конструкцией, выход 0 и прежнее значение). Это открытый пункт партии.

## Попытки (SHA-256)

- 8c3aea0a7c5a50e2853fb0e04c344b7547f024fe0db51501da416924cd51d8b9  part6/attempts/g4/received_field_read_refused.lm3  (класс B)
- d294ff5e4ce781f0f00efe5cda8ea174d0a376e2ee7ff49511f958813f42a206  part6/attempts/g4/received_structure_values.lm3  (класс B)
- 07cffaa6639b7a16318e5cc03c68cde645bad14367b8de973486530efe821cdc  part6/attempts/g4/receiver_actual_order.lm3  (класс B)
- dc8fdb46956b0fe9beacd80483003e431d0d662d4aded7ba93d3527e60ebd826  part6/attempts/g4/receiver_args_refused.lm3  (класс B)
- 6e75b9d342c74d7c3a8a22cdf1e1aa8436b498ef0bec16ae383143a8e33b686c  part6/attempts/g4/receiver_code_refused.lm3  (класс B)
- 02423f7a1353440e6469b41dd82b098b39d5eac62f17d944f08952f1e30d905b  part6/attempts/g4/receiver_colon_refused.lm3  (класс B)
- de796842eed59424cb54f9031bf15d1074f2cbbb54f3a91a2c614b531910049c  part6/attempts/g4/receiver_data_refused.lm3  (класс B)
- 430e5d7a231d22be77c4293e8a7acc71169d4cc02bf9a733b5391fa1762877a6  part6/attempts/g4/receiver_forms.lm3  (класс B)
- 04ae28d2a7c388d8cea07a68f8210a99d6228fb3fbd185c244ceec3b9d14bb44  part6/attempts/g4/receiver_inert_group.lm3  (класс B)
- 50268981c462f893311e307f96953c348b996c295b9d9c345f1dd757d88a40dc  part6/attempts/g4/receiver_name_refused.lm3  (класс B)
- d3571a2d5241192450c3e4c1194d8c5da4599ff4e121bb54f00bd70fdaf6468b  part6/attempts/g4/receiving_bare_read.lm3  (класс B)
- d843cc10bb65f6b62b4d71f747fbe02f9a130b8ad15ba25d6df6b4b23409f8c9  part6/attempts/g4/receiving_group_roles.lm2  (класс B)
- 6f8ba0b87fc543606ee9005cee3f816f77675f5256fe90a420ef98efac98548d  part6/attempts/g4/receiving_names.lm2  (класс B)
- 3cb53cfe4b948ed6514dc49ad1136a2fc8a24e3121eb046f0f53c0344b7333e3  part6/attempts/g4/receiving_unknown_door.lm2  (класс A)
- b1f708e0c2b5d09b1c504d3b703cee9903eee83e21bfc0adb10d7f5a3109ec7c  part6/attempts/g4/receiving_whole_read.lm3  (класс B)
- 767c8a7519f6ec7b2d0382165ce4bec36e3f914b55671870ab6d8dc8fdb3db0f  part6/attempts/g4/receiving_whole_read_list.lm3  (класс B)
- a2d2cd12570254de45f4e59405d54ac6b3c44658f94180f35755c1b0a0fd9baa  part6/attempts/g4/reference_alias.lm3  (класс B)
- 246cd22307fa1a12f69502ca1aa47aa1c480adf6568b826046b58c131c81f78b  part6/attempts/g4/reference_int_work.lm3  (класс B)
- 3ba82c528dd91ae8967e364a7c9d309291b0d0e3de003f39c382b11f9f03254a  part6/attempts/g4/reference_model_refused.lm3  (класс B)
- 56c734bd17e829feb7edf37352854adc3866c7ac26562b2eb987ba6e12a6e401  part6/attempts/g4/reference_number_refused.lm3  (класс B)
- 7a083872d892f1bb9542a21fa7fb71394cd2763905364df9fe35e6d436101649  part6/attempts/g4/decision.tsv
