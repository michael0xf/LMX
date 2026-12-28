# Пороги по счёту ходов перед sys.endturn (231)

Таблица: `TURNS-AS-TIME.tsv`, 117 мест. Источники: программы строк `acceptance_cases-231.tsv` (найдено в `build/texts/mc/j2/tests` и `programs`), плюс `docs/runtime_server` (4 места). `docs/com.mtk.map`, `lmx-dev/libraries` и примеры в `html/` (10 файлов упоминают `sys.endturn`) порогов по ходам не дали. Только чтение.

## Скриптом

- Условие с переменной, в имени которой есть `turn` (`X\turns < N`, `= N`, `> N`), в пределах 14 строк перед `sys.endturn`.
- Вид: (а) если в пределах 40 строк после `sys.endturn` есть `sys.thread(`, `\worker`, `asked`, `post:`, `ask:` — порог открывает проверку другого потока; (б) если в условии `arena\waits` или `&& result` / `&& got` — порог ограничивает ожидание ответа письма; (в) остальное — счёт собственных ходов.

## Итог

- (а) — 8 мест, опасные: `post_main` (строки 20, 39, 41), `post_main_fails` (25, 45, 47, 49), `post_nine` (46: `asked :@ PostNine\camera` на строке 62). Образец `post_main_fails.lm2:49`: `turns < 200` → `sys.endturn()` → `asked :@ PostMainFails\worker` (53). Строка 52 (`turns = 200`) после порога читает другой поток.
- (б) — 33 места. Почти все `turns < 400 && arena\waits != 0` (`post_ends_native`, `post_ends_turn`, `post_native_made`, `copy_path_*`, `package_deep_row`, `thread_copied_throws`) и `turns < 20 && result = 126` (серия `*_letter.lm2`, например `array_queries_letter.lm2:65`, `slice_store_letter.lm2:85`, `bare_index_letter.lm2:80`), плюс `text_reply.lm2:32` (`status = 9 && turns < 500`, в docs/runtime_server).
- (в) — 76 мест: счёт собственных ходов, `turns = 1` и `turns < N` без другого потока.

## Не проверено

- Скриптом: поиск, вид по окнам строк.
- На глаз: `post_main_fails` (прочитан полностью), `post_main` (20–48). Остальные не смотрел.
- Неясно: в (в) есть условия `turns < N && Out\done = 0` (`bool_result_interpreted.lm2:27`, `minus_of_minus_interpreted.lm2:24`) — не понял, что означает `done` (письмо или поток). Помечены «неясно» в таблице.
- Классификация по окну из 40 строк — эвристика. Строки, где другой поток упомянут дальше окна, попали бы в (б) или (в).
