# root-exit: красная и зелёная стороны на семени (haiku, 29 декабря 2026)

Программа `root_ends_before_children.lm2` (sha256 `692b849b017eccb6d7313f8ff5a8e6bb3c691fbce894f66103af9d26a725982a`): `post_node` и `post_values` в одном файле, класс `RootEndsBeforeChildren` с методом `run`, который вызывает `PostValues\turn`. Ветка `PostNode\run` достижима в коде (флаг `flag` равен 0, поэтому не выполняется). Вход — `RootEndsBeforeChildren\run`, ожидаемый код 0. Перевод в длинном режиме (по умолчанию `LMX_CASE_WAY`): рецепт `components: kernel`, `packages: test`, ядро дерева переводится в модуль.

Строки в таблице приёмки нет: по указанию opus строка остаётся здесь.

## Результаты на семени (`/home/mtk/k3-tool/lmx`, как в проверке Астры)

| сторона | дерево | результат | `lm_entry_turned` в продукте | вызовы `turned` с чтением графа | строк в C |
|---|---|---|---|---|---|
| красная | копия `ji232` без патча | FAIL, exit 16, ожидалось 0 | 7 определений | 1 | 188806 |
| зелёная | копия `ji232` с `root-exit.patch` (ec28a7929) | PASS, exit 0 | 7 определений | 1 | 188808 |

Продукты красной и зелёной сторон различаются в 6 строках `diff`: патч попадает в C.

Проверка Астры (её `check.sh` без изменений, семя, копия `ji232`): код 16, то есть красная сторона воспроизводится её собственным скриптом. Сообщения при этом: «the method turned is called by its address on a thread where no Thread of the program runs: a foreign thread reaches an actor by mail» и «a call of a post was not made: a letter calls a method that is not there».

## Инструмент поколения `ji232` (то же дерево, та же программа)

- красная (без патча): PASS, exit 0; `lm_entry_turned` в продукте 0; продукт 194396 строк, md5 `a8ace118a8963cad857e971269ffc4ed`;
- вход `turned` с чтением графа этим инструментом не генерируется, поэтому с ним строка ничего не показывает ни в красной, ни в зелёной стороне.

Вывод: исправление `root-exit.patch` на семени даёт зелёное. Инструменты разных поколений выпускают разный вход `turned`, так что строка не переносится между инструментами без проверки. Поэтому в таблицу её не ставим.

## Команды

- красная: `bash tools/lmx_dev/acceptance_by_tool_wsl.sh <копия ji232 с программой в tests/> /home/mtk/k3-tool/lmx <out> --table <строка> root_ends_before_children` с `CC=gcc LMX_KEEP=1`; вывод `/tmp/k3-coder-haiku-rootexit7-seed`;
- зелёная: то же над копией с патчем; вывод `/tmp/k3-coder-haiku-rootexit9-seed-green`.

Предыдущая попытка (инструмент поколения, оба PASS) описана в `SHA256-root-exit-20261229.txt`; её результаты сняты как неверные.
