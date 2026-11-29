# Расписка Haiku: part 6, партия g10 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 0, B 3, C 0; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| whole_empty.lm3 | PASS | run 3 | нет .expected | B | код 3 при базе PASS; удаление строк с zero\data не меняет ответ; не локализован (открыто) | не найден |
| whole_kind.lm3 | run 4 | run 4 | нет .expected | B | правило 18: старая форма main\data\result в корне; замена на main_case\result не меняет код 4 (открыто) | root: int: result main\data\result |
| whole_missing.lm3 | run 5 | run 5 | нет .expected | B | правило 18: старая форма main\data\result в корне; замена на main_case\result не меняет код 5 (открыто) | root: int: result main\data\result |

## Классы A в batches


## Контроли класса C


## Попытки (SHA-256)

- 23836553c0c59f0abf87a659e3078973baca9234ae366f0e70fd1fb26954cdae  part6/attempts/g10/whole_empty.lm3  (класс B)
- e9d8914ec9ee2f62bf6a83c58a34bc75eee0669036cd9358f09a6a8419cf51c2  part6/attempts/g10/whole_kind.lm3  (класс B)
- a7d6d53eedd486debcb23681933a2f4574b7588d9c185078eedc16b16638d3a4  part6/attempts/g10/whole_missing.lm3  (класс B)
- a6402565af7ad182289a7e5642637fb3b25eec7001090ff8a8c9fae825cbdd0f  part6/attempts/g10/decision.tsv
