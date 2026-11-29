# Расписка Haiku: part 6, партия g8 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 5, B 15, C 0; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| send_in_fn.lm3 | PASS | PASS | значения совпали | A | - | - |
| slot_atom_copy.lm3 | run 3 | run 3 | не сравнивались | B | вердикт набора exit 1 ans3: тест на успех, отказ не замысел (C не ставлю) (-65); однострочная проба: ни одна строка не даёт PASS | - |
| slot_atom_lexical.lm3 | PASS | PASS | значения совпали с .expected: seen 7 (data\seen в теле -> Observed\seen, -59) | A | - | - |
| slot_atom_replace.lm3 | run 3 | run 3 | не сравнивались | B | вердикт набора exit 1 ans3: тест на успех, отказ не замысел (C не ставлю) (-65); однострочная проба: ни одна строка не даёт PASS | - |
| slot_atom_rhs.lm3 | run 3 | run 3 | нет .expected | B | правило 18: индексная запись в слот Structure (Holder\Slots[0] := …) даёт 3; без неё PASS | slot_atom_rhs.min_nomerge.lm3: @: Holder (A(int: value 1); Choices((int: value 7)); Slots(A)) и Holder\Slots[0] := Holder\Choices[0] в main; база slot_atom_rhs.lm3 |
| slot_bounds_rhs_refused.lm3 | run 3 | run 3 | нет .expected | B | правило 22: путевая запись в корне Holder\Slots[1] := … (код вне тела) даёт 3; без неё PASS (контроль slot_bounds_rhs_refused.nohold.lm3); в теле main PASS, граница не наблюдается | строка 11: Holder\Slots[1] := merge(Holder\Choices[rhs_case\rhs()]) |
| slot_fact_growth.lm3 | PASS | run 3 | не сравнивались | B | перевод по правилу 48 (-64): DATA main в main_case, суммы в Observed; ответ 3 при вердикте успеха (exit 0); пробы sum+1, без p:=Grid[i], без первого цикла — всё 3; не локализовано | while и Grid[i] := ... в main_case |
| slot_typed_refused.lm3 | run 3 | run 3 | нет .expected | B | правило 18: индексная запись State\Typed[0] := @j в теле main даёт 3 (проверено по отдельности; State\B тоже 3); корневые записи тоже 3 | в теле: State\Typed[0] := @j (файл slot_typed_refused.only_addr.lm3) |
| slot_typed_rhs_refused.lm3 | run 3 | run 3 | нет .expected | B | код 3 не локализован: правило 12 проверено (@A: p дает тот же 3); корневые записи и дубликат не меняют ответ (открытый вопрос) | не найден |
| struct_actual_declaration.lm3 | run 3 | run 4 | код 4 как в комментарии; контроль PASS | B | правило 9/27: именованная Structure переписана под R0; декларация в фактическом аргументе даёт отказ 4 (контроль с значением PASS) | Sum\add(int: b bump_case\bump()) (контроль: Sum\add(7) проходит) |
| struct_actual_default_suppressed.lm3 | run 3 | PASS | значения совпали (.expected) | A | - | - |
| struct_actual_named_data.lm3 | run 3 | PASS | значения совпали (.expected) | A | - | - |
| struct_actual_named_unknown_refused.lm3 | run 3 | run 5 | код 5 как в комментарии; контроль PASS | B | правило 9/27: именованный фактический аргумент data без входа даёт отказ 5 (контроль с x проходит) | Step\add(data := bump_case\bump()) (контроль: имя x проходит) |
| struct_index.lm3 | run 3 | run 3 | не сравнивались | B | вердикт набора exit 1 ans3: тест на успех, отказ не замысел (C не ставлю) (-65); однострочная проба: ни одна строка не даёт PASS | - |
| struct_index_admit.lm3 | run 3 | run 3 | не сравнивались | B | вердикт набора exit 1 ans3: тест на успех, отказ не замысел (C не ставлю) (-65); контроль (int: seen 0 вместо main\data\S\j) PASS: причина — чтение main\data\S\j; перевод main_case\S\j даёт 3 | - |
| struct_index_range.lm3 | run 7 | run 7 | не сравнивались | B | ответ 7 совпал с базой; вердикт не найден; однострочная проба не даёт PASS (-65) | - |
| struct_launch_args.lm3 | run 5 | run 5 | не сравнивались | B | ответ 5 совпал с базой; вердикт не найден; однострочная проба не даёт PASS (-65) | - |
| struct_launch_given.lm3 | run 3 | run 3 | не сравнивались | B | вердикт набора exit 1 ans3: тест на успех, отказ не замысел (C не ставлю) (-65); однострочная проба: ни одна строка не даёт PASS | - |
| struct_launch_literal.lm3 | run 3 | PASS | значения совпали (.expected) | A | - | - |
| struct_launch_method.lm3 | PASS | run 3 | расходятся (SAME 2, DIFF 2) | B | правило 18: launch метода с DATA вызова; база PASS, попытка 3; значения расходятся (2 совпали, 2 нет) (-59) | - |

