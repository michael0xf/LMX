# Расписка Haiku: part 6, партия g3 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 5, B 12, C 3; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| path_write_native_level2.lm2 | PASS | run 3 | нет .expected | B | ограничение интерпретатора: присваивание адреса в ссылочное поле записи через путь (Source\p := @(Target\y)) даёт 3; объявление @int: p @Target\y в записи проходит (d53/ref_decl_record.min.lm3); старая база PASS | Source\p := @(Target\y) в main (d53/loc/m1.lm3) |
| path_write_replaces_one_cell.lm3 | PASS | PASS | значения совпали | A | - | - |
| physical_reference_int_refused.lm3 | run 3 | run answered 4 | дамп совпадает с .expected | B | код 4 совпадает с pin (graph-full: 1 1 4) и с комментарием базы; контроль не найден (варианты Bad @int: p 99 дают 3, @int: q @Bad\p дают 4); дамп = .expected (-56) | Types: @int: p (d55/phys_int.lm3) |
| physical_reference_records.lm3 | run 3 | run answered 4 | нет .expected | B | правило 18/23: DATA вызова читается в теле (\(data\ip), data\p\v) (-58) | first_i := \(data\ip) |
| physical_reference_structure_refused.lm3 | run 3 | run answered 3 | дамп совпадает с .expected | B | ответ 3 против pin 4 (graph-full: 1 1 4); дамп = .expected (before 1, after 0, touches 1, p_checked 1, s 99) -- B (-56) | Bad\Types() при @A: s (d55/phys_struct.lm3) |
| place_missing_selector_reached.lm3 | run 3 | run answered 3 | нет .expected | B | правило 18: named-актуал v := data\other — подстановка DATA родителя (-58) | p(v := data\other) |
| place_reference_launch.lm3 | PASS | run answered 3 | нет .expected | B | правило 18: q(data := D) — DATA вызова подставляется фактическим аргументом (тест проверяет подстановку, -58) | q(data := D) в теле f |
| place_reference_unknown.lm3 | run 3 | run answered 3 | нет .expected | B | правило 18: named-актуал v := data\other (-58) | p(v := data\other) |
| point_fields.lm3 | PASS | run answered 3 | проверял: перестановка аргументов (Reordered), значение по умолчанию (OnlyUsed), вложенный bump, формал @: p Point; осталось: значения совпали с .expected (58: порядок образца) | A | - | - |
| point_missing.lm3 | run 4 | run answered 4 | нет .expected | C | контроль point_missing.control.lm3 (Candidate с полем y) PASS; отказ 4 — отсутствует поле y (база 4) | Candidate с одним x |
| point_required.lm3 | run 5 | run answered 5 | нет .expected | C | контроль point_required.control.lm3 (take(Point, 1)) PASS; отказ 5 — не передан q (база 5) | take(Point) |
| point_take.lm3 | PASS | PASS | проверял: take(Point, 1) пишет r в Observed; осталось: значения совпали с .expected (y 0, x 0) | A | - | - |
| post_error.lm3 | run 6 | run 6 | контроль PASS (выход 1) | C | отказ 6 в базе и в попытке; контроль post_error.control.lm3 (1 / 1) даёт выход 1 | - |
| post_loop.lm3 | run 5 | build answered 2 | нет .expected | B | правило 18: condition\data\calls и RepeatOwn\data\x читают DATA вызова (-58) | own_before := RepeatOwn\data\x |
| precedence.lm3 | PASS | PASS | значения совпали | A | - | - |
| private_binding.lm3 | PASS | run/exit 0 PASS | 2110, 2110, 10, 2010 совпали с .expected | A | правило 13/20: обёртка private снята, действующая часть перенесена в области (значения совпали) | - |
| private_data_write.lm3 | PASS | PASS | значения расходятся: private_result 2121 ≠ 2110 | B | правило 20: назначение — private; без private поле вызывающего затеняет Library: 2121 вместо 2110 (история) | read: return: x при x=21 у вызывающего |
| private_path_write.lm3 | PASS | PASS | значения расходятся: private_result 2121 ≠ 2133 | B | правило 20: назначение — private; без private значения 2121 вместо 2133 (история) | read: return: x при x=21 у вызывающего |
| received_assignment_preflight_refused.lm3 | run 3 | run 3 | не сравнивались (отказ 3) | B | код 3: присваивание p := (missing) при предварительной проверке; контроль с p := 1 PASS (причина локализована); вердикт exit 1 — тест ждёт успех (-71) | p := (missing) |
| received_assignment_snapshots.lm3 | PASS | run answered 5 | нет .expected | B | правило 18: State\data\k — DATA вызываемой State подставляется (-58) | State\data\k := 5 |

