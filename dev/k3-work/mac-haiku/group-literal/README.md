# group-literal (232): программы по заданию mac-opus

Группа, записанная в коде как источник `copy` и `merge`: десять настоящих мест из `dev/k3-work/mac-finder/COPY-OF-GROUP.tsv` (сверка слово в слово сделана mac-finder: все десять совпали) и пункты задания 1–4 и 6. Правило — `dev/k3-work/texts/group-literal/README.md`, пункты 1–3.

Каждая программа есть в двух дорогах:
- `programs/<имя>.lm2` — перевод и запуск, вход `Probe\run`, строки `<имя>`;
- `programs/<имя>_letter.lm2` — письмо: блок BookDriver как в `examples/array-deref-operand/programs/array_deref_operand_local_letter.lm2`, вход `-`, строки `<имя>_letter`.

Ожидаемые числа выведены из правила, а не из прогона. Опорные места: `html/LMX_semantics.en.md:1622` (первый источник `merge` — модель; позднее совместимое поле заменяет слот; новое поле дописывается) и `lmx-dev/kernel-3/tests/group_values.lm2:8,27` (поля группы — её входы; указатель-вход берёт записанную структуру, `length` — число её полей). Ни одна программа не запускалась: по указанию mac-opus окно не нужно.

## Что написано

| программа | пункт | ожидаемо | как выведено |
| --- | --- | --- | --- |
| place_structures_lmx_94 | место 1 | 41 | copy((value :int 0)) в fresh: значение 0 при каждом запуске; 0 + 41 |
| place_regression_to_fable_en_2066 | место 2 | 51 | merge: записанное поле 1 заменяет 0; 1 + 50 |
| place_regression_to_fable_en_2067 | место 3 | 54 | поле 4; 4 + 50 |
| place_regression_to_fable_en_2068 | место 4 | 56 | поле 6; 6 + 50 |
| place_design_10_18_en_180 | место 5 | 52 | поле 2 у Leaf (1 по умолчанию); 2 + 50 |
| place_design_10_18_en_181 | место 6 | 53 | поле 3; 3 + 50 |
| place_design_10_18_en_182 | место 7 | 55 | поле 5; 5 + 50 |
| place_design_19_23_en_154 | место 8 | 61 | merge, возвращённый из метода: поле 1; 1 + 60 |
| place_design_19_23_en_156 | место 9 | 70 | merge, возвращённый из метода: поле 10; 10 + 60 |
| place_perl_p22_56 | место 10 | 73 | поле — локальное `initial` = 3; 3 + 70 |
| literal_merge_fields | пункт 1 | 69 | x = merge(@Pair, (a :int 5)): a 5, b 2 (52); y = merge(@Pair, (b :int 7)): a 1, b 7 (17); 52 + 17 |
| literal_merge_added_field | пункт 1 | 129 | поле c дописано к модели Pair: a 1, b 2, c 9; 100 + 20 + 9 |
| literal_merge_group_first | пункт 1 | 12 | merge((a :int 5), @Pair): поздний a = 1 заменяет 5, b = 2 дописано; 10 + 2 |
| literal_computed_fields | пункт 2 | 81 | локальное n + 1 = 7; вызов Two\two() + 5 = 7; поле другой структуры s\value + 3 = 4; 70 + 7 + 4 |
| literal_loop_addresses | пункт 3 | 159 | два круга: адреса разные (100); запись во второй не видна в первой (50 + 9) |
| literal_loop_copy | пункт 4 | 170 | copy в цикле: первый круг поставил 7, второй дал 0, записи разные; 70 + 0 + 100 |
| literal_return_as_input | пункт 6 | 14 | результат make() передан входом items: length = 1 поле; 10 * 1 + tail 4 |

Все ожидаемые числа больше нуля, меньше 256 (код выхода) и не равны 126, 134, 139.

## Не написано (открыто)

