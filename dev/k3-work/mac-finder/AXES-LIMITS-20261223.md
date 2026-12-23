# Числа осей, их максимум, размеры и `size_t`: что было, что есть, что пропало

Запрос: mac-opus (по слову автора «проверьте что не пропала проверка на число осей и их максимальный размер (там были строгие формулы зависимости от size_t)»). Только поиск. Файлы не менялись, кроме этого.

Снимок: main после `git pull` («Already up to date»). Сопоставлены: `LMX_blog/`, `html/` (оба издания), `docs/spec/` (живые), `lmx-dev/old/kernel-2/` и `lmx-dev/old/bootstrap/`, `lmx-dev/kernel-3/kernel/` и его тесты.

**Слова автора про пределы не найдены.** Во всех записях `LMX_blog/` (22–23 декабря и раньше), на поиск `size_t`, `SIZE_MAX`, `overflow`, `максимум`, `число осей`, `предел`, `ранг` ничего, что было бы словом автора о пределе осей или размеров. Все формулы ниже — наш текст или код. Даты — дата последнего коммита файла (дата текста в его нынешнем виде, не дата первой записи).

Дополнение к вопросу: «строгие формулы» в `docs/spec` и в книге о пределе **не** говорят ничего числового; книга и наши тексты утверждают отсутствие фиксированного предела.

## 1. Текст, в котором сказано про число осей и его максимум

| файл:строка | формула / предложение (дословно) | чей текст | дата файла |
|---|---|---|---|
| docs/spec/LMX_semantics.en.md:340 | «Pointer depth and Array rank are independent arbitrary finite quantities; the language has no fixed limit.» | наш | 2026-12-23 |
| docs/spec/LMX_semantics.ru.md:341 | «Глубина указателя и ранг Array — независимые произвольные конечные величины; язык не имеет фиксированного предела.» | наш | 2026-12-23 |
| docs/spec/TYPE_DECLARATION_FORMS.md:153 | «Pointer depth and Array rank are limited by available resources.» | наш | 2026-12-23 |
| html/LMX_semantics.en.md:3081 | «An address is a root-to-cell sequence of nonnegative integers. Neither branch depth nor index size has a language-defined finite maximum; an implementation checks real resource limits instead of overflowing its representation.» (про адреса WorldWideMix, не про Array) | книга | 2026-12-23 |

Тексты 340 и 153 одного смысла в живой спецификации, и они говорят одно: предела нет, ограничивают ресурсы.

## 2. Формулы размера, зависящие от `size_t`

| файл:строка | формула (дословно или код) | чей текст | дата |
|---|---|---|---|
| docs/spec/ARRAY_STORAGE.en.md:227 | «All axis lengths explicitly specified … Constructing the value allocates storage for the product of the lengths.» | наш | 2026-12-23 |
| docs/spec/ARRAY_STORAGE.en.md:316–321 | «One unconstrained axis can be derived by exact division by the positive product of all other known extents; for rank one this is simply length.» | наш | 2026-12-23 |
| docs/spec/ARRAY_STORAGE.en.md:691–693 | «With one or more unspecified axes and a positive known product, the count must be exactly divisible by that product.» | наш | 2026-12-23 |
| docs/spec/ARRAY_STORAGE.en.md:697 | «Check integer products/offsets without wraparound and publish one flat Array …» | наш | 2026-12-23 |
| docs/spec/ARRAY_STORAGE.en.md:370 | «`size_t` remains the size/length type; equality of its own width with `LMX_POINTER_SIZE` is not required.» | наш | 2026-12-23 |
| docs/spec/L1_spec_en.md:39 | «`size_t` is used for sizes and lengths and need not have the same width.» | наш | 2026-12-23 |
| html/LMX_semantics.en.md:2011 | «Its reserve is proportional to the written axes without a prescribed multiplier.» (резерв динамического массива) | книга | 2026-12-23 |

Код (kernel-3, значения формул):
- `lmx-dev/kernel-3/kernel/arrays.lm2:45` — `if: factor > (cast: (size_t) -1) / extent@` → `return: 1` (произведение известных осей не переполняет);
- `arrays.lm2:108`, `:137`, `:221` — `item_size = 0U || capacity > (cast: (size_t) -1) / item_size` (ёмкость × размер элемента);
- `arrays.lm2:213–214` — рост `if: old_capacity <= (cast: (size_t) -1) / 2U && new_capacity < old_capacity * 2U` → `new_capacity := old_capacity * 2U` (удвоение);
- `arrays.lm2:216–218` — `new_capacity > (cast: (size_t) -1) - padding` (выравнивание к произведению);
- `arrays.lm2:187–189` — `length(item) % product` и деление на произведение (выводимая ось);
- `lmx-dev/kernel-3/kernel/admission.lm2:341` — `known > (cast: (size_t) -1) / extent` → refusal (произведение при допуске);
- `admission.lm2:345–347` — `count != known` и `count % known != 0U` (точная делимость);
- `array_commit.lm2:65` — `length(into) > (cast: (size_t) -1) / width`;
- `arena.lm2:63–64` — `maximum :size_t (cast: (size_t) -1)`; `count > maximum - extra` → `return: 0`.

Тот же набор в `lmx-dev/old/kernel-2/kernel/`:
- `admission.lm2:230–232` — `if: extent != 0U && known > (cast: (size_t) -1) / extent` → `return: 1`; `known := known * extent`;
- `arrays.lm2:43–45` — `factor > (cast: (size_t) -1) / \extent`;
- `arrays.lm2:106`, `:135`, `:212–213`, `:216–219` — те же проверки ёмкости и роста;
- `array_commit.lm2:63`, `array_snapshot.lm2:68`, `arena.lm2:74`.

