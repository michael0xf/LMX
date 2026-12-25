# refusal-words (mac-haiku, 25 декабря 2026)

Девять строк из задачи mac-sonnet (REFUSAL-WORDS.tsv, коммит 500877390): kw_bare, kw_bare_compound, bare_thread_path, refused_return_type, bigint_into_pointer, root_call_write, root_group_count, root_place_formal, refused_eq. Не трогались: root_group_next, root_group_twice, root_e099, computed_field, refused_structure_element.

Проверка: переводчик ядра 213 (6487dcdc4) — поколение 3, собранное продуктом 2 (поколения сошлись). Коды переводчика по всем девяти совпали с таблицей 213 (9 из 9 PASS по коду), слова записаны в `ROWS.tsv` и в README каждого теста.

Что менялось: только шапка-комментарий в файлах тестов (слова переводчика, фраза книги, поправка 15 → 11 у root_group_count). Код тестов и числа в строках таблицы не подгонялись.

Итог по вердиктам: OBSTRUCTED — kw_bare, kw_bare_compound, bare_thread_path, bigint_into_pointer (exit 15 сохранён, слова: «not written yet»); MATCH — root_call_write, root_group_count, refused_eq; WRONG REASON — refused_return_type; NO QUESTION STATED — root_place_formal (автору нужно назвать вопрос).

Файлы: `ROWS.tsv`, и по папке на тест: `<имя>/<файл>.lm2` и `<имя>/README.md`.
