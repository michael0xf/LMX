# letters-part: проверка букв 231 поверх чистого 230 (mac-haiku, 28 декабря 2026)

## Что меняет часть
Файлы `lmx-dev/kernel-3/kernel` от `be5e0b91d`, всё — вставками по точному тексту:
- `names.lm2`: метод `Names\bare_letter_words()` — единственное место слов отказа; группа `bytes_count_to_int` (`bare`, `letters`) — проверка по байтам имени.
- `l1_emit_decl.lm2`: правило `bare_letter` берёт слова из `Names`; проверка перед печатью локального имени, входа или данных — до комментария `if: name = 0`.
- `interpreter.lm2`: проверка в `state_slot_name_record_to_int\declare`; проверка вызываемого метода в `state_group_method_to_int\started` по полю `name_checked`; сброс поля в `state_group_method_to_ref_InterpreterHead\found`; оба отказа берут слова из `Names`.
- `layout.lm2`: поле `name_checked :int` в `InterpreterHead` (отдельное от `letters` в `WalkState` чужой части).
- `unit.lm2`: проверка имени метода сразу после `node := state\reach[number_now - 1U]` (цикл, где каждый метод берётся на перевод один раз); отказ в список `state\refused` (правило, код 11), `return: 1`.

## Применить
    python3 apply.py <папка kernel из lmx-dev/kernel-3 at be5e0b91d>

Проверено: на `git archive be5e0b91d lmx-dev/kernel-3/kernel` первый запуск даёт файлы, побайтно равные оверлеям `dev/k3-work/mac-haiku/bare-letters/kernel-3/kernel`; второй запуск ничего не меняет. Скрипт сам проверяет, что каждый якорь встречается в файле ровно один раз.

## Слова отказа (одно место: `Names\bare_letter_words`)
«a bare name of executed code has a letter outside the Greek letters of grammar 1.2: write the name in backquotes»
- переводчик: отказ уровня 11, список `state\refused` (unit.lm2), правило `bare_letter` (l1_emit_decl);
- интерпретатор: `state_rule_to_int\refuse` с этим текстом (declare и started).
Имя в отказе: переводчик печатает «at the name <имя>» при печати диагностики (`tool.lm2:1493`); слова правила сами имени не несут. Что печатает интерпретатор, — см. ответы прогона ниже.

## Таблицы и ожидания
- `ACCEPTANCE-ROWS.tsv` (длинный путь, 16 строк), `ACCEPTANCE-PAIR-ROWS.tsv` (2), `ACCEPTANCE-LETTER-ROWS.tsv` (интерпретатор, 11), `programs/` — программы всех трёх таблиц.
- Отказ словами (`REFUSED`): L02 russian_name, L04 russian_entry, L08 field_letter (поле группы, где стоит `run`; его вход — имя кода), alpha_local (`Α`, CE 91), alpha_method (метод `Α`), omicron_local (`ο`, CE BF). Тот же отказ на интерпретаторе.
- L10 pi_double: 58 (exit = 314 mod 256).
- L06 и L07: 6, программы в форме контроля C06v2/C07v2 (вход — поле данных группы над `return:`).
- L12 const_letters: 6, константа в корне, как `const_read_int.lm2`, группа `Ω`, вход `Ω\run`.
- L13 sys_names_roundtrip: 0; причина отказа «the name is not declared Arena» в компилируемом пути не выяснена (у проходящих `graph_copy_make.lm2` и `shared_ref_3.lm2` то же объявление).
- P1 cena_bare_call: `REFUSED` словами правила; P2 cena_backquoted_call: 11 (работает).

## Результаты
Поколение с оверлеями этой части: `build/mac-haiku/letters-gen-overlay2` — ждёт место в окне; после него — строки, и результаты появятся здесь и в `ACCEPTANCE-CHANGED.tsv` (строки, чей ответ изменился относительно первого прогона). Хеш поколения: будет.
