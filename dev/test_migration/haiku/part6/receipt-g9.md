# Расписка Haiku: part 6, партия g9 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 4, B 13, C 3; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| struct_launch_operand.lm3 | run 5 | run 5 | нет .expected | C | контроль struct_launch_operand.control.lm3 (int: r 3 вместо launch в операнде) PASS; отказ 5 из-за launch без результата | int: r S() в теле main |
| struct_launch_operand_root.lm3 | run 5 | run 3 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 13: int: after main\data\S\k |
| struct_launch_two.lm3 | run 5 | run 5 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 22: int: seen main\data\seen |
| sub_calls.lm3 | run 5 | run 3 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 14: int: first add\data\sum |
| sub_error.lm3 | run 6 | run 3 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 13: seen := fails\data\count |
| sub_void_value.lm3 | run 5 | run 5 | нет .expected | C | контроль sub_void_value.control.lm3 (effect() вместо sink()) PASS; отказ 5 из-за sub без значения как фактического аргумента | int: wrong sink_case\sink(effect_case\effect()) |
| trailer_return_fn_body.lm3 | PASS | run 5 | значения совпали (.expected) | A | - | - |
| trailer_return_fn_data.lm3 | PASS | run 5 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 11: data\value := data\value + 1 |
| trailer_return_fn_empty.lm3 | PASS | run 5 | значения совпали (.expected) | A | - | - |
| trailer_return_fn_structure_type.lm3 | PASS | run 5 | нет .expected | B | код 5 после переноса концевого return в тело остаётся; не локализован (формал int(x) и строка int: в области) | не локализован |
| trailer_return_named.lm3 | PASS | PASS | значения совпали | B | вызов call: или :=: (правило 18, форма не переписана) | строка 11: call: Point |
| trailer_return_sub.lm3 | PASS | PASS | значения совпали | A | - | - |
| typeof.lm3 | PASS | build 2 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 18: int: t_box typeof(main\data\Box) |
| uninit_reference_merge.lm3 | run 5 | run 3 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 26: int: ran data\calls |
| uninit_reference_missing.lm3 | PASS | PASS | значения совпали | A | - | - |
| uninit_reference_places.lm3 | run 5 | build 2 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 13: @int: p @(data\x) |
| uninit_reference_visibility.lm3 | PASS | run 4 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 23: data\before_write := typeof(D[0]) |
| uninit_reference_wrong.lm3 | run 4 | run 4 | нет .expected | C | контроль uninit_reference_wrong.control.lm3 (вызов take удалён) PASS; пара @int: p и фактический аргумент даёт 4 (контроль с адресом @before тоже 4; контроль со значением в формале PASS) | take_case\take(p := Wrong) при @int: p |
| var_copy_nesting.lm3 | run 3 | run 3 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 13: Box(int: kk 9; Code(int: r 0; data\r := kk)) |
| whole_arguments.lm3 | build 5 | run 4 | нет .expected | B | старая форма data\ или main\data\ не переписана (правило 18): переписывание открыто | строка 82: int: whole_both main\data\whole_both |

## Классы A в batches

- 63803ad1ffcf723e8b9cf323fb2f6084f38b1e27482d2d20c4f2a6ee259a84e7  batches/g9/selfbuild/tests/graph/trailer_return_fn_body.lm3
- 4e21e4a313dc43805f1e1ebc950698127c72359f2ce7723c3e2d1049998fc8fd  batches/g9/selfbuild/tests/graph/trailer_return_fn_empty.lm3
- bf6709c137218ac52953c5ed9446066d0a4beefaf059dc6ba13cf143775b0f5d  batches/g9/selfbuild/tests/graph/trailer_return_sub.lm3
- dd938da557bad4ce2ed80b0feb7cdd785dae4872d5dfe46b504f98df10a60ade  batches/g9/selfbuild/tests/graph/uninit_reference_missing.lm3

## Контроли класса C