## Классы A в batches

- e6c1b8a1bbf61c9fb7ce1d8aed23119a69dcefd37ebca7d2b527e13a5dd023a4  batches/g8/selfbuild/tests/graph/send_in_fn.lm3
- 9db36ebe6ce34e6097d0e17df470ff83763d8990cb22e63278a822359105a7f6  batches/g8/selfbuild/tests/graph/slot_atom_lexical.lm3
- a306a9b3bf710a378084c8c11d5fdc5d90eb544ba2c98e2359a9d19a25a43300  batches/g8/selfbuild/tests/graph/struct_actual_default_suppressed.lm3
- 251c21c7b7beecec56d63ec40c4ad9046bd82f110e899754c0026f25c6b940e1  batches/g8/selfbuild/tests/graph/struct_actual_named_data.lm3
- 788db06396b20c6182255d3a8d67885a5290b8c99938b3e108c78eb09fd1d202  batches/g8/selfbuild/tests/graph/struct_launch_literal.lm3

## Контроли класса C


## Попытки (SHA-256)

- e6c1b8a1bbf61c9fb7ce1d8aed23119a69dcefd37ebca7d2b527e13a5dd023a4  part6/attempts/g8/send_in_fn.lm3  (класс A)
- 36bc73da6d2f2e6d21bbaa0ff9005e55a54416243b7f268ed76d8473ddf6ce68  part6/attempts/g8/slot_atom_copy.lm3  (класс B)
- 9db36ebe6ce34e6097d0e17df470ff83763d8990cb22e63278a822359105a7f6  part6/attempts/g8/slot_atom_lexical.lm3  (класс A)
- 20a5fa56c238308a18d080f244dcba78819a23d55e6aea5b969ed00829ccc28c  part6/attempts/g8/slot_atom_replace.lm3  (класс B)
- 1201f9f91fb3d2e415890811b90371ecf1565d8c8949473b4962c50a55588f46  part6/attempts/g8/slot_atom_rhs.lm3  (класс B)
- ab9f28f5e7549065886fc135c03e1cda90a0713b80d6be80b78524b970bf189b  part6/attempts/g8/slot_bounds_rhs_refused.lm3  (класс B)
- 3e1964d8f81932be98d3341f9a55c292b73c171e0dfe115d2e5dd2d8dc79e4db  part6/attempts/g8/slot_fact_growth.lm3  (класс B)
- 450978e61b0b27ae296109e01b132a13ac754953eba7ae355d82f75f3228a9b6  part6/attempts/g8/slot_typed_refused.lm3  (класс B)
- 8cb37872f7f6dcfe0ea82aac60d03cf10ec381316ceb0d596406a6674d419592  part6/attempts/g8/slot_typed_rhs_refused.lm3  (класс B)
- 8182400e5bacc3414ee3edf3aef2268df5e67e9deb14952510c527f0b35bb92e  part6/attempts/g8/struct_actual_declaration.lm3  (класс B)
- a306a9b3bf710a378084c8c11d5fdc5d90eb544ba2c98e2359a9d19a25a43300  part6/attempts/g8/struct_actual_default_suppressed.lm3  (класс A)
- 251c21c7b7beecec56d63ec40c4ad9046bd82f110e899754c0026f25c6b940e1  part6/attempts/g8/struct_actual_named_data.lm3  (класс A)
- b69cc64c3b0d2a03dc25185a2257538f55867a3755fac11723759fc2c1f075e2  part6/attempts/g8/struct_actual_named_unknown_refused.lm3  (класс B)
- 00d6fc0c6eab0d7c378e5c65b0da40ab6fb04b79b353edbe1cfe63b8c1cf0fa7  part6/attempts/g8/struct_index.lm3  (класс B)
- 565f82fa9353a4f58c6986950974d9eec67cab93418947cac655971cc0f7baaf  part6/attempts/g8/struct_index_admit.lm3  (класс B)
- 830c43e23b658b2108712ff29329dc346ee4655146e5e38eb1a8a434e9178723  part6/attempts/g8/struct_index_range.lm3  (класс B)
- dd0682becb3d17f80d9e3cb123b1e556051de10a9eb60f1222c5f324e937713c  part6/attempts/g8/struct_launch_args.lm3  (класс B)
- e3682454197292158d80103210be20c3affe204fca3b6ccf2259eb59031cf2ac  part6/attempts/g8/struct_launch_given.lm3  (класс B)
- 788db06396b20c6182255d3a8d67885a5290b8c99938b3e108c78eb09fd1d202  part6/attempts/g8/struct_launch_literal.lm3  (класс A)
- f2cecf0c1f3c8a0f4fc62f16be697be141ff797e6616e78b5086e88149575318  part6/attempts/g8/struct_launch_method.lm3  (класс B)
- dbb4d670908646f0d59b79a156b473c0f07536c58fbc64986700380212c96aba  part6/attempts/g8/decision.tsv
