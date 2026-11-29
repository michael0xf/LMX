# Расписка Haiku: part 6, партия g6 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 0, B 20, C 0); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| scan_free_name_written.lm3 | B | Q-N | fn:12 sub:18 node:19 main:18,22 root_block:6 |
| scan_structure_below_use.lm3 | B | Q-N | sub:8 node:11 main:8,15 root_block:3 |
| scan_unknown_after_effect.lm3 | B | Q-N | sub:8 node:9 main:8,14 root_block:3 |
| scan_unreached_branch_unknown.lm3 | B | Q-N | sub:9 node:10 main:9,16 root_block:4 |
| scan_variable_below_read.lm3 | B | Q-N | sub:9 node:10 main:9,15 root_block:4 |
| select_autofill_after.lm3 | B | Q-N | fn:7 sub:9 node:12 main:9,14 root_block:3 |
| select_both_one_decl.lm3 | B | Q-N | fn:7 sub:11 node:8 main:11,17 root_block:2 |
| select_both_one_field.lm3 | B | Q-N | fn:8 sub:12 node:9 main:12,17 root_block:3 |
| select_computed_opened.lm3 | B | Q-N | fn:7 sub:9 node:13 main:9,15 root_block:3 |
| select_form_before_effect.lm3 | B | Q-N | fn:7,11 sub:13 node:8 main:13,15 root_block:3 |
| select_group_receiver.lm3 | B | Q-N | fn:7 sub:9 node:12 main:9,14 root_block:3 |
| select_named_reverse_effects.lm3 | B | Q-N | fn:8,12,16 sub:18 node:9,13,19 main:18,21 root_block:3 |
| select_named_whole.lm3 | B | Q-N | fn:7,9 sub:11 node:14 main:11,16 root_block:2 |
| select_nested_carried.lm3 | B | Q-N | fn:8,13,15,17,19,21,23 sub:25 node:9,26 main:25,28 root_block:3 |
| select_nested_inner_ambiguous.lm3 | B | Q-N | fn:8,13,15,17,19 sub:21 node:9,22 main:21,24 root_block:3 |
| select_opened_name_field.lm3 | B | Q-N | fn:8 sub:12 node:9 main:12,17 root_block:3 |
| select_opened_one.lm3 | B | Q-N | fn:6 sub:8 node:11 main:8,13 root_block:2 |
| select_opened_two.lm3 | B | Q-N | fn:6 sub:8 node:11 main:8,13 root_block:2 |
| select_opened_value_field.lm3 | B | Q-N | fn:8,10 sub:12 node:15 main:12,17 root_block:3 |
| select_operator_long.lm3 | B | Q-N | fn:10,14 sub:18 node:11,15 main:18,20 root_block:5 |

## Хэши (SHA-256)

- 512d41979228e3259cd31a568a702129cd3c21cd28ea374eb395b0a03ade11ae  dev/test_migration/haiku/part6/cards.tsv
- b03ee45c55558f63b28a19ba30769dd8463542ac156c8b0999e9f77a2d945864  selfbuild/tests/graph/scan_free_name_written.lm3
- 593615b901f050afc4679655f7be83aa87395abd2a99ffc57a1f1b3c8e03c1fb  selfbuild/tests/graph/scan_structure_below_use.lm3
- 5a92971455f7178d89612a61a46374f8d4c14c68e4abee7bd69946cb3ab008f6  selfbuild/tests/graph/scan_unknown_after_effect.lm3
- c2f948ca5e4bc8b02e527c8bce0290725480cd5769d6954b89e15a4957429c6f  selfbuild/tests/graph/scan_unreached_branch_unknown.lm3
- a1e2923147a7a228588a6bf4915301cff29e50f1c258b2cf14201dfe7f306bc7  selfbuild/tests/graph/scan_variable_below_read.lm3
- a919d6494824e017dc565afcae5f7dfbf2ece67be3607cd3c4f54662569c94cb  selfbuild/tests/graph/select_autofill_after.lm3
- 73991df3ec3b6f8982752ffa6c644d4017ed7372821f3ff65250b7a9de40c9de  selfbuild/tests/graph/select_both_one_decl.lm3
- e3e2603722ef1dd701c3244d714b75e7711f3345158182eef8e03872af55e534  selfbuild/tests/graph/select_both_one_field.lm3
- 236dc2afe5a4298adfb1e32a5ba29436cbec2986cf0513bd63307758efe34104  selfbuild/tests/graph/select_computed_opened.lm3
- df41c618d67cc01565f34731405404119dd97b710ff9fe8cf6c068940775745f  selfbuild/tests/graph/select_form_before_effect.lm3
- a9063ff8c93f9b81b89255fffb2c816dbe30d27eee56c436c67aa85a7cb4033f  selfbuild/tests/graph/select_group_receiver.lm3
- 967af72cc4022adcec46429a3d1844b1baf180af9e77056328e0e8f78290f23b  selfbuild/tests/graph/select_named_reverse_effects.lm3
- b2d76db652099e5ef9c5b00e7de41571b495ffcba642d0a4f2ab238d261acf63  selfbuild/tests/graph/select_named_whole.lm3
- f9a2f320f0ea38ce74601a5147ca93e208ba6c3d46cfcde60c55b1118dd0e153  selfbuild/tests/graph/select_nested_carried.lm3
- 6a0d42a233c250e630a21e9e69943b5159389faecb7648cec2da2719c307c2de  selfbuild/tests/graph/select_nested_inner_ambiguous.lm3
- d30c8f4efb65410124e65ca31dacf39f14333c9a834f1c77227b67fe51a29a6c  selfbuild/tests/graph/select_opened_name_field.lm3
- 1bd2b98121af7b7f91c06292325732a55367311aeb04ba3f0cd4b5adeadc51dc  selfbuild/tests/graph/select_opened_one.lm3
- 2e46da199851a0094db4621592335b7a87d5f3761d2b516efbaee46d4996a833  selfbuild/tests/graph/select_opened_two.lm3
- 1501edc3f94128cf49025cb99703395763ce373e780c4888ee0602020619320c  selfbuild/tests/graph/select_opened_value_field.lm3
- b78203d5433ee3f4331a9f596fbd27bde548062616f62b2ccd074eaa7b130789  selfbuild/tests/graph/select_operator_long.lm3

## Вопросы группами

- Q-N: node из перенесённого тела (правило 21)
