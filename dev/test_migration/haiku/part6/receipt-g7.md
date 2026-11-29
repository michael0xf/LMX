# Расписка Haiku: part 6, партия g7 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 6, B 12, C 2; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| select_operator_u8.lm3 | run 4 | run 4 | control exits 0 | C | control select_operator_u8.control.lm3 (u8 formal replaced by int) exits 0; cause: u8 formal admission | line 15: fn f (u8: a) |
| select_receiver_sole_ref.lm3 | run 3 | run answered 5 | нет .expected | B | вердикт exit 1 ans3 (успех ожидается с .expected); попытка 5, не локализовано (-54) | не найден |
| select_receiver_two_ref.lm3 | PASS | run answered 5 | нет .expected | B | вердикт exit 0 ok (успех); попытка 5, не локализовано (-54) | не найден |
| select_required_default.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_required_hidden.lm3 | PASS | PASS | значения совпали с .expected: seen 5 (второй f переименован в f2_case, правило 29) | A | - | - |
| select_required_none.lm3 | run 5 | PASS | значения расходятся | B | вердикт exit 0 ans5 (отказ 5 ожидается); попытка PASS, не локализовано (-54) | не найден |
| select_sub_two_decls.lm3 | run 5 | run 5 | control exits 0 | C | control select_sub_two_decls.control.lm3 (sub actual replaced by 1, both descriptions kept) exits 0; cause: sub without value as actual | line 20: f(s()) |
| select_w_e_two_decls.lm3 | run 3 | PASS | значения расходятся | B | повторное имя области (f_case дважды): правило 29 затеняет перегрузку; перевод не выбирает нужную (-54); вердикт: f_case повторно; вердикт exit 0 ans3 (отказ 3 ожидается); попытка PASS (-54) | f_case повторно |
| select_whole_w.lm3 | PASS | run answered 5 | нет .expected | B | вердикт exit 0 ok (успех); попытка 5, не локализовано (-54) | не найден |
| selector_admission.lm3 | PASS | run 5 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 13: node\calls := node\calls + 1 |
| selector_admission_missing.lm3 | run 4 | run 5 | нет .expected | B | правило 16/21 (node или shared-состояние) | строка 10: node\calls := node\calls + 1 |
| selector_call_heads.lm3 | PASS | PASS | значения совпали: 11, 12, 13 | A | правило 9: Box сама является областью (Box(int: x; return: int; pick(return: x + 1))), пути прежние; правило 1 во второй версии не применяется ame), 9 (область в DATA записи Box); прежний A был ошибкой: fn: внутри скобок не проверялся | - |
| selector_collision.lm3 | PASS | run answered 3 | нет .expected | B | вердикт exit 0 ok (успех); попытка 3, не локализовано (-54) | не найден |
| selector_colon.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 17: int: called data\effects |
| selector_component.lm3 | PASS | PASS | значения совпали | A | - | - |
| selector_escaped.lm3 | PASS | PASS | значения совпали | B | правила 1–3 (fn: не переписан) | строка 5: fn: `a``b\c[0]+d` (int: x) int (return: x + 3) |
| selector_lookahead.lm3 | PASS | PASS | значения совпали | A | - | - |
| selector_root.lm3 | run 3 | run 3 | нет .expected | B | rule 9/22: names in backquotes (R\Q) not converted; code 3 not localized | line 8: @: backquoted R\Q record |
| self_record_dispatch.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 30: int: seen main\data\seen |
| send_exit.lm3 | PASS | PASS | значения совпали | A | - | - |

## Классы A в batches

- 681466f9da0e6a4e0a8217c5ea026c16b0fbea8560cd0ceddf724cd2af69f2f8  batches/g7/selfbuild/tests/graph/select_required_default.lm3
- 9c1c35091f79b76825d8a39aa04db38915387fcf9af28a33bf0d15d816997382  batches/g7/selfbuild/tests/graph/select_required_hidden.lm3
- 219157a09e3188b2b0a9855ec62c44a72687f464d52c4c1ba289bff3873d7b66  batches/g7/selfbuild/tests/graph/selector_call_heads.lm3
- e5d4a78de97eaeefa889c8394294d17b3e8e60c03c551ceaa6eeff1b47aff0fe  batches/g7/selfbuild/tests/graph/selector_component.lm3
- 80ca2af4dee75a226d03ab7cd878090176dca4b94d0a68911fd6e4f99ba38e45  batches/g7/selfbuild/tests/graph/selector_lookahead.lm3
- 62bc63c062c318e75cc03bef1cdf8d09250664b9ef996321def31c2ad0486b4a  batches/g7/selfbuild/tests/graph/send_exit.lm3

