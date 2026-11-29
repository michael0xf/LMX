# Расписка Haiku: part 6, партия g2 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 0, B 17, C 3); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| node_unexecuted.lm3 | B | Q-N | fn:10 sub:16 node:1,2,12,17 main:16,19 root_block:5 |
| node_vs_dynamic.lm3 | B | Q-N | fn:9,11 sub:16 node:1,2,10,17 main:16,19 root_block:4 dynamic:1 |
| node_write.lm3 | B | Q-N | sub:13,15,21 node:1,16,22,23,25 main:21,26 root_block:6 |
| occurrence_bare_refused.lm3 | C | Q-R | sub:5 main:5,12 |
| occurrence_index.lm3 | B | Q-N | sub:11,22 node:23 data:17,19,20 main:11,18 root_block:6 |
| open_data_missing.lm3 | C | Q-R | fn:4,7,13 node:5,16 |
| ordinary_nested_duplicate_refused.lm3 | C | Q-R | fn:8,10 |
| ordinary_nested_methods.lm3 | B | Q-X | fn:26,41,47,53 sub:29,65 node:31,42 data:1,24,27,28,30,37,38,48,49,52,54,55,61,62,63 root_block:4 |
| own_effects.lm3 | B | Q-N | fn:12,16,19 sub:31 node:32 data:13,24,26 main:31,39 root_block:3 |
| own_error.lm3 | B | Q-O | fn:2 |
| own_initializer.lm3 | B | Q-X | fn:2,6 data:20,21 |
| own_publication.lm3 | B | Q-N | fn:9,12 sub:21 node:22 data:1,14,18 root_block:2 |
| p0_argument_structure.lm3 | B | Q-N | fn:14,16 sub:9,24 node:25 data:18,19,21,22 main:9,20 root_block:4 |
| p0_method_data.lm3 | B | Q-N | fn:9 sub:22 node:23 data:17,18,20 root_block:4 |
| path_context_alias_after_call.lm2 | B | Q-N | sub:12,15 node:13,16 main:15,19 root_block:7 |
| path_context_alias_chain.lm2 | B | Q-N | sub:17 node:2,18 main:17,23 root_block:8 |
| path_context_alias_reassigned.lm2 | B | Q-N | sub:14 node:15 main:14,19 root_block:8 |
| path_context_rhs_call_once.lm2 | B | Q-N | fn:13 sub:17 node:14,18 main:17,20 root_block:7 |
| path_write.lm3 | B | Q-N | fn:27 sub:17,23,39 node:40 data:30,31,32,33,35,36,37 main:17,34 root_block:10 |
| path_write_double_field.lm3 | B | Q-X | sub:7 node:8 main:7,10 root_block:3 |

## Хэши (SHA-256)

- 548262af25a1592a1d8f8e2f2fe3a08789a6dcd59354aeb8a5a48b1ff93a7534  dev/test_migration/haiku/part6/cards.tsv
- 9243ba332d4356081a44422738a4853d8c9b17584d09c290c5aac29e161e02da  selfbuild/tests/graph/node_unexecuted.lm3
- 205e02c9dbf9007c17e7256c3496c504b94469e22678b1aedc00c817e8c14c21  selfbuild/tests/graph/node_vs_dynamic.lm3
- e64d99b02177b9b5c2aa9ff93964074279370c57c18ed2c11034a4c651b681b0  selfbuild/tests/graph/node_write.lm3
- 7283b2f91329cb9171496058d33502781276a6c5f3c033538b079e465ffbdabc  selfbuild/tests/graph/occurrence_bare_refused.lm3
- 5fe3cb4d97f1512388d8c123c77fd14422d08258b36082908be49fcb94321e7f  selfbuild/tests/graph/occurrence_index.lm3
- 6608ce6b467cca4847cca8825e12d869a460b438154c54d47ecf0b904f463ec0  selfbuild/tests/graph/open_data_missing.lm3
- eff5a1f3ec3a0d2ad7df749790e52344c580c2de92aecf081d1abd9b607fc7ff  selfbuild/tests/graph/ordinary_nested_duplicate_refused.lm3
- 52d71dcb0a198769378193e2ba6975e54d3b19ef8bb29a920080c5b8e4307301  selfbuild/tests/graph/ordinary_nested_methods.lm3
- b19f949179b08fe59cd0825fae38e6e7e8cd2f2c3c24f8729249d3d3fa72e218  selfbuild/tests/graph/own_effects.lm3
- 4d0a0bd95d7160610fda985b9f367a315fcb4ff681dd183db0ef2e45afc3206f  selfbuild/tests/graph/own_error.lm3
- bd27067429d907aeba5d120bbce576e58dcd4722960e3d8636b2b3ea46633415  selfbuild/tests/graph/own_initializer.lm3
- f8ccf3a29a2c1536815005a23fc31b2084307b6e3b054eee313bfb5d0fa24a7b  selfbuild/tests/graph/own_publication.lm3
- 428507b1c82ab3d124ae3684362e6888a8391be8f4d3568acc479847d1177285  selfbuild/tests/graph/p0_argument_structure.lm3
- 2a4dd6e854dac76a939d7d8b87adfe0a3e14c26344a17b59b5ea7fc3e38f71f7  selfbuild/tests/graph/p0_method_data.lm3
- 8ffd0ee2a96e45f985f1e7e73e9f65f8a5d212d0fee1fe626c384e5065b3178a  selfbuild/tests/graph/path_context_alias_after_call.lm2
- 5b18911f27cfd40803fa2ce2d1d038d9ce36c4d81fb6e04ee167375dd9c5f6f0  selfbuild/tests/graph/path_context_alias_chain.lm2
- ea0fe34140d63253b3e41405ab8302ebbaa7eeefd37a449cc78901110666194c  selfbuild/tests/graph/path_context_alias_reassigned.lm2
- 41a07384a72eea33d6bc8190798731dc5225317da0e7b674c731658459875cbd  selfbuild/tests/graph/path_context_rhs_call_once.lm2
- 30d294776f67dda2580cb9b9a075741c69832a43f232c9129b24539d4d597708  selfbuild/tests/graph/path_write.lm3
- e12288eb71b8187ad51828424176360447a9ca7bfddf4863d1affa3a03711deb  selfbuild/tests/graph/path_write_double_field.lm3

## Вопросы группами

- Q-N: node из перенесённого тела (правило 21)
- Q-O: публикация при ошибке: наблюдение в тексте не записано
- Q-R: отказ: ожидание = наблюдаемая база прежнего текста на run_texts (класс C)
- Q-X: база не проходит при положительном назначении (код по базе; класс B)
