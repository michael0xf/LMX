# Последовательности

Последовательности — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb и STC.

[Все группы операторов](../operators.ru.md)

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_klib.lmx) |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stc.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stc.lmx) |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | [Каталог](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx) |

## Стандартные методы

### Преобразование последовательностей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\filter`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L35) | `filter(items, accepts)` | Сохранить элементы, принятые предикатом, в исходном порядке и профиле хранения. |
| [`seq\foldl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L64) | `foldl(items, seed, step)` | Последовательно накапливать результат слева направо, начиная с заданного значения. |
| [`seq\groupBy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L234) | `groupBy(items, keyOf, sameKey)` | Сгруппировать элементы по ключам, сохранив порядок групп и элементов. По умолчанию: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\map`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L14) | `map(items, transform)` | Применить метод к каждому элементу по порядку и собрать результаты. |
| [`seq\scanl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L139) | `scanl(items, seed, step)` | Вернуть начальное значение и все промежуточные результаты накопления слева направо. |
| [`seq\transpose`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L192) | `transpose(rows)` | Транспонировать прямоугольную структуру строк. |
| [`seq\traverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L166) | `traverse(items, next)` | Собрать присутствующие результаты Maybe; остановиться при первом отсутствии. |
| [`seq\zip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L89) | `zip(first, second)` | Составить пары соответствующих элементов до конца более короткой последовательности. |
| [`seq\zipWith`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L112) | `zipWith(first, second, combine)` | Применить бинарный метод к соответствующим элементам двух последовательностей. |

### Значения и продолжения

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\bind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L98) (Array) | `bind(input, next)` | Применить метод к элементам и объединить полученные последовательности на один уровень. |
| [`seq\list`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L89) | `list(values)` | Создать поверхностную копию последовательности в массиве ссылок. |