- struct_launch_operand.lm3: struct_launch_operand.control.lm3 (см. маршрут)
- sub_void_value.lm3: sub_void_value.control.lm3 (см. маршрут)
- uninit_reference_wrong.lm3: uninit_reference_wrong.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- e1a5275169a8c8ccf0878105768a39062e87d2d88f5e18f76f628f632ff365d9  part6/attempts/g9/struct_launch_operand.lm3  (класс C)
- f1b9a67ccee70d4de3e44b8b9c52e3e96e3b60b321ab90e069e185407e209943  part6/attempts/g9/struct_launch_operand_root.lm3  (класс B)
- 8d88a3346bd4360c8bb3ef1d85b7ee0a39ac3adaae5a39cb8ada258f8981cb59  part6/attempts/g9/struct_launch_two.lm3  (класс B)
- 3a852bddc487f142c76c544ec4c18282cc9331a83cf440e54d727f0cf2f9ad0a  part6/attempts/g9/sub_calls.lm3  (класс B)
- 1ba6648e5659faebd88cc8ed08e5794bcda88d3785be4c66688113edda98c48a  part6/attempts/g9/sub_error.lm3  (класс B)
- 39ff05be79f66fda35f86f5eb9797ff9d570e88b4a2ea9ef743a52950bd8fe87  part6/attempts/g9/sub_void_value.lm3  (класс C)
- 63803ad1ffcf723e8b9cf323fb2f6084f38b1e27482d2d20c4f2a6ee259a84e7  part6/attempts/g9/trailer_return_fn_body.lm3  (класс A)
- c2290abc9c62fea2494a72b59c128d964ddc83eb76ba25db87eb4c38075cec80  part6/attempts/g9/trailer_return_fn_data.lm3  (класс B)
- 4e21e4a313dc43805f1e1ebc950698127c72359f2ce7723c3e2d1049998fc8fd  part6/attempts/g9/trailer_return_fn_empty.lm3  (класс A)
- c59b61425ddbc109fb66b52e5f6aacdbd4c83c2747ff3b7db5ce648de0afda8f  part6/attempts/g9/trailer_return_fn_structure_type.lm3  (класс B)
- ec1366bfb04bef2e812a24528672e40fe2a5aa77593c55ae739986bc628dbb73  part6/attempts/g9/trailer_return_named.lm3  (класс B)
- bf6709c137218ac52953c5ed9446066d0a4beefaf059dc6ba13cf143775b0f5d  part6/attempts/g9/trailer_return_sub.lm3  (класс A)
- 5565988d4d11e1eb6cd9d5ce2a45344624c0b98fb8e5523e5bab20dc01ea4dea  part6/attempts/g9/typeof.lm3  (класс B)
- c1cfbeb80c2e7d852bb64dd3a4829dfaca55377593750cc887ebea0053815faf  part6/attempts/g9/uninit_reference_merge.lm3  (класс B)
- dd938da557bad4ce2ed80b0feb7cdd785dae4872d5dfe46b504f98df10a60ade  part6/attempts/g9/uninit_reference_missing.lm3  (класс A)
- c6be36d2fc977a90adaa3686df0907880704b092d179f17fb86be50789fe1a10  part6/attempts/g9/uninit_reference_places.lm3  (класс B)
- 34f42b34a0f310468cbe7abd5107fb03309f35df82bbb2f2d44021a8fa34addf  part6/attempts/g9/uninit_reference_visibility.lm3  (класс B)
- b3514c06b616f10362f3b2f76580bb8abd34f62a1272d755dc2ab578df41f1e1  part6/attempts/g9/uninit_reference_wrong.lm3  (класс C)
- 84f0bf1dc63715f31c16764f42e2b1012dd857af7cea6e4fbdf0c614c2e7fd36  part6/attempts/g9/var_copy_nesting.lm3  (класс B)
- 810c36abf9068d688448fd7e62b1a490d69a2ab5c5c3acdfef89ebb975fb16e9  part6/attempts/g9/whole_arguments.lm3  (класс B)
- aa55a8cc1983e8c05ad35807b75bb7fd35597441524da15a28319f88aebd3663  part6/attempts/g9/decision.tsv
