# Расписка Haiku: part 6, партия g3 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 2, B 17, C 1; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| path_write_native_level2.lm2 | PASS | run 3 | нет .expected | B | ограничение интерпретатора: присваивание адреса в ссылочное поле записи через путь (Source\p := @(Target\y)) даёт 3; объявление @int: p @Target\y в записи проходит (d53/ref_decl_record.min.lm3); старая база PASS | Source\p := @(Target\y) в main (d53/loc/m1.lm3) |
| path_write_replaces_one_cell.lm3 | PASS | PASS | значения совпали | A | - | - |
| physical_reference_int_refused.lm3 | run 3 | run answered 4 | дамп совпадает с .expected | B | вопрос к набору: перевод даёт отказ 4 (как в комментарии базы; база 3 из-за старой формы); дамп совпадает с .expected (before 1, after 0, calls 0); вердикт exit 1 ans3 (-54/-55) | Bad\Types() при @int: p (d55/phys_int.lm3) |
| physical_reference_records.lm3 | run 3 | run 4 | нет .expected | B | правило 18 (путь data\ не определён) | строка 21: first_i := \(data\ip) |
| physical_reference_structure_refused.lm3 | run 3 | run answered 3 | дамп совпадает с .expected | B | вопрос к набору: перевод даёт отказ 3 (как база и вердикт); дамп совпадает с .expected (before 1, after 0, touches 1, p_checked 1, s 99); решение о ожидании набора | Bad\Types() при @A: s (d55/phys_struct.lm3) |
| place_missing_selector_reached.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 20: p(v := data\other) |
| place_reference_launch.lm3 | PASS | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 35: int: seen main\data\seen |
| place_reference_unknown.lm3 | run 3 | run 3 | нет .expected | B | правило 18 (путь data\ не определён) | строка 17: p(v := data\other) |
| point_fields.lm3 | PASS | run 5 | нет .expected | B | правило 18 (путь data\ не определён) | строка 42: data\reordered := take_case\take(Reordered, 1) |
| point_missing.lm3 | run 4 | run 5 | нет .expected | B | правило 18 (путь data\ не определён) | строка 24: int: r main\data\r |
| point_required.lm3 | run 5 | run 4 | нет .expected | B | правило 18 (путь data\ не определён) | строка 21: int: r main\data\r |
| point_take.lm3 | PASS | run 5 | нет .expected | B | правило 18 (путь data\ не определён) | строка 21: data\r := take_case\take(Point, 1) |
| post_error.lm3 | run 6 | run 6 | контроль PASS (выход 1) | C | отказ 6 в базе и в попытке; контроль post_error.control.lm3 (1 / 1) даёт выход 1 | - |
| post_loop.lm3 | run 5 | build 2 | нет .expected | B | правило 18 (путь data\ не определён) | строка 125: condition_calls := condition\data\calls |
| precedence.lm3 | PASS | PASS | значения совпали | A | - | - |
| private_binding.lm3 | PASS | build 2 | нет .expected | B | правило 13/20 (private: не переписан) | строка 4: private: (int: x 10) |
| private_data_write.lm3 | PASS | PASS | значения расходятся: private_result 2121 ≠ 2110 | B | правило 20: назначение — private; без private поле вызывающего затеняет Library: 2121 вместо 2110 (история) | read: return: x при x=21 у вызывающего |
| private_path_write.lm3 | PASS | PASS | значения расходятся: private_result 2121 ≠ 2133 | B | правило 20: назначение — private; без private значения 2121 вместо 2133 (история) | read: return: x при x=21 у вызывающего |
| received_assignment_preflight_refused.lm3 | run 3 | run answered 5 | after rule 16: run answered 5 | B | rule 16 applied; правила 1–3 (fn: не переписан) | line 13: fn: prepared |
| received_assignment_snapshots.lm3 | PASS | run 5 | нет .expected | B | правило 18 (путь data\ не определён) | строка 26: @: Number State\data\number |

## Классы A в batches