### Поиск, сравнение и повтор

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\findFirst`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx#L10) | `findFirst(items, accepts)` | Вернуть Maybe с первым элементом, принятым предикатом. |

### Сортировка и уникальные значения

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\sort`](../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx#L16) | `sort(items, compare)` | Создать устойчиво отсортированную последовательность по заданному сравнению. |
| [`seq\unique`](../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx#L79) | `unique(items, same)` | Сохранить первые вхождения различных значений в исходном порядке. По умолчанию: `same` — `0`. |

### Разбиение, накопление и множества

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\adjoin`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L512) | `adjoin(items, value, same)` | Добавить значение в начало нового массива, если его ещё нет в источнике. По умолчанию: `same` — `0`. |
| [`seq\chunks`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L170) | `chunks(items, size, strict)` | Разделить последовательность на неперекрывающиеся части заданного размера. По умолчанию: `strict` — `0`. |
| [`seq\collect`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L476) | `collect(next, limit)` | Собирать значения производителя до Stop или заданного предела. По умолчанию: `limit` — `-1`. |
| [`seq\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L411) | `cycle(items, count, rejectNegative)` | Повторить последовательность заданное конечное число раз. По умолчанию: `rejectNegative` — `0`. |
| [`seq\difference`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L552) | `difference(first, second, same)` | Сохранить уникальные значения первого источника, отсутствующие во втором. По умолчанию: `same` — `0`. |
| [`seq\drop`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L42) | `drop(items, count)` | Создать суффикс после указанного количества элементов. |
| [`seq\dropWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L80) | `dropWhile(items, accepts)` | Вернуть суффикс начиная с первого отвергнутого предикатом элемента. |
| [`seq\enumerate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L118) | `enumerate(items, start)` | Сопоставить элементам последовательные индексы, начиная с указанного числа. По умолчанию: `start` — `0`. |
| [`seq\filterMap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L293) | `filterMap(items, transform)` | Преобразовать элементы в Maybe и собрать присутствующие значения. |
| [`seq\findMap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L299) | `findMap(items, transform)` | Вернуть первый присутствующий результат преобразования в Maybe. |
| [`seq\foldr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L246) | `foldr(items, seed, step)` | Накапливать результат справа налево, передавая шагу элемент и аккумулятор. |
| [`seq\groupAdjacent`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L354) | `groupAdjacent(items, keyOf, sameKey)` | Объединить соседние элементы с одинаковым ключом. По умолчанию: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\includes`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L502) | `includes(items, value, same)` | Проверить присутствие значения по выбранному сравнению. По умолчанию: `same` — `0`. |
| [`seq\intersection`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L549) | `intersection(first, second, same)` | Сохранить уникальные значения первого источника, встречающиеся во втором. По умолчанию: `same` — `0`. |
| [`seq\intersperse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L184) | `intersperse(items, separator)` | Вставить заданный разделитель между соседними элементами. |
| [`seq\isSubset`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L565) | `isSubset(first, second, same)` | Проверить, встречается ли каждое различное значение первого источника во втором. По умолчанию: `same` — `0`. |
| [`seq\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L212) (Array) | `join(parts, separator)` | Объединить части последовательности с заданным разделителем. |
| [`seq\mapAccumL`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L339) | `mapAccumL(items, seed, step)` | Преобразовать элементы слева направо, передавая состояние между шагами. |
| [`seq\mapAccumR`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L342) | `mapAccumR(items, seed, step)` | Преобразовать элементы справа налево, сохранив выходы на исходных позициях. |
| [`seq\mapWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L296) | `mapWhile(items, transform)` | Преобразовывать элементы в Maybe до первого отсутствующего результата. |
| [`seq\partition`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L94) | `partition(items, accepts)` | Разделить элементы на две устойчивые группы по результату предиката. |
| [`seq\replicate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L393) | `replicate(value, count)` | Создать заданное число копий готовой записи значения; ссылки сохраняют общую цель. |
| [`seq\scanr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L249) | `scanr(items, seed, step)` | Вернуть результаты накопления справа налево, включая начальное значение в конце. |
| [`seq\span`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L84) | `span(items, accepts)` | За один проход предиката получить принимаемый префикс и оставшийся суффикс. |
| [`seq\splitAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L45) | `splitAt(items, count)` | Разделить последовательность в одной проверенной позиции и вернуть обе части. |
| [`seq\starmap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L427) | `starmap(rows, operation)` | Использовать каждую строку как набор аргументов одного вызова метода. |
| [`seq\symmetricDifference`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L555) | `symmetricDifference(first, second, same)` | Собрать значения, присутствующие только в одном из двух источников. По умолчанию: `same` — `0`. |
| [`seq\take`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L39) | `take(items, count)` | Создать префикс указанной длины, ограниченной длиной источника. |
| [`seq\takeWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L76) | `takeWhile(items, accepts)` | Взять наибольший начальный фрагмент, принимаемый предикатом. |
| [`seq\union`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L546) | `union(first, second, same)` | Собрать уникальные значения первого, затем второго источника. По умолчанию: `same` — `0`. |
| [`seq\unzip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L225) | `unzip(pairs)` | Разделить последовательность пар на две последовательности. |
| [`seq\windows`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L143) | `windows(items, width, step, partial)` | Получить окна заданной ширины и шага; partial разрешает последнее неполное окно. По умолчанию: `width` — `2`, `step` — `1`, `partial` — `0`. |
| [`seq\zipLongest`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L448) | `zipLongest(first, second, fill)` | Соединить последовательности до большей длины, дополняя отсутствующие элементы заданным значением. |

### Обработка значений и полей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\findField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L194) | `findField(source, label, occurrence)` | Вернуть Maybe с указанным вхождением именованного поля. |
| [`seq\getField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L223) | `getField(source, label, occurrence)` | Получить запись указанного вхождения поля; отсутствие даёт FxIndex. |
| [`seq\hasField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L215) | `hasField(source, label, occurrence)` | Проверить наличие указанного вхождения именованного поля. |

### Заполнение массива

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\fill`](../../docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx#L6) | `fill(target, value)` | Записать заданное значение во все элементы существующего массива, сохранив его длину и идентичность. |

### Последние элементы

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\last`](../../docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx#L6) | `last(items, count)` | Создать массив из последних min(count, length) элементов в исходном порядке. |

### Двоичный поиск

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\lowerBound`](../../docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx#L7) | `lowerBound(items, needle, less)` | Двоичным поиском найти первый элемент, для которого less(element, needle) ложно. |

### Профили последовательностей и текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L53) (profile) | `format(value, profile, arguments)` | Преобразовать значение в представление по явно выбранному профилю. `arguments` по умолчанию — пустая группа `()`. |
| [`seq\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L63) (profile) | `parse(source, profile, arguments)` | Разобрать источник по явно выбранному профилю и его контракту результата. `arguments` по умолчанию — пустая группа `()`. |
| [`seq\range`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L18) (profile) | `range(start, stop, step, profile)` | Построить диапазон по профилю, задающему тип массива, порядок, проверку и шаг. |

### Диапазоны, срезы и поиск

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\all`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L189) | `all(items, accepts)` | Проверять элементы по порядку до первого ложного результата. |
| [`seq\any`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L167) | `any(items, accepts)` | Проверять элементы по порядку до первого истинного результата. |
| [`seq\compress`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L133) | `compress(source, mask)` | Выбрать элементы по логической маске той же длины. |
| [`seq\concat`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L84) | `concat(parts)` | Объединить последовательности на один уровень. |
| [`seq\count`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L233) | `count(items, accepts)` | Посчитать элементы, принятые предикатом. |
| [`seq\index`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L211) | `index(items, accepts)` | Вернуть Maybe с индексом первого принятого предикатом элемента. |
| [`seq\range`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L10) | `range(start, stop, step)` | Построить полуоткрытый диапазон с заданными началом, концом и шагом. По умолчанию: `step` — `1`. |
| [`seq\reverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L68) | `reverse(source)` | Создать контейнер с обратным порядком элементов, сохранив адреса целей ссылок. |
| [`seq\slice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L52) | `slice(source, begin, end)` | Создать проверенный полуоткрытый срез с исходным профилем хранения. |

### Изменение диапазонов

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\append`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L94) | `append(target, values)` | Добавить значения в конец и вернуть ту же цель. |
| [`seq\deleteAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L116) | `deleteAt(target, begin, end)` | Удалить указанный диапазон и вернуть ту же цель. |
| [`seq\insert`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L106) | `insert(target, position, values)` | Вставить значения в указанную позицию и вернуть ту же цель. |
| [`seq\replaceRange`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L14) | `replaceRange(target, begin, end, values)` | Заменить диапазон с безопасной обработкой перекрытия и вернуть ту же цель. |
| [`seq\splice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L77) | `splice(target, begin, end, values)` | Заменить диапазон и вернуть удалённые элементы в отдельном поверхностном контейнере. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Строковые последовательности](seq--strings.ru.md) | 110 |
| [Буферы и потоковые блоки](seq--buffers.ru.md) | 55 |
| [Размеры, память и операции контейнеров](seq--utilities.ru.md) | 94 |

## Содержание

- [Массивы, таблицы и свойства](#purpose-arrays)
- [Хеш-таблицы и множества](#purpose-hash)
- [Очереди, списки и пул ресурсов](#purpose-queues)
- [Сортировка и поиск](#purpose-sorting)
- [Разбор выражений и преобразования](#purpose-expressions)
- [Случайные и статистические последовательности](#purpose-statistical)

<a id="purpose-arrays"></a>
## Массивы, таблицы и свойства

- [`seq\SDL_ClearProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4743) — Удалить свойство из группы свойств.
- [`seq\SDL_CopyProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4779) — Скопировать группу свойств.
- [`seq\SDL_CreateProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4807) — Создать группу свойств.
- [`seq\SDL_DestroyProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4869) — Уничтожить группу свойств.
- [`seq\SDL_EnumerateProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4912) — Перечислить свойства в группе.
- [`seq\SDL_GetBooleanProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5054) — Получить булево свойство из группы.
- [`seq\SDL_GetFloatProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5110) — Получить свойство с плавающей точкой из группы.
- [`seq\SDL_GetGlobalProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5168) — Получить глобальные свойства SDL.
- [`seq\SDL_GetNumberProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5246) — Получить числовое свойство из группы.
- [`seq\SDL_GetPointerProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5258) — Получить свойство-указатель из группы.
- [`seq\SDL_GetPropertyType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5267) — Получить тип свойства в группе.
- [`seq\SDL_HasProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5454)
- [`seq\SDL_LockProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5578) — Заблокировать группу свойств.
- [`seq\SDL_UnlockProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6101) — Разблокировать группу свойств.
- [`seq\apr_array_append`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L255) — Создать новый массив, добавив один массив в конец другого.
- [`seq\apr_array_cat`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L256) — Соединить два массива.
- [`seq\apr_array_clear`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L257) — Удалить все элементы массива.
- [`seq\apr_array_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L258) — Скопировать весь массив.
- [`seq\apr_array_copy_hdr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L259) — Скопировать заголовки массива, отложив копирование элементов до последующего `push` или `arraycat`.
- [`seq\apr_array_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L260)
- [`seq\apr_array_pop`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L261) — Удалить элемент из массива, используемого как стек: первым вошёл — последним вышел.
- [`seq\apr_array_push`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L263) — Добавить элемент в массив, используемый как стек: первым вошёл — последним вышел.
- [`seq\apr_is_empty_array`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L460) — Проверить, пуст ли массив: равен `NULL` или не содержит элементов.
- [`seq\apr_is_empty_table`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L461) — Проверить, пуста ли таблица: равна `NULL` или не содержит элементов.
- [`seq\apr_table_add`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L770) — Добавить данные в таблицу независимо от наличия элемента с тем же ключом.
- [`seq\apr_table_addn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L771) — Добавить данные в таблицу независимо от наличия элемента с тем же ключом.
- [`seq\apr_table_clear`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L772) — Удалить все элементы таблицы.
- [`seq\apr_table_clone`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L773) — Создать новую таблицу с глубокой копией содержимого указанной таблицы.
- [`seq\apr_table_compress`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L774) — Удалить избыточные записи таблицы, перезаписав или объединив дубликаты.
- [`seq\apr_table_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L775) — Создать новую таблицу и скопировать в неё другую таблицу.
- [`seq\apr_table_do`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L776) — Обойти таблицу, вызвав указанную функцию один раз для каждого элемента.
- [`seq\apr_table_elts`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L778) — Получить элементы таблицы.
- [`seq\apr_table_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L779) — Получить значение по указанному ключу из таблицы.
- [`seq\apr_table_getm`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L780) — Получить значения по указанному ключу из таблицы.
- [`seq\apr_table_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L781) — Создать новую таблицу.
- [`seq\apr_table_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L782) — Добавить данные в таблицу, объединив значение с уже сохранёнными данными.
- [`seq\apr_table_mergen`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L783) — Добавить данные в таблицу, объединив значение с уже сохранёнными данными.
- [`seq\apr_table_overlap`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L784) — Добавить элементы таблицы `b` в `a`: объединить значения при `APR_OVERLAP_TABLES_MERGE`, сохранить дубликаты при `APR_OVERLAP_TABLES_ADD`, иначе заменить значения совпадающих ключей.
- [`seq\apr_table_overlay`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L785) — Объединить две таблицы в новую.
- [`seq\apr_table_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L786) — Добавить пару ключ–значение в таблицу.
- [`seq\apr_table_setn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L787) — Добавить пару ключ–значение в таблицу.
- [`seq\apr_table_unset`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L788) — Удалить данные из таблицы.
- [`seq\apr_table_vdo`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L789) — Обойти таблицу, вызвав указанную функцию один раз для каждого элемента.

<a id="purpose-hash"></a>
## Хеш-таблицы и множества

- [`seq\SDL_SetBooleanProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5896) — Задать булево свойство в группе.
- [`seq\SDL_SetFloatProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5909) — Задать свойство с плавающей точкой в группе.
- [`seq\SDL_SetNumberProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5947) — Задать целочисленное свойство в группе.
- [`seq\SDL_SetPointerProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5949) — Задать свойство-указатель в группе.
- [`seq\SDL_SetPointerPropertyWithCleanup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5950) — Задать свойство-указатель в группе и функцию очистки, вызываемую при удалении свойства.
- [`seq\SDL_SetStringProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5965) — Задать строковое свойство в группе.
- [`seq\apr_bucket_file_set_buf_size`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L188) — Задать размер буфера чтения bucket типа `FILE` при выключенном отображении памяти; по умолчанию `APR_BUCKET_BUFF_SIZE`.
- [`seq\apr_hash_clear`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L438) — Удалить все пары ключ–значение из хеш-таблицы.
- [`seq\apr_hash_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L439) — Скопировать хеш-таблицу.
- [`seq\apr_hash_count`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L440) — Получить число пар ключ–значение в хеш-таблице.
- [`seq\apr_hash_do`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L441) — Обойти хеш-таблицу, вызвав указанную функцию один раз для каждого элемента.
- [`seq\apr_hash_first`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L443) — Начать обход записей хеш-таблицы.
- [`seq\apr_hash_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L444) — Найти значение по ключу в хеш-таблице.
- [`seq\apr_hash_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L445) — Создать хеш-таблицу.
- [`seq\apr_hash_make_custom`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L446) — Создать хеш-таблицу с пользовательской хеш-функцией.
- [`seq\apr_hash_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L447) — Объединить две хеш-таблицы в новую.
- [`seq\apr_hash_next`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L448) — Продолжить обход записей хеш-таблицы.
- [`seq\apr_hash_overlay`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L449) — Объединить две хеш-таблицы в новую.
- [`seq\apr_hash_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L450) — Связать значение с ключом в хеш-таблице.
- [`seq\apr_hash_this`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L451) — Получить сведения о текущей записи из состояния обхода.
- [`seq\apr_hash_this_key`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L452) — Получить ключ текущей записи из состояния обхода.
- [`seq\apr_hash_this_key_len`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L453) — Получить длину ключа текущей записи из состояния обхода.
- [`seq\apr_hash_this_val`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L454) — Получить значение текущей записи из состояния обхода.
- [`seq\apr_hashfunc_default`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L455) — Вычислить хеш функцией по умолчанию.
- [`seq\bgzf_set_cache_size`](../../docs/core_catalog/catalog/base_klib.lmx#L221) — Задать размер кеша.
- [`seq\c_basehash_n`](../../docs/core_catalog/catalog/base_stc.lmx#L220)
- [`seq\c_hash_n`](../../docs/core_catalog/catalog/base_stc.lmx#L269)
- [`seq\c_hash_str`](../../docs/core_catalog/catalog/base_stc.lmx#L270)
- [`seq\cbits_set_all`](../../docs/core_catalog/catalog/base_stc.lmx#L323)
- [`seq\cbits_set_pattern`](../../docs/core_catalog/catalog/base_stc.lmx#L324)
- [`seq\csview_hash`](../../docs/core_catalog/catalog/base_stc.lmx#L582)
- [`seq\ke_set_default_func`](../../docs/core_catalog/catalog/base_klib.lmx#L314)
- [`seq\ke_set_int`](../../docs/core_catalog/catalog/base_klib.lmx#L315)
- [`seq\ke_set_real`](../../docs/core_catalog/catalog/base_klib.lmx#L316)
- [`seq\ke_set_real_func1`](../../docs/core_catalog/catalog/base_klib.lmx#L317)
- [`seq\ke_set_real_func2`](../../docs/core_catalog/catalog/base_klib.lmx#L318)
- [`seq\ke_set_str`](../../docs/core_catalog/catalog/base_klib.lmx#L319)
- [`seq\kh_hash_bytes`](../../docs/core_catalog/catalog/base_klib.lmx#L352)
- [`seq\kh_hash_str`](../../docs/core_catalog/catalog/base_klib.lmx#L354)
- [`seq\kh_hash_uint32`](../../docs/core_catalog/catalog/base_klib.lmx#L355)
- [`seq\kh_hash_uint64`](../../docs/core_catalog/catalog/base_klib.lmx#L356)
- [`seq\stbds_hash_bytes`](../../docs/core_catalog/catalog/base_stb.lmx#L641)
- [`seq\stbds_hash_string`](../../docs/core_catalog/catalog/base_stb.lmx#L642)
- [`seq\zsview_hash`](../../docs/core_catalog/catalog/base_stc.lmx#L671)

<a id="example-capi_3abbbeae1e474cb4"></a>
### Пример: `seq\apr_hash_count`

Подсчёт двух разных ключей после вставки alpha и beta в новую хеш-таблицу APR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_platform_extra_apr\capi_3abbbeae1e474cb4(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_ht` | `apr_hash_t` из живого пула APR с различными ключами `alpha` и `beta` и ненулевыми значениями. |

Условия примера:

- Инициализируйте APR и пул, создайте хеш-таблицу и используйте `APR_HASH_KEY_STRING` либо корректные явные длины ключей. Строки ключей и значения должны оставаться живыми.
- Вставка в хеш-таблицу APR заимствует хранилища ключа и значения; уничтожение владеющего пула освобождает таблицу. Нулевое значение означает удаление, поэтому пример использует ненулевые значения.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx)

<a id="purpose-queues"></a>
## Очереди, списки и пул ресурсов

- [`seq\apr_bucket_heap_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L192) — Создать bucket со ссылкой на память в куче.
- [`seq\apr_bucket_heap_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L193) — Установить в переданном bucket ссылку на данные в куче.
- [`seq\apr_bucket_pool_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L200) — Создать bucket со ссылкой на память, выделенную из пула.
- [`seq\apr_bucket_pool_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L201) — Установить в переданном bucket ссылку на данные в пуле.
- [`seq\apr_queue_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L347) — Создать очередь FIFO.
- [`seq\apr_queue_interrupt_all`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L348) — Прервать все потоки, ожидающие в этой очереди.
- [`seq\apr_queue_pop`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L349) — Извлечь объект из очереди, ожидая, если она пуста.
- [`seq\apr_queue_push`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L350) — Добавить объект в очередь, ожидая, если она заполнена.
- [`seq\apr_queue_size`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L351)
- [`seq\apr_queue_term`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L352) — Завершить работу очереди, отправив прерывание всем ожидающим потокам.
- [`seq\apr_queue_trypop`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L353) — Извлечь объект из очереди, немедленно вернувшись, если она пуста.
- [`seq\apr_queue_trypush`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L354) — Добавить объект в очередь, немедленно вернувшись, если она заполнена.
- [`seq\apr_reslist_acquire`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L379) — Получить ресурс из списка, при необходимости создав новый.
- [`seq\apr_reslist_acquired_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L380)
- [`seq\apr_reslist_cleanup_order_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L381) — Задать порядок очистки `reslist`.
- [`seq\apr_reslist_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L383) — Создать новый список ресурсов с заданными параметрами.
- [`seq\apr_reslist_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L384) — Уничтожить указанный список ресурсов и все ресурсы, которыми он управляет.
- [`seq\apr_reslist_invalidate`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L386) — Пометить ресурс пула как непригодный, например безвозвратно потерянное соединение с базой данных.
- [`seq\apr_reslist_maintain`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L387) — Выполнить регулярное обслуживание списка ресурсов.
- [`seq\apr_reslist_release`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L388)
- [`seq\apr_reslist_timeout_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L389) — Задать тайм-аут ожидания свободного ресурса при достижении максимального числа ресурсов.
- [`seq\kmp_alloc`](../../docs/core_catalog/catalog/base_klib.lmx#L397)
- [`seq\kmp_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L399)
- [`seq\kmp_free`](../../docs/core_catalog/catalog/base_klib.lmx#L401)
- [`seq\kmp_init`](../../docs/core_catalog/catalog/base_klib.lmx#L403)
- [`seq\kt_forpool`](../../docs/core_catalog/catalog/base_klib.lmx#L492)
- [`seq\kt_forpool_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L493)
- [`seq\kt_forpool_init`](../../docs/core_catalog/catalog/base_klib.lmx#L494)
- [`seq\ncproplistadd`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L638)
- [`seq\ncproplistaddbytes`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L639)
- [`seq\ncproplistaddx`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L641)
- [`seq\ncproplistclone`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L642)
- [`seq\ncproplistfree`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L643)
- [`seq\ncproplistget`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L644)
- [`seq\ncproplistith`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L645)
- [`seq\ncproplistnew`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L647)

<a id="purpose-sorting"></a>
## Сортировка и поиск

- [`seq\SDL_bsearch`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6207) — Выполнить двоичный поиск в отсортированном массиве.
- [`seq\SDL_bsearch_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6208) — Выполнить двоичный поиск в отсортированном массиве, передавая функции сравнения указатель `userdata`.
- [`seq\SDL_qsort`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6313)
- [`seq\SDL_qsort_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6314) — Отсортировать массив, передавая функции сравнения указатель `userdata`.
- [`seq\gb_radix_sort_u16`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L583)
- [`seq\gb_radix_sort_u32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L584)
- [`seq\gb_radix_sort_u64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L585)
- [`seq\gb_radix_sort_u8`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L586)
- [`seq\gb_sort`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L617)
- [`seq\kson_by_index`](../../docs/core_catalog/catalog/base_klib.lmx#L478)
- [`seq\kson_by_key`](../../docs/core_catalog/catalog/base_klib.lmx#L479)
- [`seq\kson_by_path`](../../docs/core_catalog/catalog/base_klib.lmx#L480)
- [`seq\kson_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L481)
- [`seq\kson_format`](../../docs/core_catalog/catalog/base_klib.lmx#L482)
- [`seq\kson_parse`](../../docs/core_catalog/catalog/base_klib.lmx#L484)
- [`seq\lmx_ea_bsearch`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L45)
- [`seq\lmx_ea_heapsort`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L53)
- [`seq\lmx_ea_heapsort_r`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L54)
- [`seq\lmx_ea_qsort`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L93)
- [`seq\lmx_ea_qsort_r`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L94)

<a id="purpose-expressions"></a>
## Разбор выражений и преобразования

- [`seq\cco_make_timer_sec`](../../docs/core_catalog/catalog/base_stc.lmx#L350)
- [`seq\kbi_DNAcount64`](../../docs/core_catalog/catalog/base_klib.lmx#L284)
- [`seq\kbi_popcount64`](../../docs/core_catalog/catalog/base_klib.lmx#L285)
- [`seq\ke_core_sstq`](../../docs/core_catalog/catalog/base_klib.lmx#L305) — Вычислить собственные значения и векторы трёхдиагональной матрицы.
- [`seq\ke_core_strq`](../../docs/core_catalog/catalog/base_klib.lmx#L306) — Преобразовать вещественную симметричную матрицу в трёхдиагональную.
- [`seq\ke_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L307)
- [`seq\ke_eigen_sd`](../../docs/core_catalog/catalog/base_klib.lmx#L308) — Вычислить собственные значения и векторы плотной симметричной матрицы.
- [`seq\ke_eval`](../../docs/core_catalog/catalog/base_klib.lmx#L309)
- [`seq\ke_eval_int`](../../docs/core_catalog/catalog/base_klib.lmx#L310)
- [`seq\ke_eval_real`](../../docs/core_catalog/catalog/base_klib.lmx#L311)
- [`seq\ke_parse`](../../docs/core_catalog/catalog/base_klib.lmx#L312)
- [`seq\ke_print`](../../docs/core_catalog/catalog/base_klib.lmx#L313)
- [`seq\ke_unset`](../../docs/core_catalog/catalog/base_klib.lmx#L320)
- [`seq\kurl_buflen`](../../docs/core_catalog/catalog/base_klib.lmx#L496)
- [`seq\kurl_close`](../../docs/core_catalog/catalog/base_klib.lmx#L497)
- [`seq\kurl_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L498)
- [`seq\kurl_dopen`](../../docs/core_catalog/catalog/base_klib.lmx#L499)
- [`seq\kurl_eof`](../../docs/core_catalog/catalog/base_klib.lmx#L500)
- [`seq\kurl_error`](../../docs/core_catalog/catalog/base_klib.lmx#L501)
- [`seq\kurl_fileno`](../../docs/core_catalog/catalog/base_klib.lmx#L502)
- [`seq\kurl_init`](../../docs/core_catalog/catalog/base_klib.lmx#L503)
- [`seq\kurl_open`](../../docs/core_catalog/catalog/base_klib.lmx#L504)
- [`seq\kurl_read`](../../docs/core_catalog/catalog/base_klib.lmx#L505)
- [`seq\kurl_seek`](../../docs/core_catalog/catalog/base_klib.lmx#L506)
- [`seq\kurl_tell`](../../docs/core_catalog/catalog/base_klib.lmx#L507)

<a id="purpose-statistical"></a>
## Случайные и статистические последовательности

- [`seq\calloc2`](../../docs/core_catalog/catalog/base_klib.lmx#L224)
- [`seq\crand32_from`](../../docs/core_catalog/catalog/base_stc.lmx#L379)
- [`seq\crand32_make_uniform`](../../docs/core_catalog/catalog/base_stc.lmx#L380)
- [`seq\crand32_real`](../../docs/core_catalog/catalog/base_stc.lmx#L381)
- [`seq\crand32_real_r`](../../docs/core_catalog/catalog/base_stc.lmx#L382)
- [`seq\crand32_seed`](../../docs/core_catalog/catalog/base_stc.lmx#L383)
- [`seq\crand32_seed_r`](../../docs/core_catalog/catalog/base_stc.lmx#L384)
- [`seq\crand32_uint`](../../docs/core_catalog/catalog/base_stc.lmx#L385)
- [`seq\crand32_uint_r`](../../docs/core_catalog/catalog/base_stc.lmx#L386)
- [`seq\crand32_uniform`](../../docs/core_catalog/catalog/base_stc.lmx#L387)
- [`seq\crand32_uniform_r`](../../docs/core_catalog/catalog/base_stc.lmx#L388)
- [`seq\crand64_from`](../../docs/core_catalog/catalog/base_stc.lmx#L389)
- [`seq\crand64_make_uniform`](../../docs/core_catalog/catalog/base_stc.lmx#L390)
- [`seq\crand64_normal`](../../docs/core_catalog/catalog/base_stc.lmx#L391)
- [`seq\crand64_normal_r`](../../docs/core_catalog/catalog/base_stc.lmx#L392)
- [`seq\crand64_real`](../../docs/core_catalog/catalog/base_stc.lmx#L393)
- [`seq\crand64_real_r`](../../docs/core_catalog/catalog/base_stc.lmx#L394)
- [`seq\crand64_seed`](../../docs/core_catalog/catalog/base_stc.lmx#L395)
- [`seq\crand64_seed_r`](../../docs/core_catalog/catalog/base_stc.lmx#L396)
- [`seq\crand64_uint`](../../docs/core_catalog/catalog/base_stc.lmx#L397)
- [`seq\crand64_uint_r`](../../docs/core_catalog/catalog/base_stc.lmx#L398)
- [`seq\crand64_uniform`](../../docs/core_catalog/catalog/base_stc.lmx#L399)
- [`seq\crand64_uniform_r`](../../docs/core_catalog/catalog/base_stc.lmx#L400)
- [`seq\hmm_Q`](../../docs/core_catalog/catalog/base_klib.lmx#L225)
- [`seq\hmm_Q0`](../../docs/core_catalog/catalog/base_klib.lmx#L226)
- [`seq\hmm_Viterbi`](../../docs/core_catalog/catalog/base_klib.lmx#L227)
- [`seq\hmm_add_expect`](../../docs/core_catalog/catalog/base_klib.lmx#L228)
- [`seq\hmm_backward`](../../docs/core_catalog/catalog/base_klib.lmx#L229)
- [`seq\hmm_delete_data`](../../docs/core_catalog/catalog/base_klib.lmx#L230)
- [`seq\hmm_delete_exp`](../../docs/core_catalog/catalog/base_klib.lmx#L231)
- [`seq\hmm_delete_par`](../../docs/core_catalog/catalog/base_klib.lmx#L232)
- [`seq\hmm_expect`](../../docs/core_catalog/catalog/base_klib.lmx#L233)
- [`seq\hmm_forward`](../../docs/core_catalog/catalog/base_klib.lmx#L234)
- [`seq\hmm_lk`](../../docs/core_catalog/catalog/base_klib.lmx#L235)
- [`seq\hmm_new_data`](../../docs/core_catalog/catalog/base_klib.lmx#L236)
- [`seq\hmm_new_exp`](../../docs/core_catalog/catalog/base_klib.lmx#L237)
- [`seq\hmm_new_par`](../../docs/core_catalog/catalog/base_klib.lmx#L238)
- [`seq\hmm_post_decode`](../../docs/core_catalog/catalog/base_klib.lmx#L239)
- [`seq\hmm_post_state`](../../docs/core_catalog/catalog/base_klib.lmx#L240)
- [`seq\hmm_pre_backward`](../../docs/core_catalog/catalog/base_klib.lmx#L241)
- [`seq\hmm_simulate`](../../docs/core_catalog/catalog/base_klib.lmx#L242)
- [`seq\kr_drand_r`](../../docs/core_catalog/catalog/base_klib.lmx#L432)
- [`seq\kr_rand_r`](../../docs/core_catalog/catalog/base_klib.lmx#L434)
- [`seq\kr_srand_r`](../../docs/core_catalog/catalog/base_klib.lmx#L436)
- [`seq\stbds_rand_seed`](../../docs/core_catalog/catalog/base_stb.lmx#L691)

<a id="base-array-access"></a>
## Индексирование, срезы и broadcasting

| Запись | Действие |
| --- | --- |
| `array[i]`, `array[i][j]` | Выбрать элемент по индексам массива. |
| `array[start:stop:step]` | Выбрать срез; конечная граница не включается. |
| `slice .: values` | Присваивание срезу с broadcasting. |

При `destination := source` массив сохраняет свой дескриптор, а элементы копируются в его хранилище. При broadcasting оси правой части выравниваются справа: соответствующий размер должен совпадать с размером назначения или равняться 1.

```lmx
ScalarFill:
    return: @
    run:
        throws: copy(@`.:`\throws) copy(@slice\throws) copy(@`:=`\throws) ReceiverIndex
        []int: values [3 4 5]
        values[:] .: [7]
        values[1] := 8
        return: values
```

`ScalarFill\run()` возвращает `[7 8 7]`. [Исходный пример](../../docs/spec/examples/assignment_forms/005_scalar_fill.lm3).

[Массивы](../LMX_semantics.ru.md#arrays) · [Срезы](../../docs/spec/TERNARY_AND_SLICES.ru.md#slice-values)

[Все группы операторов](../operators.ru.md)
