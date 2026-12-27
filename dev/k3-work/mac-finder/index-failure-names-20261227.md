# Имена отказов при выходе индекса и границы среза — опись (27 декабря 2026)

Запрос: mac-opus для fable_pc. Только чтение. Ничего в html, docs/spec, библиотеке, ядре и таблице не менялось.
Срез `main` на момент проверки (`origin/main`, последний коммит — 1e7723e3b в моей папке, ядро не трогалось).

## Сводка по видам

- **`ReceiverIndex`** — отказ строгого среза и индексной проверки библиотеки. В текстах: `slice(source begin end)` при `begin`/`end` вне `0 <= begin <= end <= length` (`docs/spec/TERNARY_AND_SLICES.en.md:131`, `docs/spec/CORE_SEQUENCES_REGEX.en.md:380, 395`). В библиотеке: 7 мест `throw: ReceiverIndex()` (см. раздел 3).
- **`interpreter`** — неявный отказ ядра при операции с ошибкой в корректном графе: выход индекса за `extent`, деление на ноль, длина, не умещающаяся в размер. Имя ловится как `interpreter` в `catch:` (`interpreter.lm2:5264`, `:3748`, `walk.lm2:34145`).
- **Прямой индекс `a[i]`** — в ядре проверяется интерпретатором по extent; переводчик отказывает на известном отрицательном индексе в подготовке (`TERNARY_AND_SLICES.en.md:138`).
- **Срез `a[x:y]`** — отдельная нормализация границ (`TERNARY_AND_SLICES.en.md:54–59`, `:151`); строгий `slice(source begin end)` — отдельный профиль (`:131`).
- **Метод библиотеки `FxSeqSlice\slice`** — строгий профиль, его `throws` через `copy(@(FxThrows\sequence))` содержит `ReceiverIndex` (`src/failures.lmx`, список `sequence`).

Числа: `ReceiverIndex` встречается в `html/` 11 раз, в `docs/spec/` 1817 раз (почти всё — строки `throws:` и списки отказов комплектов сравнения), в `docs/spec/patterns/LMX_Fn_Receivers/src/` 38 раз (из них 7 бросков). В ядре `lmx-dev/kernel-3` 3 файла, все — тесты и программа `writer_view_graph_text.lm2`.

## 1. html (обе редакции)

Прозы о выходе индекса с именем отказа мало. Строки `throws:` здесь не перечисляю, их 11 с `ReceiverIndex`, все в `html/`:

| файл:строка | редакция | вид | дословно |
|---|---|---|---|
| html/LMX_semantics.en.md:2137 | en | `interpreter`, длина | "With any other length the assignment fails with the implicit `interpreter` failure, as an index out of range does." |
| html/LMX_semantics.ru.md:2137 | ru | `interpreter`, длина | «При другой длине присваивание завершается неявным отказом `interpreter`, как выход индекса за границу.» |
| html/LMX_semantics.en.md:2015 | en | строка `throws:` | `throws: copy(@\`:=\`\throws) ReceiverIndex` |
| html/LMX_semantics.ru.md:2015 | ru | строка `throws:` | то же |
| html/LMX_semantics_guide.en.md:1293 | en, путеводитель | `ReceiverIndex` | "In `throws`, `ReceiverIndex` names a possible indexing failure." |
| html/LMX_semantics_guide.ru.md:1293 | ru, путеводитель | `ReceiverIndex` | «В `throws` имя `ReceiverIndex` обозначает возможный отказ при индексации.» |
| html/LMX_semantics_guide.en.md:1282 | en | строка `throws:` | `throws: copy(@\`.:\`\throws) copy(@(slice\throws)) copy(@\`:=\`\throws) ReceiverIndex` |
| html/LMX_semantics_guide.ru.md:1282 | ru | строка `throws:` | то же |
| html/operators/seq.en.md:5352 | en, учебный пример | строка `throws:` | то же, что guide 1282 |
| html/operators/seq.ru.md:5281 | ru | строка `throws:` | то же |
| html/textbook/textbook.ru.md:1144 | ru, учебник | список `LibraryFailures` | `ReceiverIndex` без пояснения |