`lmx-dev/old/bootstrap/runtime.py:100` — `if (!alignment || bytes > SIZE_MAX - alignment - prefix) lm_fail("record size overflow");`; `runtime.py:114` — `if (capacity > SIZE_MAX - offsetof(LmChunk, bytes)) lm_fail("arena size overflow");`. Загрузчик удалён 22 декабря; его формулы выше в kernel-3 не дублируются буквально, но `arena.lm2:63–64` делает ту же проверку.

## 3. Таблица проверок

| проверка | было в старом ядре (kernel-2) | есть в документах сейчас | есть в kernel-3 | есть тест | что пропало |
|---|---|---|---|---|---|
| Предел числа осей (ранг) | нет (поиск по `rank`, `axes`, `depth` с числом — пусто) | да: LMX_semantics.en.md:340, TYPE_DECLARATION_FORMS.md:153 — «предела нет» | нет (ни одного предела ранга) | нет | ничего: предела и раньше не было |
| Предел глубины указателя | нет | да: :340 | нет; есть только предел кадра `interpreter.lm2:1615` (`depth >= 250`) и `walk.lm2:1683` (`reads_depth >= 64U`), к рангу не относятся | нет | ничего |
| Произведение осей не переполняет | да: `admission.lm2:230–232`, `arrays.lm2:43–45` | да по смыслу: ARRAY_STORAGE.en.md:697 «without wraparound» | да: `admission.lm2:341`, `arrays.lm2:45` | нет прямого теста; `extents.lm2` (сумма, переполняющая extent) — только как ожидаемый ответ | ничего |
| Произведение есть точное число (fixed storage) | да (arrays) | да: ARRAY_STORAGE.en.md:227 | да: `arrays.lm2` | да: `tests/arrays.lm2` (фиксированный тип) | ничего |
| Выводимая ось: точное деление | да | да: ARRAY_STORAGE.en.md:316–321, 691–693 | да: `arrays.lm2:187–189`, `admission.lm2:345–347` | да: `tests/arrays.lm2` (zero_type, unknown_type) | ничего |
| Ёмкость × размер элемента не переполняет | да: `arrays.lm2:106, 135, 219` | нет (молчит) | да: `arrays.lm2:108, 137, 221` | нет прямого | ничего в коде; в документах не записано |
| Рост ёмкости удвоением с защитой | да: `arrays.lm2:212–213` | нет; книга говорит «без заранее заданного множителя» (html:2011) | да: `arrays.lm2:214` | нет | расхождение: код удваивает, книга не задаёт множитель (это не пропажа, а несогласованность) |
| Число записей (граф, коллекции) × `sizeof(@)` не переполняет | да: `graph.lm2:10, 64`, `collection.lm2:595`, `post.lm2:248`, `executor_mail.lm2:190`, `translation_map.lm2:95, 143`, `translation_worker.lm2:65`, `binding*.lm2` | нет | да: `graph.lm2:12, 65`, `collection.lm2:640`, `post.lm2:239`, `service.lm2:62`, `executor_mail.lm2:192` | нет | пропали проверки трансляционных карт и связывания (`translation_map`, `translation_worker`, `binding`, `binding_control`) — вместе с теми путями, а не из-за формулы |
| Квадрат: `length(square) <= (size_t)-1 / sizeof(...)` | да: `extent.lm2:85` | нет | нет файла `extent.lm2` в kernel-3 | нет | **пропало**: защита длины квадратной группы в extent не перенесена в kernel-3 |
| Маркер «размер неизвестен» `(size_t)-1` | да | не записан | да: `admission.lm2:168–256` (как значение-отказ, не проверка) | нет | не проверка, а сентинел; переименован в тот же смысл |
| Размер `size_t` — отдельно от ширины указателя | — | да: ARRAY_STORAGE.en.md:370; L1_spec_en.md:39 | — | — | ничего |

## 4. Что пропало (итог)

1. **Защита длины квадратной группы** (`extent.lm2:85`) — в kernel-3 её нет, потому что нет `extent.lm2`; в документах правила нет.
2. **Проверки карт трансляции и связывания** (`translation_map.lm2:95, 143`, `translation_worker.lm2:65`, `binding.lm2:374, 2672`, `binding_control.lm2:43`) — пропали вместе с путями, которые их использовали; формула размера в документах не записана, поэтому её нельзя вернуть по тексту.
3. **Предел числа осей** никогда не был записан ни в коде, ни в документах: в документах записано обратное («предела нет»).

Что проверить тестом (в kernel-3 тестов на эти формулы не найдено): переполнение произведения осей (`arrays.lm2:45`, `admission.lm2:341`), переполнение ёмкости (`arrays.lm2:108`), защита `sizeof(@)` для графа (`graph.lm2:12`).

## 5. История и что не проверено

- `git log -G` по документам и книге (фоновый поиск, закончился без ошибки): `SIZE_MAX` и `size_t) -1` встречаются в коммитах `3afdd2331` (удаление загрузчика и прежних деревьев), `2787720cd` (redisign 5), `09c0bfbeb`, `335d46a37`, `d7480280e`, `7f0be9364` — в коде, не в документах. Слова о пределе осей в документах по этим коммитам не нашлись: совпадения `maximum (rank|axes|number)` и `axes.*limit` в `html` и `docs/spec` при повторной проверке оказались шумом.
- Поэтому в документах формула предела осей и `size_t` не терялась по истории; терялась только кодовая проверка (квадратная группа, карты трансляции).
- Не проверено: `lmx-dev/redesign/`, `design/`, `provenance/`, `dev/k3-actors/`, `docs/tasks` построчно; тестов старого ядра не искал.
