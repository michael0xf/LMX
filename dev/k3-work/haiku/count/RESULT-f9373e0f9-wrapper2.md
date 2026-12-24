# Счёт над f9373e0f9 с обёрткой, которая читает пакеты примечания (wrapper2)

Изменение: `count/wrapper/acceptance_run.lm2` — `packages := Recipe\arena_root\packages(arena recipe)` и это значение во втором аргументе `Tool\arena_components_folder_path_whole_index_root\read` (как `tool.lm2:689`) вместо нуля; `count/run/case_one.sh` — `LMX_PACKAGES` = папка библиотек дерева (как у mac-haiku `rows_tool.sh`). Обёртка собрана TinyCC (`build_wrapper_wsl.sh`) над тем же генерационным инструментом, что и счёт. Ядро не менялось.

Проверка (`count/run/wrapper_w2.sh`, пробная папка `/tmp/k3-haiku-pk-probe3`; таблицы в `full/tables`):

| строка | было | стало (wrapper2) | слова |
|---|---|---|---|
| decimal_ops (`packages: numbers;`) | not-run (подготовка) | note | `a call of what is not one method of the program is not interpreted yet: sys.c\zero …` (вызовы в C-дверь) |
| power_check (`packages: numbers;`) | not-run | note | `a value that is no number is not interpreted yet` |
| operator_branches (`packages: numbers;`) | not-run | note | как decimal_ops (C-дверь) |
| decimal_values (без пакета в примечании) | not-run | note | C-дверь; выводится отдельно, не считается |
| decimal_compare (без пакета в примечании) | not-run | note | C-дверь; выводится отдельно, не считается |
| lexer (контроль) | hang | hang | `no outcome line within 20 s` — как было |
| branch_copy (контроль) | note | note | как было |
| postfix_update (контроль) | different, 5 | different, 5 | как было |
| running_answer (контроль) | hang | hang | как было |

Четыре строки `no method - at the top of the graph` (interpreter_decimal, interpreter_decimal_refused с `packages: numbers;`; interpreter_decimal_no_package; root_return) остаются not-run: точка входа — метод на верхнем уровне графа, а обёртка ищет вход только внутри группы. Это не пакеты; отдельный пробел обёртки.

Четыре строки `array_*` (array_commit, array_snapshot, array_snapshot_oom, array_snapshot_reason) остаются not-run: файлов их тестов нет в коммите f9373e0f9 (таблица — более ранняя).

## Сумма (481 строка)

Итог по строкам, которые считаются (без двух «по C-двери»):

- same 173; note 295 (292 + три строки с пакетом); different 1 (postfix_update); hang 2 (lexer, fold_random_gen); not-run 8 (четыре `no method…`, четыре `array_*`); итого 479.
- Отдельно, по C-двери, не считаются: decimal_values, decimal_compare — 2. Всего 481.

Оговорка: это сумма старой таблицы (`RESULT-f9373e0f9-root.md`, предел 20 с, с 300-секундными поправками из `RESULT-f9373e0f9-root-300s.md`) и новых исходов пяти строк с пакетами из пробного прогона; полного прогона всех 481 строк с wrapper2 не делал. Контрольные строки без пакетов дали прежние исходы; обёртка меняет граф только там, где в рецепте есть `packages:`.
