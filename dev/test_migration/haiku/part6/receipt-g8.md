# Расписка Haiku: part 6, партия g8 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 1, B 19, C 0); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| send_in_fn.lm3 | A | Q-A | fn:4,6 |
| slot_atom_copy.lm3 | B | Q-E | sub:1,27 data:22,23,24,26,29,31 main:1,21 |
| slot_atom_lexical.lm3 | B | Q-N | fn:12 sub:6,19 node:20 data:15,17 main:6,16 root_block:2 |
| slot_atom_replace.lm3 | B | Q-E | sub:2 data:19,20,21 main:2,18 |
| slot_atom_rhs.lm3 | B | Q-N | fn:10 sub:17 node:11,12,18,19 main:17,21 root_block:2 |
| slot_bounds_rhs_refused.lm3 | B | Q-N | fn:4 node:5 |
| slot_fact_growth.lm3 | B | Q-N | sub:9,38 node:39 data:28,31,32,34,35,36 main:9,33 root_block:3 |
| slot_typed_refused.lm3 | B | Q-N | sub:15 node:16 main:15,18 root_block:3 |
| slot_typed_rhs_refused.lm3 | B | Q-N | fn:12 sub:19 node:13,20,21 main:19,24 root_block:2 |
| struct_actual_declaration.lm3 | B | Q-N | fn:12 node:13,26,28 |
| struct_actual_default_suppressed.lm3 | B | Q-N | fn:7 node:8 |
| struct_actual_named_data.lm3 | B | Q-N | fn:11 node:12,25,27 |
| struct_actual_named_unknown_refused.lm3 | B | Q-N | fn:10 node:11,23,25 |
| struct_index.lm3 | B | Q-E | fn:36 sub:5 data:51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72 main:5,50 |
| struct_index_admit.lm3 | B | Q-E | sub:3 data:11 main:3,10 |
| struct_index_range.lm3 | B | Q-E | sub:4 data:12 main:4,11 |
| struct_launch_args.lm3 | B | Q-E | fn:10 sub:5 data:15 main:5,14 |
| struct_launch_given.lm3 | B | Q-D | data:1,17 |
| struct_launch_literal.lm3 | B | Q-D | fn:28 data:6 |
| struct_launch_method.lm3 | B | Q-N | fn:21 sub:15,33 node:34 data:1,16,17,27,29,30,31 main:15,28 root_block:2 |

## Хэши (SHA-256)

- 512d41979228e3259cd31a568a702129cd3c21cd28ea374eb395b0a03ade11ae  dev/test_migration/haiku/part6/cards.tsv
- e4b339faee0b18959fdc581e0068eef7f2ce778c1ae488abc8c9cea4d160f264  selfbuild/tests/graph/send_in_fn.lm3
- 3223032d6d5e5585dab63e068ebec4699375dc21d07bd1b61428c07e51e6c024  selfbuild/tests/graph/slot_atom_copy.lm3
- 083c34aa286ee3d4c47ce642e12c2e8b674579325002c3dbd53224b2e857e64f  selfbuild/tests/graph/slot_atom_lexical.lm3
- 372df74bfae3f06cb8e31b2e9255e6f96fcbf4ed9f3e767e2e1aab9d56e7d942  selfbuild/tests/graph/slot_atom_replace.lm3
- 281b4879b8ecb627d9e793c2efe78d1589e24816691b5666d24f0320f6c15ec9  selfbuild/tests/graph/slot_atom_rhs.lm3
- 11c9d71523478ea9fca3cdfd15f08b049efa9937820dce7aa68170d0d0fc063a  selfbuild/tests/graph/slot_bounds_rhs_refused.lm3
- 45075c1e4c488a56c71454ca90c192bee000b4fc3b227462e4f8c6d967cca572  selfbuild/tests/graph/slot_fact_growth.lm3
- 7f3b9886a9c609339a0c256c11dd0378a5a9976f0aa50c1d2dc26679068de11a  selfbuild/tests/graph/slot_typed_refused.lm3
- 83098f6797845a063a9140f408b723bbebc263ef6dd5d3e4199feb8eff5fbc15  selfbuild/tests/graph/slot_typed_rhs_refused.lm3
- f79a67d8da5186f802a2039d14653699bef60721cf60e1364ee0bf25d35050b2  selfbuild/tests/graph/struct_actual_declaration.lm3
- b8afb6587067f427394c20d120ef26c1c236c4447263f6b8ed8cf629e270366b  selfbuild/tests/graph/struct_actual_default_suppressed.lm3
- abe2894d04208e974d3edb9273fd1b9e303802122cd984e800aaeaf2cf5c3e52  selfbuild/tests/graph/struct_actual_named_data.lm3
- 2decd4a413a4c30a4d2acf8a868bb54039b4a01a3e2b9006fd0ce41abf9bf0cd  selfbuild/tests/graph/struct_actual_named_unknown_refused.lm3
- 40f2d6a7c1e7f29ee5ad4eda523c61abb026a02b115ccaab9589208b17d1572e  selfbuild/tests/graph/struct_index.lm3
- 5150ccf5883a2b9ea30bb5952838b59cab566a4210b533744f814ba1f108a85d  selfbuild/tests/graph/struct_index_admit.lm3
- 31c60cb0229e03eef948501d94db04cd0cc47479249df635e5fe4f05e1b826b4  selfbuild/tests/graph/struct_index_range.lm3
- a19f156d746e9186f7828b9f15550fcb9b5f14aff35e6e27bec9f08e392fa3fa  selfbuild/tests/graph/struct_launch_args.lm3
- 2224fd41c95967d98db5b4845b39ce71da906b1d859d8710454458a90f73b455  selfbuild/tests/graph/struct_launch_given.lm3
- a03ce7af86227a726029a560c3ec798ecbd90741c098a55557b510223b82b21f  selfbuild/tests/graph/struct_launch_literal.lm3
- 4decf05733a301febd991fb788b494497538e02b01a96070995e5d20d2980c38  selfbuild/tests/graph/struct_launch_method.lm3
- 2b5c704ba607fa78acbb559f6e85a6bf4bea8933f9603ffd8d245d1197fe6385  dev/test_migration/haiku/batches/g8/selfbuild/tests/graph/send_in_fn.lm3

## Вопросы группами

- Q-A: механический перенос fn: в область (класс A)
- Q-D: путь data\ с неоднозначным Structure (правило 18; класс B по данным правила B)
- Q-E: вход sub: main или main() (правило 22)
- Q-N: node из перенесённого тела (правило 21)
