# Расписка Haiku: part 6, партия g8 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 1, B 19, C 0; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| send_in_fn.lm3 | PASS | PASS | значения совпали | A | - | - |
| slot_atom_copy.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 24: int: copied_number main\data\copied_number |
| slot_atom_lexical.lm3 | PASS | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 19: data\seen := patch_case\patch(9) |
| slot_atom_replace.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 21: int: first main\data\first |
| slot_atom_rhs.lm3 | run 3 | run 3 | нет .expected | B | код 3 не локализован: удаление корневых путевых записей, дубля calls и объявления Holder ответа не меняет (открытый вопрос) | не найден |
| slot_bounds_rhs_refused.lm3 | run 3 | run 3 | нет .expected | B | правило 22: путевая запись в корне Holder\Slots[1] := … (код вне тела) даёт 3; без неё PASS (контроль slot_bounds_rhs_refused.nohold.lm3); в теле main PASS, граница не наблюдается | строка 11: Holder\Slots[1] := merge(Holder\Choices[rhs_case\rhs()]) |
| slot_fact_growth.lm3 | PASS | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 27: data\sum := data\sum + \p |
| slot_typed_refused.lm3 | run 3 | run 3 | нет .expected | B | правило 18: индексная запись State\Typed[0] := @j в теле main даёт 3 (проверено по отдельности; State\B тоже 3); корневые записи тоже 3 | в теле: State\Typed[0] := @j (файл slot_typed_refused.only_addr.lm3) |
| slot_typed_rhs_refused.lm3 | run 3 | run 3 | нет .expected | B | код 3 не локализован: правило 12 проверено (@A: p дает тот же 3); корневые записи и дубликат не меняют ответ (открытый вопрос) | не найден |
| struct_actual_declaration.lm3 | run 3 | run 3 | нет .expected | B | правила 9/22 (именованная запись Name: не переписана) | строка 21: Counter: |
| struct_actual_default_suppressed.lm3 | run 3 | run 3 | нет .expected | B | правила 9/22 (именованная запись Name: не переписана) | строка 16: Counter: |
| struct_actual_named_data.lm3 | run 3 | run 3 | нет .expected | B | правила 9/22 (именованная запись Name: не переписана) | строка 20: Box: |
| struct_actual_named_unknown_refused.lm3 | run 3 | run 3 | нет .expected | B | правила 9/22 (именованная запись Name: не переписана) | строка 19: Box: |
| struct_index.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 58: int: v_first main\data\first |
| struct_index_admit.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 13: int: seen main\data\S\j |
| struct_index_range.lm3 | run 7 | run 7 | нет .expected | B | правило 18 (путь data\ не определён) | строка 14: int: t main\data\t |
| struct_launch_args.lm3 | run 5 | run 5 | нет .expected | B | правило 18 (путь data\ не определён) | строка 21: int: seen main\data\seen |
| struct_launch_given.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 17: data\x := data\x + 10 |
| struct_launch_literal.lm3 | run 3 | run 3 | нет .expected | B | правила 9/22 (именованная запись Name: не переписана) | строка 15: Observed: |
| struct_launch_method.lm3 | PASS | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 15: Own(int: n 5; data\n := data\n + 1) |

## Классы A в batches

- e6c1b8a1bbf61c9fb7ce1d8aed23119a69dcefd37ebca7d2b527e13a5dd023a4  batches/g8/selfbuild/tests/graph/send_in_fn.lm3

## Контроли класса C


## Попытки (SHA-256)

- e6c1b8a1bbf61c9fb7ce1d8aed23119a69dcefd37ebca7d2b527e13a5dd023a4  part6/attempts/g8/send_in_fn.lm3  (класс A)
- 36bc73da6d2f2e6d21bbaa0ff9005e55a54416243b7f268ed76d8473ddf6ce68  part6/attempts/g8/slot_atom_copy.lm3  (класс B)
- 61b91ac636474179aa235cf13abf5ffeaad056a1a0caf9e5cb44bc9f792ea2bc  part6/attempts/g8/slot_atom_lexical.lm3  (класс B)
- 20a5fa56c238308a18d080f244dcba78819a23d55e6aea5b969ed00829ccc28c  part6/attempts/g8/slot_atom_replace.lm3  (класс B)
- 1201f9f91fb3d2e415890811b90371ecf1565d8c8949473b4962c50a55588f46  part6/attempts/g8/slot_atom_rhs.lm3  (класс B)
- ab9f28f5e7549065886fc135c03e1cda90a0713b80d6be80b78524b970bf189b  part6/attempts/g8/slot_bounds_rhs_refused.lm3  (класс B)
- 65dc7b7e86827f27e8227c309f0d4b56fec1d46402c82a5821672c722fb2b95f  part6/attempts/g8/slot_fact_growth.lm3  (класс B)
- 450978e61b0b27ae296109e01b132a13ac754953eba7ae355d82f75f3228a9b6  part6/attempts/g8/slot_typed_refused.lm3  (класс B)
- 8cb37872f7f6dcfe0ea82aac60d03cf10ec381316ceb0d596406a6674d419592  part6/attempts/g8/slot_typed_rhs_refused.lm3  (класс B)
- d8ddbdf5f16d67579810901a6a988ea80d1499f69880c59b037621a4f4c3c202  part6/attempts/g8/struct_actual_declaration.lm3  (класс B)
- b63559af925a25dbd499e9c0785db05a5c74ba91e2282348bee8ad7e6a707fba  part6/attempts/g8/struct_actual_default_suppressed.lm3  (класс B)
- 455b4754c356dfad415eb0f5fc1a9ebeead6338ba1ab36c7b3797ec473f156d2  part6/attempts/g8/struct_actual_named_data.lm3  (класс B)
- 66315502719aec0829f5572798e73e4dcdb974016a7b4f614f1710490afc5643  part6/attempts/g8/struct_actual_named_unknown_refused.lm3  (класс B)
- 00d6fc0c6eab0d7c378e5c65b0da40ab6fb04b79b353edbe1cfe63b8c1cf0fa7  part6/attempts/g8/struct_index.lm3  (класс B)
- 565f82fa9353a4f58c6986950974d9eec67cab93418947cac655971cc0f7baaf  part6/attempts/g8/struct_index_admit.lm3  (класс B)
- 830c43e23b658b2108712ff29329dc346ee4655146e5e38eb1a8a434e9178723  part6/attempts/g8/struct_index_range.lm3  (класс B)
- dd0682becb3d17f80d9e3cb123b1e556051de10a9eb60f1222c5f324e937713c  part6/attempts/g8/struct_launch_args.lm3  (класс B)
- e3682454197292158d80103210be20c3affe204fca3b6ccf2259eb59031cf2ac  part6/attempts/g8/struct_launch_given.lm3  (класс B)
- 545afaafc373cddce0cd2f133eef41e3ec926bd103433aeff32e5e2e49396597  part6/attempts/g8/struct_launch_literal.lm3  (класс B)
- f2cecf0c1f3c8a0f4fc62f16be697be141ff797e6616e78b5086e88149575318  part6/attempts/g8/struct_launch_method.lm3  (класс B)
- d1451703aeb9b5058919fd9aaad0f0a8e6e1bbd60719c77af1d49abc759ff9dd  part6/attempts/g8/decision.tsv