## Классы A в batches

- 8533266ec2daca60ea8f20c3adf044e25f390d9b5be6db5d82a9da185c702bb0  batches/g3/selfbuild/tests/graph/path_write_replaces_one_cell.lm3
- 75146cbbce71ada06f99aa52f9b276f0f827470f69900b6bd522652d15fff485  batches/g3/selfbuild/tests/graph/point_fields.lm3
- 82952a43bbc65fdf9c49585f9fabcf3352cd1310cf3be789a4b511863c68d2ed  batches/g3/selfbuild/tests/graph/point_take.lm3
- 0c3bb56b4f2eedebee613f5b14a636acc9034af98ec09334ca76d4813e1cae87  batches/g3/selfbuild/tests/graph/precedence.lm3
- 39f7ff515d4bbb12bf37bdd5689638240fd1ac3b614f74d969196bcbf7038d2c  batches/g3/selfbuild/tests/graph/private_binding.lm3

## Контроли класса C

- point_missing.lm3: point_missing.control.lm3 (см. маршрут)
- point_required.lm3: point_required.control.lm3 (см. маршрут)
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
- 75146cbbce71ada06f99aa52f9b276f0f827470f69900b6bd522652d15fff485  part6/attempts/g3/point_fields.lm3  (класс A)
- 42c8e1f301b29aedae835a4858f7582705a2e8119ff1f6d8c082e547678c0928  part6/attempts/g3/point_missing.lm3  (класс C)
- bd68c1dcf17421091e896d28390c9fe10b8c38540ca2201e9032c7296db5bdbc  part6/attempts/g3/point_required.lm3  (класс C)
- 82952a43bbc65fdf9c49585f9fabcf3352cd1310cf3be789a4b511863c68d2ed  part6/attempts/g3/point_take.lm3  (класс A)
- 9a719e0f86ba5c648c862015ac5132aec47d73779c454e0507ccd045be0d81a9  part6/attempts/g3/post_error.lm3  (класс C)
- c40a77cd18940d96f6ce96886408135e9bef363811cfb2d24038c2e7092c4777  part6/attempts/g3/post_loop.lm3  (класс B)
- 0c3bb56b4f2eedebee613f5b14a636acc9034af98ec09334ca76d4813e1cae87  part6/attempts/g3/precedence.lm3  (класс A)
- 39f7ff515d4bbb12bf37bdd5689638240fd1ac3b614f74d969196bcbf7038d2c  part6/attempts/g3/private_binding.lm3  (класс A)
- d06fdd4b4ee9679a4faa15f80b20331b88de248dd89646b2f2cc70ddb91a70d7  part6/attempts/g3/private_data_write.lm3  (класс B)
- d06fdd4b4ee9679a4faa15f80b20331b88de248dd89646b2f2cc70ddb91a70d7  part6/attempts/g3/private_path_write.lm3  (класс B)
- df1aee3cbf3c2a0ab7a0718743d08e4e02eb7a8d023b17a8dcd0b30fc77ecb52  part6/attempts/g3/received_assignment_preflight_refused.lm3  (класс B)
- fb1b47ccc3a7c405b4436db38fffa841d81544a5e8cc038f73ff0503ed2fafa5  part6/attempts/g3/received_assignment_snapshots.lm3  (класс B)
- e7152cf575ba4be1635dd6c58260a888c51d91d6ac16df8625ac5b5c1cdb32fa  part6/attempts/g3/decision.tsv
