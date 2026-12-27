# Условное выражение: TYPE имени и присваивания (патч для 227)

Автор патча: helper (27 декабря 2026), по поручению opus. Основа: `d52cb02c7`, файл `lmx-dev/kernel-3/kernel/interpreter.lm2`. Ветка `main` не менялась: патч лежит здесь и ждёт, пока opus вольёт его вручную.

## Хеши

- `told-227.patch` — sha256 `2d3f94fa9d0e01ea54e93dfdec5f51ae0ece6c2b20ea6d928d785d40c6c255ea` (15 изменённых строк, CRLF сохранены, накладывается на `d52cb02c7` и на `ae6ce71a4`: интерпретатор между коммитами выпуска не менялся).
- Результат патча, `interpreter.lm2` — sha256 `4f7a1dd870f2b5b94adad4f40c61ce286d77da3e0bcf36655e6bf66d17f5da2c`; именно этот файл собрала проверка.

## Что меняет патч

Оба правила сделаны внутри `told` (в интерпретаторе). Вызовов `Walk` нет.

1. **Имя, до которого поток не дошёл** (атом, не вычисленный, например невыбранная ветка условного): его TYPE — TYPE его места. Берётся `Interpreter\state_name_to_ref_ref\visible(state name)` и `Records\value\type_of(record)`. Литерал, не вычисленный, остаётся с ответом 0 (как было).
2. **Присваивание `A := B`** (ячейка с именем `:=` и двумя ячейками внутри): его TYPE — TYPE A, взятый через `told` левой стороны. Проверка: `length(holder) = 2U` и имя ячейки `:=`.

Первый прогон провалился по двум причинам: (а) я требовал `word = 0` у узла присваивания, и адрес узла несёт имя, поэтому правило не срабатывало; исправлено — условие только по имени ячейки и длине; (б) два decimal-случая ждали значение, а интерпретатор по коду отказывает словами (см. ниже). Этот документ описывает исправленный патч.

## Строки на двух дорогах

Программы — `untaken-taken.lm2`, `untaken-other.lm2`, `common-name-0.lm2`, `common-name-1.lm2` (копии в `tests/` дерева: `cond_untaken_taken`, `cond_untaken_other`, `cond_common_0`, `cond_common_1`). Строки таблицы и случаи `interpreter_check` — в `add_cases.py`.

| строка | переводчик (C) | интерпретатор |
| --- | --- | --- |
| untaken-taken (flag 1) | PASS: exit 198 (454 mod 256) | PASS: 454 (случай `interpreter_check`) |
| untaken-other (flag 0) | PASS: exit 99 | PASS: 99 (случай `interpreter_check`) |
| common-name-0 (flag 0) | REFUSED exit 11: «the conversion table has no route from the TYPE of the initial value to the declared TYPE value» | отказ словами: «a conditional whose other branch has no TYPE that is told without evaluating it is not interpreted yet» (литерал 1.5 не вычислен) |
| common-name-1 (flag 1) | REFUSED exit 11, те же слова | отказ словами: «a written number with a fraction is decimal, which the interpreter does not hold yet» |

Два decimal-случая переводчик отказывает до патча и после: `walk.lm2` патч не трогает. Ожидание «значение 1 и 0» в таблице для них не выполняется. Это решение за opus: маршрут int → decimal в условном отсутствует намеренно или это пробел (см. «Вопросы»).

`interpreter_check` (все существующие случаи и четыре новых): PASS. Существующие случаи не изменились.

## Список изменившихся ответов (для opus, «что было → что стало»)

- `s0536/03a` (`flag ? (x := 4) : (x := 9)`, ожидание 8): интерпретатор **отказ словами** «a conditional whose other branch has no TYPE…» → **8**. Переводчик 8 → 8 без изменений.
- `s0536/03b` (ожидание 18): интерпретатор **отказ словами** → **18**. Переводчик 18 → 18.

Отказ, ставший ожидаемым значением (опус, по его правилу, без вопроса). Других изменений нет: переводчик не изменился, существующие случаи `interpreter_check` PASS.

## Поколения

Быстрая проверка изменения (`tools/lmx_dev/fast_check_wsl.sh`, копия `d52cb02c7` с патчем в `/tmp`): **GENERATIONS EQUAL** (поколение 2 = поколение 3). В журнале: «product 1 differs from product 2: the change alters what the translator writes; lines of the C that differ: 2» — различие первого и второго продукта, то есть эффект патча на C, который пишет переводчик из исходников ядра, в 2 строках. Журнал — `fast-check-log.txt`.

## Книжные строки (`check.py`, DIRECT = переводчик, LETTER = интерпретатор)

- до патча (инструмент `/tmp/k3-opus-t226c/lmx`): `books-before.out`;
- с патчем (поколение 3 проверки): `books-after.out`.

## Файлы

- `told-227.patch`, `interp-told-227.lm2` (результат патча) — изменение интерпретатора;
- `tests-227.patch` — тесты: четыре случая в `interpreter_check.lm2` и четыре файла `cond_*.lm2` с программами (новые файлы), строки таблицы `acceptance_cases.tsv` для них — в `table-rows.tsv`;
- `README.md` (этот файл), `fast-check-log.txt`, `books-before.out`, `books-after.out`, `cond-base-results.txt` (контроль переводчика на инструменте `t226c` до патча: те же четыре вердикта, что и с патчем);
- программы: `untaken-taken.lm2`, `untaken-other.lm2`, `common-name-0.lm2`, `common-name-1.lm2`;
- скрипты: `told_patch.py` (правка), `add_cases.py`, `told-check.sh`, `told-books.sh`, `told-chain.sh` (первая цепочка: проверка и выпуск), `told-chain2.sh` (исправленная проверка и книжные строки).

## Вопросы к opus

1. Decimal-строки `common-name-0/1`: переводчик отказывает «no route … to the declared TYPE value» и на `t226c` до патча (контроль — `cond-base-results.txt`), то есть это не эффект патча. Ожидание «значение 1 и 0» в таблице не выполняется ни до, ни после. Это ожидаемо (маршрута int → decimal в условном нет) или строку надо снять/переписать? Интерпретатор отказывает словами по своим правилам (литерал 1.5 в условном).
2. Патч и тесты — вливать вручную в `lmx-dev/kernel-3` для 227 (два файла: `interpreter.lm2`, `tests/interpreter_check.lm2`, плюс четыре программы и строки таблицы).
