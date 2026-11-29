# Расписка Haiku: part 6, партия g7 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 1, B 19, C 0); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| select_operator_u8.lm3 | B | Q-N | fn:10,14 sub:18 node:11,15 main:18,20 root_block:5 |
| select_receiver_sole_ref.lm3 | B | Q-N | fn:8 sub:10 node:14 main:10,16 root_block:3 |
| select_receiver_two_ref.lm3 | B | Q-N | fn:8 sub:10 node:14 main:10,16 root_block:3 |
| select_required_default.lm3 | B | Q-N | fn:6 sub:8 node:9 main:8,11 root_block:2 |
| select_required_hidden.lm3 | B | Q-N | fn:7,9 sub:11 node:14 main:11,16 root_block:3 |
| select_required_none.lm3 | B | Q-N | fn:7 sub:9 node:12 main:9,14 root_block:3 |
| select_sub_two_decls.lm3 | B | Q-N | fn:11,15 sub:8,17 node:9,12 main:17,19 root_block:3 |
| select_w_e_two_decls.lm3 | B | Q-N | fn:7,11 sub:15 node:8,12 main:15,19 root_block:2 |
| select_whole_w.lm3 | B | Q-N | fn:7 sub:9 node:12 main:9,14 root_block:2 |
| selector_admission.lm3 | B | Q-N | fn:10 sub:16 node:11,17,18 main:16,20 root_block:2 |
| selector_admission_missing.lm3 | B | Q-N | fn:6 node:7 |
| selector_call_heads.lm3 | B | Q-N | sub:17 node:18 main:17,22 root_block:2 |
| selector_collision.lm3 | B | Q-N | sub:32 node:33 main:32,44 root_block:2 |
| selector_colon.lm3 | B | Q-N | fn:10 sub:20 node:11,21 data:18 main:20,24 root_block:2 |
| selector_component.lm3 | B | Q-N | sub:14 node:15 main:14,19 root_block:2 |
| selector_escaped.lm3 | B | Q-N | fn:6 sub:9 node:10 main:9,12 root_block:2 |
| selector_lookahead.lm3 | B | Q-N | sub:11 node:12 main:11,15 root_block:2 |
| selector_root.lm3 | B | Q-N | fn:9 sub:17 node:18 main:17,23 root_block:2 |
| self_record_dispatch.lm3 | B | Q-N | sub:4,6,8 node:5 data:21,22 main:8,20 |
| send_exit.lm3 | A | Q-A | fn:4 |

## Хэши (SHA-256)

- 548262af25a1592a1d8f8e2f2fe3a08789a6dcd59354aeb8a5a48b1ff93a7534  dev/test_migration/haiku/part6/cards.tsv
- f9683d66eb001772cba890743e4f958c470d4efbfb2528427d628a261661672b  selfbuild/tests/graph/select_operator_u8.lm3
- be6274d14591f35459861a036e695cbb177a86c7add1637fdb197feb6e77a198  selfbuild/tests/graph/select_receiver_sole_ref.lm3
- fb153baa591b50294ee3eefd2dcc8ec609f4cfafadc7745c7186e524d3929ef2  selfbuild/tests/graph/select_receiver_two_ref.lm3
- ad5af7339af8574b4c38e6d2d4a5e37b1c93e768fea75fb031ed56c444c94416  selfbuild/tests/graph/select_required_default.lm3
- 28187419dd9a3c4c9ef551c5dfbf8d32fa69ade2d1ef9d318f6fe86e91bb8255  selfbuild/tests/graph/select_required_hidden.lm3
- aa95feaedfa8b0eb410a7587e892c397c2a1f8b9350251f008c844e95956626b  selfbuild/tests/graph/select_required_none.lm3
- 3928f9fb418d596cd8fc4ae86f04bf9cc8bcd81c427ec0afb7b95a14e3a8d395  selfbuild/tests/graph/select_sub_two_decls.lm3
- 6eea3d52a6c1174a35048a972b0936e951f61c0f99ee192fbc7097798fdbdb04  selfbuild/tests/graph/select_w_e_two_decls.lm3
- 7a876be949bd1a3d8b62404ed796c6d1b259a55fdebbb3f16aedac629a054f34  selfbuild/tests/graph/select_whole_w.lm3
- 5460e6a47dbcef73f2be7c1301a1f47ec83dc67f96c2d216c91044c6b9f6e6f5  selfbuild/tests/graph/selector_admission.lm3
- 5669824dd5387d34c9c2d470f65d962237655bcf541118fa87a7fa91f74450b5  selfbuild/tests/graph/selector_admission_missing.lm3
- 2fc4d5eb350715945d4c976bb39a7f41019725a050a6e8238a2377f6ff7452f4  selfbuild/tests/graph/selector_call_heads.lm3
- 250a90fe1901444866531f16cbefd3d3a388ad9f8cf3b3ed98040e9992b370e7  selfbuild/tests/graph/selector_collision.lm3
- 1ebaace40bb3eace7767bb5793644331fc5041f6e1daf5b1c98a972fbd3d64ae  selfbuild/tests/graph/selector_colon.lm3
- 1c627eb6ca674aa411698337210f3e34f45ccad9c6ab2d4c631d6a83a17ef619  selfbuild/tests/graph/selector_component.lm3
- 56792e0d9985105a937f7bc89c7f43afeec73ae63572d4ccfbd4c43e765e9665  selfbuild/tests/graph/selector_escaped.lm3
- 5de6f4d96a387228c4d13cd2514fdafcb8cb334a9eef75b8cc7ecdb62cca188e  selfbuild/tests/graph/selector_lookahead.lm3
- 913486f974af0b64e1b16b2d7a4276c82a0a6e89a342fd15759be5a4c38f2388  selfbuild/tests/graph/selector_root.lm3
- 218e8bbe80ab49147fe52b349c86f0ed3ffdfe0a27bb1143111fd86925ba89d2  selfbuild/tests/graph/self_record_dispatch.lm3
- b2c6c6a70149a0103f539d08a319d372944ca5292630c75b42be833e000a70d5  selfbuild/tests/graph/send_exit.lm3
- a7d7fac4f848e92b12cee5bf407eaa8110ff2ff45cdf76f06ef9f386fbcfeda4  dev/test_migration/haiku/batches/g7/selfbuild/tests/graph/send_exit.lm3

## Вопросы группами

- Q-A: механический перенос fn: в область (класс A)
- Q-N: node из перенесённого тела (правило 21)
