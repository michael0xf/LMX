# Расписка Haiku: part 6, партия g6 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 8, B 7, C 5; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| scan_free_name_written.lm3 | PASS | PASS | значения совпали | A | - | - |
| scan_structure_below_use.lm3 | PASS | PASS | значения совпали | A | rule 15: comment quoted a removed rule (both directions) replaced | - |
| scan_unknown_after_effect.lm3 | run 3 | run 3 | control exits 0 | C | control scan_unknown_after_effect.control.lm3 exits 0; cause: unknown name nosuch(1) after effect | line 11: t := nosuch(1) |
| scan_unreached_branch_unknown.lm3 | PASS | PASS | значения совпали | A | - | - |
| scan_variable_below_read.lm3 | run 3 | run 3 | control exits 0 | C | control scan_variable_below_read.control.lm3 exits 0; cause: read of later before its declaration | line 11: int: a later |
| select_autofill_after.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_both_one_decl.lm3 | run 3 | run 5 | нет .expected | B | перевод правила 12 исправлен (S(@A: s; @B: t)); код 5 остаётся, не локализован (старая база 3) | не найден |
| select_both_one_field.lm3 | run 3 | run 5 | нет .expected | B | перевод правила 12 исправлен (S(@A: s)); код 5 остаётся, не локализован (старая база 3) | не найден |
| select_computed_opened.lm3 | run 4 | run 4 | control exits 0 | C | control select_computed_opened.control.lm3 (f(1; 2)) exits 0; cause: merge operand | line 18: f(merge(A; B)) |
| select_form_before_effect.lm3 | run 5 | run 5 | control exits 0 | C | control select_form_before_effect.control.lm3 exits 0; cause: unknown name z before the effect | line 22: f(tick(); z := 3) |
| select_group_receiver.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_named_reverse_effects.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_named_whole.lm3 | PASS | run answered 4 | нет .expected | B | повторное имя области (f_case дважды): правило 29 затеняет перегрузку; перевод не выбирает нужную (-54); вердикт: exit 0 ok; попытка 4, переименование 5 | f_case повторно (d55/select_named_whole.rn.lm3) |
| select_nested_carried.lm3 | PASS | run answered 5 | нет .expected | B | повторное имя области (f_case дважды): правило 29 затеняет перегрузку; перевод не выбирает нужную (-54); вердикт: k_case, h_case, g_case повторно; вердикт exit 0 ok (-54) | k_case, h_case, g_case повторно |
| select_nested_inner_ambiguous.lm3 | run 3 | run answered 5 | нет .expected | B | повторное имя области (f_case дважды): правило 29 затеняет перегрузку; перевод не выбирает нужную (-54); вердикт: h_case, g_case повторно; вердикт exit 0 ans3 (отказ 3 ожидается) (-54) | h_case, g_case повторно |
| select_opened_name_field.lm3 | run 3 | run answered 4 | нет .expected | B | вердикт exit 0 ans3 (отказ 3 ожидается); попытка 4, не локализовано (-54) | не найден |
| select_opened_one.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_opened_two.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_opened_value_field.lm3 | PASS | run answered 4 | нет .expected | B | повторное имя области (f_case дважды): правило 29 затеняет перегрузку; перевод не выбирает нужную (-54); вердикт: exit 0 ok; попытка 4, переименование 4 | f_case повторно |
| select_operator_long.lm3 | run 4 | run 4 | control exits 0 | C | control select_operator_long.control.lm3 (int formal, operator kept) exits 0; cause: long formal admission | line 17: fn f (long: a) |

## Классы A в batches

- 864d2fa23470c41c3a1f9587cc81c8b5b85bfe3e7448cf0675642fa5e9c39144  batches/g6/selfbuild/tests/graph/scan_free_name_written.lm3
- 3dd0a8f770672302bbb8911201559deef35dda81b125d2147331f33d3734e7ea  batches/g6/selfbuild/tests/graph/scan_structure_below_use.lm3
- 74f9229a118cabe84907e597d7d5408277de239900a015868503017eb8ee85c8  batches/g6/selfbuild/tests/graph/scan_unreached_branch_unknown.lm3
- 1ad498eaa50bec36561911aed54e3b510ba552e8b7030638c0fd36f6c5eed9d9  batches/g6/selfbuild/tests/graph/select_autofill_after.lm3
- 434a9ba4124d95ee230672a33ad12ac87bbcfaf97da6527051619b1236edbf9f  batches/g6/selfbuild/tests/graph/select_group_receiver.lm3
- ebfbfec55f392986a7b0b7fd343e7337da2720159d7e5db2099df94c9f0d72b7  batches/g6/selfbuild/tests/graph/select_named_reverse_effects.lm3
- e575175fae5a4061770eb741a89c6253458f6a82265da41919cbaa4beb1f8ebb  batches/g6/selfbuild/tests/graph/select_opened_one.lm3
- 0dc27a855441da452e2aeaf8a9b38b93f842f2bba538f201e871a0db3407b76e  batches/g6/selfbuild/tests/graph/select_opened_two.lm3

