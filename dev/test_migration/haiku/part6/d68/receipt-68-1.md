# Расписка Haiku: -68, пять строк (SONNET-HAIKU-TESTMIG-20261129-68)

| строка | база | попытка | значения | класс | маршрут |
| --- | --- | --- | --- | --- | --- |
| var_copy_nesting | run 3 | run 3 | Box kk 9 совпало; Code r: ожидалось 0, получено 9 | B | явная запись Code\r := kk меняет сохранённую запись (копия не сохранена); локальная запись r := kk даёт seen 0 |
| whole_arguments | build 5 | PASS | qz: ожидалось 15, получено 50; остальные записи и поля совпали | B | позиционный k(s): база берёт вложенную запись q (1*10+5 = 15), формал @: q Q получает s (5*10 = 50) |
| sub_error | run 6 | run 6 | - | C | контроль sub_error.control.lm3 (1 / 1) PASS; отказ 6 деления на ноль по замыслу |
| struct_launch_operand_root | run 5 | run 5 | - | C | контроль struct_launch_operand_root.control.lm3 (r := s\k) PASS; отказ 5 при запуске по операнду s() |
| trailer_return_fn_data | PASS | PASS | seen 8 совпало с .expected | A | - |

Классы A и C: A 1 (trailer_return_fn_data), C 2 (sub_error, struct_launch_operand_root), B 2 (var_copy_nesting, whole_arguments).

## Попытки (SHA-256)

- fb5c9d5483a344f32386ffa6f59612dc40ef6101a79c6f5e49b81200013c54a5  part6/attempts/g9/var_copy_nesting.lm3
- 27119048d65525d9e036f35c161faec52e4eeef6c62a70e40aee0cbd64ba9c8f  part6/attempts/g9/whole_arguments.lm3
- 9bc468aef583c01b91f8798d56e7505d8ff7c21da20e9997eb1f44355c27f34f  part6/attempts/g9/sub_error.lm3
- 5bb5efeec988a66e3d194734a45b75d80d2a40262fa412287661e1b45fd292f5  part6/attempts/g9/struct_launch_operand_root.lm3
- bcbbac1b93e9ead1b128a4de46b572448646721488ac5afaba6cd9bf259eeb9c  part6/attempts/g9/trailer_return_fn_data.lm3
- f67afc51f7e0ff9ca34519af398dbc58bc37387834ee80a60bdc158c5439e589  part6/attempts/g9/sub_error.control.lm3
- e6ed0b4eb043794af9275119c25abb372c89860eb4cc5f007142ba231a6976fd  part6/attempts/g9/struct_launch_operand_root.control.lm3
