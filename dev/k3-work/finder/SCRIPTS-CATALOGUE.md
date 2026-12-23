# Каталог скриптов вне `dev/` и `lmx-dev/old`: что вызывают, кто их называет, кто делает то же

Запрос Opus, часть 2 из двух (пункт 19 плана: все скрипты на lm3). Только чтение. Строки на каждый скрипт — в **`SCRIPTS-TO-LM3-CALLS.tsv`** (591 строка, та же выборка, что `SCRIPTS-TO-LM3.tsv`). Сортировка TOOL / CONTENT / DEAD уже сделана mac-finder: **`dev/k3-work/mac-finder/SCRIPTS-TO-LM3-SORTED.md`** (с таблицей `SCRIPTS-TO-LM3-SORTED.tsv`); fable-страница: **`dev/k3-actors/fable/SCRIPTS-TO-LM3-20261223.md`** (её часть «что есть» взята из моей описи). Эту страницу я не переписываю, а ссылаюсь на эти три файла и добавляю столбцы, которых в них не было.

## Что значит каждый столбец

| столбец | откуда | что это на самом деле |
|---|---|---|
| `lines` | `wc`-подобный подсчёт | строк в файле |
| `starter` («started by») | поиск имени файла в живых файлах (документы, инструменты, другие скрипты) | кто **называет** скрипт, а не кто его **запускает** сегодня. Прямого вызова не проверял. |
| `alive` | там же: 0 названий → «left over» | «named by N living file(s)» или «left over? nothing living names it» |
| `last commit`, `date` | `git log` по пути | последнее изменение файла |
| `programs called` | разбор командных строк: список программ в вызовах `subprocess`/`os.system`, первые слова строк `.sh`, cmdlet и `& "…"` в `.ps1`, первые слова строк `.bat` | **эвристика по тексту**; «none found» значит, что такой вызов не найден, а не что скрипт ничего не вызывает |
| `network`, `environment`, `browser`, `WSL paths` | поиск слов (`urllib`, `https://`, `os.environ`, `$env:`, `playwright`, `/mnt/c`…) | эвристика; `bind(`/`listen(` могут давать ложные срабатывания |
| `same calls (group size)` | скрипты с одинаковым языком и одинаковым набором программ | группа «то же самое», размер группы |
| `same name pattern (group size)` | имя без цифр и разделителей совпадает | группа «то же по имени», размер группы |

Скрипт: `dev/k3-work/finder/scripts_calls_lm3.py` (запуск: `.venv/lmx-dev/Scripts/python.exe -I`). Он переписан дважды: первая версия находила `type`, `start`, `call` внутри строк — сужены шаблоны по языкам; после этого 63 скрипта с программами (было 235, где большинство было ложными).

## Счёт

- Скриптов 591, строк 116 398 (по языкам: `.py` 494 / 101 296; `.mjs` 54 / 9 699; `.sh` 25 / 2 233; `.js` 5 / 2 002; `.ps1` 9 / 1 102; `.bat` 4 / 68).
- Названы живым файлом (`alive: named`): 516. Никто не называет («left over»): 75.
- Сортировка mac-finder: TOOL 320, CONTENT 199, DEAD 72 (CONTENT — примеры и образцы книги, данные каталога, тесты-образцы; это перенос категорий, не моя классификация).
- Программы, найденные хотя бы в одном скрипте: 63 скрипта. Чаще всего: `git` 25, `mkdir` 14, `sed` 13, `grep` 12, `cp` 12, `test-path` 9, `cat` 9, `new-item` 8, `rm` 7, `get-content` 7, `tcc` 6, `start-process` 6, `wc` 5, `ulimit` 5, `tar` 5, `sh` 5, `awk` 5, `sha256sum` 4, `python3` 4, `gcc` 4, `cc` 4.
- Сеть (эвристика): 86 скриптов. Переменные окружения: 111. Браузер: 7. Пути WSL: 15.

## Что вызывают ключевые инструменты (остальное — в CALLS.tsv)

| скрипт | строк | называет | вызывает | кто запускает (называет) |
|---|---|---|---|---|
| `tools/lmx_dev/fast_check_wsl.sh` | 16 | — | `mkdir` (остальное через `sh`, `bash`, `lmx`, `nohup`) | `lmx-dev` MCP-док (`tools/lmx_dev/USAGE.md`) |
| `tools/lmx_dev/acceptance_by_tool_wsl.sh` | 226 | — | `awk`, `sed`, `sh`, `sha256sum`, `ulimit`, `wc`, `cp`, `mkdir`, `chmod` | приёмка (`tools/lmx_dev`) |
| `tools/lmx_dev/daily_wsl.sh` | 283 | — | `git`, `tcc`, `cc`, `python3`, `tar`, `sha256sum`, `ulimit`, `free`, `diff`, `tee`, `mv`, `awk`, `sh`, `bash` | ежедневная самосборка на WSL |
| `tools/lmx_dev/generations_wsl.sh` | 149 | — | `tcc`, `timeout`, `diff`, `free`, `bash`, `tee`, `awk`, `cp`, `rm` | поколения самосборки |
| `tools/lmx_dev/form_gate_wsl.sh` | 227 | — | `tcc`, `ulimit`, `sha256sum`, `awk`, `cp`, `rm` | ворота формы |
| `tools/lmx_dev/syntax_build_wsl.sh` | 79 | — | `tcc`, `cp`, `mv`, `sed`, `grep`, `mkdir` | сборка синтаксиса |
| `tools/lmx_dev/tool_check_wsl.sh` | 64 | — | `tcc`, `sh`, `xargs`, `find`, `cp`, `mv` | проверка инструмента |
| `tools/build_from_seed.sh` | 107 | — | `cc`, `cp`, `mkdir` | чистый клон из `seed/linux` |
| `tools/k3_share.sh` | 42 | — | `git`, `sed`, `grep` | общая отправка агентов на `main` (см. правило в `AGENTS.md`) |
| `tools/k3_work.sh` | 141 | — | `git`, `wsl`, `tar`, `find`, `cat`, `sed`, `rm`, `mkdir`, `cp` | рабочая папка агента |
| `tools/sync_lmx_mirrors.sh` | 393 | — | `git`, `python3`, `find`, `rm`, `sed`, `grep` | зеркала |
| `tools/lmx_dev/start.sh` | 19 | — | `uname` | запуск службы |

