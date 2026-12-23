# Скрипты проекта и переход на lm3: опись, слова автора, книга, драйверы приёмки

Запрос fable_pc (страница 2, по плану пункт 19, `work_plan.md:89`). Только чтение; ничего не запускалось. Опись — по `git ls-files` на момент подсчёта (2026-12-23). Таблица по строкам: `SCRIPTS-TO-LM3.tsv`; счётчики по папкам `dev/`: `SCRIPTS-TO-LM3-DEV-COUNTS.tsv`. Скрипт: `scripts_to_lm3_inventory.py`.

## C. Опись

**Что входит.** Все отслеживаемые `.py .sh .mjs .js .ps1 .bat .cmd`, кроме `lmx-dev/old/`, `steps/`, `third_party/`, `html/vendor/`. Папки `dev/` — только счётчиками по папке (как просил Opus), без строк.

**Итоги (строки таблицы, вне `dev/`):** 591 файл, 116 398 строк.

| язык | файлов | строк |
|---|---|---|
| Python `.py` | 494 | 101 296 |
| JavaScript-модули `.mjs` | 54 | 9 699 |
| shell `.sh` | 25 | 2 231 |
| JavaScript `.js` | 5 | 2 002 |
| PowerShell `.ps1` | 9 | 1 102 |
| cmd/bat `.bat` | 4 | 68 |

**Папки `dev/` (счётчики):** 1 052 скрипта, 113 146 строк, 26 папок. Самые большие: `dev/k3-work` (345 файлов, 32 140 строк, `.py` 211, `.sh` 134; по агентам внутри папки не разбивал), `dev/test_migration` (167), `dev/mixa_sandbox` (91, в основном `.ps1` 82), `dev/script_ports` (91), `dev/pointer_forms` (85; по агентам не разбивал). Полный список — в `SCRIPTS-TO-LM3-DEV-COUNTS.tsv`.

**Кто ссылается (колонка «started by»).** Это не «кто запускает», а кто называет скрипт в живых файлах (документы, инструменты, другие скрипты, сайт). Прямого вызова по строке не проверял. Классы: `docs`, `tool`, `script`, `site/docs`, `other`. Скрипты, которых никто не называет, — 75 строк (колонка «left over?»), остальные 516 названы хотя бы одним живым файлом. Если скрипта не назвал ни один документ, это ещё не значит, что он мёртв.

**Чего им нужно (колонка «needs», по строкам файлов):** файлы 458; процессы (через `subprocess`, `os.system`, `Popen`, `cmd /c`, `bash -c`, компиляторы) 222; переменные окружения 85; сеть (`socket`, `urllib`, `requests`, `http(s)://`, `curl`, `ssh`) 83; пути WSL 15; браузер 7. Внешние библиотеки (только `.py`): `PIL` 3, `fastmcp`/`mcp` 1. Ни одной признаки не найдено у 96 скриптов.

**Пять потребностей, общих для большинства:** файлы (458), процессы (222), переменные окружения (85), сеть (83), пути WSL (15). Метки эвристические (поиск слов в тексте файла).

## A. Слова автора

- `LMX_blog/2026-12-23-scripts-to-lm3-tests-to-test.md:8` (автор): «проверь что в плане после интерпретатора есть перенос всех вообще скриптов на lmx и тестов в оператор test»; `:10` (автор): «lm3 то есть».
- Удалённый журнал, `git show 3324c44b8^:LMX_blog/2026-10-22.md:19–23` (автор): «и ps1 прекращайте, мы не windows пишем. Я посмотрел -- там у вас простейшие скрипты и тесты,их точно можно написать на L3 и на L2. Не пишите такие вещи на L1-c-py-ps, все тесты и скрипты переписывйте на L2 L3».
- `LMX_blog/2026-12-06-parser-and-semantic-completion.md:24` (автор): «И в python-скрипты проверочные внеси этот нюанс» — здесь Python-скрипты названы как проверочные.
- `LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:12, :16` (автор): «фактически тулза это просто аналог компилятора для данных»; «это язык который предоставляет инструменты, но вы поддерживаете все инструменты ядра».
- `LMX_blog/2026-12-23-native-…` и `2026-12-23-agent-api-mix-platforms.md` — о Mix и API, не о скриптах.
- Слов автора о процессах, файлах, сети, времени, окружении или аргументах запуска как о частях LMX не найдено. Фраза «аргументы запуска — тоже LMX» в запросе не подтверждена: в корпусе такой цитаты нет.
- `dev/APPLICATION_SCRIPT_SANDBOX.md` (наш текст, отдельно): не читал в этой странице.

