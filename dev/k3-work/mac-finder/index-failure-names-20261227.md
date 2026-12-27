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

## 6. Поправка и новый раздел (по запросу mac-opus, 27 декабря 2026)

### 6.1. Поправка к разделу 1: имя отказа у прямого индекса

- `html/LMX_semantics.en.md:2187` называет имя отказа: «In shape `[2,3]`, coordinate `[0,3]` has index 3 and selects the same element as `[1,0]`; index 6 fails with the implicit `interpreter` failure. ... Native L2 omits automatic checks without making invalid accesses meaningful.»
- `html/LMX_semantics.en.md:1852` (тот же отказ, общее правило): «When the interpreter detects an operation error in a correctly constructed graph, it uses the implicit failure name `interpreter`. This includes a type incompatibility found by automatic `satisfies` at a reached call.»

Вывод: прямой индекс `a[i]` за границей даёт неявный отказ `interpreter`, `ReceiverIndex` здесь не назван.

### 6.2. Исходы: доходит ли программа до `ReceiverIndex` прямым индексом

Поиск `catch:` с веткой `ReceiverIndex`, `ReceiverIndex:`, комментариев `-> ReceiverIndex` и поля `failure`/`outcome` в json: ни одного совпадения в `html/`, `docs/spec/` (кроме таблиц и отказов в тексте), `tests/doc_examples/` и `tools/`.

Ожидания с именем отказа, найденные при поиске:

| место | программа | индекс | ожидание |
|---|---|---|---|
| `docs/spec/tools/ternary_slices_reference.py:114` | `scalar_index_offset(length, index)` | `index` вне `0 <= index < length` (прямой скалярный индекс) | `SliceFailure("ReceiverIndex", "scalar index outside array")` |
| `docs/spec/tools/ternary_slices_reference.py:121` | `check_known_scalar_index(index)` | известный отрицательный скалярный индекс (прямой, на этапе перевода) | `SliceFailure("ReceiverIndex", "known negative scalar index")` |
| `docs/spec/validation/ternary_slices_reference_test.py:79–81` | `test_scalar_negative_never_means_from_end` | `-1` и `7` в `length 7` | `self.failure("ReceiverIndex", ...)` |
| `docs/spec/tools/ternary_slices_reference.py:89` | `strict_slice_plan` | строгий срез `slice(source begin end)` | `ReceiverIndex` (не прямой индекс) |
| `docs/spec/validation/ternary_slices_reference_test.py:63–64` | строгий срез | `(-1, 2)`, `(0, 3)` в `[1,2]` | `ReceiverIndex` (не прямой индекс) |

**Конфликт.** Эталонная модель `docs/spec/tools/ternary_slices_reference.py` (строки 114 и 121) и её тест дают прямому скалярному индексу имя `ReceiverIndex`. Текст `docs/spec/TERNARY_AND_SLICES.en.md:138–140` и ядро (`interpreter.lm2:5264`, `walk.lm2:34137`) дают `interpreter` или диагностику перевода без имени. Решение fable_pc («прямой индекс — `interpreter`») расходится с этой моделью. Нужен решатель, какой из двух источников главный.

Таблицы `CORE_SEQUENCES_REGEX.en.md:395` и `.ru.md:384` тоже дают `ReceiverIndex` для «неверного физического индекса», но в ряду с `slice`, `replaceRange`, `splice`. Про прямой индекс там не сказано.

### 6.3. Источники html-примеров с `ReceiverIndex` в `throws:`

| где | что | источник |
|---|---|---|
| `html/LMX_semantics.en.md:2015`, `.ru.md:2015` | `ArrayCopyProbe\run` с `throws: copy(@\`:=\`\throws) ReceiverIndex`; тело: `destination := source`, `reference[0] := 99` | Написан прямо в html. В `docs/spec` и `tests/doc_examples` такого текста нет. Правится в `html/`. |
| `html/LMX_semantics_guide.en.md:1282` / `.ru.md:1282` | `ScalarFill\run` с `throws: ... ReceiverIndex`; тело: `values[:] .: [7]`, `values[1] := 8` | Написан в html. Соответствует `docs/spec/examples/assignment_forms/005_scalar_fill.lm3`, но не генерируется из него. |
| `html/operators/seq.en.md:5352`, `.ru.md:5281` | то же `ScalarFill`; в seq.en.md:5359 ссылка «Source example» на `docs/spec/examples/assignment_forms/005_scalar_fi…` | Написан в html, ссылка на исходный пример |
| `html/LMX_semantics_guide.en.md:1293`, `.ru.md:1293` | прозе «In `throws`, `ReceiverIndex` names a possible indexing failure» | прозой в html |

