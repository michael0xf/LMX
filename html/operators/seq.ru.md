# Последовательности

Последовательности — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb и STC.

[Все группы операторов](../operators.ru.md)

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stc.lm3) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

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

Динамические массивы хранят элементы по индексам; таблицы свойств SDL — именованные типизированные значения. У контейнера сохраняются собственные правила выделения памяти и владения элементами.

- `seq\SDL_ClearProperty` — Удалить свойство из группы свойств.
- `seq\SDL_CopyProperties` — Скопировать группу свойств.
- `seq\SDL_CreateProperties` — Создать группу свойств.
- `seq\SDL_DestroyProperties` — Уничтожить группу свойств.
- `seq\SDL_EnumerateProperties` — Перечислить свойства в группе.
- `seq\SDL_GetBooleanProperty` — Получить булево свойство из группы.
- `seq\SDL_GetFloatProperty` — Получить свойство с плавающей точкой из группы.
- `seq\SDL_GetGlobalProperties` — Получить глобальные свойства SDL.
- `seq\SDL_GetNumberProperty` — Получить числовое свойство из группы.
- `seq\SDL_GetPointerProperty` — Получить свойство-указатель из группы.
- `seq\SDL_GetPropertyType` — Получить тип свойства в группе.
- `seq\SDL_HasProperty`
- `seq\SDL_LockProperties` — Заблокировать группу свойств.
- `seq\SDL_UnlockProperties` — Разблокировать группу свойств.
- `seq\apr_array_append` — Создать новый массив, добавив один массив в конец другого.
- `seq\apr_array_cat` — Соединить два массива.
- `seq\apr_array_clear` — Удалить все элементы массива.
- `seq\apr_array_copy` — Скопировать весь массив.
- `seq\apr_array_copy_hdr` — Скопировать заголовки массива, отложив копирование элементов до последующего `push` или `arraycat`.
- `seq\apr_array_make`
- `seq\apr_array_pop` — Удалить элемент из массива, используемого как стек: первым вошёл — последним вышел.
- `seq\apr_array_push` — Добавить элемент в массив, используемый как стек: первым вошёл — последним вышел.
- `seq\apr_is_empty_array` — Проверить, пуст ли массив: равен `NULL` или не содержит элементов.
- `seq\apr_is_empty_table` — Проверить, пуста ли таблица: равна `NULL` или не содержит элементов.
- `seq\apr_table_add` — Добавить данные в таблицу независимо от наличия элемента с тем же ключом.
- `seq\apr_table_addn` — Добавить данные в таблицу независимо от наличия элемента с тем же ключом.
- `seq\apr_table_clear` — Удалить все элементы таблицы.
- `seq\apr_table_clone` — Создать новую таблицу с глубокой копией содержимого указанной таблицы.
- `seq\apr_table_compress` — Удалить избыточные записи таблицы, перезаписав или объединив дубликаты.
- `seq\apr_table_copy` — Создать новую таблицу и скопировать в неё другую таблицу.
- `seq\apr_table_do` — Обойти таблицу, вызвав указанную функцию один раз для каждого элемента.
- `seq\apr_table_elts` — Получить элементы таблицы.
- `seq\apr_table_get` — Получить значение по указанному ключу из таблицы.
- `seq\apr_table_getm` — Получить значения по указанному ключу из таблицы.
- `seq\apr_table_make` — Создать новую таблицу.
- `seq\apr_table_merge` — Добавить данные в таблицу, объединив значение с уже сохранёнными данными.
- `seq\apr_table_mergen` — Добавить данные в таблицу, объединив значение с уже сохранёнными данными.
- `seq\apr_table_overlap` — Добавить элементы таблицы `b` в `a`: объединить значения при `APR_OVERLAP_TABLES_MERGE`, сохранить дубликаты при `APR_OVERLAP_TABLES_ADD`, иначе заменить значения совпадающих ключей.
- `seq\apr_table_overlay` — Объединить две таблицы в новую.
- `seq\apr_table_set` — Добавить пару ключ–значение в таблицу.
- `seq\apr_table_setn` — Добавить пару ключ–значение в таблицу.
- `seq\apr_table_unset` — Удалить данные из таблицы.
- `seq\apr_table_vdo` — Обойти таблицу, вызвав указанную функцию один раз для каждого элемента.

<a id="purpose-hash"></a>
## Хеш-таблицы и множества

Хеш-таблица связывает ключи со значениями. APR поддерживает обход и объединение таблиц; SDL setters задают значения свойств и при необходимости обработчик их освобождения.

