# Расписка Haiku: part 6, партия g10 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 3 (A 0, B 3, C 0); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| whole_empty.lm3 | B | Q-N | fn:9,12 sub:20 node:21 main:20,26 root_block:2 |
| whole_kind.lm3 | B | Q-E | fn:2 sub:4 data:11 main:4,10 |
| whole_missing.lm3 | B | Q-E | fn:2 sub:4 data:11 main:4,10 |

## Хэши (SHA-256)

- 512d41979228e3259cd31a568a702129cd3c21cd28ea374eb395b0a03ade11ae  dev/test_migration/haiku/part6/cards.tsv
- d6470ded897f3fed0d3739e24176f56334994c7b94c86f7097f9c2bca276f1f1  selfbuild/tests/graph/whole_empty.lm3
- 5fcd71a6e57f48a6e902971a2c46a4be6da773241eedb3dff240cff978bf55d7  selfbuild/tests/graph/whole_kind.lm3
- 0887504365d993a1c0286faaa3e23dffcea36f3d865942e1ea6d11fdf7e3bb7e  selfbuild/tests/graph/whole_missing.lm3

## Вопросы группами

- Q-E: вход sub: main или main() (правило 22)
- Q-N: node из перенесённого тела (правило 21)
