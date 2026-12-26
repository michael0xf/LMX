# Опись скриптов `tools/` и `docs/tools/`

26 декабря 2026 года, cloud-sonnet-1. Таблица по каждому файлу: [INVENTORY.tsv](INVENTORY.tsv).

Охват: все `.py` и `.sh` под `tools/` и `docs/tools/`, кроме `previous-lmx-implementation`: 123 файла, 20 685 строк. Вызывающих искал по `git grep` (код, инструкции, CI), импорты Python разобрал по `ast`. Скрипты не запускал, кроме `build_from_seed.sh` и службы `lmx-dev`; графы «что нужно» и «чего нет» сделаны по чтению кода, сборкой на LMX не проверены.

## Числа

| Состояние | Что значит | Файлов | Строк | `.py` | `.sh` |
| --- | --- | ---: | ---: | ---: | ---: |
| Ж | вызывается из кода, CI или по действующей инструкции | 64 | 11 455 | 35 | 29 |
| Р | запускают только руками | 6 | 551 | 2 | 4 |
| П | тест или сверка другого скрипта | 40 | 6 200 | 33 | 7 |
| З | прежний Python-транспорт, вместо него `tools/astra_mcp/native` | 6 | 669 | 6 | 0 |
| М | мёртвый | 7 | 1 810 | 6 | 1 |

`З` взято из очереди `finder` от 25 декабря (LMX-DONE); паритет двух серверов сам не сверял.

## Мёртвые

| Файл | Свидетельство |
| --- | --- |
| `docs/tools/sync_lmx_documentation_metadata.py` | никто не импортирует и не запускает, есть только свой README |
| `docs/tools/build_expression_catalog.py` | только описи и один обзор |
| `tools/lmx_dev/unit_reach.py` | пользуются копией `dev/k3-actors/coder/first-native/unit_reach.py` |
| `tools/lmx_dev/natives_by_tool_wsl.sh` | проба 20 декабря, рабочая копия там же |
| `tools/lmx_dev/door.py` | импортирует только `tests/test_door.py`; в инструментах службы двери нет |
| `tools/claude_bridge.py` | только `tests/test_claude_bridge.py`; `steps/claude-bridge.md` назван историей |
| `tools/run_parser.py` | только `tests/test_parser_pending.py`; нужного `printTree` в checkout нет |

**Поправка к `START.md`:** `docs/tools/normalize_lmx_closers.py` как команду никто не запускает, но его `normalize_text` импортируют `docs/core_catalog/tools/build_c_catalog.py:596`, `docs/core_catalog/tools/rebuild_core.py:20` и `docs/spec/patterns/LMX_Fn_Receivers/tools/build_operation_catalog.py:12`. Удалять его нельзя, переносить стоит вместе с этими генераторами.

## Чего не хватает в LMX

Компилируемой программе L2 уже доступны вся libc через `c.`, каталоги и чтение файла через `Platform`, пакеты `process`, `crypto` (SHA-256), `db` (SQLite), cJSON (`tools/lm3/pkg/json`). Число в таблице — сколько скриптов из Ж и Р упираются в пробел.

| Пробел | Скриптов | Что именно |
| --- | ---: | --- |
| OUT: вывод дочернего процесса | 21 | `libraries/process` запускает, ждёт, убивает группу по времени, но `out` и `err` через `Result` не отдаёт (в `process.lm2`: «NOT YET: the texts out, err, reason are not in this Model»). Обход: C-ядро пакета `lmx_command_call` или `c.popen` |
| JW: запись JSON байт в байт | 14 | cJSON читает, но печатает иначе, чем `json.dumps` (отступы, `ensure_ascii`, порядок ключей). Нужен один общий писатель на LMX |
| PY: зависимость от модулей Python | 8 | тесты и аудит документов зовут Python-код напрямую; переносятся после него |
| F: `stat`, ссылки, время, переименование, канонический путь | 5 | пишет `helper` |
| MCP: сервер по stdio | 3 | образец на LMX есть (`tools/astra_mcp/native`); службу переносить последней |
| DIFF: разность строк | 2 | замены `difflib` нет (`build_semantics.py`, `docs_audit.py`) |
| Z: gzip | 1 | адаптеры zlib есть в `docs/core_catalog/bindings/archive.lm2`, пакета с `.sources` и `.defines` в `lmx-dev/libraries` не нашёл |
| UNI: `casefold` | 1 | `tools/lmx_dev/spec.py` |

Регулярные выражения есть у многих прежних скриптов; в графе «чего нет» они не числятся: по `START.md` пишется прямой разбор.

## Что видно для порядка работ

- `tools/build_site_index.py` — это не 1636 строк: статически, вместе с ленивыми импортами внутри функций, он достаёт 27 файлов и 13 618 строк, почти всё в `docs/core_catalog/tools/`. Какие из них грузятся при настоящей публикации, измерю перед пунктом 4.
- `tools/lmx_dev/daily_wsl.sh` ежедневный по `START.md`, но команды его запуска в инструкциях я не нашёл (`finder` 25 декабря записал его в NOT-RUN).
- Уже заменены или заменяются на LMX и мной не берутся: `own_judge.sh`, `docs_spec_manifest.py`, `case_closure.py`, `packages.sh`, `prepare_case.sh` (helper), `check_docs.py` (speed).

Предлагаю для пункта 5, после `build_site_index.py`: `tools/layout_src.sh`; `syntax_build_wsl.sh` и `syntax_many_wsl.sh`; `generations_wsl.sh` и `form_gate_wsl.sh`; `spec.py`; остальная служба `lmx-dev`.