- `seq\SDL_SetBooleanProperty` — Задать булево свойство в группе.
- `seq\SDL_SetFloatProperty` — Задать свойство с плавающей точкой в группе.
- `seq\SDL_SetNumberProperty` — Задать целочисленное свойство в группе.
- `seq\SDL_SetPointerProperty` — Задать свойство-указатель в группе.
- `seq\SDL_SetPointerPropertyWithCleanup` — Задать свойство-указатель в группе и функцию очистки, вызываемую при удалении свойства.
- `seq\SDL_SetStringProperty` — Задать строковое свойство в группе.
- `seq\apr_bucket_file_set_buf_size` — Задать размер буфера чтения bucket типа `FILE` при выключенном отображении памяти; по умолчанию `APR_BUCKET_BUFF_SIZE`.
- `seq\apr_hash_clear` — Удалить все пары ключ–значение из хеш-таблицы.
- `seq\apr_hash_copy` — Скопировать хеш-таблицу.
- `seq\apr_hash_count` — Получить число пар ключ–значение в хеш-таблице.
- `seq\apr_hash_do` — Обойти хеш-таблицу, вызвав указанную функцию один раз для каждого элемента.
- `seq\apr_hash_first` — Начать обход записей хеш-таблицы.
- `seq\apr_hash_get` — Найти значение по ключу в хеш-таблице.
- `seq\apr_hash_make` — Создать хеш-таблицу.
- `seq\apr_hash_make_custom` — Создать хеш-таблицу с пользовательской хеш-функцией.
- `seq\apr_hash_merge` — Объединить две хеш-таблицы в новую.
- `seq\apr_hash_next` — Продолжить обход записей хеш-таблицы.
- `seq\apr_hash_overlay` — Объединить две хеш-таблицы в новую.
- `seq\apr_hash_set` — Связать значение с ключом в хеш-таблице.
- `seq\apr_hash_this` — Получить сведения о текущей записи из состояния обхода.
- `seq\apr_hash_this_key` — Получить ключ текущей записи из состояния обхода.
- `seq\apr_hash_this_key_len` — Получить длину ключа текущей записи из состояния обхода.
- `seq\apr_hash_this_val` — Получить значение текущей записи из состояния обхода.
- `seq\apr_hashfunc_default` — Вычислить хеш функцией по умолчанию.
- `seq\bgzf_set_cache_size` — Задать размер кеша.
- `seq\c_basehash_n`
- `seq\c_hash_n`
- `seq\c_hash_str`
- `seq\cbits_set_all`
- `seq\cbits_set_pattern`
- `seq\csview_hash`
- `seq\ke_set_default_func`
- `seq\ke_set_int`
- `seq\ke_set_real`
- `seq\ke_set_real_func1`
- `seq\ke_set_real_func2`
- `seq\ke_set_str`
- `seq\kh_hash_bytes`
- `seq\kh_hash_str`
- `seq\kh_hash_uint32`
- `seq\kh_hash_uint64`
- `seq\stbds_hash_bytes`
- `seq\stbds_hash_string`
- `seq\zsview_hash`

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