Грамматика (`html/LMX_grammar.en.md`) и учебник английской редакции по индексу границ отдельных предложений не содержат. Найдено только в `LMX_semantics.en.md:2187`: «check the final index once against `0 <= k < length(array)`» — без имени отказа.

## 2. docs/spec (обе редакции и таблицы отказов)

| файл:строка | редакция | вид | дословно |
|---|---|---|---|
| docs/spec/TERNARY_AND_SLICES.en.md:131 | en | строгий `slice(source begin end)` | "invalid input fails with `ReceiverIndex`" |
| docs/spec/TERNARY_AND_SLICES.ru.md:131 | ru | то же | `ReceiverIndex` |
| docs/spec/TERNARY_AND_SLICES.en.md:138 | en | прямой индекс `a[i]` | "A valid scalar Array index is an integer within the allowed bounds ... Diagnose a known negative index during preparation; reached computed indexes are checked by L3 and by interpreted execution of **both** L2 and L3." (имени отказа нет) |
| docs/spec/TERNARY_AND_SLICES.en.md:140 | en | прямой индекс | "Native L2 adds no automatic bounds check." |
| docs/spec/CORE_SEQUENCES_REGEX.en.md:380 | en | строгий срез | "a bound out of range is refused with `ReceiverIndex`, not clipped." |
| docs/spec/CORE_SEQUENCES_REGEX.ru.md:369 | ru | то же | строка по смыслу та же |
| docs/spec/CORE_SEQUENCES_REGEX.en.md:395 | en, таблица отказов | неверный физический индекс; границы `slice`, `replaceRange`, `splice` | `ReceiverIndex` |
| docs/spec/CORE_SEQUENCES_REGEX.ru.md:384 | ru, таблица отказов | то же | `ReceiverIndex` |
| docs/spec/GENERIC_OPERATIONS.md:237, 239, 241 | — | пример библиотеки | `throw: ReceiverIndex()` |
| docs/spec/GENERIC_OPERATIONS.md:767 | — | список отказов | `ReceiverIndex` |
| docs/spec/GENERIC_EQUALITY.md:132, 176 | — | отказы сравнения | `ReceiverIndex` |
| docs/spec/ARRAY_STORAGE.en.md:197, 537, 826 | en | границы массива и срезов | "Ordinary index bounds", "Slice bounds have their separate selected-axis normalization contract" — имени отказа нет |
| docs/spec/OPERATION_FORMS.md | — | таблица отказов | `ReceiverIndex` не встречается |
| docs/DECISIONS.md | — | решения | `ReceiverIndex` и «индекс» как отказ не встречаются |

Сравнения с другими языками: `docs/spec/comparision/perl_comparison/library_comparisons/PI02_comparision.md:179, 188, 199, 212` — `die "ReceiverIndex\n"` в Perl-коде. Это чужой язык, не LMX.

## 3. библиотека `docs/spec/patterns/LMX_Fn_Receivers/src`

Семь мест, где бросается `throw: ReceiverIndex()` (группа\метод уточнены по строкам файла):

| файл:строка | метод | условие | вид |
|---|---|---|---|
| src/coreStandardLisp.lmx:59 | `FxAssoc\assoc` | `keyIndex < 0` | поиск по ключу |
| src/coreStandardLisp.lmx:151 | `FxSequenceDifference\find` | `heldFirstStart < 0 \|\| heldSecondStart < 0 \|\| heldCount < 0` | строгий срез |
| src/coreStandardLisp.lmx:153 | `FxSequenceDifference\find` | `heldFirstStart > length(heldFirst) \|\| heldSecondStart > length(heldSecond)` | строгий срез |
| src/coreStandardLisp.lmx:155 | `FxSequenceDifference\find` | `heldCount > length(...) - ...` | строгий срез |
| src/coreStandardLisp.lmx:196 | `FxSearchSequence\searchSequence` | `start < 0 \|\| start > size` | строгий срез |
| src/sequences_core.lmx:75 | `FxSeqBounds\count` | `begin < 0 \|\| end < begin \|\| end > length(source)` | строгий срез (вид `slice`) |
| src/sequences_selection.lmx:19 | `FxSeqIndices\check` | `at < 0 \|\| at >= total` | прямой индекс `values[i]`-подобный |

