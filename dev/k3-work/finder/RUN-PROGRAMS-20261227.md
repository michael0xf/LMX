# Программы LMX, которые проект запускает ежедневно или в приёмке (27 декабря 2026)

Поиск только чтением: скрипты в репозитории, страницы ежедневного прогона на WSL (`/home/mtk/lmx-daily`, последний прогон 26 декабря 01:43), README `tools/lm3`. Секунды — только там, где записаны. Где секунд нет, в колонке стоит «не записано».

| Программа | Файл | Команда | Вход | Секунды (где записано) |
|---|---|---|---|---|
| Сборка ядра: три поколения самосборки | `src/tool/recipe.lm2`, `src/tool/tool-program.lm2`, `src/kernel/` | `tools/lmx_dev/generations_wsl.sh TREE GENS` (в `daily_wsl.sh` строка 135) | дерево `lmx-dev/kernel-3` с `tools` и `libraries` | 183 s (страница 26 декабря, строка «the generations are equal») |
| Чистый клон: сборка из `seed/linux/lmx.c` | `seed/linux/lmx.c` (C, не LMX) | `sh tools/build_from_seed.sh` внутри чистого клона (строка 114) | клон без рабочих файлов | 111 s (страница 26 декабря, «reproduces the seed, twice») |
| Самосборка раскладки `src/` (три продукта) | `src/tool/recipe.lm2`, `src/kernel`, `src/tool/tool-program.lm2` | продукт поколения 3 вызывается с `recipe.lm2 src/kernel tool-program.lm2 DIR` (строка 156) | `src/`, раскладка `layout_src.sh` | «1 s» для win32 (страница 26 декабря); сама самосборка не записана |
| Программа подготовки случаев | `tools/lm3/case/prepare.lm2`, вход `Prepare\run` | `LM3_PROGRAM=… LM3_ENTRY='Prepare\run' sh tools/lm3/build.sh …` (строка 127) | дерево и `sources` | не записано в `daily` (сборка в `prepare-build.log`); по случаю: `prepare.ms` 462–652 мс (папки случаев WSL) |
| Проверка форм (form gate) | `tools/lmx_dev/form_gate_wsl.sh` над `lmx-dev/kernel-3/tests` | `sh tools/lmx_dev/form_gate_wsl.sh TREE OUT` | 968 тестовых файлов | 84 s (страница 26 декабря) |
| Приёмка: каждый случай как программа | `tools/lmx_dev/acceptance_cases.tsv` с файлами из `lmx-dev/kernel-3/tests|programs` | `acceptance_by_tool_wsl.sh TREE TOOL OUT --jobs 8` через `room_wsl.sh --whole` (строка 226) | одна строка таблицы на случай | 2801 s на 1145 случаев (страница 26 декабря); одна случаи — 652 мс подготовки |
| Проверка читателя (`reader_check`) | `tools/lmx_dev/daily_wsl.sh` строка 20 | внутри `daily_wsl.sh` | наборы `stream`, `set`, `own` | не записано |
| Случайный разбор (`parser_random`) | `tools/lmx_dev/daily_wsl.sh` строка 32 | внутри `daily_wsl.sh` | 23 семейства, 84 источника | не записано |
| Примеры документации (`doc_examples`) | `tools/lmx_dev/doc_examples.py` | внутри `daily_wsl.sh` строка 40 | блоки `html/LMX_grammar.*.md`, `html/LMX_semantics.*.md` (126) | не записано |
| Проверка границ | `tools/lmx_dev/bounds_check_wsl.sh` | внутри ежедневного прогона | — | не записано |
| Проверка сервисов | `tools/lmx_dev/services_check.sh TOOL_DIR TREE OUT` (`STEP_TIMEOUT` 900 s) | вручную | `docs/com.mtk.map/http/orders/service_actions.lm2`, `docs/com.mtk.map/lmx_commander/examples/service.lm2` | не записано |
| Сервер правил Astra (MCP) | `tools/astra_mcp/native/program.lm2` (+ `rules.lm2`, `files.lm2`, `registry.lm2`, `index.lm2`, `query.lm2`, `walk.lm2`, `closure.lm2`, `checks.lm2`) | сборка `CC=gcc sh tools/astra_mcp/native/build.sh TOOL OUT`; запуск `OUT/lmx` с `LMX_MCP_ROOT=<корень>` по стандартным потокам | `tools/astra_mcp/catalogue.json`, `tools.json` | не записано |
| Судья приёмки на LM3 (`own_judge.lm3`) | `tools/lm3/own_judge.lm3` (продукт сборкой `build.sh`) | `tools/lm3/own_judge_check.sh` | та же папка приёмки и таблица случаев | 30 s на TinyCC, 10 s на gcc -O1 (`tools/lm3/README.md` строка 19) |
| Судья приёмки в шелле (`judge.sh`) | `tools/lm3/judge.sh` | `sh tools/lm3/judge.sh OUTDIR` | `docs_spec_manifest.lm3` | 9 s и 10 s (README строка 20); скрипт 62 s против 156 s шелла на занятой машине (строка 184) |
| Проверка манифеста документов (`clean`, `stale`, `fix`) | `tools/lm3/docs_spec_manifest.lm3` | `tools/lm3/judge.sh` | дерево документов | clean 13.8 s и 4.1 s; stale 12.5 s и 4.6 s; fix 45.5 s и 15.5 s (README строка 20) |
| Полная проверка документов (`check_docs.lm3`) | `tools/lm3/check_docs.lm3` и части `tools/lm3/docs/*.lm3` | `python3 tools/lm3/run_docs.py` | все документы | 2672 s под `/mnt/c`; 283–308 s на диске Linux (README строка 39) |
| Проверки `tools/lm3` (`check.sh`) | `tools/lm3/checks/answer.lm3`, `refusal.lm3`, `none.lm3`, `door.lm3` | `sh tools/lm3/check.sh OUT` | константа, отказ, отсутствие сценария, вызов C | не записано |
| Программы, переписанные из шелла и Python (11 файлов) | `dev/k3-work/cloud-sonnet-1/`: `common/common.lm2`, `common/fences.lm2`, `doc/doc.lm2`, `doc/unicode.lm2`, `doc/unitext.lm2`, `json/dumps.lm2`, `json/json_in.lm2`, `json/json_out.lm2`, `process/programs/process_outputs.lm2`, `process/win/process_outputs_win.lm2`, `site/site.lm2` | команда в `INVENTORY.md` не указана | — | не записано |

## Что не удалось найти

- Команда и вход для каждой из 11 программ `cloud-sonnet-1`: в `INVENTORY.md` их нет.
- Секунды для `reader_check`, `parser_random`, `doc_examples`, `bounds_check`, `services_check`, `astra_mcp`, `check.sh`: в страницах прогона и в README их нет.
- Только что найденные записи отражают страницы на 26 декабря. Прогон 27 декабря в `lmx-daily` ещё не записан.
- Сокращённые имена `generations_wsl.sh`, `form_gate_wsl.sh` и т.д. — в каталоге `tools/lmx_dev/`.