## Контроли класса C

- select_operator_u8.lm3: select_operator_u8.control.lm3 (см. маршрут)
- select_sub_two_decls.lm3: select_sub_two_decls.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- 4cf4fc634106867105524659610e560c6cb44dacbd50718d50ea808615ec5641  part6/attempts/g7/select_operator_u8.lm3  (класс C)
- e6ba7202e510ec85af4678a3f52baeb5c1d64f8e20f1480e5b8f36fb06f8ad39  part6/attempts/g7/select_receiver_sole_ref.lm3  (класс B)
- 58ea9d762d879e5a9b1faeb0fa68c4dc39dadb04394535b1d15b347fbc072e87  part6/attempts/g7/select_receiver_two_ref.lm3  (класс B)
- 681466f9da0e6a4e0a8217c5ea026c16b0fbea8560cd0ceddf724cd2af69f2f8  part6/attempts/g7/select_required_default.lm3  (класс A)
- 9c1c35091f79b76825d8a39aa04db38915387fcf9af28a33bf0d15d816997382  part6/attempts/g7/select_required_hidden.lm3  (класс A)
- fa9657c49c5fa1e91d2ba1f24d3085cf9f961d6d2bda5f2aebb8a5d3f4ba81a9  part6/attempts/g7/select_required_none.lm3  (класс B)
- 739fa15e44851b1322a4051c56cccce72d0405ae6adf6d51ee07c01d15e5a6be  part6/attempts/g7/select_sub_two_decls.lm3  (класс C)
- 4580a03d3cd1b46d4b37db5bbf8932ac4b3415fedf0eb49fb149a8a4f4e6cc1f  part6/attempts/g7/select_w_e_two_decls.lm3  (класс B)
- 9b9bd7ee6e56f33b339d56067c16d80ad94b40b14ad530a5d27b675efd6875d1  part6/attempts/g7/select_whole_w.lm3  (класс B)
- d0cb520c161d0bbdee8c4865c4d50c82572f82bf6c6d12d9a0c02280ef17bce8  part6/attempts/g7/selector_admission.lm3  (класс B)
- 1e9fe813dfeb084f0198fe975c9feccd1cceecdfdec18d9bb811c28a84309541  part6/attempts/g7/selector_admission_missing.lm3  (класс B)
- 219157a09e3188b2b0a9855ec62c44a72687f464d52c4c1ba289bff3873d7b66  part6/attempts/g7/selector_call_heads.lm3  (класс A)
- 3358da39c15f888370ff2d8d869a2bbfbe11a45f851487b2ca364c626bf776d2  part6/attempts/g7/selector_collision.lm3  (класс B)
- 6d40b20edc9d5381f19dcbf37b41cd64dc47fac4b67b75f2f957dceb03db9ee0  part6/attempts/g7/selector_colon.lm3  (класс B)
- e5d4a78de97eaeefa889c8394294d17b3e8e60c03c551ceaa6eeff1b47aff0fe  part6/attempts/g7/selector_component.lm3  (класс A)
- 0179a95d779edf43d5b714be65255b7cfaf73a31c6521e399e10979fed1db467  part6/attempts/g7/selector_escaped.lm3  (класс B)
- 80ca2af4dee75a226d03ab7cd878090176dca4b94d0a68911fd6e4f99ba38e45  part6/attempts/g7/selector_lookahead.lm3  (класс A)
- c97cd1d36cf6762ebce37fe939a2858793db8e3ccfb5ab5a99826b6a554f6642  part6/attempts/g7/selector_root.lm3  (класс B)
- 09bb19ee47e0a0e1a5d67bba9d226a457f0b2b05609fcfcd6d62844968db6558  part6/attempts/g7/self_record_dispatch.lm3  (класс B)
- 62bc63c062c318e75cc03bef1cdf8d09250664b9ef996321def31c2ad0486b4a  part6/attempts/g7/send_exit.lm3  (класс A)
- 922598966013201990b25912cec52bbae154adb92768bf496d9de377cf8fc634  part6/attempts/g7/decision.tsv