### 6.4. Источники `docs/spec/examples/assignment_forms`

- Исходные `.lm3`: `005_scalar_fill.lm3:4`, `021_flat_row_places.lm3:4`, `002_reference_rebinding.lm3:4`, `003_element_assignment_identity.lm3:4`, `010_sibling_groups.lm3:4`, `017_nested_places.lm3:4`. Все шесть объявляют `ReceiverIndex`.
- Тела: все индексы в пределах (`values[1]` при длине 3, `alias[1]`, `first[0]`, `values[0]`, `values[2] values[3]` при 2×2 flat). Прямого выхода за границу нет.
- `cases.json`: 005 — ожидание `{"value": [7, 8, 7]}`; 021 — ожидание в том же файле. Отказа нет.
- Генератор `docs/spec/tools/register_assignment_examples.py`: пишет `README.md` и `doc_examples/src/*.lm3` (копии с `assignment_forms__` в имени) и `doc_examples/index.tsv`, `places.tsv`. Сами `.lm3` в `examples/assignment_forms/` он не пишет.
- Поэтому правка в `005`/`021` требует повторного запуска генератора, иначе `README.md`, `doc_examples/src/` и `tests/doc_examples/site/examples/assignment_forms__*.lm3` останутся старыми.
- Сопутствующие копии: `tests/doc_examples/site/examples/assignment_forms__{002,003,005,010,017,021}.lm3`, `docs/spec/examples/assignment_forms/doc_examples/src/`, `tests/doc_examples/retired/…`, `tests/spec_revision_examples/src/GENERIC_OPERATIONS.*.lm3`.

### 6.5. Методы с `ReceiverIndex` в `throws:` и только прямыми индексами в теле

Объявление консервативное: `src/failures.lmx` (шапка): «Conservative declarations are retained, not inferred or minimized.» Значит, `ReceiverIndex` в `throws:` не говорит, что индекс выходит за границу.

- `docs/spec/examples/assignment_forms/002_reference_rebinding.lm3` (`ReferenceRebinding\run`): тело — `selected[0] := 70`, в пределах.
- `docs/spec/examples/assignment_forms/003_element_assignment_identity.lm3` (`ElementAssignmentIdentity\run`): `alias[1] := 80`, в пределах.
- `docs/spec/examples/assignment_forms/005_scalar_fill.lm3` (`ScalarFill\run`): `values[1] := 8`, в пределах.
- `docs/spec/examples/assignment_forms/010_sibling_groups.lm3` (`SiblingGroups\run`): `first[0]`, `second[1]`, `third[0]`, в пределах.
- `docs/spec/examples/assignment_forms/017_nested_places.lm3` (`NestedPlaces\run`): `values[0]`, `values[1]`, в пределах.
- `docs/spec/examples/assignment_forms/021_flat_row_places.lm3` (`FlatRowPlaces\run`): `values[2] values[3] values[0] values[1]` при flat-длине 4, в пределах.
- html: `ArrayCopyProbe\run` (`LMX_semantics.en.md:2015`), `ScalarFill\run` (guide 1282, seq 5352) — то же.

Всего таких методов: 6 в `docs/spec/examples/assignment_forms` (плюс их копии и README) и 3 в html (ArrayCopyProbe, ScalarFill в guide и seq, в обоих языках).

### 6.6. Что не сделано

- Не запускал тесты и генератор; решения по `ReceiverIndex`/`interpreter` для прямого индекса — за fable_pc.
- Не проверял `tests/doc_examples/site/language/LMX_semantics_392fdb841415.lmx` построчно.
- Список `docs/spec/patterns/**` с `ReceiverIndex` в `throws:` (~1800 строк) не разбирал, это объявления.
