# Расписка Haiku: part 6, партия g10 (SONNET-HAIKU-TESTMIG-20261129-38)

Итог: A 0, B 1, C 2; B без попытки: 0.
Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,
попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.
Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.

| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |
| --- | --- | --- | --- | --- | --- | --- |
| whole_empty.lm3 | PASS | run 3 | нет .expected | B | правило 18: путь zero\data (DATA вызова как фактический аргумент) даёт 3; z0 и d0 без zero\data проходят | int: z1 zero_case\zero(zero\data) при Observed и zero_case |
| whole_kind.lm3 | run 4 | run 4 | нет .expected | C | правило 23: результат main читается через Observed\result; контроль (Wrong с полями c и a) PASS: отказ 4 — вид структуры | Wrong с c(int: x 1) (вид) |
| whole_missing.lm3 | run 5 | run 5 | нет .expected | C | правило 23: результат через Observed\result; контроль (OnlyC с полем a) PASS: отказ 5 — отсутствует поле a | OnlyC с одним c |

## Классы A в batches


## Контроли класса C

- whole_kind.lm3: whole_kind.control.lm3 (см. маршрут)
- whole_missing.lm3: whole_missing.control.lm3 (см. маршрут)

## Попытки (SHA-256)

- 23836553c0c59f0abf87a659e3078973baca9234ae366f0e70fd1fb26954cdae  part6/attempts/g10/whole_empty.lm3  (класс B)
- 66fb4517484ac0b899ebf1906e2a769c92fae5823a0d88636845b7c2e5c84449  part6/attempts/g10/whole_kind.lm3  (класс C)
- 81f7e7acfb527a51a016fc66089a33fb3e69caf737baf3633372edf66c7a4dc9  part6/attempts/g10/whole_missing.lm3  (класс C)
- 3b47766a84db20638df02e5b7f7dccdb646a90bc1248bcb279d9bfcbb7460d07  part6/attempts/g10/decision.tsv
