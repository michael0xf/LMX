# Расписка Haiku: part 6, партия g9 (SONNET-HAIKU-TESTMIG-20261129-36)

Карточки: 20 (A 0, B 19, C 1); строки в part6/cards.tsv.
Прогоны базы: run_texts на прежних текстах, наблюдения в колонке expected (база: ...).
Черновики класса A: разбор check_texts и прогон run_texts с ожиданием строки (см. ниже).

| путь | класс | вопрос | формы (номера строк) |
| --- | --- | --- | --- |
| struct_launch_operand.lm3 | B | Q-E | sub:5 main:5,9 |
| struct_launch_operand_root.lm3 | B | Q-E | sub:3 data:11 main:3,10 |
| struct_launch_two.lm3 | B | Q-E | fn:11 sub:5 data:16 main:5,15 |
| sub_calls.lm3 | B | Q-E | fn:44 sub:2,15,23,35,46,53 data:10,12,14,21,22,34,43,50,63 main:15,20 |
| sub_error.lm3 | B | Q-D | sub:1 data:10 |
| sub_void_value.lm3 | C | Q-R | fn:4 sub:1 |
| trailer_return_fn_body.lm3 | B | Q-N | fn:7 sub:12 node:13 main:12,15 root_block:3 |
| trailer_return_fn_data.lm3 | B | Q-N | fn:8 sub:13 node:14 data:2,9,10 main:13,16 root_block:4 |
| trailer_return_fn_empty.lm3 | B | Q-N | fn:9,11 sub:16 node:17 main:16,20 root_block:4 |
| trailer_return_fn_structure_type.lm3 | B | Q-N | fn:8 sub:12 node:13 main:12,15 root_block:4 |
| trailer_return_named.lm3 | B | Q-E | sub:3 main:3,11 |
| trailer_return_sub.lm3 | B | Q-N | sub:8,10 node:11 root_block:4 |
| typeof.lm3 | B | Q-E | fn:22 sub:8 data:17,18,26 main:8,13 |
| uninit_reference_merge.lm3 | B | Q-N | fn:4 sub:8 node:5 data:17 |
| uninit_reference_missing.lm3 | B | Q-N | fn:5 node:6 |
| uninit_reference_places.lm3 | B | Q-D | fn:23 sub:11,13,15 data:12,14 |
| uninit_reference_visibility.lm3 | B | Q-N | sub:14,36 node:37,38,39,40,41 data:24,25,26,27,29,31,32,33,34 main:36,42 root_block:7 |
| uninit_reference_wrong.lm3 | B | Q-N | fn:6 node:7 |
| var_copy_nesting.lm3 | B | Q-D | fn:12 data:6,12,14 |
| whole_arguments.lm3 | B | Q-E | fn:2,4,36,38 sub:6 data:52,53,54,55,56,57,58,59,60,61,62,63,64 main:6,51 |

## Хэши (SHA-256)

- 548262af25a1592a1d8f8e2f2fe3a08789a6dcd59354aeb8a5a48b1ff93a7534  dev/test_migration/haiku/part6/cards.tsv
- 62334c1cd5022fdb2230c8456ee4e708d5180b182c1158953fcb446f46b6c25a  selfbuild/tests/graph/struct_launch_operand.lm3
- 40b170110f1a75c6fc30705188e7c65b7f048632bfd95b2c5a4a78c6313adbcd  selfbuild/tests/graph/struct_launch_operand_root.lm3
- e05d05477e85fef79c7e9585a954ef9baa4b5a43366fc7f0570a350e58565ecf  selfbuild/tests/graph/struct_launch_two.lm3
- a898202b37f62cbc63046c2612c1717f1602a9e88066bb14f5563f47447dbabd  selfbuild/tests/graph/sub_calls.lm3
- 04ca22357f6079180d976606023bbd1fe941162afc46fa6b257709a7b0f93763  selfbuild/tests/graph/sub_error.lm3
- f794cfbd2655f5e890d6a0cb39763081780f0aa4998d2c321cbcac9cdb90da5f  selfbuild/tests/graph/sub_void_value.lm3
- aed44a698e865c74f0a179c816f9d36a1f6b84242d91e084a4a065c878de284b  selfbuild/tests/graph/trailer_return_fn_body.lm3
- 7fb884f11bbf0524c320a17f9d2920d7258f057d4247f410bef90588124e1d5b  selfbuild/tests/graph/trailer_return_fn_data.lm3
- 6d1c0a304bda27b99603749b90e97770336712e02b5c664ea26ae6efb709b71c  selfbuild/tests/graph/trailer_return_fn_empty.lm3
- 60fa910d02ded371637b8c2cbc36dee050e471b9620ee41ba26443132899bde9  selfbuild/tests/graph/trailer_return_fn_structure_type.lm3
- b660e4e4be032e8134bd221a6c6cb6b8a4bed30e8eef738ca1276e07218fee45  selfbuild/tests/graph/trailer_return_named.lm3
- bebe4cb0ef85d9f9125761fde27cd7f53fefc84982a56c25e955c11df145b6e2  selfbuild/tests/graph/trailer_return_sub.lm3
- 4db9eb8d48146f5007053d9c56313601d0356496adaf4c2f956d79bd5cbcc629  selfbuild/tests/graph/typeof.lm3
- 5f5862da4e104be0c66339f0276170761f51a348344c950fd94f898ef439e432  selfbuild/tests/graph/uninit_reference_merge.lm3
- 23c6d708d0da8aea654264dcb87005d8608a22afc0af035cc14e74233ea45a8c  selfbuild/tests/graph/uninit_reference_missing.lm3
- 052505c351b098171d1e3098a8176894e29c578d183885a159f2a1f9222e32cf  selfbuild/tests/graph/uninit_reference_places.lm3
- 2e619f72fb61d6ed82bfc2a2a2a6d0f8c19eac8d3e3b6efb0e1e228ad1d8668e  selfbuild/tests/graph/uninit_reference_visibility.lm3
- 8fd2af7370d240b28acdabd0a8c93235bf9070cb7e23cdfe738d0e352c490670  selfbuild/tests/graph/uninit_reference_wrong.lm3
- 83bc9474f3a383e584b119b60db76dae22ac12b8de3acfa2c0398229c75b452b  selfbuild/tests/graph/var_copy_nesting.lm3
- 7459450ab039457b954d20b60debc07201a7eb7d21c70ab83353f7e7b0243da2  selfbuild/tests/graph/whole_arguments.lm3

## Вопросы группами

- Q-D: путь data\ с неоднозначным Structure (правило 18; класс B по данным правила B)
- Q-E: вход sub: main или main() (правило 22)
- Q-N: node из перенесённого тела (правило 21)
- Q-R: отказ: ожидание = наблюдаемая база прежнего текста на run_texts (класс C)
