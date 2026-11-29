# Расписка Haiku: part 6, партия g5 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 2, B 18, C 0; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| reference_state_in_frame.lm3 | PASS | build 2 | нет .expected | B | правило 18 (путь data\ не определён) | строка 31: Observed\zero := build\data\h |
| reference_work.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 4: main\data\pending := main\data\A |
| requirement_at_use_ok.lm3 | PASS | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 18: C(data\entered := 1; int: x tick_case\tick(); data\x := x) |
| requirement_at_use_refused.lm3 | run 4 | run 4 | нет .expected | B | правило 18 (путь data\ не определён) | строка 18: C(data\entered := 1; int: x tick_case\tick(); data\x := x) |
| retained_declaration_rhs_write.lm3 | run 3 | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 29: node\r := cf_description_case\cf_description() |
| root_callable_before_line.lm3 | PASS | run 3 | нет .expected | B | код/фаза/значения: база PASS, попытка run 3; нет .expected | не локализован (старые формы не найдены) |
| root_closed_names.lm3 | PASS | PASS | значения совпали | A | - | - |
| root_computed_early_refused.lm3 | run 3 | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 8: node\touches := node\touches + 1 |
| root_computed_namespace.lm3 | PASS | PASS | значения совпали | B | правило 18 (путь data\ не определён) | строка 24: int: made_calls make\data\calls |
| root_frame_snapshots.lm3 | PASS | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 20: node\x := 8 |
| root_occurrence_index.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 11: int: seen data\[1]x |
| root_repeat_refused.lm3 | PASS | PASS | значения совпали | A | - | - |
| saved_address.lm3 | PASS | run 3 | нет .expected | B | код/фаза/значения: база PASS, попытка run 3; нет .expected | не локализован (старые формы не найдены) |
| sc_nested_emitted_body.lm3 | run 4 | run 4 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 16: return: node\Box |
| sc_result_as_actual.lm3 | run 3 | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 19: node\r := Use_case\Use(D\C()) |
| scan_callable_below_call.lm3 | PASS | run 3 | нет .expected | B | код/фаза/значения: база PASS, попытка run 3; нет .expected | не локализован (старые формы не найдены) |
| scan_free_name_address_assigned.lm3 | PASS | run 4 | нет .expected | B | код/фаза/значения: база PASS, попытка run 4; нет .expected | не локализован (старые формы не найдены) |
| scan_free_name_address_first_use.lm3 | PASS | run 3 | нет .expected | B | код/фаза/значения: база PASS, попытка run 3; нет .expected | не локализован (старые формы не найдены) |
| scan_free_name_held.lm3 | PASS | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 11: node\x := 99 |
| scan_free_name_held_argument.lm3 | PASS | run 3 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 17: node\x := 99 |

## Классы A в batches

- 0d557105a387d95766969aeff34da2875a226f4f008eb5d448e7beefd8cc4b83  batches/g5/selfbuild/tests/graph/root_closed_names.lm3
- de9331115be15471de7e49e7014fd9b6984d4ad46ab942a535f88f2a9c0f75a9  batches/g5/selfbuild/tests/graph/root_repeat_refused.lm3

## Контроли класса C

Контроли к отказным текстам класса C не написаны в этом проходе: нужен контроль
(та же программа с исправленной конструкцией, выход 0 и прежнее значение). Это открытый пункт партии.

## Попытки (SHA-256)

- 3adbb4725b3f3113f4c9b2c6cd7da8720c49b6701608591178315bfd02709e29  part6/attempts/g5/reference_state_in_frame.lm3  (класс B)
- a2111052d5d0c383a8788273e552b566748c4ec36c3ceb9a8a167d8b823b5328  part6/attempts/g5/reference_work.lm3  (класс B)
- bf1f5043e7fc5d007c68ff0a2439c176f39dc9902781f066e74dba66c34754c5  part6/attempts/g5/requirement_at_use_ok.lm3  (класс B)
- 21469e6d401f9e9f5e0195da77d7246917420f88e9f080208e19b313018adaf2  part6/attempts/g5/requirement_at_use_refused.lm3  (класс B)
- d373a72d664a310cd713c2207fef07c529f654e4bee13732320123f4238c9b76  part6/attempts/g5/retained_declaration_rhs_write.lm3  (класс B)
- 4133a2ad331e11f41426757d72f18360e14dbe89037712b138600f412b48cdda  part6/attempts/g5/root_callable_before_line.lm3  (класс B)
- 0d557105a387d95766969aeff34da2875a226f4f008eb5d448e7beefd8cc4b83  part6/attempts/g5/root_closed_names.lm3  (класс A)
- 44295159ca37e486e61fb425a06aed2b06836ca9beee02dea2b89f04c5dff464  part6/attempts/g5/root_computed_early_refused.lm3  (класс B)
- 796e8f8c89b53ebb758ba0a63d1555ff2a35833e2bcaf4bc54eebf27a3785e84  part6/attempts/g5/root_computed_namespace.lm3  (класс B)
- 575332a1a708ffab99cfc16a5c4e4bb2a2f25d16bf0259ddcda63f63361d4394  part6/attempts/g5/root_frame_snapshots.lm3  (класс B)
- fee7eeed1a5d8e6e753afa4f2b41b661060afa63981e2e6049a4ac23c16be296  part6/attempts/g5/root_occurrence_index.lm3  (класс B)
- de9331115be15471de7e49e7014fd9b6984d4ad46ab942a535f88f2a9c0f75a9  part6/attempts/g5/root_repeat_refused.lm3  (класс A)
- 5aba64d473fd5643730305967ac5dd317e81002d77eca014dbbb191914e292ad  part6/attempts/g5/saved_address.lm3  (класс B)
- 0fef300e023f50de101cb89c130cd41b02cd20e0ec8ff43cabc93557c89021f0  part6/attempts/g5/sc_nested_emitted_body.lm3  (класс B)
- 38b90bb9d6b0a3c9bf2209956fac77717478e152e6bd90f4fead5407bbfc3d77  part6/attempts/g5/sc_result_as_actual.lm3  (класс B)
- 7a7fde9e89f31a92128cc875b4f8a1faf308fa9f269f5747f42c37bc738ed0ea  part6/attempts/g5/scan_callable_below_call.lm3  (класс B)
- e8f9da399fbc897f6993ffa7a5d2a2d13be95901f269c3a28ef59be0a874fe8e  part6/attempts/g5/scan_free_name_address_assigned.lm3  (класс B)
- 1073a6d72e7beac394b1b266f185874f2268dab5e837e98e480d7e29a88188cd  part6/attempts/g5/scan_free_name_address_first_use.lm3  (класс B)
- 22f1596a4ab16ce1f54a8dc1d21138f94343309495a01bccb3c90048392db503  part6/attempts/g5/scan_free_name_held.lm3  (класс B)
- 83ffa2111fa87aa3e68e32fb1afbf9312d3f0bcdd7b0c8ea6c6a1957d1df8741  part6/attempts/g5/scan_free_name_held_argument.lm3  (класс B)
- 38c8440c3d4c09a8e56499aaded8e4cca53f8f139dee94e11d20f0262735e316  part6/attempts/g5/decision.tsv
