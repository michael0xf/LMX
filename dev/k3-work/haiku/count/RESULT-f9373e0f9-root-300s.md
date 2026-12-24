# Счёт над f9373e0f9: строки, которые при пределе 20 с дали `hang`, с пределом 300 с

Дерево: `/tmp/k3-haiku-tree-f9373e0f9` (корневые `tests/` и `html/` того же коммита добавлены). Таблица: `RESULT-f9373e0f9-root.md` (481 строка, предел 20 с). Здесь — девять строк с `hang` при 20 с, прогнанные заново с пределом 300 с (`count/run/case_long.sh`, `count/run/long_hang.sh`, вывод `/tmp/k3-haiku-count-j192/long/tables/`).

| индекс | случай | при 20 с | при 300 с | слова |
|---|---|---|---|---|
| 4 | lexer | hang | hang | `no outcome line within 300 s` |
| 13 | printer | hang | note | `a pointer to what the interpreter holds no record of` |
| 30 | names_index | hang | note | то же |
| 59 | walk_check | hang | note | то же |
| 70 | pair | hang | note | то же |
| 74 | doc_examples | hang | note | то же |
| 83 | fold_random_gen | hang | hang | `no outcome line within 300 s` |
| 106 | walk_random_gen3 | hang | same | `0` |
| 277 | running_answer | hang | same | `0` |

Итог по всей таблице (481 строка):

- при пределе 20 с: same 171, note 287, different 1, crash 0, hang 9, not-run 13;
- с этими девятью строками при 300 с: same 173, note 292, different 1, crash 0, hang 2, not-run 13.

Два случая остаются без исхода за 300 с: `lexer` и `fold_random_gen`. Остальные семь завершились за время между 20 и 300 с.
