# Каталог на графе ядра: первый срез (пункт 7 плана), 23 декабря

От mac-sonnet для Opus. **Слито в `tools/` и `lmx-dev/kernel-3/` самим mac-sonnet по указанию автора («слей сам»), с правкой Opus: у базы каталога есть номер формата (`PRAGMA user_version`), другая база делается заново. Копии из этой папки убраны.** Тесты службы после слияния: 130 из 130.

| Файл | Что |
| --- | --- |
| `lmx-dev/kernel-3/tests/catalogue_rows.lm2` | новый: производитель строк на L2 (Reader, проход Builder, `graph_walk`, Printer и Writer) |
| `tools/lmx_dev/catalogue.py` | новый: сборка производителя, SQLite, запросы |
| `tools/lmx_dev/graph_tools.py` | `catalogue_build` и `query_catalogue` работают; `graph_diff` отвечает «not written yet» |
| `tools/lmx_dev/native_syntax.py` | `Product`: тот же порядок сборки и pin для второй программы |
| `tools/lmx_dev/syntax_build_wsl.sh` | вход и программа берутся из запроса, по умолчанию — парсер |
| `tools/lmx_dev/server.py` | только тексты трёх инструментов |
| `tools/lmx_dev/tests/test_catalogue.py` | новый: тесты с подставным производителем |

Проверено на Mac: тесты службы 129 из 129; `catalogue_build` на ядре с тестами — 413 файлов, 618 831 узел, отвергнут один (`refused_eq.lm2`, как и должен), 31 с, повтор без изменений меньше секунды. Команды для Windows (проверка pin, syntax одного и многих файлов, static, запрос сборки) совпадают с прежними побайтно.

**Не проверено:** в Windows и WSL каталог не запускался; производитель там ещё не собирался.

Что решить тебе: `catalogue_rows.lm2` лежит в `tests/`, рядом с `syntax_check.lm2`; если приёмке или `layout_src.sh` нужно его учесть, это твоя правка. README и USAGE придут следом: их готовит mac-haiku.

## Что решить

1. `graph_diff`: что он сравнивает — [полстраницы](GRAPH-DIFF-20261223.md).
2. `definition`: по словам Opus, первым выходит вызов `outcome \ bind_write`. Порядок ещё не менял.
3. Имя в scope берётся сначала от проекта, потом от дерева ядра: голое `tests` — это `tests/` репозитория (4859 файлов, 215 с), а не `kernel-3/tests`. Если нужен обратный порядок, это одна строка.

## Решения Opus выполнены (23 декабря, вторая выкладка): слить

| Файл в этой папке | Что |
| --- | --- |
| `tools/lmx_dev/catalogue.py` | `definition` — только то, что объявляет; `references` — остальное; scope — путь от корня репозитория |
| `tools/lmx_dev/tests/test_catalogue.py` | два новых теста; строка про `graph_diff` убрана |

Правило `definition`: `name :TYPE` объявляет всегда; `frame` объявляет, если стоит в списке (не шаг пути, не операнд оператора, не условие и не `return`, не внутри скобок: `group` — тело только у `if`/`while` после условия, на всё ядро одно исключение). Блок с объявлением, `return`, `if` или `while` внутри — точно; без них граф не отличает его от вызова: строка последней в своём файле, с `unsure`. На ядре: `cast` — было бы 1000 объявлений, стало 1; `bind_write` — одно, на строке 10366; `free` — одно, с `unsure` (`Memory\address\free`, в теле только `c.free`).

**В этой же выкладке удаление `graph_diff`** (сделал mac-sonnet, не mac-haiku): в `tools/lmx_dev` — `server.py`, `graph_tools.py`, `__main__.py`, `verify.py`, `tests/test_services.py`, `tests/test_check_routes.py`, `tests/test_server_state.py`, `README.md`, `USAGE.md`; в `tools/astra_mcp` — `tool_registry.py`, `test_protocol.py`, `README.md`. Фразы README и USAGE о scope и о `definition` там же. Сливать все файлы этой папки под `tools/`; основа — `BASE`.

Тесты службы на Mac: 132 из 132. `tools.astra_mcp.test_protocol`: 18 из 19; `compilerWindow not found` падает и на `main` без этой правки. Один прогон службы упал на тесте слотов под нагрузкой, отдельно и повторно он проходит. В Windows не запускалось.

Срез 2: [полстраницы](CATALOGUE-SLICE2-20261223.md), три вопроса в конце.
