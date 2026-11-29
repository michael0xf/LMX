# Расписка Haiku: part 6, партия g4 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 0, B 14, C 6); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| received_field_read_refused.lm3 | B | Q-N | fn:9 sub:15 node:2,10,16 main:15,20 root_block:4 |
| received_structure_values.lm3 | B | Q-N | fn:4,26 sub:12 node:5 data:16,17,19,20,21,37,41,47 |
| receiver_actual_order.lm3 | B | Q-N | fn:6,10,15 node:7,11 |
| receiver_args_refused.lm3 | C | Q-R | fn:5 |
| receiver_code_refused.lm3 | C | Q-R | fn:5 |
| receiver_colon_refused.lm3 | C | Q-R | fn:2 |
| receiver_data_refused.lm3 | C | Q-R | fn:5 |
| receiver_forms.lm3 | B | Q-N | fn:8,9 sub:12 node:13 main:12,16 root_block:3 |
| receiver_inert_group.lm3 | B | Q-N | fn:8 sub:11 node:12 main:11,15 root_block:3 |
| receiver_name_refused.lm3 | C | Q-R | fn:6 |
| receiving_bare_read.lm3 | B | Q-N | fn:11 sub:14 node:12 main:14,16 |
| receiving_group_roles.lm2 | B | Q-N | fn:11,14,21,29,33,34,35,36 sub:44 node:12,45,46 main:44,51 root_block:2 |
| receiving_names.lm2 | B | Q-N | fn:14 sub:32 node:33 main:32,42 root_block:3 |
| receiving_unknown_door.lm2 | C | Q-R | fn:2,3 |
| receiving_whole_read.lm3 | B | Q-N | fn:6 node:7 |
| receiving_whole_read_list.lm3 | B | Q-N | fn:6 node:7 |
| reference_alias.lm3 | B | Q-E | fn:3 sub:6 data:20,21,25,26,27,28,29,30,31,32 main:6,24 |
| reference_int_work.lm3 | B | Q-E | sub:2 data:5,10,11,12,14,17,18,19,20,21 main:2,16 |
| reference_model_refused.lm3 | B | Q-E | sub:2,4 data:11 main:4,10 |
| reference_number_refused.lm3 | B | Q-N | fn:3 sub:6 node:4 main:6,11 |

## Хэши (SHA-256)

- 548262af25a1592a1d8f8e2f2fe3a08789a6dcd59354aeb8a5a48b1ff93a7534  dev/test_migration/haiku/part6/cards.tsv
- 0e00ff52dba51dfeb61de988053a5aca641cc0cbea71551d306736c121c84f7c  selfbuild/tests/graph/received_field_read_refused.lm3
- 07892db2c0e77ff2c7dd91d89ecea18a61dcbfc05ee5a6e7bc40baed6f4a731e  selfbuild/tests/graph/received_structure_values.lm3
- ca7844d03715ea3f4632a259ef35f8fa64baea5471793f92b2ce2c84f803f5ef  selfbuild/tests/graph/receiver_actual_order.lm3
- d99a9002bbc5e5db8d6f43215d78b6d3bb3770eb840dfd206b33f0fc04746e39  selfbuild/tests/graph/receiver_args_refused.lm3
- 187654bbe724ec7b66a090f8294af7b50d97ef8d4044d1e52bf7bc65c246dbd7  selfbuild/tests/graph/receiver_code_refused.lm3
- 31699adaf00b84f48da06fe848b516212971cd10452c7daf48bd8b06c8f0b80e  selfbuild/tests/graph/receiver_colon_refused.lm3
- 8431f40f5e1ee5190f8510d30e9de1fbf10fdbac97c217963717cd8f0d36e43f  selfbuild/tests/graph/receiver_data_refused.lm3
- 720149dd1cbd333fd235160cb2618d58d108b3d3189f766567e7eafab21d6e26  selfbuild/tests/graph/receiver_forms.lm3
- d92a55d165fdabf66c4269a42275b7e813618c4489820c7fec51902e63be6330  selfbuild/tests/graph/receiver_inert_group.lm3
- 9e22450cf40bf6ac623defc91acffc12fedf8ef3c9d75bbf9c427e61b2e8a7d6  selfbuild/tests/graph/receiver_name_refused.lm3
- 162d245c90a18b8c8deedec84a64824dc4c31fb53e22278a1405958614f332cc  selfbuild/tests/graph/receiving_bare_read.lm3
- 77b4223451a1701734b3a75338a545604b9efddf1b13b042e81efeb8e59e3f8c  selfbuild/tests/graph/receiving_group_roles.lm2
- 280af9a6c3932648fd7f8a0ba718a91ce922353329f5b0a4eb73e03f0ad70998  selfbuild/tests/graph/receiving_names.lm2
- 92215562d61d53adf8eb1b39a5ead1f6ba82074aca41dc02d325c12f7b58d870  selfbuild/tests/graph/receiving_unknown_door.lm2
- b912ba8dcdeb350f1448455df09a1e5d32f4c01cc78a7cd349de1a54fff126f5  selfbuild/tests/graph/receiving_whole_read.lm3
- 6dc301d57abb1184780544a6d093af85402973411b122476424cc8112474762b  selfbuild/tests/graph/receiving_whole_read_list.lm3
- 7c12a9195caaf13f09b9455a5dda284b24589fd939132fd6154d3978b0d25932  selfbuild/tests/graph/reference_alias.lm3
- 85d989ef77706bc4405a6fc6619a8b1dc00510a57ff43ec7ac96f89a14a2eebc  selfbuild/tests/graph/reference_int_work.lm3
- 7ab4f52c00f8eb4ff6915941dc0d5d1d2d62169032b115b3834f048f7a0b0b9d  selfbuild/tests/graph/reference_model_refused.lm3
- 3f68132d98ae911a0b43260d3d0606ebca22ad02f1757e12765e29f2887fbd70  selfbuild/tests/graph/reference_number_refused.lm3

## Вопросы группами

- Q-E: вход sub: main или main() (правило 22)
- Q-N: node из перенесённого тела (правило 21)
- Q-R: отказ: ожидание = наблюдаемая база прежнего текста на run_texts (класс C)
