# Расписка Haiku: строки 11–20: два хвоста группы g3–g9 и восемь node-строк g1–g2 (SONNET-HAIKU-TESTMIG-20261129-71)

| строка | партия | база | попытка | значения | класс | маршрут / вопрос |
| --- | --- | --- | --- | --- | --- | --- |
| selector_escaped.lm3 | g7 | PASS (ok) | PASS | result 7 совпало с .expected | A | правило 1–3: fn с именем в обратных кавычках стала методом S_case; имя сохранено |
| trailer_return_named.lm3 | g9 | PASS (ok) | PASS | y 7 совпало с .expected (Point_case\y := x + 4 и вызов Point_case\Point()) | D | история (правило 41): голый return на уровне записи Point (раздел 17) — граница кадра; в переводе его нет, значение 7 сохранено |
| node_read.lm3 | g1 | PASS (ok) | run/exit 0 PASS | seen 4 совпало с .expected | A | правило 21: node читает поле корня hits через запись Store (правило 5, Observed сохранён) |
| node_bare_local.lm3 | g1 | PASS (ok) | run/exit 0 PASS | x 30, r 1130 совпали с .expected | A | правило 21/16: node\x -> Observed\x; локальный x в CODE метода probe (правило 4) |
| node_if_body.lm3 | g1 | PASS (ok) | run/exit 0 PASS | hits 6, r 6 совпали с .expected | A | правило 21/16: node\hits в if-теле метода f_case переписан на Observed\hits; if закрыт end: if |
| node_inner_read.lm3 | g1 | PASS (ok) | run/exit 0 PASS | seen 7 совпало с .expected | A | правило 21: вложенный inner в области outer_case читает outer_case\total (node = область) |
| node_structure.lm3 | g1 | PASS (ok) | run/exit 0 PASS | seen 5 совпало с .expected | A | правило 21: node в Bump = область main_case (main_case\hits := main_case\hits + 1); call: Bump -> Bump() |
| node_structure_given.lm3 | g1 | PASS (ok) | run/exit 0 PASS | seen 101, kept 100 совпали с .expected | B | двухоперандный call(D; Bump) сохранён (правило 30: запуск кода над чужими DATA); значения совпали, класс B по правилу для двухоперандного call |
| node_unexecuted.lm3 | g2 | PASS (ok) | run/exit 0 PASS | r 7 совпало с .expected | A | правило 21: node\hits в невыполненной ветви -> Store\hits; if: 0 не выполняется |
| node_write.lm3 | g2 | PASS (ok) | run/exit 0 PASS | hits 9, after_bare 5, after_put 9 совпали с .expected | A | правило 16: hits корня -> Observed\hits; bare и put в областях bare_case и put_case, запись явным путём |

Классы: A 8, B 1, D 1

## Попытки (SHA-256)

- 777a668ffa5811bd49e7dbae8b815653927a843853dfff2bf02645d73d53a295  part6/attempts/g7/selector_escaped.lm3
- a97921f7196e16b51e58db02461302321b9355b89e041ed45e71b8e2b132e914  part6/attempts/g9/trailer_return_named.lm3
- 7b87d7d88fb098a2944312e03d6644ef1ef076bb4f50d2bf39be41b6d5083ee4  part6/attempts/g1/node_read.lm3
- 73193d1872cd544f98946ae35512af85a7bf596754ac6df771af189e5239306f  part6/attempts/g1/node_bare_local.lm3
- 4f0ff7d82fba221c3b4a7a1943040ccecc45a5312385f83129be8e536eed7b2e  part6/attempts/g1/node_if_body.lm3
- f1a55edf50e28d600b1399d97aa9748f008cb8c559fe9b60c51abad1eb95395e  part6/attempts/g1/node_inner_read.lm3
- fba1433af6f64aba8c93daa7f9d9222f51c51f400c714cccda01eef387b3d666  part6/attempts/g1/node_structure.lm3
- befc4eead8c54ea6404b42e556aee98df71df52f17db9970711aa5e50d10489b  part6/attempts/g1/node_structure_given.lm3
- c246ec421ef8730584a971e55162223c944e589d20ce70779dbccecd0f176740  part6/attempts/g2/node_unexecuted.lm3
- 186d4c3ba04f0ec17016d1b232979c470bcffd2d93c9be70fd3cd2767edd2cc7  part6/attempts/g2/node_write.lm3
