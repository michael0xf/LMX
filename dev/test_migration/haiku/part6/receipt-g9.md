# Расписка Haiku: part 6, партия g9 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 2, B 8, C 5; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| struct_launch_operand.lm3 | run 5 | run 5 | нет .expected | C | контроль struct_launch_operand.control.lm3 (int: r 3 вместо launch в операнде) PASS; отказ 5 из-за launch без результата | int: r S() в теле main |
| struct_launch_operand_root.lm3 | run 5 | run 5 | совпало (см. маршрут) | C | контроль struct_launch_operand_root.control.lm3 (r := s\k вместо r := s()) PASS; отказ 5 при запуске по операнду s(), совпал с базой (-68) | r := s() |
| struct_launch_two.lm3 | run 5 | run 5 | нет .expected | B | правило 23 применено (Observed\seen); отказ 5 остаётся; контроль с Bump(A) тоже 5: не локализован (открыто) | не найден |
| sub_calls.lm3 | run 5 | run 3 | не сравнивалось | B | правило 30: call: Other add запускает код add над DATA Other (other_sum 112); не переводится в новый текст (-68) | - |
| sub_error.lm3 | run 6 | run 6 | совпало (см. маршрут) | C | контроль sub_error.control.lm3 (count := 1 / 1 вместо 1 / 0) PASS; отказ 6 деления на ноль по замыслу, совпал с базой (-68) | count := 1 / 0 |
| sub_void_value.lm3 | run 5 | run 5 | нет .expected | C | контроль sub_void_value.control.lm3 (effect() вместо sink()) PASS; отказ 5 из-за sub без значения как фактического аргумента | int: wrong sink_case\sink(effect_case\effect()) |
| trailer_return_fn_body.lm3 | PASS | run 5 | значения совпали (.expected) | D | история снятой формы (правило 41): терминальный return на уровне заголовка fn/sub; перевод в область его убирает (-48) | - |
| trailer_return_fn_data.lm3 | PASS | PASS | seen 8 совпало, но это не сохранённое назначение | D | история (правило 41): завершающий return старой формы fn с частью данных уходит в конец тела; при переносе назначение не сохраняется (-69) | return: data\value в конце fn counter |
| trailer_return_fn_empty.lm3 | PASS | run 5 | значения совпали (.expected) | D | история снятой формы (правило 41): терминальный return на уровне заголовка fn/sub; перевод в область его убирает (-48) | - |
| trailer_return_fn_structure_type.lm3 | PASS | run answered 5 | нет .expected | B | вердикт exit 0 ok (успех); попытка 5, не локализовано (-54) | не найден |
| trailer_return_named.lm3 | PASS | PASS | y 7 совпало с .expected (Point_case\y := x + 4 и вызов Point_case\Point()) | D | история (правило 41): голый return на уровне записи Point (раздел 17) — граница кадра; в переводе его нет, значение 7 сохранено | - |
| trailer_return_sub.lm3 | PASS | PASS | значения совпали | D | история снятой формы (правило 41): терминальный return на уровне заголовка fn/sub; перевод в область его убирает (-48) | - |
| typeof.lm3 | PASS | run 3 | не сравнивались | B | перевод по правилу 48 (Box, h в DATA main_case; fn inside в область inside_case; main\data\Box -> main_case\Box): отказ 3 (-67) | - |
| uninit_reference_merge.lm3 | run 5 | run 5 | расходятся с ожидаемым успехом: отказ 5 (база 5); без строки call(Mixed; fill_case\Fill) отказ 2 (-69) | B | call(Mixed; fill_case\Fill) запускает код Fill над данными Mixed (правило 30) и отказ 5; без этой строки отказ 2: не локализовано | call(Mixed; Fill) |
| uninit_reference_missing.lm3 | PASS | PASS | значения совпали | A | - | - |
| uninit_reference_places.lm3 | run 5 | run 3 | отказ 3 при базе 5; без строк call отказ 3 (-69) | B | не локализовано: отказ 3 остаётся без строк call; строки call(S; ...) — правило 30 (-69) | call(S; writex_case\WriteX) |
| uninit_reference_visibility.lm3 | PASS | PASS | before_write 1001028, after_set 1001025, after_null 1001025, seen 7 совпали с .expected (-69) | A | - | - |
| uninit_reference_wrong.lm3 | run 4 | run 4 | нет .expected | C | контроль uninit_reference_wrong.control.lm3 (вызов take удалён) PASS; пара @int: p и фактический аргумент даёт 4 (контроль с адресом @before тоже 4; контроль со значением в формале PASS) | take_case\take(p := Wrong) при @int: p |
| var_copy_nesting.lm3 | run 3 | run 3 | Box kk 9 совпало; Code r расходится (ожидалось 0, получено 9) | B | правило 48: call: data\Box\Code переведён путём от main_case (Box, затем Code) со скобками; явная запись Code\r := kk меняет сохранённую запись (копия не сохранена); локальная запись r := kk не переносит значение (seen 0) (-68) | Code\r := kk в скобочной записи Code |
| whole_arguments.lm3 | build 5 | PASS | расходятся: qz 15 vs 50 | B | перевод постранично (tst, mytest, k, first в области); значения совпали для записей Pack, Only, Inner, Extra, Mixed и корневых полей, кроме qz: .expected 15, перевод 50; позиционный k(s) в базе совпадает с вложенной записью q (1*10+5), перевод передаёт сам s (-68) | k_case\k(s) позиционный аргумент: формал @: q Q получает s |

