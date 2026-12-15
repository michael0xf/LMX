# Граница: проверка пункта 10 на LMX вместо python-теста

Запрос Соннет: команда в `docs/tools/NORMALIZE_LMX_CLOSERS.md` (сейчас строка 42 — `python docs/tools/test_normalize_lmx_closers.py`) должна запускать программу на LMX: все 25 тестов эталона, те же входы и ожидания, код 0 при успехе, ненулевой код с названием первого провалившегося случая.

Выбран вариант «программа рядом с портом», а не прямой вызов функций из Python. Ядро нормализации одно и то же для обеих программ.

## Общее ядро (один набор файлов)

Заголовок, копии помощников `byte_at`, `vpush_char` (из принятой статической проверки) и помощники `p4_*` (из принятого каталожного проверщика), затем части `parts/10_scan.lm2`, `11_norm.lm2`, `12_md.lm2`, `13_sha.lm2`, `14_out.lm2`.

Входы ядра, которыми пользуются программы:
- `p10_norm_text(buf, n, lineoff, out, outn, rl, rc, rr, nrec, wl, nwl, cwl, early, proj)` → 0 норма, 1 ранние предупреждения, 2 проекция изменилась;
- `p10_markdown(buf, n, out, outn, outc, ub, ubl, ubc, tr, trl, trc, tp, tpl, tpc, proj_all, nrec_all, nwarn_all)` → 0 или 2.

## Программа 1: CLI (`docs/tools/normalize_lmx_closers.exe`)

Ядро + `parts/20_cli.lm2`, `21_run.lm2`, `22_main.lm2` + платформенный блок с `main` → `p10_cli`. Исходник `normalize_lmx_closers.lm2`, в нём ничего не меняется по этому пункту.

## Программа 2: тест (`docs/tools/tests/normalize_lmx_closers/test_normalize_lmx_closers.exe`)

Ядро + `test_parts/30_test_driver.lm2` (драйвер: читает вход и ожидаемый файл, вызывает ядро, сравнивает) + `test_parts/31_test_cases.lm2` (таблица 44 вызовов, генерируется из эталонного списка) + платформенный блок с `main` → `tc_main`. Исходник `normalize_lmx_closers_test.lm2`.

Поведение: `test_normalize_lmx_closers.exe <каталог cases>`. Успех: код 0 и строка `normalize_lmx_closers: 44 cases passed`. Провал: код 1, в stderr `FAIL <случай>: <причина>` для первого провалившегося случая, дальше не идём. Нет каталога или аргументов: код 2.

## Данные

`docs/tools/tests/normalize_lmx_closers/cases/` — для каждого из 44 вызовов `check_case` / `normalize_*` два файла: `NNcase_имя.in` (исходный текст, байты) и `NNcase_имя.out` (ожидаемый результат).

Ожидания: число удалений из теста; проекция сохранена; второй проход ничего не меняет (как в `check_case`); побайтовое совпадение с ожидаемым выводом. Ожидаемый вывод взят у эталонной функции; она проходит 25 юнит-тестов без правок. Все явные проверки теста (строки `\n\n`, `endswith`, `assertIn`, точные тексты) следуют из побайтового ожидания.

Соответствие 25 тестов и 44 вызовов — в `cases-map.md` рядом с данными (будет создан при сборке).

## Команда для документа (замена строки 42)

    docs/tools/tests/normalize_lmx_closers/test_normalize_lmx_closers.exe docs/tools/tests/normalize_lmx_closers/cases

## Что не переносится

Сам эталонный `test_normalize_lmx_closers.py` и генератор данных (Python) остаются в рабочем каталоге `build2`, в репозиторий не идут. Файлы данных — единственный след эталона в репозитории.

## Публикация

Как у пункта 4: `.lm2` и `.exe` рядом с оригиналом, README и `toolchain.json` в `dev/application_sandboxes/normalize_lmx_closers/`. Публикует Соннет; я правок в опубликованные исходники не делаю.
