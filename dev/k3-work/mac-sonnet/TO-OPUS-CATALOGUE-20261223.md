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