- 8533266ec2daca60ea8f20c3adf044e25f390d9b5be6db5d82a9da185c702bb0  batches/g3/selfbuild/tests/graph/path_write_replaces_one_cell.lm3
- 0c3bb56b4f2eedebee613f5b14a636acc9034af98ec09334ca76d4813e1cae87  batches/g3/selfbuild/tests/graph/precedence.lm3

## Контроли класса C

- post_error.lm3: post_error.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- ab1cb14e9d2970b4e1d12f14515e8061946f2ecc3edf74ebd9852b953f3422fc  part6/attempts/g3/path_write_native_level2.lm2  (класс B)
- 8533266ec2daca60ea8f20c3adf044e25f390d9b5be6db5d82a9da185c702bb0  part6/attempts/g3/path_write_replaces_one_cell.lm3  (класс A)
- 025527ed23e88722f3feaaaf2abe8e058ae5279a496f35d12c7fda76f548a58f  part6/attempts/g3/physical_reference_int_refused.lm3  (класс B)
- 3fe1963314e6a3780c7490d5b2c096b919598d00f8b05a0c044e1f38561804d6  part6/attempts/g3/physical_reference_records.lm3  (класс B)
- 9afdb89540623a26fdfdb70450dbf39e8c18510536d392cc018eac1b0e9234f1  part6/attempts/g3/physical_reference_structure_refused.lm3  (класс B)
- 06cb32c4f2a0dd099ac816a76909d8cae4bd2e34659b5073fd6aa6ea980d753e  part6/attempts/g3/place_missing_selector_reached.lm3  (класс B)
- 54cd5034dd2ffa2558937c95a6a2a47e4b9f33c7e2cf6d0ff61088fd4e1020aa  part6/attempts/g3/place_reference_launch.lm3  (класс B)
- 5bcf13ddaddcc6a1add6dddfd8c59db223f647a5bc07911f003d3dd0851f16c2  part6/attempts/g3/place_reference_unknown.lm3  (класс B)
- 82479a72731dfee134d73b3fe0c1b0700765690402949e4b2518a7624839cacd  part6/attempts/g3/point_fields.lm3  (класс B)
- aaf6107fb45f784aff49653db37a67b8faa647e108545f96302bd7bc42795296  part6/attempts/g3/point_missing.lm3  (класс B)
- c0a2787f2eb971e8bd1b8f3865bb8ffa67dd636a05833426c60916fe9896ce67  part6/attempts/g3/point_required.lm3  (класс B)
- 574a97125009d079f5f3006864fb1d94a3d54762dbbe545dd3136fdf53faf8e8  part6/attempts/g3/point_take.lm3  (класс B)
- 9a719e0f86ba5c648c862015ac5132aec47d73779c454e0507ccd045be0d81a9  part6/attempts/g3/post_error.lm3  (класс C)
- c40a77cd18940d96f6ce96886408135e9bef363811cfb2d24038c2e7092c4777  part6/attempts/g3/post_loop.lm3  (класс B)
- 0c3bb56b4f2eedebee613f5b14a636acc9034af98ec09334ca76d4813e1cae87  part6/attempts/g3/precedence.lm3  (класс A)
- edd1517450ad0adda3e51a56325aa8bd7748af8a7936898b3d40fb69a1269f15  part6/attempts/g3/private_binding.lm3  (класс B)
- d06fdd4b4ee9679a4faa15f80b20331b88de248dd89646b2f2cc70ddb91a70d7  part6/attempts/g3/private_data_write.lm3  (класс B)
- d06fdd4b4ee9679a4faa15f80b20331b88de248dd89646b2f2cc70ddb91a70d7  part6/attempts/g3/private_path_write.lm3  (класс B)
- 1f4939875ef48d1d6ba73c2e8cf073e3bed1d36e6614c79c31b3c6f0be310511  part6/attempts/g3/received_assignment_preflight_refused.lm3  (класс B)
- fb1b47ccc3a7c405b4436db38fffa841d81544a5e8cc038f73ff0503ed2fafa5  part6/attempts/g3/received_assignment_snapshots.lm3  (класс B)
- cd0f2f5bb323c1314007b7120d5bc5d4986abbb6944a73f9429ef066d191c37b  part6/attempts/g3/decision.tsv
