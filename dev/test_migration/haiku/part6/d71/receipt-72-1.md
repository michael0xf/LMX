# Расписка Haiku: -72: node-строки и псевдоним после_вызова (SONNET-HAIKU-TESTMIG-20261129-71)

| строка | партия | база | попытка | значения | класс | маршрут / вопрос |
| --- | --- | --- | --- | --- | --- | --- |
| node_read.lm3 | g1 | PASS (ok) | run/exit 0 PASS | seen 4 совпало с .expected | A | правило 21: node\hits в теле read_case сохранён; поле hits в области read_case (образец node_read) |
| node_bare_local.lm3 | g1 | PASS (ok) | run/exit 0 PASS | x 30, r 1130 совпали с .expected | A | правило 21/16: node\x в теле probe_case сохранён; поле x в области probe_case; x := x + 1 пишет поле области |
| node_if_body.lm3 | g1 | PASS (ok) | run/exit 0 PASS | hits 6, r 6 совпали с .expected | A | правило 21: node\hits в if-теле f_case сохранён; поле hits в f_case |
| node_inner_read.lm3 | g1 | PASS (ok) | run/exit 0 PASS | seen 7 совпало с .expected | A | правило 21: node\total во вложенном inner сохранён; total в области outer_case |
| node_inner_write.lm3 | g1 | PASS (ok) | run/exit 0 PASS | first 4, second 9, cell 14 совпали с .expected | A | правило 21: node\total в inner сохранён; total в области outer_case |
| node_structure.lm3 | g1 | PASS (ok) | run/exit 0 PASS | seen 5 совпало с .expected | A | правило 21/48: node\hits в Bump сохранён; поле hits в main_case; чтение после вызова явным путём main_case\hits |
| node_unexecuted.lm3 | g2 | PASS (ok) | run/exit 0 PASS | r 7 совпало с .expected | A | правило 21: node\hits в невыполненной ветви сохранён; hits в f_case |
| node_write.lm3 | g2 | PASS (ok) | run/exit 0 PASS | hits 5 при .expected 9; after_bare 5 и after_put 9 совпали | B | правило 21: node\hits в put указывает на область put, корневое hits недостижимо через node без именования корня; bare hits в bare попадает в корень (правило 25) |
| node_vs_dynamic.lm3 | g2 | run 3 (отказ) | run 3 | не сравнивались (отказ 3); ожидалось 2510 | B | dynamic: int: x и node\x в одной области probe_case: отказ 3 (правила 17 и 21) |
| path_context_alias_after_call.lm2 | g2 | PASS (ok) | run/exit 0 PASS | seen 1, done 9 совпали с .expected | A | правило 16/21: псевдоним top = Observed объявлен в DATA main_case до вызова; запись top\done после вызова |

Классы: A 8, B 2

## Попытки (SHA-256)

- 34fcbe1bb62734f49a7b70015c20a6dbce471a0e7b8eada46897f093e1c94030  part6/attempts/g1/node_read.lm3
- 3b2469e1cd4f70bbe36aa67f797e7919e2a46bad211b01e953e5a316ceb1e698  part6/attempts/g1/node_bare_local.lm3
- 1eb645e4d17b645ce568e51c12c11e48189de2625eb2b6046c9a49e3f82e67bd  part6/attempts/g1/node_if_body.lm3
- a55bd59eaa836aa66ff7eb8acfef05238bbae2dc5425b4938b05ddcabd59b672  part6/attempts/g1/node_inner_read.lm3
- 464d0d7a3781b13e7ef3d8bff6fe0e4cc9cbcc00998cf2d11dc815d54ee9af77  part6/attempts/g1/node_inner_write.lm3
- 53724747476ecd22f395a274eb2db6f9a8c27aa41694de8d233f7a70673fe7a1  part6/attempts/g1/node_structure.lm3
- 4c46c61915fd9492d0de84484e953a349e8efd5f09dd69784309596e874e2db3  part6/attempts/g2/node_unexecuted.lm3
- cd89e93099271bf66b46e18f3527db5444a77b0d74074e12ffe8c8c2afd2f500  part6/attempts/g2/node_write.lm3
- 2171abb5ef730fdcd08d2630672e8bd5b8177e6b22289b9faa5f7e4513ca89b8  part6/attempts/g2/node_vs_dynamic.lm3
- d8aaedd635c069d7f6c1971f93edf5672d5a4a1c6c67852b76d89a9907dc34c4  part6/attempts/g2/path_context_alias_after_call.lm2