## B. Книга (`html/LMX_semantics.en.md`)

- `:73` — «| L2 | LMX with direct machine interfaces, written as `c.*`. |»
- `:74` — «| L3 | LMX with checked operations and without direct `c.*` interfaces. |»
- `:76` — «For a processor, the translation stages are L3 → L2 → L1 → C99 → L0. … Source profiles use `.lm2` and `.lm3`…»
- `:80` — «L3 supports structural calls, graph changes, arrays, pointers, tables and local actors. L2 additionally provides direct machine interfaces, written as `c.*` under `L2:`.»
- `:3356` — «Calls into another language use **gateways**: `c.*` leads to C and `py.*` to Python.»
- `:3371` — «A `c.*` call crosses an adapter boundary. Checking the LMX side of that call does not instrument or sandbox the C function's body, its allocator, or its memory operations.»
- `:3399` — «Both L2 and L3 can address a connected Python runtime through `py.*`. For example, `py.abs(-7)` calls Python's `abs`.» (здесь `py.*` дан и L3; `:74` говорит, что у L3 нет прямых `c.*`; это не одно и то же.)
- Системные операции для файлов, процессов, сети, времени, окружения и аргументов в книге **не найдены**: поиск по `sys.` с этими словами пуст; `sys.toLmx`/`sys.fromLmx` (`:2839`, `:2852`) — только граф.

## D. Kernel-3 и `.lm3`

- В `lmx-dev/kernel-3` файлов `.lm3`: **0**. В `lmx-dev/old`: **0**.
- Код, который различает `.lm2` и `.lm3`: `lmx-dev/kernel-3/kernel/tool.lm2:99–110` (`is_source`): «1 where a name ends in .lm2, .lm3 or .lmx: a source of the language»; `:107` — `if: Memory\left_right_count\compare(last ".lm3", 4U) = 0` → `return: 1`; `:110` — `.lmx` тем же способом. То есть инструмент принимает `.lm3` как исходник, без другой обработки.
- `tool.lm2:140` — «every source of the language (.lm2, .lm3, .lmx) of the folder folder/name, in the order of their names».
- `sys.*` и C-включения ядра (`#include`, `sys\c\include`): `lmx-dev/kernel-3/kernel/l1_receivers.lm2:4, 205` — `sys\c\include` печатает строки `#include` единиц; `l1_emit_header.lm2:250`. Полного списка `sys.*` операций ядра с номерами строк здесь не составлял.

## E. Драйверы приёмки

- `tools/lmx_dev/acceptance_by_tool_wsl.sh` — 226 строк. Внешние программы, которые он запускает (по подсчёту вхождений): `lmx` 28, `sh` 16, `awk` 11, `timeout` 8, `ulimit` 8, `mkdir` 6, `env` 5, `grep` 9, `sort` 3, `cp` 3, `sed` 2, **`tcc` 4**, **`cc` 2**, `bash` 2, `sha256sum` 1, `free` 1.
- `tools/lmx_dev/fast_check_wsl.sh` — 16 строк. Программы: `sh` 5, `lmx` 5, `bash` 3, `sed` 1, `nohup` 1, `mkdir` 1.

## Три строки

1. Скриптов: 591 (116 398 строк) вне `dev/`, плюс 1 052 в `dev/` (26 папок). По языкам — `.py` 494 файла (101 296 строк), `.mjs` 54, `.sh` 25, `.ps1` 9, `.js` 5, `.bat` 4.
2. Пять потребностей, общих для большинства: файлы (458), процессы (222), переменные окружения (85), сеть (83), пути WSL (15).
3. Первый скрипт для переноса, который называет автор или документ, — **не назван**. Пункт 19 плана велит сначала опись, затем перенос по одному (`work_plan.md:89`), но не указывает, какой первым.