## Классы A в batches

- dd938da557bad4ce2ed80b0feb7cdd785dae4872d5dfe46b504f98df10a60ade  batches/g9/selfbuild/tests/graph/uninit_reference_missing.lm3
- 3c3a7e9afb12b074a03bdc7d24cd22dccbd10bdde76d4e5945a21de4a38d0fa6  batches/g9/selfbuild/tests/graph/uninit_reference_visibility.lm3

## Контроли класса C

- struct_launch_operand.lm3: struct_launch_operand.control.lm3 (см. маршрут)
- struct_launch_operand_root.lm3: struct_launch_operand_root.control.lm3 (см. маршрут)
- sub_error.lm3: sub_error.control.lm3 (см. маршрут)
- sub_void_value.lm3: sub_void_value.control.lm3 (см. маршрут)
- uninit_reference_wrong.lm3: uninit_reference_wrong.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- e1a5275169a8c8ccf0878105768a39062e87d2d88f5e18f76f628f632ff365d9  part6/attempts/g9/struct_launch_operand.lm3  (класс C)
- 5bb5efeec988a66e3d194734a45b75d80d2a40262fa412287661e1b45fd292f5  part6/attempts/g9/struct_launch_operand_root.lm3  (класс C)
- d50b602a42f612b47c58b09ad67e92b9ff72507b9604c051a3425bf3175f9fb6  part6/attempts/g9/struct_launch_two.lm3  (класс B)
- 3a852bddc487f142c76c544ec4c18282cc9331a83cf440e54d727f0cf2f9ad0a  part6/attempts/g9/sub_calls.lm3  (класс B)
- 9bc468aef583c01b91f8798d56e7505d8ff7c21da20e9997eb1f44355c27f34f  part6/attempts/g9/sub_error.lm3  (класс C)
- 39ff05be79f66fda35f86f5eb9797ff9d570e88b4a2ea9ef743a52950bd8fe87  part6/attempts/g9/sub_void_value.lm3  (класс C)
- 63803ad1ffcf723e8b9cf323fb2f6084f38b1e27482d2d20c4f2a6ee259a84e7  part6/attempts/g9/trailer_return_fn_body.lm3  (класс D)
- 4e21e4a313dc43805f1e1ebc950698127c72359f2ce7723c3e2d1049998fc8fd  part6/attempts/g9/trailer_return_fn_empty.lm3  (класс D)
- c59b61425ddbc109fb66b52e5f6aacdbd4c83c2747ff3b7db5ce648de0afda8f  part6/attempts/g9/trailer_return_fn_structure_type.lm3  (класс B)
- a97921f7196e16b51e58db02461302321b9355b89e041ed45e71b8e2b132e914  part6/attempts/g9/trailer_return_named.lm3  (класс D)
- bf6709c137218ac52953c5ed9446066d0a4beefaf059dc6ba13cf143775b0f5d  part6/attempts/g9/trailer_return_sub.lm3  (класс D)
- a6e14e493858f9f835efa9557ae54cd9c52d24978320a89e021c911d0bcceeb1  part6/attempts/g9/typeof.lm3  (класс B)
- eb9c18c0c7536ce4ca45760064241864466e6e6b7d8186dc7d3460cf89b64912  part6/attempts/g9/uninit_reference_merge.lm3  (класс B)
- dd938da557bad4ce2ed80b0feb7cdd785dae4872d5dfe46b504f98df10a60ade  part6/attempts/g9/uninit_reference_missing.lm3  (класс A)
- 4e32ad48625e80c6e81a013090c2f4184cf75117c4527a5c3f6ed9c3191a0cbe  part6/attempts/g9/uninit_reference_places.lm3  (класс B)
- 3c3a7e9afb12b074a03bdc7d24cd22dccbd10bdde76d4e5945a21de4a38d0fa6  part6/attempts/g9/uninit_reference_visibility.lm3  (класс A)
- b3514c06b616f10362f3b2f76580bb8abd34f62a1272d755dc2ab578df41f1e1  part6/attempts/g9/uninit_reference_wrong.lm3  (класс C)
- fb5c9d5483a344f32386ffa6f59612dc40ef6101a79c6f5e49b81200013c54a5  part6/attempts/g9/var_copy_nesting.lm3  (класс B)
- 27119048d65525d9e036f35c161faec52e4eeef6c62a70e40aee0cbd64ba9c8f  part6/attempts/g9/whole_arguments.lm3  (класс B)
- 14320acc7b61a023eedcdaf4a2517bb4395796c029afb101ada9aef2933b8334  part6/attempts/g9/decision.tsv