[Пример на LMX](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx#L62)

<a id="purpose-queues"></a>
## Очереди, списки и пул ресурсов

Очередь передаёт элементы между производителем и потребителем. Блокирующие и пробные операции различаются ожиданием; bucket-объекты отдельно описывают блоки памяти или потоковых данных.

- `seq\apr_bucket_heap_create` — Создать bucket со ссылкой на память в куче.
- `seq\apr_bucket_heap_make` — Установить в переданном bucket ссылку на данные в куче.
- `seq\apr_bucket_pool_create` — Создать bucket со ссылкой на память, выделенную из пула.
- `seq\apr_bucket_pool_make` — Установить в переданном bucket ссылку на данные в пуле.
- `seq\apr_queue_create` — Создать очередь FIFO.
- `seq\apr_queue_interrupt_all` — Прервать все потоки, ожидающие в этой очереди.
- `seq\apr_queue_pop` — Извлечь объект из очереди, ожидая, если она пуста.
- `seq\apr_queue_push` — Добавить объект в очередь, ожидая, если она заполнена.
- `seq\apr_queue_size`
- `seq\apr_queue_term` — Завершить работу очереди, отправив прерывание всем ожидающим потокам.
- `seq\apr_queue_trypop` — Извлечь объект из очереди, немедленно вернувшись, если она пуста.
- `seq\apr_queue_trypush` — Добавить объект в очередь, немедленно вернувшись, если она заполнена.
- `seq\apr_reslist_acquire` — Получить ресурс из списка, при необходимости создав новый.
- `seq\apr_reslist_acquired_count`
- `seq\apr_reslist_cleanup_order_set` — Задать порядок очистки `reslist`.
- `seq\apr_reslist_create` — Создать новый список ресурсов с заданными параметрами.
- `seq\apr_reslist_destroy` — Уничтожить указанный список ресурсов и все ресурсы, которыми он управляет.
- `seq\apr_reslist_invalidate` — Пометить ресурс пула как непригодный, например безвозвратно потерянное соединение с базой данных.
- `seq\apr_reslist_maintain` — Выполнить регулярное обслуживание списка ресурсов.
- `seq\apr_reslist_release`
- `seq\apr_reslist_timeout_set` — Задать тайм-аут ожидания свободного ресурса при достижении максимального числа ресурсов.
- `seq\kmp_alloc`
- `seq\kmp_destroy`
- `seq\kmp_free`
- `seq\kmp_init`
- `seq\kt_forpool`
- `seq\kt_forpool_destroy`
- `seq\kt_forpool_init`
- `seq\ncproplistadd`
- `seq\ncproplistaddbytes`
- `seq\ncproplistaddx`
- `seq\ncproplistclone`
- `seq\ncproplistfree`
- `seq\ncproplistget`
- `seq\ncproplistith`
- `seq\ncproplistnew`

<a id="purpose-sorting"></a>
## Сортировка и поиск

Сортировка задаёт порядок элементов через сравнение или разряды ключа. Двоичный поиск используют с уже упорядоченными данными и тем же правилом сравнения.

- `seq\SDL_bsearch` — Выполнить двоичный поиск в отсортированном массиве.
- `seq\SDL_bsearch_r` — Выполнить двоичный поиск в отсортированном массиве, передавая функции сравнения указатель `userdata`.
- `seq\SDL_qsort`
- `seq\SDL_qsort_r` — Отсортировать массив, передавая функции сравнения указатель `userdata`.
- `seq\gb_radix_sort_u16`
- `seq\gb_radix_sort_u32`
- `seq\gb_radix_sort_u64`
- `seq\gb_radix_sort_u8`
- `seq\gb_sort`
- `seq\kson_by_index`
- `seq\kson_by_key`
- `seq\kson_by_path`
- `seq\kson_destroy`
- `seq\kson_format`
- `seq\kson_parse`
- `seq\lmx_ea_bsearch`
- `seq\lmx_ea_heapsort`
- `seq\lmx_ea_heapsort_r`
- `seq\lmx_ea_qsort`
- `seq\lmx_ea_qsort_r`

<a id="purpose-expressions"></a>
## Разбор выражений и преобразования

Численные помощники вычисляют выражения, собственные значения и статистики битовых представлений. Их состояния и входные массивы относятся к конкретному алгоритму, отдельно от стандартных методов seq.

- `seq\cco_make_timer_sec`
- `seq\kbi_DNAcount64`
- `seq\kbi_popcount64`
- `seq\ke_core_sstq` — Вычислить собственные значения и векторы трёхдиагональной матрицы.
- `seq\ke_core_strq` — Преобразовать вещественную симметричную матрицу в трёхдиагональную.
- `seq\ke_destroy`
- `seq\ke_eigen_sd` — Вычислить собственные значения и векторы плотной симметричной матрицы.
- `seq\ke_eval`
- `seq\ke_eval_int`
- `seq\ke_eval_real`
- `seq\ke_parse`
- `seq\ke_print`
- `seq\ke_unset`
- `seq\kurl_buflen`
- `seq\kurl_close`
- `seq\kurl_destroy`
- `seq\kurl_dopen`
- `seq\kurl_eof`
- `seq\kurl_error`
- `seq\kurl_fileno`
- `seq\kurl_init`
- `seq\kurl_open`
- `seq\kurl_read`
- `seq\kurl_seek`
- `seq\kurl_tell`

<a id="purpose-statistical"></a>
## Случайные и статистические последовательности

Генераторы сохраняют состояние между выборками, распределения преобразуют случайные значения, а HMM-методы работают с параметрами модели. Для воспроизводимого примера задают начальное состояние явно.

- `seq\calloc2`
- `seq\crand32_from`
- `seq\crand32_make_uniform`
- `seq\crand32_real`
- `seq\crand32_real_r`
- `seq\crand32_seed`
- `seq\crand32_seed_r`
- `seq\crand32_uint`
- `seq\crand32_uint_r`
- `seq\crand32_uniform`
- `seq\crand32_uniform_r`
- `seq\crand64_from`
- `seq\crand64_make_uniform`
- `seq\crand64_normal`
- `seq\crand64_normal_r`
- `seq\crand64_real`
- `seq\crand64_real_r`
- `seq\crand64_seed`
- `seq\crand64_seed_r`
- `seq\crand64_uint`
- `seq\crand64_uint_r`
- `seq\crand64_uniform`
- `seq\crand64_uniform_r`
- `seq\hmm_Q`
- `seq\hmm_Q0`
- `seq\hmm_Viterbi`
- `seq\hmm_add_expect`
- `seq\hmm_backward`
- `seq\hmm_delete_data`
- `seq\hmm_delete_exp`
- `seq\hmm_delete_par`
- `seq\hmm_expect`
- `seq\hmm_forward`
- `seq\hmm_lk`
- `seq\hmm_new_data`
- `seq\hmm_new_exp`
- `seq\hmm_new_par`
- `seq\hmm_post_decode`
- `seq\hmm_post_state`
- `seq\hmm_pre_backward`
- `seq\hmm_simulate`
- `seq\kr_drand_r`
- `seq\kr_rand_r`
- `seq\kr_srand_r`
- `seq\stbds_rand_seed`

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
