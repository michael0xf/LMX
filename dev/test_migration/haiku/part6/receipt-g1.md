# Расписка Haiku: part 6, партия g1 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 0, B 14, C 6); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| named_admission_order.lm3 | C | Q-R | fn:7,10,13 sub:2 data:18 main:2,17 |
| named_arguments.lm3 | B | Q-N | fn:23,26,36,39,53 sub:44,60,67 node:68 data:24,32,40,43,55,56,58,59,61,63,65 main:44,57 root_block:3 |
| named_duplicate.lm3 | B | Q-S | fn:1,5 |
| named_mixed_duplicate.lm3 | B | Q-S | fn:1,5 |
| named_positional_after.lm3 | B | Q-S | fn:1,5 |
| named_required.lm3 | B | Q-M | fn:1,5 |
| named_unknown.lm3 | B | Q-S | fn:1,5 |
| nested_expressions.lm3 | B | Q-N | fn:16,18,20,34,36,38 sub:22,55 node:56 data:40,41,42,43,45,46,49,50,53 main:22,44 root_block:3 |
| nested_missing.lm3 | C | Q-R | fn:9 sub:2 data:13 main:2,12 |
| node_assign.lm3 | C | Q-R | fn:4 node:1,2,5 |
| node_bare_local.lm3 | B | Q-N | fn:11 sub:17 node:1,2,13,14,18,19 main:17,21 root_block:5 |
| node_fn_name.lm3 | C | Q-R | fn:2 node:1,2 |
| node_formal.lm3 | C | Q-R | sub:4 node:1,4 |
| node_if_body.lm3 | B | Q-N | fn:10 sub:16 node:1,2,12,13,17,18 main:16,20 root_block:4 |
| node_inner_read.lm3 | B | Q-N | fn:8,9 sub:15 node:1,10,16 main:15,18 root_block:4 |
| node_inner_write.lm3 | B | Q-N | fn:12 sub:13,21 node:2,14,22 data:4,19 main:21,26 root_block:6 |
| node_read.lm3 | B | Q-N | fn:9 sub:13 node:1,2,10,14 main:13,16 root_block:4 |
| node_record.lm3 | C | Q-R | fn:3 node:1,3 |
| node_structure.lm3 | B | Q-N | sub:6,15 node:9,16 data:13 main:6,12 root_block:2 |
| node_structure_given.lm3 | B | Q-N | sub:7,18 node:11,19 data:15,16 main:7,14 root_block:2 |

## Хэши (SHA-256)

- 548262af25a1592a1d8f8e2f2fe3a08789a6dcd59354aeb8a5a48b1ff93a7534  dev/test_migration/haiku/part6/cards.tsv
- ba8cde101c1b08fbdba496fd597f9c8e7ab8055bfb85fda0c11aec355e08ac78  selfbuild/tests/graph/named_admission_order.lm3
- ea45636f1ebd984503b8a58251399c0a2521676f5f02dcbd68a7333115216aa9  selfbuild/tests/graph/named_arguments.lm3
- 1f35015842c46bc08523c8513ab0d3af1dbecb3caadd8639225fc49f089d9670  selfbuild/tests/graph/named_duplicate.lm3
- edd764f90a669e95fa059e298ce0ef72d7c4743b704000c4dcc2ea72dfe69a93  selfbuild/tests/graph/named_mixed_duplicate.lm3
- 8dc992265d562afe8a2cddeb77650da9cd80a16c31a870c0087514397f6150e6  selfbuild/tests/graph/named_positional_after.lm3
- 9cea4564acdc246cd3f1421870654b6b085e1b8f45daa1ae597d86f82c9564b2  selfbuild/tests/graph/named_required.lm3
- c60ec2ec22850a642829ff442c20f1dfd0d9b95daf38e5abaf316666c780efa9  selfbuild/tests/graph/named_unknown.lm3
- a45d10d5856e1a5e3493c0b8ae0dc9a67c898cd207216cc20248a941b07be228  selfbuild/tests/graph/nested_expressions.lm3
- 046c8d9c8118bb3490e97d9d10b09b6ae99f60f3da9953efe1acd17e939debb8  selfbuild/tests/graph/nested_missing.lm3
- bbe11479fd1e1acebf431ad491b0609fdc2562331065daecc814f6cd33a5d1aa  selfbuild/tests/graph/node_assign.lm3
- f1f997829ee746549e64a1190c1a790c58f2837720543ef03b16ca6071ae406c  selfbuild/tests/graph/node_bare_local.lm3
- babf59dc69f714718519fd1453c040404824a10a63e042fdb4038ed9394a4f7a  selfbuild/tests/graph/node_fn_name.lm3
- 063c21d97b005b901e89efce5fa8e2d95a6220ba8dbf725c00f399cd61ff79c8  selfbuild/tests/graph/node_formal.lm3
- ebc30e060fa0bb3b0e5597a2bb21f9a08dafc81eebb43efafac520b0b1b77985  selfbuild/tests/graph/node_if_body.lm3
- 2924e18a33c49e8cc8a4b3ebe314aca6f011a6ce5481176b27d9432a1f234824  selfbuild/tests/graph/node_inner_read.lm3
- 130aef151fe81a32a2f7398b5a7dcbe332f3cd4eb30482d462fa2ce49c9aa31c  selfbuild/tests/graph/node_inner_write.lm3
- 85037c501f982b27d5bd0a5664e693fd51fe94f5b451449a68d44da2480abeac  selfbuild/tests/graph/node_read.lm3
- 9c2d73bf7fa6b6968b0033bb0a9d8bf84d2091346ccdd393b0ba12a77a83d4c9  selfbuild/tests/graph/node_record.lm3
- 2d5ea53f0cac088d24a3df91bb45810bee7a76f19c87fdb7cf38853813920feb  selfbuild/tests/graph/node_structure.lm3
- 8fa94e8cd7518b12f9d6d38a2fc077ecaae7e6fb88baa67ffe2391256092555f  selfbuild/tests/graph/node_structure_given.lm3

## Вопросы группами

- Q-M: имя тела совпадает с меткой модификатора (правило 5)
- Q-N: node из перенесённого тела (правило 21)
- Q-R: отказ: ожидание = наблюдаемая база прежнего текста на run_texts (класс C)
- Q-S: код отказа тот же, фаза сместилась: build стал run (правило C, класс B)