Строки `throws:` с `ReceiverIndex` здесь же (`src/sequences_core.lmx:72`, `src/coreStandardLisp.lmx:57`). `FxSeqSlice\slice` (`src/sequences.lmx:47`) получает `ReceiverIndex` через `copy(@(FxThrows\sequence))` (список в `src/failures.lmx`).

## 4. ядро `lmx-dev/kernel-3/kernel` (227)

Переводчик (`walk.lm2`) и интерпретатор (`interpreter.lm2`) не используют слово `ReceiverIndex`. Имя отказа — `interpreter`.

- **Выход индекса за `extent`, чтение и запись** (`interpreter.lm2:5264`): «an index outside the Array is an operation error in a correct graph: the implicit failure `interpreter` (html/LMX_semantics :1710)». Условие: `answer\negative && magnitude != 0` или `magnitude >= extent`. Возвращается `Interpreter\state_failure_to_int\raised` (неявный отказ `interpreter`).
- **Переполнение индекса** (`interpreter.lm2:5268–5271`): «Index computation must not wrap ...» (LMX_semantics :2156); тот же неявный отказ.
- **Длина, не умещающаяся в размер** (`interpreter.lm2:3942`): неявный отказ `interpreter`.
- **Присваивание массива другой длины** (`interpreter.lm2:3741`, `walk.lm2:34137–34145`): неявный отказ `interpreter`, ловится `catch:` с именем `interpreter`.
- **Адрес `@a[i]` в переводчике** (`walk.lm2:29621`): «An index with an outside value (not a size) is not written yet» — отказ переводчика, не выход индекса.
- **Срез `a[x:y]`**: ядро не нашёл отдельного слова отказа по имени в `walk.lm2`/`interpreter.lm2`; в тексте спецификации срез описан отдельно (`TERNARY_AND_SLICES.en.md:54–59`).

Что не проверено: какой именно код возврата даёт неявный отказ `interpreter` у переводчика при известном выходе константного индекса; нужен запуск.

## 5. строки таблицы `tools/lmx_dev/acceptance_cases.tsv`

Прямо об индексе или границе среза по имени, с ожиданием:

| строка таблицы | файл | вход | ожидание | о чём |
|---|---|---|---|---|
| refused_index_scalar | refused_index_scalar.lm2 | RefusedIndex\run | refused:11 | индекс скаляра (прямой индекс) |
| move_field_10 | mf10.lm2 | MF10\run | 16 | moveField за длиной нового родителя — граница, не индекс |
| move_field_11 | mf11.lm2 | MF11\run | 16 | то же, отрицательный индекс |
| array_pointer_null | ../programs/array_pointer_null.lm2 | ArrayPointerNull\run | 16 | Array через нулевое место указателя, неявный отказ `interpreter` (не индекс) |
| slice_row | ../programs/slice_row.lm2 | SLICE_ROW\run | refused:11 | срез или индекс как значение Array — отказ по словам |
| slice_declared | ../programs/slice_declared.lm2 | SLICE_DECLARED\run | 8 | срез, данный значением Array, — новый Array |
| array_field_behind | ../programs/array_field_behind.lm2 | ArrayFieldBehind\run | 158 | запись за концом Array: 222 записано, длина сохранена (граница, без отказа) |

Строк, где имя `ReceiverIndex` прямо проверяется в expectation, в таблице нет. Таблица не различает `ReceiverIndex` и `interpreter` в колонке ожидания: ожидание числом (16, 11, 8).

Значение `16` в `move_field_*` и `array_pointer_null` указывает на неявный отказ `interpreter`, но связь кода выхода с именем я здесь не подтвердил: нужна строка из таблицы выходов.

## Что не сделано и ограничения

- Список `throws:` с `ReceiverIndex` по `docs/spec/patterns/**` (~1800 строк) не перечислял построчно: это объявления, а не речь об индексе. Их число — в сводке.
- Переводчик и интерпретатор по `a[i]` за границей проверены по тексту, не запуском.
- `docs/DECISIONS.md` не содержит ни имени, ни термина «индекс» в значении отказа.
