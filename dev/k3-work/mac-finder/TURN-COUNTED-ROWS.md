# Строки, которые отмеряют ходы счётом перед проверкой другого потока

Поручение mac (по mac-opus). Таблица: `TURN-COUNTED-ROWS.tsv`. Источник: `turn-rows.tsv` (537 строк), программы из `j4/lmx-dev/kernel-3/tests` и `programs` (все 532 файла найдены). Только чтение.

## Как искал (скриптом)

- Счётчик: условие `if:` с переменной, в имени которой есть `turn` (например `turns < 200`, `Box\turns < 3`).
- `sys.endturn` в пределах 13 строк после условия.
- Ссылка на другой поток в пределах 40 строк после `sys.endturn`: `sys.thread(`, `\worker`, `asked`, `post:`, `ask:`, `answer:` — это «явно другой поток». Если найден только `arena\waits`, это «не другой поток» (ожидание писем арены), и я его отметил отдельно.

## Найдено

Явно другой поток (N и что проверяется после):

- `post_main_fails` — `tests/post_main_fails.lm2:49` `PostMainFails\turns < 200` → `sys.endturn()` (50) → `asked :@ PostMainFails\worker` (53) + `post: ask:` (это пример из поручения). Строка 52: `PostMainFails\turns = 200` → опрос `asked`.
- `post_main_fails` — строки 25, 45, 47: `Box\turns < 3` (после него `PostMainFails\worker := sys.thread(@MainCounter)`, строка 48); `turns > 4000`, `turns = 1` (после них `asked :@ PostMainFails\worker`, строка 53).
- `post_main` — строки 20, 39, 41: `Box\turns < 3`, `PostMain\turns > 4000`, `PostMain\turns = 1`; после них `PostMain\worker := sys.thread(@MainCounter)` (42) или `asked :@ PostMain\worker` (48).

Остальные строки (`arena\waits`, не другой поток; сравнения `turns` с N, после которых читается ожидание арены):

- `post_nine` (46, `turns = 1`), `door_turns` (52, `Box\turns = 1`; 55, `Box\turns < 40`), `post_ends_native` (45, `> 100000`; 47, `< 400`), `post_ends_turn` (44, `< 400`), `post_native_made` (69, `> 100000`; 73, `< 400`), `copy_path_inside` (27, 35), `copy_path_outside` (31, 39), `copy_path_block` (32, 40), `copy_path_stored` (30, 39), `package_deep_row` (16, 22) — все с `N` в колонке таблицы.

## Проверено и не проверено

- Скриптом: поиск окон, список строк, N.
- На глаз: `post_main_fails` (строки 1–64) и `post_main` (строки 20–48) прочитаны полностью; остальные строки из второй группы на глаз не смотрел.
- Не проверял: счётчики, которые считают ходы внутри одного потока и не связаны с другим потоком (например `calls`, `answers`, `replies`) — по поручению не нужны.
