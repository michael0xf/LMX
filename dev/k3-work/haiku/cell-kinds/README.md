# cell-kinds: перенос трёх сущностей Builder в kernel/cell_kinds.lm2 (haiku, 30 декабря 2026, для fifth)

Скрипт: `apply_cell_kinds.py TREE`. TREE — дерево из `git archive refs/opus/233D lmx-dev/kernel-3 tools`
(скрипт пишет только внутри TREE; в main ничего не публикуется).

Что делает:
1. переносит строки 3097–3162 `kernel/builder.lm2` (от `---` перед `cells:` до `return: Builder\cells\call`) в новый
   файл `kernel/cell_kinds.lm2` под группой `CellKinds:` (тот же каркас, что у builder.lm2: include, `immutable:`,
   группа на четыре пробела, члены на восемь);
2. переписывает во всех `.lm2` под `kernel/` и `tests/`: `Builder\cells\` → `CellKinds\cells\`,
   `Builder\list_place_to_int\` → `CellKinds\list_place_to_int\`, `Builder\arena_word_to_int\statement` → `CellKinds\arena_word_to_int\statement`;
3. добавляет `cell_kinds` в компонент `graph` в `tools/layout_src.sh`;
4. проверяет: якоря переноса (до записи), отсутствие старых имён, и `tools/layout_src.sh` на дереве.

Результат прогона на `refs/opus/233D` (`git archive` в скретч, 30 декабря):
- перенесено 66 строк; переписано 174 ссылки в четырёх файлах: cell_kinds.lm2 — 13, interpreter.lm2 — 113,
  interpreter_post.lm2 — 6, walk.lm2 — 42;
- старых имён не осталось (0);
- имени `CellKinds` до переноса в ядре и тестах не было;
- проверка списка файлов сборки: **не чисто**, но сбой не от переноса: на нетронутом `refs/opus/233D` та же
  проверка даёт «in the folder, in no component: emit.lm2» (exit 1). Файл `emit.lm2` в компонент не внесён; это решает
  автор файла, скрипт его не трогает.

Не сделано: проверка синтаксиса изменённых файлов через `check_file` (инструмент в моей сессии не отвечает на фазу
syntax; проверить на копиях и удалить копии — по указанию fifth, если инструмент заработает). Сверка C до/после и
поколения — за fifth (судья fable_pc: различие C только в переименованных функциях модуля).
