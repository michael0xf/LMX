# Расписка Haiku: part 6, партия g5 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 3, B 16, C 1; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| reference_state_in_frame.lm3 | PASS | run 4 | не сравнивались | B | правило 9/22 применено (Box, build в DATA области build_case); отказ 4 вместо PASS базы; не локализовано (-60) | build_case\build() |
| reference_work.lm3 | run 3 | PASS | 7 из 8 значений | B | семь значений из восьми совпали, target 1 вместо 2: прежняя публикация рабочего значения при выходе соответствия не имеет (-61) | образец reference_work.lm3 |
| requirement_at_use_ok.lm3 | PASS | PASS | значения совпали с образцом: ticks 1, entered 1, x 7 (-61) | A | - | - |
| requirement_at_use_refused.lm3 | run 4 | run answered 4 | run answered 4 | C | контроль requirement_at_use_refused.control.lm3 (int: x 0 вместо @: x 0) PASS; отказ 4 — требование места при использовании (база 4) (-61) | C\D\x: int x 0 -> @: x 0 |
| retained_declaration_rhs_write.lm3 | run 3 | run answered 3 | answer 3 unchanged after removing data line | B | rules 22 and 9: entry record Main and separator not converted; answer 3 not localized (removing the data line keeps 3) | line of Main: record (unconverted) |
| root_callable_before_line.lm3 | PASS | run 3 | нет .expected | B | раннее обращение из R0 (-51): P_case объявлен ниже вызова int: got P_case\P(); при переносе области выше вызова PASS (d53/root_callable_above.check.lm3) | int: got P_case\P() выше @: P_case |
| root_closed_names.lm3 | PASS | PASS | значения совпали | A | - | - |
| root_computed_early_refused.lm3 | run 3 | PASS | не сравнивались (отказа нет) | B | вопрос: ранний вызов в корне с вычисленным аргументом (int: early future(touch()), отказ 3 у дескриптора Prepared) в области отказа не даёт; минимальный пример: @: Prepared (name: future; args: (int: a); return: int; code: (return: a)) и int: early future(touch()) | int: early future(touch()) |
| root_computed_namespace.lm3 | PASS | PASS | значения совпали | B | PASS и значения совпали с .expected, но старые формы остаются: name:, args:, data:, code:, make\data\calls — не A (правило 1–3, 18) (-59) | make\data\calls |
| root_frame_snapshots.lm3 | PASS | run answered 3 | after rule 16: run answered 3 | B | rule 16 applied; code changed: base PASS, attempt run answered 3 | not localized after rule 16 |
| root_occurrence_index.lm3 | run 3 | run 3 | нет .expected | B | расширенное правило 48 (-60) не применено: нет образца, перевод не сделан; прежняя причина: правило 18: @: shared data[0] и data\[1]x — индексированный DATA; база PASS, поп | int: seen data\[1]x |
| root_repeat_refused.lm3 | PASS | PASS | значения совпали | A | rule 15: comment quoted node[0] and shared path replaced | - |
| saved_address.lm3 | PASS | run 3 | нет .expected | B | ограничение: корневое объявление ссылочного места @int: p (с @i или 0) даёт 3; в записи R проходит (d53/ref_decl_record.min.lm3); база PASS со старой формой @: p int @i | @int: p 0 в корне (d53/ref_decl_root.min.lm3) |
| sc_nested_emitted_body.lm3 | run 4 | run 5 | не сравнивались (отказ 5) | B | код 5: присваивание структуры, которую вернул метод D_case\C() (return: D_case\Box), в типизированное место @: result Box; без этой строки PASS (-71) | Observed\result := D_case\C() |
| sc_result_as_actual.lm3 | run 3 | run answered 3 | answer 3 unchanged after removing separator | B | rules 22 and 9: entry record Main and separator not converted; answer 3 not localized (removing separator keeps 3) | line of Main: record (unconverted) |
| scan_callable_below_call.lm3 | PASS | run 3 | нет .expected | B | раннее обращение внутри main (-51): later_case объявлен ниже вызова; при переносе выше PASS (d53/scan_callable_above.check.lm3) | a later_case\later() выше @: later_case |
| scan_free_name_address_assigned.lm3 | PASS | run 4 | нет .expected | B | ограничение: ссылочное место @int: p в CODE области (3) и чтение \p; как saved_address | @int: p в CODE функции |
| scan_free_name_address_first_use.lm3 | PASS | run 3 | нет .expected | B | ограничение: @int: p @x в CODE функции (3); как saved_address | @int: p @x в CODE функции |
| scan_free_name_held.lm3 | PASS | run answered 3 | after rule 16: run answered 3 | B | rule 16 applied; code changed: base PASS, attempt run answered 3 | not localized after rule 16 |
| scan_free_name_held_argument.lm3 | PASS | run answered 3 | after rule 16: run answered 3 | B | rule 16 applied; code changed: base PASS, attempt run answered 3 | not localized after rule 16 |

