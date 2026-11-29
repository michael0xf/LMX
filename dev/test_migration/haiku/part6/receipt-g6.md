# Расписка Haiku: part 6, партия g6 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 8, B 7, C 5; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| scan_free_name_written.lm3 | PASS | PASS | значения совпали | A | - | - |
| scan_structure_below_use.lm3 | PASS | PASS | значения совпали | A | - | - |
| scan_unknown_after_effect.lm3 | run 3 | run 3 | нет .expected | C | - | - |
| scan_unreached_branch_unknown.lm3 | PASS | PASS | значения совпали | A | - | - |
| scan_variable_below_read.lm3 | run 3 | run 3 | нет .expected | C | - | - |
| select_autofill_after.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_both_one_decl.lm3 | run 3 | run 5 | нет .expected | B | код/фаза/значения: база run 3, попытка run 5; нет .expected | не локализован (старые формы не найдены) |
| select_both_one_field.lm3 | run 3 | run 5 | нет .expected | B | код/фаза/значения: база run 3, попытка run 5; нет .expected | не локализован (старые формы не найдены) |
| select_computed_opened.lm3 | run 4 | run 4 | нет .expected | C | - | - |
| select_form_before_effect.lm3 | run 5 | run 5 | нет .expected | C | - | - |
| select_group_receiver.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_named_reverse_effects.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_named_whole.lm3 | PASS | run 4 | нет .expected | B | код/фаза/значения: база PASS, попытка run 4; нет .expected | не локализован (старые формы не найдены) |
| select_nested_carried.lm3 | PASS | run 5 | нет .expected | B | код/фаза/значения: база PASS, попытка run 5; нет .expected | не локализован (старые формы не найдены) |
| select_nested_inner_ambiguous.lm3 | run 3 | run 5 | нет .expected | B | код/фаза/значения: база run 3, попытка run 5; нет .expected | не локализован (старые формы не найдены) |
| select_opened_name_field.lm3 | run 3 | run 4 | нет .expected | B | код/фаза/значения: база run 3, попытка run 4; нет .expected | не локализован (старые формы не найдены) |
| select_opened_one.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_opened_two.lm3 | PASS | PASS | значения совпали | A | - | - |
| select_opened_value_field.lm3 | PASS | run 4 | нет .expected | B | код/фаза/значения: база PASS, попытка run 4; нет .expected | не локализован (старые формы не найдены) |
| select_operator_long.lm3 | run 4 | run 4 | нет .expected | C | - | - |

## Классы A в batches

- 864d2fa23470c41c3a1f9587cc81c8b5b85bfe3e7448cf0675642fa5e9c39144  batches/g6/selfbuild/tests/graph/scan_free_name_written.lm3
- 4037bb7c911335dbbfb59b3de0c9b0dd64cc9a8d981b3a9a02b91b49b750eeba  batches/g6/selfbuild/tests/graph/scan_structure_below_use.lm3
- 74f9229a118cabe84907e597d7d5408277de239900a015868503017eb8ee85c8  batches/g6/selfbuild/tests/graph/scan_unreached_branch_unknown.lm3
- 1ad498eaa50bec36561911aed54e3b510ba552e8b7030638c0fd36f6c5eed9d9  batches/g6/selfbuild/tests/graph/select_autofill_after.lm3
- 434a9ba4124d95ee230672a33ad12ac87bbcfaf97da6527051619b1236edbf9f  batches/g6/selfbuild/tests/graph/select_group_receiver.lm3
- ebfbfec55f392986a7b0b7fd343e7337da2720159d7e5db2099df94c9f0d72b7  batches/g6/selfbuild/tests/graph/select_named_reverse_effects.lm3
- e575175fae5a4061770eb741a89c6253458f6a82265da41919cbaa4beb1f8ebb  batches/g6/selfbuild/tests/graph/select_opened_one.lm3
- 0dc27a855441da452e2aeaf8a9b38b93f842f2bba538f201e871a0db3407b76e  batches/g6/selfbuild/tests/graph/select_opened_two.lm3

## Контроли класса C

Контроли к отказным текстам класса C не написаны в этом проходе: нужен контроль
(та же программа с исправленной конструкцией, выход 0 и прежнее значение). Это открытый пункт партии.

## Попытки (SHA-256)

- 864d2fa23470c41c3a1f9587cc81c8b5b85bfe3e7448cf0675642fa5e9c39144  part6/attempts/g6/scan_free_name_written.lm3  (класс A)
- 4037bb7c911335dbbfb59b3de0c9b0dd64cc9a8d981b3a9a02b91b49b750eeba  part6/attempts/g6/scan_structure_below_use.lm3  (класс A)
- bd006feabb0fbe99a0e2f2fbc7d54e94328c51c5fefec087e4774e05b93cb61e  part6/attempts/g6/scan_unknown_after_effect.lm3  (класс C)
- 74f9229a118cabe84907e597d7d5408277de239900a015868503017eb8ee85c8  part6/attempts/g6/scan_unreached_branch_unknown.lm3  (класс A)
- 09f696563d6b597f7a5785204622b6a43be716c87c25825e56515eb3956228d6  part6/attempts/g6/scan_variable_below_read.lm3  (класс C)
- 1ad498eaa50bec36561911aed54e3b510ba552e8b7030638c0fd36f6c5eed9d9  part6/attempts/g6/select_autofill_after.lm3  (класс A)
- 566d087498d8278e5cc853dd02a80d29686c6f5fa8428b113497d5a908b297ae  part6/attempts/g6/select_both_one_decl.lm3  (класс B)
- eeee8ef14b8d292093d755b135ee92eeae5f89cfe93ea3d69f093c0fe0c0e6b6  part6/attempts/g6/select_both_one_field.lm3  (класс B)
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
- c7f2b637a9f4bdf0329d1e18d77ed27a28f472b16be1bb1fc394aaeb60ea4162  part6/attempts/g6/decision.tsv