## Контроли класса C

- scan_unknown_after_effect.lm3: scan_unknown_after_effect.control.lm3 (см. маршрут)
- scan_variable_below_read.lm3: scan_variable_below_read.control.lm3 (см. маршрут)
- select_computed_opened.lm3: select_computed_opened.control.lm3 (см. маршрут)
- select_form_before_effect.lm3: select_form_before_effect.control.lm3 (см. маршрут)
- select_operator_long.lm3: select_operator_long.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- 864d2fa23470c41c3a1f9587cc81c8b5b85bfe3e7448cf0675642fa5e9c39144  part6/attempts/g6/scan_free_name_written.lm3  (класс A)
- 3dd0a8f770672302bbb8911201559deef35dda81b125d2147331f33d3734e7ea  part6/attempts/g6/scan_structure_below_use.lm3  (класс A)
- bd006feabb0fbe99a0e2f2fbc7d54e94328c51c5fefec087e4774e05b93cb61e  part6/attempts/g6/scan_unknown_after_effect.lm3  (класс C)
- 74f9229a118cabe84907e597d7d5408277de239900a015868503017eb8ee85c8  part6/attempts/g6/scan_unreached_branch_unknown.lm3  (класс A)
- 09f696563d6b597f7a5785204622b6a43be716c87c25825e56515eb3956228d6  part6/attempts/g6/scan_variable_below_read.lm3  (класс C)
- 1ad498eaa50bec36561911aed54e3b510ba552e8b7030638c0fd36f6c5eed9d9  part6/attempts/g6/select_autofill_after.lm3  (класс A)
- 2e880a8839e9051df47c86b0f138406c85a8d201e2455127cf8ef1e8274ed2f1  part6/attempts/g6/select_both_one_decl.lm3  (класс B)
- 3b1480cc3ff7f3c95191b1ed55d28ec1c70d44d0faa1661138a7852da1f387a7  part6/attempts/g6/select_both_one_field.lm3  (класс B)
- 650a1ba9efbda1279ef7f165f4242499b22fc25fb2af94f08c3ac50552055125  part6/attempts/g6/select_computed_opened.lm3  (класс C)
- 35f45b6b538d1cd04ed1a4680348fc461248ca6107207e24c4fa51151310a23b  part6/attempts/g6/select_form_before_effect.lm3  (класс C)
- 434a9ba4124d95ee230672a33ad12ac87bbcfaf97da6527051619b1236edbf9f  part6/attempts/g6/select_group_receiver.lm3  (класс A)
- ebfbfec55f392986a7b0b7fd343e7337da2720159d7e5db2099df94c9f0d72b7  part6/attempts/g6/select_named_reverse_effects.lm3  (класс A)
- ac4251fd269a779a6a7cdb5801d7e308dea09637cb33fed79b994ce704c53d40  part6/attempts/g6/select_named_whole.lm3  (класс B)
- a755e7c8b1e113a848afa5cc6dc86975e7f1a10228d7115cd1c9b264ca926e1d  part6/attempts/g6/select_nested_carried.lm3  (класс B)
- b3592a37073773f35d4c9c6f29b3e542abbf720afea76ba2344274f96a695de8  part6/attempts/g6/select_nested_inner_ambiguous.lm3  (класс B)
- 5d56c02b2e91df873b7dc8314afbdfa69ee6ebfd5b3c51b911d8e06e17def416  part6/attempts/g6/select_opened_name_field.lm3  (класс B)
- e575175fae5a4061770eb741a89c6253458f6a82265da41919cbaa4beb1f8ebb  part6/attempts/g6/select_opened_one.lm3  (класс A)
- 0dc27a855441da452e2aeaf8a9b38b93f842f2bba538f201e871a0db3407b76e  part6/attempts/g6/select_opened_two.lm3  (класс A)
- 1ac3d6cce56ccfc823123053fdf5b0592c4cccb30339b735380f9d2fbef7d8eb  part6/attempts/g6/select_opened_value_field.lm3  (класс B)
- 730cb80a985091c961d79cc4f4039912e6bb800702b05f6765bf7f5c6118e522  part6/attempts/g6/select_operator_long.lm3  (класс C)
- 76f761b68837038354205cb2728f4822b3c1a5654e66ac264aeea51a94cc1798  part6/attempts/g6/decision.tsv