## Классы A в batches

- ead6c4c1a64f82880f36e6dc21f921c81e47d6a44f386904b81099af82f68756  batches/g5/selfbuild/tests/graph/requirement_at_use_ok.lm3
- 0d557105a387d95766969aeff34da2875a226f4f008eb5d448e7beefd8cc4b83  batches/g5/selfbuild/tests/graph/root_closed_names.lm3
- e42b9d02f8c84f7554798ca71344ed273824f5a5ac9ea7d2c3613b8999363a05  batches/g5/selfbuild/tests/graph/root_repeat_refused.lm3

## Контроли класса C

- requirement_at_use_refused.lm3: requirement_at_use_refused.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- 1e89242fe4705468329c84fc96af946b0985e924e66e993ffaa9fd87d2c399f5  part6/attempts/g5/reference_state_in_frame.lm3  (класс B)
- a2111052d5d0c383a8788273e552b566748c4ec36c3ceb9a8a167d8b823b5328  part6/attempts/g5/reference_work.lm3  (класс B)
- ead6c4c1a64f82880f36e6dc21f921c81e47d6a44f386904b81099af82f68756  part6/attempts/g5/requirement_at_use_ok.lm3  (класс A)
- 0e88b0b3a06bed6dcf1f01175177d1f01288c2a4ad70133be24e816072fcd3a6  part6/attempts/g5/requirement_at_use_refused.lm3  (класс C)
- 87b980f029f5ab06ebcccb2a04017facd00a83c5990c62413186dfa9dcb8bfea  part6/attempts/g5/retained_declaration_rhs_write.lm3  (класс B)
- 4133a2ad331e11f41426757d72f18360e14dbe89037712b138600f412b48cdda  part6/attempts/g5/root_callable_before_line.lm3  (класс B)
- 0d557105a387d95766969aeff34da2875a226f4f008eb5d448e7beefd8cc4b83  part6/attempts/g5/root_closed_names.lm3  (класс A)
- 60099e97095827aef2de4264b9416387e7ad91728c3840f131a5cb122f38f473  part6/attempts/g5/root_computed_early_refused.lm3  (класс B)
- 796e8f8c89b53ebb758ba0a63d1555ff2a35833e2bcaf4bc54eebf27a3785e84  part6/attempts/g5/root_computed_namespace.lm3  (класс B)
- f0e180c893fb813f4044f12ab5e3c8813f5414dec868712fe286e1b8c71d8103  part6/attempts/g5/root_frame_snapshots.lm3  (класс B)
- fee7eeed1a5d8e6e753afa4f2b41b661060afa63981e2e6049a4ac23c16be296  part6/attempts/g5/root_occurrence_index.lm3  (класс B)
- e42b9d02f8c84f7554798ca71344ed273824f5a5ac9ea7d2c3613b8999363a05  part6/attempts/g5/root_repeat_refused.lm3  (класс A)
- 5aba64d473fd5643730305967ac5dd317e81002d77eca014dbbb191914e292ad  part6/attempts/g5/saved_address.lm3  (класс B)
- 0f05a58fcedef98c07913407ff9868170bd31c7f7093e744a2a656b2955a5af3  part6/attempts/g5/sc_nested_emitted_body.lm3  (класс B)
- 7474860d2b84759536ebc0a76c3100d1acace80504289624db3e12a2b609f1eb  part6/attempts/g5/sc_result_as_actual.lm3  (класс B)
- 7a7fde9e89f31a92128cc875b4f8a1faf308fa9f269f5747f42c37bc738ed0ea  part6/attempts/g5/scan_callable_below_call.lm3  (класс B)
- e8f9da399fbc897f6993ffa7a5d2a2d13be95901f269c3a28ef59be0a874fe8e  part6/attempts/g5/scan_free_name_address_assigned.lm3  (класс B)
- 1073a6d72e7beac394b1b266f185874f2268dab5e837e98e480d7e29a88188cd  part6/attempts/g5/scan_free_name_address_first_use.lm3  (класс B)
- a684c27777e864b41bd12ee52afd4926e5105fcf45a364325ee97641465e3283  part6/attempts/g5/scan_free_name_held.lm3  (класс B)
- 38a5eaddd4182b7f46cf6bd8de6363889ff68fc83b2d39156f7c1951e8c10271  part6/attempts/g5/scan_free_name_held_argument.lm3  (класс B)
- d4a15104a7a74b900357f937da5cf6addf0a6e2eea78ce5c85b5921b4f6e8434  part6/attempts/g5/decision.tsv
