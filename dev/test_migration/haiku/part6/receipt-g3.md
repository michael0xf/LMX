# Расписка Haiku: part 6, партия g3 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 0, B 18, C 2); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| path_write_native_level2.lm2 | B | Q-N | sub:15 node:16 main:15,20 root_block:6 |
| path_write_replaces_one_cell.lm3 | B | Q-N | sub:10 node:11 main:10,14 root_block:4 |
| physical_reference_int_refused.lm3 | C | Q-R | fn:15 |
| physical_reference_records.lm3 | B | Q-E | sub:3 data:20,21,25,26,28,29,30,31 main:3,27 |
| physical_reference_structure_refused.lm3 | C | Q-R | fn:20 |
| place_missing_selector_reached.lm3 | B | Q-D | data:5,6,20 |
| place_reference_launch.lm3 | B | Q-E | fn:19 sub:3 data:27,28,29,30,31 main:3,26 |
| place_reference_unknown.lm3 | B | Q-D | data:4,6,17 |
| point_fields.lm3 | B | Q-N | fn:11,27 sub:13,39 node:40 data:29,30,31,33,34,35,36,37 main:13,32 root_block:3 |
| point_missing.lm3 | B | Q-E | fn:10 sub:2 data:14 main:2,13 |
| point_required.lm3 | B | Q-E | fn:8 sub:2 data:12 main:2,11 |
| point_take.lm3 | B | Q-N | fn:13 sub:7,19 node:20 data:15,17 main:7,16 root_block:3 |
| post_error.lm3 | B | Q-O | fn:1 |
| post_loop.lm3 | B | Q-E | fn:3,10,14,25,33,38,45 sub:52 data:93,98,100,105,106,107,108,109,110,111,112,113,114,115,116,117 main:52,104 |
| precedence.lm3 | B | Q-N | sub:12 node:13 main:12,15 root_block:3 |
| private_binding.lm3 | B | Q-N | fn:6,17,23,29 sub:33 node:18,24,30,34 main:33,40 root_block:1 private:5,19,29 dynamic:3 |
| private_data_write.lm3 | B | Q-N | fn:6,15,20,25 sub:29 node:16,21,26,30 main:29,35 root_block:1 private:5,17,25 dynamic:3 |
| private_path_write.lm3 | B | Q-N | fn:6,15,20,25 sub:28 node:16,21,26,29 main:28,35 root_block:1 private:5,17,25 dynamic:3 |
| received_assignment_preflight_refused.lm3 | B | Q-N | fn:5,11 node:13 |
| received_assignment_snapshots.lm3 | B | Q-N | fn:3,8,12,14,17 node:9,10,15,16,18 data:23,24,26,28,29,30 dynamic:1 |

## Хэши (SHA-256)

- 548262af25a1592a1d8f8e2f2fe3a08789a6dcd59354aeb8a5a48b1ff93a7534  dev/test_migration/haiku/part6/cards.tsv
- 7d1feb5fc01e0ef2b5283582eba8b815768aba0c170e9db403b8ab11dc45b3ce  selfbuild/tests/graph/path_write_native_level2.lm2
- 854f769da786cacca6ed794d95c25ea5795b299fd338be40bfee3047a50949de  selfbuild/tests/graph/path_write_replaces_one_cell.lm3
- c12b26ab185b6437bc3912bb8434d0ca0f7fd9e9c8e566f1cab6414a8b46bdaa  selfbuild/tests/graph/physical_reference_int_refused.lm3
- ac6f5cfcfe2070f9101617c486e99b5bca1ccceb5ba1872824e9d0bd5ea6ae60  selfbuild/tests/graph/physical_reference_records.lm3
- 371f0407bf862c51c78a08351029b3ccf9d3d1429b41b9a608f2976aae30cd6d  selfbuild/tests/graph/physical_reference_structure_refused.lm3
- 101dd7a05dfff5985059141d8f955c5d7990cc04bd90a503754478b8149f5af5  selfbuild/tests/graph/place_missing_selector_reached.lm3
- 27864003ac5a4138fe400d01fa49dd35151c4c7ce85e0ca8bd9f6716b091661d  selfbuild/tests/graph/place_reference_launch.lm3
- 81df2ad0d877e7b4e4b99ea0892e9cff90177675de7edcb55ae43cdf2702441c  selfbuild/tests/graph/place_reference_unknown.lm3
- 9431bd0ce467090d0d36a6d79ee943f3b9efe9e4e406689828f4e54aa37af67a  selfbuild/tests/graph/point_fields.lm3
- feb5da6abd8c677c12106f85328478cf9481429e97645e5b1112a9d65f7b9912  selfbuild/tests/graph/point_missing.lm3
- 5ebf677176cccf010e4a5474e5b77753a66a4c2cffed8ece07a6f81ae4da709d  selfbuild/tests/graph/point_required.lm3
- 95e7975fcf2464c62ed3362867f2851e2923eb9c5f9ba72a93a6d935c0397171  selfbuild/tests/graph/point_take.lm3
- 3c234de04ff336f067681bdb5a9484145df384445ae41f7d2a9bd3b1f47a370c  selfbuild/tests/graph/post_error.lm3
- bfa538df95c2f7a49b632d097f2711a653baa2b2c6506a70d60cae2b508f040a  selfbuild/tests/graph/post_loop.lm3
- bdebcf312b0ee2ce81d1a57fa8c9a32fc74b0911cab000a54bcfbba2d5c5b25c  selfbuild/tests/graph/precedence.lm3
- a5ebf6f223d37a8b4d0c7cb38536d897dd322caf6da72b674297289e48353430  selfbuild/tests/graph/private_binding.lm3
- 4245c3ff91b3bb7f82b4cba3f9a79c2f25beb22b6a05232350110d88e1008d60  selfbuild/tests/graph/private_data_write.lm3
- 318deb1adf3bfa6b54271c07b250f35a143afed780a409c4d3a2b4aec1b8d5b3  selfbuild/tests/graph/private_path_write.lm3
- 7723b95764cf950e49376a0bffde9c8efeb054f7658accb1fdccaf710157bac9  selfbuild/tests/graph/received_assignment_preflight_refused.lm3
- d93f5d90ef0343289de496f7688aa80a3de527c2c954e20d24aa07cb37d95f04  selfbuild/tests/graph/received_assignment_snapshots.lm3

## Вопросы группами

- Q-D: путь data\ с неоднозначным Structure (правило 18; класс B по данным правила B)
- Q-E: вход sub: main или main() (правило 22)
- Q-N: node из перенесённого тела (правило 21)
- Q-O: публикация при ошибке: наблюдение в тексте не записано
- Q-R: отказ: ожидание = наблюдаемая база прежнего текста на run_texts (класс C)
