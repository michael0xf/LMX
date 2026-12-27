# Рабочий список скриптов вне LMX, 27 декабря 2026 (поправка)

Таблица [SCRIPTS-WORK-20261227.tsv](SCRIPTS-WORK-20261227.tsv): 856 строк описи без `steps/` и `dev/`. Ничего не удалено и не переписано. Историю 98 неясных скриптов см. в [SCRIPTS-WORK-HISTORY-20261227.tsv](SCRIPTS-WORK-HISTORY-20261227.tsv), программы `docs/core_catalog` — в [SCRIPTS-CORE-CLOSURE-20261227.tsv](SCRIPTS-CORE-CLOSURE-20261227.tsv).

## Итог для пункта 19

**`runs`: 389 файлов, 78 368 строк.** (Было 371 и 74 237: добавлены 15 модулей браузера и 3 скрипта, которые Astra-2 оставила для ручного запуска.)

| Потребность | Файлов | Строк | Как часто (файлов) |
|---|---:|---:|---|
| site | 99 | 30 012 | by hand 60, every commit 33, every kernel 6 |
| acceptance | 156 | 35 917 | every kernel 82, by hand 59, every release 9, every commit 6 |
| release | 33 | 2 252 | every release 32, by hand 1 |
| application | 101 | 10 187 | by hand 55, every kernel 43, every release 3 |

## По видам

| Вид | Файлов | Строк |
|---|---:|---:|
| `runs` | 389 | 78 368 |
| `sample` | 154 | 17 871 |
| `old` | 119 | 22 688 |
| `?` | 194 | 22 563 |

Из `runs` 54 файлов (12 293 строк) подключены только импортом из других запускаемых скриптов (колонка `how_started`).

## Вид `?`: что проверено и что осталось

- **98 `test_*.py`, которые никто не называет.** Пакетного запускателя нет: ни `discover`, ни `pytest`, ни загрузчика `unittest`, ни `glob` по `test_*.py` в коде, конфигурации и `.github/workflows` (поиск по origin/main вне `steps/` и `dev/`). Каждый файл запускается только собственной строкой `unittest.main()`. Вид не выведен — остаются `?`.
- **16 модулей браузера в `html/`.** 15 загружают страницы: `index.html`, `examples.html`, `operators.html`, `patterns.html`, `read.html` через `reader.js` (`import`) или `src`. Они перенесены в `runs` (потребность `site`, как часть сайта, который `pages.yml` публикует на каждый push). `html/vendor/prism-1.30.0/prism-c.mjs` не загружает ни одна страница: его грузит только `tests/viewer/prism_c.test.mjs`; остаётся `?`.
- **49 без вызывающего и 49 только с совпадением имени.** По истории `git log -S` (в области каждого файла): у большинства имя никогда не удалялось. Удаление по существу (имя убрано из вызывающего) есть у 7. Три из них — Astra-2 перенесла проверку на L2, но сам скрипт оставила для Windows и macOS (её таблица C5, строки 40, 44, 59): переведены в `runs` с ручным запуском. Остальные 4 с удалением не сказано, зачем: остаются `?` с коммитом. **В `old` никто не переведён**: по темам коммитов удаление не было сознательным отказом от скрипта.
- **Замечание о `git log -S`:** поиск по всей истории занимает около 50 секунд на одно имя, поэтому область ограничена папкой скрипта или файлом вызывающего. Удаление вне этой области не видно.

## Программы `docs/core_catalog` целиком

| Программа | Модулей | Строк (сумма) | Главные модули |
|---|---:|---:|---|
| `docs/core_catalog/tools/build_c_catalog.py` | 5 | 2 195 | build_c_catalog.py, documentation_migration.py, normalize_lmx_closers.py, package_notation.py |
| `docs/core_catalog/tools/build_adapter_drafts.py` | 24 | 11 441 | method_help.py, build_adapter_drafts.py, source_implementations.py, build_c_catalog.py |
| `tools/build_site_index.py` | 29 | 14 049 | build_site_index.py, method_help.py, build_adapter_drafts.py, source_implementations.py |

Переписывать их нужно программой целиком: модули связаны, `build_c_catalog` тянет 5 модулей, `build_adapter_drafts` 24, `build_site_index` 29. Состав и строки — в [SCRIPTS-CORE-CLOSURE-20261227.tsv](SCRIPTS-CORE-CLOSURE-20261227.tsv). Учтены `import` в любом месте файла, в том числе внутри функций; вызовы через `subprocess` и строки с именами файлов не учтены.

## Как считалось

- **Вид**: `sample` — `docs/spec/{patterns,comparision,examples}` и тестовые входы; `old` — папки из перечня opus и `docs/c99_archive`; `runs` — живой вызов из кода или документа, шапка с порядком запуска, загрузка страницами сайта, либо отдельное ручное запуск по решению Astra-2; `?` — остальное с причиной.
- **Потребность**: по месту живого вызывающего; для скриптов без вызывающего — по своей папке; для browser-модулей — `site`.
- **Как часто**: `.github/` (push в main) — `every commit`; имена с `fast_check`, `acceptance`, `kernel`, `lmx_dev`, `validation`, `gate` — `every kernel`; с `release`, `kit`, `install` — `every release`; иначе `by hand`. Эвристика по именам.
- **Секунды**: у 3 файлов; мало.
