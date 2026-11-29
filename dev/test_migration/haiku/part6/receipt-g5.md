# Расписка Haiku: part 6, партия g5 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 0, B 20, C 0); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| reference_state_in_frame.lm3 | B | Q-E | sub:16,22 data:30 main:22,33 |
| reference_work.lm3 | B | Q-E | sub:2,4 data:3,18,24,26,27,28,29,30,31,32,33 main:4,25 |
| requirement_at_use_ok.lm3 | B | Q-N | fn:8 node:9 data:4,14 |
| requirement_at_use_refused.lm3 | B | Q-N | fn:8 node:9 data:4,14 |
| retained_declaration_rhs_write.lm3 | B | Q-N | fn:11,15 node:22 |
| root_callable_before_line.lm3 | B | Q-N | fn:9 sub:11 node:3,12 root_block:4 |
| root_closed_names.lm3 | B | Q-N | sub:10 node:11 main:10,13 root_block:4 |
| root_computed_early_refused.lm3 | B | Q-N | fn:5,16 node:6 |
| root_computed_namespace.lm3 | B | Q-D | fn:11 sub:21 data:24,25,26,27 |
| root_frame_snapshots.lm3 | B | Q-N | fn:18 sub:27,36 node:3,4,5,19,28,37,40,42,45 root_block:6 |
| root_occurrence_index.lm3 | B | Q-E | sub:14 data:2,12 main:14,16 root_block:5 |
| root_repeat_refused.lm3 | B | Q-N | sub:11 node:3,12 main:11,14 root_block:4 |
| saved_address.lm3 | B | Q-N | sub:15 node:16 main:15,19 root_block:3 |
| sc_nested_emitted_body.lm3 | B | Q-N | fn:19 node:16,20,21,25 |
| sc_result_as_actual.lm3 | B | Q-N | fn:10 node:14 |
| scan_callable_below_call.lm3 | B | Q-N | fn:13 sub:8 node:9 main:8,16 root_block:3 |
| scan_free_name_address_assigned.lm3 | B | Q-N | fn:12 sub:20 node:21 main:20,24 root_block:6 |
| scan_free_name_address_first_use.lm3 | B | Q-N | fn:12 sub:19 node:20 main:19,23 root_block:6 |
| scan_free_name_held.lm3 | B | Q-N | fn:12 sub:10,19 node:1,2,11,20 main:19,22 root_block:5 |
| scan_free_name_held_argument.lm3 | B | Q-N | fn:9,13 sub:11,20 node:1,12,21 main:20,23 root_block:4 |

## Хэши (SHA-256)

- 548262af25a1592a1d8f8e2f2fe3a08789a6dcd59354aeb8a5a48b1ff93a7534  dev/test_migration/haiku/part6/cards.tsv
- 0e302ee54c060ae82a25950109da96950d980b93f1dc90f82ef23be7b5392fb0  selfbuild/tests/graph/reference_state_in_frame.lm3
- feac6f719173190114f82bcd6ba854d5b23104d831441ac3ab43ea51ee025dfb  selfbuild/tests/graph/reference_work.lm3
- b3e4bbb4cb81ecff35fa3bb7ec7a7e99d8a3b6c04e9c9ed5d28eb3b51629d2cf  selfbuild/tests/graph/requirement_at_use_ok.lm3
- 013576f1abf5f2d92ae9391f7986d91342736767689000b81f22f20ab25502e6  selfbuild/tests/graph/requirement_at_use_refused.lm3
- 6ced73f74cd0001caa98bed6bfd7f7f67a15bc7461e6f56547d944fc75fbccc8  selfbuild/tests/graph/retained_declaration_rhs_write.lm3
- 59e37abcda3e14315141624ad69442a8d058bbbce871d2feff47658ecbbbf738  selfbuild/tests/graph/root_callable_before_line.lm3
- 97ded396207980026ec14f3277e99a128e84c5b41a597e69504a2c9f822e2a0b  selfbuild/tests/graph/root_closed_names.lm3
- 546a3879d239d1bf8bf0aca864f611bc84cacf934e28a3a8d41535e36a81a435  selfbuild/tests/graph/root_computed_early_refused.lm3
- 9c2d48b326abbe7afecf6116abd304c48ec9697ef19a23955d53735ddf591b7d  selfbuild/tests/graph/root_computed_namespace.lm3
- f0c22e6252127b7b968fe97d76dd0db560f7410ba791f9e8266c67139b2d2777  selfbuild/tests/graph/root_frame_snapshots.lm3
- 1426c3657bb353cf52d2634adc1e861fb6f5051c4781dac67ddc09a0857e0f9f  selfbuild/tests/graph/root_occurrence_index.lm3
- b94ec40f4a48e1929eb5fb8f93c64afefbc62001b1a89012efeaccd6390305d5  selfbuild/tests/graph/root_repeat_refused.lm3
- 788aaf00163b20de2fa71a263d7eec59e1d0995670cd8ab6dfd5fc9e816907e9  selfbuild/tests/graph/saved_address.lm3
- 26e7433963880637f77314feba2edd0c10d22f0d8b9cde66dfa0d8935fe001ad  selfbuild/tests/graph/sc_nested_emitted_body.lm3
- 2c4900870dfb1e23ef3ca61a379a41ef8d3d679f16dcaeaff18636edd7edf75f  selfbuild/tests/graph/sc_result_as_actual.lm3
- 701c7e5d561366a7f26940a156fe651bf5355d99a00a8d22f76ae535d6bc2c55  selfbuild/tests/graph/scan_callable_below_call.lm3
- 84107d65b73bfcaafceab783c5f8d9eecfdd3847118d14a06f9efdaa4b47b17b  selfbuild/tests/graph/scan_free_name_address_assigned.lm3
- 0331bf9940e96bb1248a74173568d521fbc438d296e8d9cbd986461d743923ce  selfbuild/tests/graph/scan_free_name_address_first_use.lm3
- 4dccb19caf4f3d4c6de63f930ab07e8d00b4c9d3c0256b80529501d3ad5cff69  selfbuild/tests/graph/scan_free_name_held.lm3
- c65e3d5b5b4f37d2dba3df39b2edd2cdb254fabe52a49c9ef5e30299f217f1b9  selfbuild/tests/graph/scan_free_name_held_argument.lm3

## Вопросы группами

- Q-D: путь data\ с неоднозначным Structure (правило 18; класс B по данным правила B)
- Q-E: вход sub: main или main() (правило 22)
- Q-N: node из перенесённого тела (правило 21)
