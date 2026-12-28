# letters-part: проверка букв 231 поверх чистого 230 (mac-haiku, 28 декабря 2026)

## Что меняет часть
Оверлеи в `dev/k3-work/mac-haiku/bare-letters/kernel-3/kernel` (основа — `be5e0b91d`), вставками по точному тексту (`apply.py`):
- `names.lm2`: группа `to_ref_char` с методом `bare_letter` — единственное место слов отказа; группа `bytes_count_to_int` (`bare`, `letters`) — проверка по байтам имени.
- `l1_emit_decl.lm2`: правило `bare_letter` берёт слова из `Names\to_ref_char\bare_letter()`; проверка имени локального значения, входа или поля данных перед печатью.
- `interpreter.lm2`: проверка в `state_slot_name_record_to_int\declare`; проверка вызываемого метода в `state_group_method_to_int\started` по полю `name_checked`; оба отказа — теми же словами.
- `layout.lm2`: поле `name_checked :int` в `InterpreterHead`.
- `unit.lm2`: метод `foreign_letter` в группе `state_node_to_int` проверяет имя метода и поля его группы, у которых вид `record` (поле с готовым значением) или `declaration` (объявление без значения). Поля вложенных групп и методы (виды `group`, `method`) не проверяются. Вызывается дважды: в досягаемом цикле и в ветке точек входа.
- `translator.lm2` не меняется.

## Применить
    python3 apply.py <папка kernel lmx-dev/kernel-3 при be5e0b91d>

`apply.py` собирается из оверлеев генератором `make_apply.py`. Проверено на `git archive be5e0b91d`: первый запуск даёт файлы, побайтно равные оверлеям; второй ничего не меняет.

## Слова отказа
«a bare name of executed code has a letter outside the Greek letters of grammar 1.2: write the name in backquotes» — код 11 у переводчика и код 126 с теми же словами у интерпретатора.

## Поколение 7 (`build/mac-haiku/letters-gen-overlay7`, GENERATIONS EQUAL)
- Длинный путь, 16 строк: 16 of 16 PASS, в том числе L08_field_letter — отказ нашими словами.
- Пары, 2 строки: 2 of 2 PASS.
- Интерпретатор, 11 строк: 11 of 11 PASS.
- Кириллица из таблицы 230 (`sys_name_cyrillic`, `rule_g0146_01a`, `rule_g0146_01a_interpreted`): 3 of 3 PASS.
- Граничные строки, обе дороги: 3 of 3 PASS на каждой:
  - `boundary_nested` (вложенная группа с русским именем, объявлена и прочитана путём `Probe\Вложенная\a` без кавычек, ожидание 5): PASS на длинном пути и в интерпретаторе;
  - `boundary_nested_v2` (русская вложенная группа объявлена в группе с методом, но путём не читается; метод читает ASCII-поле `b`, ожидание 6): PASS на обеих дорогах;
  - `boundary_input` (вход метода в обратных кавычках, ожидание 6): PASS на обеих дорогах.
- Контроли вложенной группы: ASCII-имя — PASS (с `import: @layout` и без него); имя в обратных кавычках и в объявлении, и в пути — PASS (с import и без него); объявлено без кавычек, прочитано в кавычках — отказ переводчика (exit 15, «the path is not written yet») и интерпретатора (126).

## Соседи (поколение 6; между 6 и 7 различие только в условии проверки полей)
- `nb0`: 164 of 164 PASS.
- `nb1`: 165 of 165 PASS.
- Всего 329 строк. Правило отбора: строка есть в `tools/lmx_dev/acceptance_cases.tsv`, ожидание и файл оттуда; 29 строк префиксов 231-частей исключены (в таблице 230 их нет). Четыре строки, где в соседях стояли ожидания 231 (`copy_path_other`, `copy_path_store`, `copy_path_shared`, `merge_path_last`), идут по таблице 230.

## Вопрос к fable_pc
Одно ли это имя: объявлено `Вложенная:` без кавычек, прочитано в `` `Вложенная` ``? Переводчик отвечает exit 15 («the path is not written yet»), интерпретатор — 126.

## Файлы
- Прогоны поколения 7: `build/mac-haiku/ov7-*` (семь таблиц седьмого раунда), `build/mac-haiku/ov7c-boundary-*` (граничные строки), логи в `build/mac-haiku/`.
- `programs/`, `tests/` — программы строк; `*_letter.lm2` — двойники для интерпретатора (с хвостом BookDriver).
- `ACCEPTANCE-ROWS.tsv` (длинный путь), `ACCEPTANCE-PAIR-ROWS.tsv`, `ACCEPTANCE-LETTER-ROWS.tsv` (интерпретатор), `ACCEPTANCE-BOUNDARY-*.tsv`, `ACCEPTANCE-CYRILLIC-*.tsv`.
- `ACCEPTANCE-CHANGED.tsv` — строки, чей ответ менялся относительно первого прогона (поколение 2).
- `../letters-run/run-letters7.sh`, `run-boundary7.sh`, `chain7.sh` — прогоны; `../neighbours/` — соседи, `prepare_nb.py`, `dropped-*.tsv`, пустой `exclude.txt`.
- `make_apply.py` — генератор `apply.py`.