Все `.sh`-скрипты инструментов Windows-пути через `WSL` (`wsl`, `/mnt/c`) не вызывают; это Bash на WSL, то есть «shell → WSL» — отдельный путь переноса.

## Группы «то же самое»

**По набору программ (размер группы ≥ 2):**
- `git` (17 скриптов `.py`): `docs/core_catalog/tools/argument_documentation.py`, `…/argument_semantics.py`, `…/import_khronos_arguments.py`, `…/method_help.py`, `…/source_implementations.py`, `…/write_package_change_log.py`, `docs/spec/patterns/too…`. Все называют `git` через `subprocess`: один и тот же шаблон «прочитать историю через git».
- `gcc` (2 `.py`): `docs/core_catalog/tools/argument_round2_khronos_graphics.py`, `…/extract_inventory.py`.
- `git, tar` (2 `.py`): `lmx-dev/redesign/haiku/old-p0-check/old_p0_check.py`, `…/old_p0_closers.py`.
- `node` (2 `.py`): `lmx-dev/redesign/astra/check_restored_tools.py`, `tools/astra_mcp/documentation_backend.py`.
- `python` (2 `.bat`): `claude/fable_chat.bat`, `claude_chat/attach.bat` — оба запускают Python из `.bat`.
- `sh` (2 `.py`): `lmx-dev/review/astra/23-Dec-2026/replay.py`, `tools/lmx_dev/tests/test_host.py`.
- Windows `ps1` (2 и 2): `tests/parser/imported/02-lingvamyxa/…/run_parser.ps1` и `…/03-l1/…/run_parser.ps1` (одинаковые, копии); `run_legacy_p0.ps1` в тех же двух папках.

**По имени (размер группы ≥ 2):**
- `rebuild` (4): `docs/spec/comparision/{SBCL,haskell,julia,perl}_comparison/tools/rebuild.py`.
- `check` (4): `docs/spec/comparision/haskell_comparision/tools/check.py`, `…/julia_comparison/tools/check.py`, `lmx-dev/js-parser/check.mjs`, `tests/doc_examples/typed/check.py`.
- `validate` (3): `docs/spec/comparision/SBCL_comparison/tools/validate.py`, `…/perl_comparison/tools/validate.py`, `docs/spec/patterns/11_state_and_simulation_patterns/tests/validate.py`.
- `run parser` (3): два `run_parser.ps1` и `tools/run_parser.py`.
- `fable chat` (3): `claude/fable_chat.bat`, `claude/fable_chat.sh`, `fable_chat/fable_chat.py` — одно и то же: запуск чата.
- `static check` (2): `docs/com.mtk.map/validation/static_check.py`, `include_languages/validation/static_check.py`.
- `run probes` (2), `run host probe` (2), `server` (2), `entry` (2), `host` (2), `start` (2), `verify` (2), `register` (2), `edit distance` (2), `dirty flag` (2), `fixed timestep` (2), `check sync` (2): пары `tools/lmx_dev/…` и `tools/astra_mcp/…`, либо один пример на двух языках (`.py` и `.js`).

**Что видно.** Самое большое «то же» — три пары копий и `git`-шаблон из 17 скриптов в `docs/core_catalog/tools` (подготовка таблиц из истории). Для переноса на lm3 это один шаблон: чтение истории через `git` одним оператором, а не 17 скриптов.

## Что это значит для переноса (факты, без предложения)

- Скрипты, которые вызывают ядро или приёмку (`lmx-dev` / `tools/lmx_dev`), — это `.sh` на WSL, вызывающие `tcc`, `lmx`, `sha256sum`, `ulimit`. Для lm3 нужны процессы (вызов `lmx` и `tcc`), файлы и лимиты; лимитов в книге нет (это уже в `SCRIPTS-TO-LM3.md`).
- Скрипты `docs/core_catalog/tools` (`git`-шаблон) и `docs/spec/comparision` (`rebuild`/`check`/`validate`) — самые одинаковые; по объёму они не первые.
- 75 скриптов никто не называет (кроме DEAD у mac-finder — 72): это кандидаты на удаление, но удалять ничего не надо — решение у владельца.

## Оговорки

- «starter» — называет ли живой файл; это не проверка запуска.
- Программы — эвристика по тексту; для `.py` с вызовом через переменную (`cmd = …; subprocess.run(cmd)`) программа не будет найдена.
- Ядро `lmx-dev/old` и `steps/`, `third_party/`, `html/vendor/` исключены из описи (как в `SCRIPTS-TO-LM3.md`).