- Пункт 1: поля `@char` и `double`, вложенная структура в группе, три источника, однострочная и блочная записи. В semantics этого нет; нужен пример или цитата.
- Пункт 2: порядок вычисления, если у вызовов есть следы, и «каждое поле считается один раз» — счётчик вызовов не записан.
- Пункт 3: `sys.toLmx` метода до и после — не записано, синтаксис `sys.toLmx` не сверял.
- Пункт 5: два потока с вычисляемым полем — не записано; нужен шаблон потоков из `dev/k3-work/mac-sonnet/chunks/judges/burst.lm2`.
- Чтение полей по индексу записи (`x[0]`, `x[1]`, `x[2]`, как в copy_literal) — форма не проверена прогоном; в трёх программах пункта 1 она может дать красную строку, а не ложное число.

## Второй список (образцы mac-opus, 29 декабря 2026)

Шесть программ, каждая на обе дороги (`<имя>.lm2` — вход `Probe\run`, для потоков `Probe\turn`; `<имя>_letter.lm2`), 12 строк в ACCEPTANCE-ROWS.tsv.

| программа | пункт | ожидаемо |
| --- | --- | --- |
| literal_merge_char | 1, @char | 102: strlen("de") = 2 и первая буква 'd' = 100 |
| literal_merge_double | 1, double | 25: (2.5 * 10.0), приведённое к int |
| literal_merge_three_sources | 1, три источника | 49: v берётся из последнего источника B (9), 9 + 40 |
| literal_order_once | 5, порядок и «один раз» | 122: a = 1, b = 2, Log n = 2 |
| literal_text_unchanged | 6, текст прежний | 150: первый результат 7 сохранён, второй 9, Leaf 1 |
| literal_threads_two | 7, два потока | 40: 400 слияний, несовпадений 0 |

Слепая сверка: каждое из шести чисел вывели отдельные агенты только по правилам (без моих чисел и без комментариев программ). Все шесть совпали с ожидаемыми. Их замечания, которые правила не решают (проверить на прогоне): что вызывает `end: Probe`; назначение указателя без цели (`p :@Pair` и затем `p := (merge(...))`); результат метода с `return: @` и индексация `:lmx`; число ответов за ход в потоках.

Не написано, и почему:
- Пункт 2, вложенная структура `merge(@Outer, (Inner: x :int 7))` с чтением `m\Inner\x`: книга этого не даёт. `html/LMX_semantics.en.md:51`: «The lexical parent (`parent`) of a nested Structure is the Structure in which it is written». В разделах 14.3.2–14.3.3 записи вложенной группы внутри merge нет. Слияние верхнего уровня: `html/LMX_semantics.en.md:2587`, «unmatched fields append in source order». Программу не писал, как велено.
- Пункт 4, блочная запись: ни в одном из 60 мест COPY-OF-GROUP.tsv группа не записана блоком, все скобки на одной строке. Не писал.

Разделитель полей: `;`. Подтверждено книгой и тестами: `docs/spec/patterns/LMX_examples_and_analogies.ru.md:207` (`(saved :int first; operation :@ binary)`) и `tests/pair-sources.txt:32` (`g(x :int 5; y :int (a + 1); z :@Point; 3)`). Запятой как разделителя полей не нашлось. В `literal_order_once.lm2` записано `;`; в образце mac-opus было `,`.

Не проверено на живом коде: форма `(rate :double 2.5)` и `(cast: (int) (x * 10.0))`. В живом коде есть только в строках тестов (`tests/interpreter_check.lm2:171`). Первая буква через `m\title@` — по образцу `tests/graph_dump.lm2:588` (`first :@char @encoded[0]`); `c.strlen` — по `kernel/memory.lm2:52`.

## Changes of 29 December 2026 (mac-opus's note)
- literal_threads_two: mac-opus's sample group_two_threads.lm2 (117c5d8e3): 100 merges (50 pairs), turn cap 1000000, expected 40. The earlier 400 answers with a cap of 5000 turns reached only about 145 of 400.
- literal_threads_two_letter: the same program without the entry line, with the top-level call Probe\turn() at the end; expected 40.
- literal_merge_char_letter: the letters of "de" are asked by index, as group_text_field.lm2 asks them (the letter road does not call c.strlen of a path); expected 201.
