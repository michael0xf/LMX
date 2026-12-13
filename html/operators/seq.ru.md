# Последовательности

Последовательности — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb и STC.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_klib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2548) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5585) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5825) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2310) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2402) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L12) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L830) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5100) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4913) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

## Стандартные методы

<a id="map-many"></a>
### Преобразование последовательностей

`map` применяет метод к каждому элементу одной последовательности. Если нужно обрабатывать элементы попарно, `zipWith` берёт их из двух последовательностей. Для любого числа последовательностей служит `mapMany`. Все три метода идут по порядку до конца самой короткой последовательности.

Допустим, для каждой позиции заказа известны цена единицы товара, количество и скидка на всю позицию. Чтобы получить стоимость каждой позиции, передадим три списка в том же порядке, в каком объявлены входы метода `amount`.

```lmx
OrderLine:
    int: price quantity discount
    return: int
    amount:
        return: price * quantity - discount

Order:
    return: @
    totals:
        throws: copy(@seq\mapMany\throws)
        []int:
            prices := [10 20 30]
            quantities := [2 3]
            discounts := [1 4 9]
        return: seq\mapMany((prices; quantities; discounts), @OrderLine\amount)
```

[Пример на LMX](../../docs/spec/examples/sequences/map_many.lm3) · [`seq\mapMany`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L50)

Сначала `amount` получает `10`, `2` и `1`. Стоимость первой позиции составляет `10 × 2 − 1 = 19`. Для второй получаем `20 × 3 − 4 = 56`. Третьего количества нет, поэтому `Order\totals()` возвращает две записи со значениями `19` и `56`.

Если один из списков пуст, результат тоже пуст. Если не передать ни одного списка, `mapMany` сообщит об ошибке `FxArity`. Вложенный список внутри одного источника передаётся методу целиком.

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\filter`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L80) | `filter(items, accepts)` | Сохранить элементы, принятые предикатом, в исходном порядке и профиле хранения. |
| [`seq\foldl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L108) | `foldl(items, seed, step)` | Последовательно накапливать результат слева направо, начиная с заданного значения. |
| [`seq\groupBy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L259) | `groupBy(items, keyOf, sameKey)` | Сгруппировать элементы по ключам, сохранив порядок групп и элементов. По умолчанию: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\map`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L68) | `map(items, transform)` | Применить метод к каждому элементу по порядку и собрать результаты. |
| [`seq\mapMany`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L50) | `mapMany(sources, transform)` | Передать методу по одному элементу из каждого источника и собрать результаты. |
| [`seq\scanl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L167) | `scanl(items, seed, step)` | Вернуть начальное значение и все промежуточные результаты накопления слева направо. |
| [`seq\transpose`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L218) | `transpose(rows)` | Транспонировать прямоугольную структуру строк. |
| [`seq\traverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L193) | `traverse(items, next)` | Собрать присутствующие результаты Maybe; остановиться при первом отсутствии. |
| [`seq\zip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L132) | `zip(first, second)` | Составить пары соответствующих элементов до конца более короткой последовательности. |
| [`seq\zipWith`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L154) | `zipWith(first, second, combine)` | Применить бинарный метод к соответствующим элементам двух последовательностей. |

### Значения и продолжения

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\bind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L91) (Array) | `bind(input, next)` | Применить метод к элементам и объединить полученные последовательности на один уровень. |
| [`seq\list`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L83) | `list(values)` | Создать поверхностную копию последовательности в массиве ссылок. |

### Поиск, сравнение и повтор

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\findFirst`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx#L9) | `findFirst(items, accepts)` | Вернуть Maybe с первым элементом, принятым предикатом. |

### Сортировка и уникальные значения

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\sort`](../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx#L15) | `sort(items, compare)` | Создать устойчиво отсортированную последовательность по заданному сравнению. |
| [`seq\unique`](../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx#L77) | `unique(items, same)` | Сохранить первые вхождения различных значений в исходном порядке. По умолчанию: `same` — `0`. |

### Разбиение, накопление и множества

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\adjoin`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L487) | `adjoin(items, value, same)` | Добавить значение в начало нового массива, если его ещё нет в источнике. По умолчанию: `same` — `0`. |
| [`seq\chunks`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L161) | `chunks(items, size, strict)` | Разделить последовательность на неперекрывающиеся части заданного размера. По умолчанию: `strict` — `0`. |
| [`seq\collect`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L453) | `collect(next, limit)` | Собирать значения производителя до Stop или заданного предела. По умолчанию: `limit` — `-1`. |
| [`seq\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L391) | `cycle(items, count, rejectNegative)` | Повторить последовательность заданное конечное число раз. По умолчанию: `rejectNegative` — `0`. |
| [`seq\difference`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L525) | `difference(first, second, same)` | Сохранить уникальные значения первого источника, отсутствующие во втором. По умолчанию: `same` — `0`. |
| [`seq\drop`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L39) | `drop(items, count)` | Создать суффикс после указанного количества элементов. |
| [`seq\dropWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L75) | `dropWhile(items, accepts)` | Вернуть суффикс начиная с первого отвергнутого предикатом элемента. |
| [`seq\enumerate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L111) | `enumerate(items, start)` | Сопоставить элементам последовательные индексы, начиная с указанного числа. По умолчанию: `start` — `0`. |
| [`seq\filterMap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L278) | `filterMap(items, transform)` | Преобразовать элементы в Maybe и собрать присутствующие значения. |
| [`seq\findMap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L284) | `findMap(items, transform)` | Вернуть первый присутствующий результат преобразования в Maybe. |
| [`seq\foldr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L233) | `foldr(items, seed, step)` | Накапливать результат справа налево, передавая шагу элемент и аккумулятор. |
| [`seq\groupAdjacent`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L336) | `groupAdjacent(items, keyOf, sameKey)` | Объединить соседние элементы с одинаковым ключом. По умолчанию: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\includes`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L478) | `includes(items, value, same)` | Проверить присутствие значения по выбранному сравнению. По умолчанию: `same` — `0`. |
| [`seq\intersection`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L522) | `intersection(first, second, same)` | Сохранить уникальные значения первого источника, встречающиеся во втором. По умолчанию: `same` — `0`. |
| [`seq\intersperse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L174) | `intersperse(items, separator)` | Вставить заданный разделитель между соседними элементами. |
| [`seq\isSubset`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L537) | `isSubset(first, second, same)` | Проверить, встречается ли каждое различное значение первого источника во втором. По умолчанию: `same` — `0`. |
| [`seq\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L201) (Array) | `join(parts, separator)` | Объединить части последовательности с заданным разделителем. |
| [`seq\mapAccumL`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L322) | `mapAccumL(items, seed, step)` | Преобразовать элементы слева направо, передавая состояние между шагами. |
| [`seq\mapAccumR`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L325) | `mapAccumR(items, seed, step)` | Преобразовать элементы справа налево, сохранив выходы на исходных позициях. |
| [`seq\mapWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L281) | `mapWhile(items, transform)` | Преобразовывать элементы в Maybe до первого отсутствующего результата. |
| [`seq\partition`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L88) | `partition(items, accepts)` | Разделить элементы на две устойчивые группы по результату предиката. |
| [`seq\replicate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L374) | `replicate(value, count)` | Создать заданное число копий готовой записи значения; ссылки сохраняют общую цель. |
| [`seq\scanr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L236) | `scanr(items, seed, step)` | Вернуть результаты накопления справа налево, включая начальное значение в конце. |
| [`seq\span`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L79) | `span(items, accepts)` | За один проход предиката получить принимаемый префикс и оставшийся суффикс. |
| [`seq\splitAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L42) | `splitAt(items, count)` | Разделить последовательность в одной проверенной позиции и вернуть обе части. |
| [`seq\starmap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L406) | `starmap(rows, operation)` | Использовать каждую строку как набор аргументов одного вызова метода. |
| [`seq\symmetricDifference`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L528) | `symmetricDifference(first, second, same)` | Собрать значения, присутствующие только в одном из двух источников. По умолчанию: `same` — `0`. |
| [`seq\take`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L36) | `take(items, count)` | Создать префикс указанной длины, ограниченной длиной источника. |
| [`seq\takeWhile`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L71) | `takeWhile(items, accepts)` | Взять наибольший начальный фрагмент, принимаемый предикатом. |
| [`seq\union`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L519) | `union(first, second, same)` | Собрать уникальные значения первого, затем второго источника. По умолчанию: `same` — `0`. |
| [`seq\unzip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L213) | `unzip(pairs)` | Разделить последовательность пар на две последовательности. |
| [`seq\windows`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L135) | `windows(items, width, step, partial)` | Получить окна заданной ширины и шага; partial разрешает последнее неполное окно. По умолчанию: `width` — `2`, `step` — `1`, `partial` — `0`. |
| [`seq\zipLongest`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx#L426) | `zipLongest(first, second, fill)` | Соединить последовательности до большей длины, дополняя отсутствующие элементы заданным значением. |

### Обработка значений и полей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\findField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L180) | `findField(source, label, occurrence)` | Вернуть Maybe с указанным вхождением именованного поля. |
| [`seq\getField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L209) | `getField(source, label, occurrence)` | Получить запись указанного вхождения поля; отсутствие даёт FxIndex. |
| [`seq\hasField`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L201) | `hasField(source, label, occurrence)` | Проверить наличие указанного вхождения именованного поля. |

### Заполнение массива

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\fill`](../../docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx#L5) | `fill(target, value)` | Записать заданное значение во все элементы существующего массива, сохранив его длину и идентичность. |

### Последние элементы

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\last`](../../docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx#L5) | `last(items, count)` | Создать массив из последних min(count, length) элементов в исходном порядке. |

### Двоичный поиск

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\lowerBound`](../../docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx#L6) | `lowerBound(items, needle, less)` | Двоичным поиском найти первый элемент, для которого less(element, needle) ложно. |

### Профили последовательностей и текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L50) (profile) | `format(value, profile, arguments)` | Преобразовать значение в представление по явно выбранному профилю. `arguments` по умолчанию — пустая группа `()`. |
| [`seq\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L59) (profile) | `parse(source, profile, arguments)` | Разобрать источник по явно выбранному профилю и его контракту результата. `arguments` по умолчанию — пустая группа `()`. |
| [`seq\range`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L17) (profile) | `range(start, stop, step, profile)` | Построить диапазон по профилю, задающему тип массива, порядок, проверку и шаг. |

### Диапазоны, срезы и поиск

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\all`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L182) | `all(items, accepts)` | Проверять элементы по порядку до первого ложного результата. |
| [`seq\any`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L161) | `any(items, accepts)` | Проверять элементы по порядку до первого истинного результата. |
| [`seq\compress`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L128) | `compress(source, mask)` | Выбрать элементы по логической маске той же длины. |
| [`seq\concat`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L80) | `concat(parts)` | Объединить последовательности на один уровень. |
| [`seq\count`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L224) | `count(items, accepts)` | Посчитать элементы, принятые предикатом. |
| [`seq\index`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L203) | `index(items, accepts)` | Вернуть Maybe с индексом первого принятого предикатом элемента. |
| [`seq\range`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L9) | `range(start, stop, step)` | Построить полуоткрытый диапазон с заданными началом, концом и шагом. По умолчанию: `step` — `1`. |
| [`seq\reverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L65) | `reverse(source)` | Создать контейнер с обратным порядком элементов, сохранив адреса целей ссылок. |
| [`seq\slice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx#L50) | `slice(source, begin, end)` | Создать проверенный полуоткрытый срез с исходным профилем хранения. |

### Изменение диапазонов

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\append`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L91) | `append(target, values)` | Добавить значения в конец и вернуть ту же цель. |
| [`seq\deleteAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L111) | `deleteAt(target, begin, end)` | Удалить указанный диапазон и вернуть ту же цель. |
| [`seq\insert`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L102) | `insert(target, position, values)` | Вставить значения в указанную позицию и вернуть ту же цель. |
| [`seq\replaceRange`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L13) | `replaceRange(target, begin, end, values)` | Заменить диапазон с безопасной обработкой перекрытия и вернуть ту же цель. |
| [`seq\splice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx#L75) | `splice(target, begin, end, values)` | Заменить диапазон и вернуть удалённые элементы в отдельном поверхностном контейнере. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `props`, `arr`, `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `key`, `name`, `val`, `default_value` | Ключ/имя свойства, значение и запасное значение при отсутствии ключа. В APR hash klen задаёт длину ключа; hi хранит текущую позицию итератора. |
| `p`, `src`, `dst`, `nelts`, `first`, `second`, `overlay`, `base` | Источник/назначение копирования или объединения, размеры массива и callbacks сравнения/слияния/освобождения. Pool задаёт время жизни APR-контейнера. |

- [`seq\ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L5264)

  Удалить свойство из группы свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L5264):**

  ```lm2
  seq\sdl\ClearProperty(input_props input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_properties.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-732)

  Источник: [SDL_properties.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-497) · [Адаптер LMX: seq.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5255) · [SDL_properties.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-509) · [Адаптер LMX: seq.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c164360972172d71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClearProperty](https://wiki.libsdl.org/SDL3/SDL_ClearProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5197)

  Скопируйте группу свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5197):**

  ```lm2
  seq\sdl\CopyProperties(input_src input_dst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скопируйте все свойства из одной группы свойств в другую, за исключением свойств, требующих очистки (устанавливаемых с помощью SDL_SetPointerPropertyWithCleanup()), которые копироваться не будут. Любое свойство, которое уже существует в `dst`, будет перезаписано.

  потокобезопасность: эту function можно безопасно вызывать из любого thread. Эта function одновременно блокирует mutex как для исходного, так и для целевого набора свойств.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_properties.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-251)

  Источник: [SDL_properties.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-136) · [Адаптер LMX: seq.lm2:5189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5189) · [SDL_properties.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-155) · [Адаптер LMX: seq.lm2:5189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_886bf223744e56fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CopyProperties](https://wiki.libsdl.org/SDL3/SDL_CopyProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5528)

  Создайте группу свойств.

  **Результат:** ID для новой группы свойств или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5528):**

  ```lm2
  seq\sdl\CreateProperties()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все свойства автоматически уничтожаются при вызове SDL_Quit().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyProperties

  </details>

  **Реализация C:** [SDL_properties.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-156)

  Источник: [SDL_properties.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-120) · [Адаптер LMX: seq.lm2:5521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5521) · [SDL_properties.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-134) · [Адаптер LMX: seq.lm2:5521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5521)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_904be658aca3f19d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateProperties](https://wiki.libsdl.org/SDL3/SDL_CreateProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5179)

  Уничтожить группу объектов.

  **Форма вызова [`SDL_DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5179):**

  ```lm2
  seq\sdl\DestroyProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все свойства будут удалены, и будут вызваны их function очистки, если таковые имеются.

  безопасность thread: эту function не следует вызывать, пока эти свойства заблокированы или другие thread могут устанавливать или получать значения из этих свойств.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProperties

  </details>

  **Реализация C:** [SDL_properties.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-812)

  Источник: [SDL_properties.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-548) · [Адаптер LMX: seq.lm2:5174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5174) · [SDL_properties.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-564) · [Адаптер LMX: seq.lm2:5174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d714b83cbbedec7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyProperties](https://wiki.libsdl.org/SDL3/SDL_DestroyProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5237)

  Перечислите свойства, содержащиеся в группе свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5237):**

  ```lm2
  seq\sdl\EnumerateProperties(input_props input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback вызывается для каждого свойства в группе свойств. Свойства блокируются во время перечисления.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_properties.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-754)

  Источник: [SDL_properties.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-530) · [Адаптер LMX: seq.lm2:5226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5226) · [SDL_properties.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-546) · [Адаптер LMX: seq.lm2:5226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8190e5286692f2db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EnumerateProperties](https://wiki.libsdl.org/SDL3/SDL_EnumerateProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5379)

  Получите boolean свойство из группы свойств.

  **Результат:** значение свойства или `default_value`, если оно не установлено или не является boolean свойством.

  **Форма вызова [`SDL_GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5379):**

  ```lm2
  seq\sdl\GetBooleanProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете использовать SDL_GetPropertyType(), чтобы узнать, существует ли свойство и является ли оно boolean.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPropertyType
  са: SDL_HasProperty
  са: SDL_SetBooleanProperty

  </details>

  **Реализация C:** [SDL_properties.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-688)

  Источник: [SDL_properties.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-475) · [Адаптер LMX: seq.lm2:5368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5368) · [SDL_properties.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-495) · [Адаптер LMX: seq.lm2:5368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6ee594c3da79c2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetBooleanProperty](https://wiki.libsdl.org/SDL3/SDL_GetBooleanProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5348)

  Получите свойство с плавающей запятой из группы свойств.

  **Результат:** значение свойства или `default_value`, если оно не установлено или не является свойством float.

  **Форма вызова [`SDL_GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5348):**

  ```lm2
  seq\sdl\GetFloatProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете использовать SDL_GetPropertyType(), чтобы узнать, существует ли свойство и является ли оно свойством с плавающей запятой.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPropertyType
  са: SDL_HasProperty
  са: SDL_SetFloatProperty

  </details>

  **Реализация C:** [SDL_properties.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-644)

  Источник: [SDL_properties.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-453) · [Адаптер LMX: seq.lm2:5337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5337) · [SDL_properties.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-473) · [Адаптер LMX: seq.lm2:5337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5337)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23d0705623d0841a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetFloatProperty](https://wiki.libsdl.org/SDL3/SDL_GetFloatProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L5535)

  Получите глобальные свойства SDL.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L5535):**

  ```lm2
  seq\sdl\GetGlobalProperties()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_properties.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-142)

  Источник: [SDL_properties.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:5521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5521) · [SDL_properties.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:5521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5521)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bef45b345cdc9803).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGlobalProperties](https://wiki.libsdl.org/SDL3/SDL_GetGlobalProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5288)

  Получите числовое свойство из группы свойств.

  **Результат:** значение свойства или `default_value`, если оно не установлено или не является числовым свойством.

  **Форма вызова [`SDL_GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5288):**

  ```lm2
  seq\sdl\GetNumberProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете использовать SDL_GetPropertyType(), чтобы узнать, существует ли свойство и является ли оно числовым свойством.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPropertyType
  са: SDL_HasProperty
  са: SDL_SetNumberProperty

  </details>

  **Реализация C:** [SDL_properties.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-600)

  Источник: [SDL_properties.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-431) · [Адаптер LMX: seq.lm2:5277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5277) · [SDL_properties.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-451) · [Адаптер LMX: seq.lm2:5277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49639e86b91acb45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumberProperty](https://wiki.libsdl.org/SDL3/SDL_GetNumberProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5410)

  Получите свойство pointer из группы свойств.

  **Результат:** значение свойства или `default_value`, если оно не установлено или не является свойством pointer.

  **Форма вызова [`SDL_GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5410):**

  ```lm2
  seq\sdl\GetPointerProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По соглашению имена свойств, которые SDL предоставляет object, будут начинаться с "SDL.", а имена свойств, которые SDL использует внутри, будут начинаться с "SDL.internal.". Они должны рассматриваться как доступные read-only и не должны изменяться приложениями.

  безопасность thread: эту function можно безопасно вызывать из любого thread, хотя возвращаемые данные не защищены и потенциально могут быть освобождены, если вы вызовете SDL_SetPointerProperty() или SDL_ClearProperty() для этих свойств из другого thread.
  Если вам нужно избежать этого, используйте SDL_LockProperties() и SDL_UnlockProperties().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetBooleanProperty
  са: SDL_GetFloatProperty
  са: SDL_GetNumberProperty
  са: SDL_GetPropertyType
  са: SDL_GetStringProperty
  са: SDL_HasProperty
  са: SDL_SetPointerProperty

  </details>

  **Реализация C:** [SDL_properties.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-508)

  Источник: [SDL_properties.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-374) · [Адаптер LMX: seq.lm2:5399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5399) · [SDL_properties.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-405) · [Адаптер LMX: seq.lm2:5399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_487a4063721ab5d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPointerProperty](https://wiki.libsdl.org/SDL3/SDL_GetPointerProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L5251)

  Получите type свойства в группе свойств.

  **Результат:** type свойства или SDL_PROPERTY_TYPE_INVALID, если оно не установлено.

  **Форма вызова [`SDL_GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L5251):**

  ```lm2
  seq\sdl\GetPropertyType(input_props input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasProperty

  </details>

  **Реализация C:** [SDL_properties.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-479)

  Источник: [SDL_properties.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-358) · [Адаптер LMX: seq.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5242) · [SDL_properties.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-372) · [Адаптер LMX: seq.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e00a8ba6c3d0a9cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPropertyType](https://wiki.libsdl.org/SDL3/SDL_GetPropertyType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L5272)

  Возвращает значение, существует ли свойство в группе свойств.

  **Результат:** true, если свойство существует, или false, если его нет.

  **Форма вызова [`SDL_HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L5272):**

  ```lm2
  seq\sdl\HasProperty(input_props input_name)
  ```

  <a id="worked-capi_41335ad8b39f8ea0"></a>
  **Пример на LMX · `SDL_HasProperty`**

  Сохраним ответ `HasProperty` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := seq\sdl\HasProperty(props name)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPropertyType

  </details>

  **Реализация C:** [SDL_properties.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-474)

  Источник: [SDL_properties.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-343) · [Адаптер LMX: seq.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5255) · [SDL_properties.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-356) · [Адаптер LMX: seq.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41335ad8b39f8ea0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasProperty](https://wiki.libsdl.org/SDL3/SDL_HasProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5170)

  Заблокируйте группу свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5170):**

  ```lm2
  seq\sdl\LockProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите многопоточную lock для этих свойств. Другие thread будут ждать, пытаясь заблокировать эти свойства, пока они не будут разблокированы. Свойства должны быть разблокированы до того, как они будут уничтожены.

  lock автоматически применяется при настройке отдельных свойств. Эта function необходима только в том случае, если вы хотите установить несколько свойств атомарно или хотите гарантировать, что запрашиваемые свойства не будут освобождены в другом thread.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UnlockProperties

  </details>

  **Реализация C:** [SDL_properties.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-286)

  Источник: [SDL_properties.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:5163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5163) · [SDL_properties.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-179) · [Адаптер LMX: seq.lm2:5163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5163)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adcd3ba84df2fdbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LockProperties](https://wiki.libsdl.org/SDL3/SDL_LockProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5185)

  Разблокируйте группу свойств.

  **Форма вызова [`SDL_UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5185):**

  ```lm2
  seq\sdl\UnlockProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockProperties

  </details>

  **Реализация C:** [SDL_properties.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-303)

  Источник: [SDL_properties.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-181) · [Адаптер LMX: seq.lm2:5174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5174) · [SDL_properties.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-192) · [Адаптер LMX: seq.lm2:5174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d75e0e3ad3d4acc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UnlockProperties](https://wiki.libsdl.org/SDL3/SDL_UnlockProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\array_append`](../../docs/core_catalog/bindings/seq.lm2#L340)

  Добавьте один array в конец другого, создавая при этом новый array.

  **Результат:** Новый array, содержащий данные из двух переданных array.

  **Форма вызова [`apr_array_append`](../../docs/core_catalog/bindings/seq.lm2#L340):**

  ```lm2
  seq\apr\array_append(input_p input_first input_second)
  ```

  **Реализация C:** [apr_tables.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-213)

  Источник: [apr_tables.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-199) · [Адаптер LMX: seq.lm2:330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-330) · [apr_tables.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-206) · [Адаптер LMX: seq.lm2:330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_12f730edb47f9831).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_cat`](../../docs/core_catalog/bindings/seq.lm2#L156)

  Объедините два array вместе.

  **Форма вызова [`apr_array_cat`](../../docs/core_catalog/bindings/seq.lm2#L156):**

  ```lm2
  seq\apr\array_cat(input_dst input_src)
  ```

  **Реализация C:** [apr_tables.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-143)

  Источник: [apr_tables.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-168) · [Адаптер LMX: seq.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-149) · [apr_tables.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a806ec14dcd21d8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_clear`](../../docs/core_catalog/bindings/seq.lm2#L616)

  Удалить все элементы из array. Поскольку базовое storage выделяется из пула, эта операция не освобождает memory, но доступна для повторного использования.

  **Форма вызова [`apr_array_clear`](../../docs/core_catalog/bindings/seq.lm2#L616):**

  ```lm2
  seq\apr\array_clear(input_arr)
  ```

  **Реализация C:** [apr_tables.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-93)

  Источник: [apr_tables.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-160) · [Адаптер LMX: seq.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-610) · [apr_tables.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-166) · [Адаптер LMX: seq.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-610)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d8495f5f495dc06a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_copy`](../../docs/core_catalog/bindings/seq.lm2#L298)

  Скопируйте весь array. Альтернативный метод apr_array_copy_hdr() копирует только заголовок и организует копирование элементов, если (и только если) код впоследствии выполняет push или arraycat.

  **Результат:** Точная копия переданного array

  **Форма вызова [`apr_array_copy`](../../docs/core_catalog/bindings/seq.lm2#L298):**

  ```lm2
  seq\apr\array_copy(input_p input_arr)
  ```

  **Реализация C:** [apr_tables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-168)

  Источник: [apr_tables.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-177) · [Адаптер LMX: seq.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-288) · [apr_tables.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-186) · [Адаптер LMX: seq.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-288)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6ce4f2cbf944e471).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L307)

  Скопируйте заголовки array и организуйте копирование элементов тогда и только тогда, когда код впоследствии выполняет push или arraycat. Альтернативный apr_array_copy() копирует *весь* array.

  **Результат:** Точная копия переданного array

  **Форма вызова [`apr_array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L307):**

  ```lm2
  seq\apr\array_copy_hdr(input_p input_arr)
  ```

  **Реализация C:** [apr_tables.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-199)

  Источник: [apr_tables.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-188) · [Адаптер LMX: seq.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-288) · [apr_tables.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-196) · [Адаптер LMX: seq.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-288)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f93fd254360b10e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_make`](../../docs/core_catalog/bindings/seq.lm2#L266)

  Создайте array.

  **Результат:** Новый array

  **Форма вызова [`apr_array_make`](../../docs/core_catalog/bindings/seq.lm2#L266):**

  ```lm2
  seq\apr\array_make(input_p input_nelts input_elt_size)
  ```

  **Реализация C:** [apr_tables.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-83)

  Источник: [apr_tables.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-256) · [apr_tables.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-121) · [Адаптер LMX: seq.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ec8178bedba39003).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_pop`](../../docs/core_catalog/bindings/seq.lm2#L598)

  Удалить элемент из array (в виде stack «первый вошел — последний вышел»). Если в array нет элементов, возвращается NULL.

  **Результат:** Расположение элемента в array.

  **Форма вызова [`apr_array_pop`](../../docs/core_catalog/bindings/seq.lm2#L598):**

  ```lm2
  seq\apr\array_pop(input_arr)
  ```

  **Реализация C:** [apr_tables.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-98)

  Источник: [apr_tables.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-152) · [Адаптер LMX: seq.lm2:590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-590) · [apr_tables.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-590)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_08bc17debf0c4d3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\array_push`](../../docs/core_catalog/bindings/seq.lm2#L606)

  Добавьте новый элемент в array (в виде stack «первым пришел — последним вышел»). Если в array нет свободных мест, то эта function выделит новое место для нового элемента.

  **Результат:** Местоположение нового элемента array.

  **Форма вызова [`apr_array_push`](../../docs/core_catalog/bindings/seq.lm2#L606):**

  ```lm2
  seq\apr\array_push(input_arr)
  ```

  **Реализация C:** [apr_tables.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-107)

  Источник: [apr_tables.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-590) · [apr_tables.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-131) · [Адаптер LMX: seq.lm2:590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-590)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a65f7b06606b0c65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L716)

  Определите, пуст ли array (NULL или не содержит элементов).

  **Результат:** True, если пусто, False в противном случае

  **Форма вызова [`apr_is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L716):**

  ```lm2
  seq\apr\is_empty_array(input_a)
  ```

  **Реализация C:** [apr_tables.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-78)

  Источник: [apr_tables.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-107) · [Адаптер LMX: seq.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-709) · [apr_tables.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-112) · [Адаптер LMX: seq.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-709)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_694533da2ba3c66f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L728)

  Определите, пуста ли таблица (NULL или не содержит элементов).

  **Результат:** True, если пусто, False в противном случае

  **Форма вызова [`apr_is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L728):**

  ```lm2
  seq\apr\is_empty_table(input_t)
  ```

  **Реализация C:** [apr_tables.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-395)

  Источник: [apr_tables.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-100) · [Адаптер LMX: seq.lm2:721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-721) · [apr_tables.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4a9e6d7a999572b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_add`](../../docs/core_catalog/bindings/seq.lm2#L495)

  Добавляйте данные в таблицу независимо от того, существует ли другой элемент с тем же ключом. При добавлении данных эта function создает копию ключа и значения.

  **Форма вызова [`apr_table_add`](../../docs/core_catalog/bindings/seq.lm2#L495):**

  ```lm2
  seq\apr\table_add(input_t input_key input_val)
  ```

  **Реализация C:** [apr_tables.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-790)

  Источник: [apr_tables.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-338) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486) · [apr_tables.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-347) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0b186a7aa0028107).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_addn`](../../docs/core_catalog/bindings/seq.lm2#L505)

  Добавляйте данные в таблицу независимо от того, существует ли другой элемент с тем же ключом. При добавлении данных эта function не создает копию ключа или значения, поэтому следует позаботиться о том, чтобы значения не изменились после их добавления.

  **Форма вызова [`apr_table_addn`](../../docs/core_catalog/bindings/seq.lm2#L505):**

  ```lm2
  seq\apr\table_addn(input_t input_key input_val)
  ```

  **Реализация C:** [apr_tables.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-810)

  Источник: [apr_tables.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-350) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486) · [apr_tables.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-360) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1d86e2408ff87add).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_clear`](../../docs/core_catalog/bindings/seq.lm2#L704)

  Удалить все элементы из таблицы.

  **Форма вызова [`apr_table_clear`](../../docs/core_catalog/bindings/seq.lm2#L704):**

  ```lm2
  seq\apr\table_clear(input_t)
  ```

  **Реализация C:** [apr_tables.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-465)

  Источник: [apr_tables.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-255) · [Адаптер LMX: seq.lm2:699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-699) · [apr_tables.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-259) · [Адаптер LMX: seq.lm2:699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dc7a9d5abbebe46a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_clone`](../../docs/core_catalog/bindings/seq.lm2#L408)

  Создайте новую таблицу, содержимое которой глубоко скопировано из данной таблицы. Операция глубокого копирования копирует все field и создает копии динамически выделенной memory, на которую указывают field.

  **Результат:** Передана глубокая копия таблицы

  **Форма вызова [`apr_table_clone`](../../docs/core_catalog/bindings/seq.lm2#L408):**

  ```lm2
  seq\apr\table_clone(input_p input_t)
  ```

  **Реализация C:** [apr_tables.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-434)

  Источник: [apr_tables.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-244) · [Адаптер LMX: seq.lm2:398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-398) · [apr_tables.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-252) · [Адаптер LMX: seq.lm2:398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_baf2ce631863eb23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_compress`](../../docs/core_catalog/bindings/seq.lm2#L571)

  Удалите избыточные записи в таблице, перезаписав или объединив дубликаты.

  **Форма вызова [`apr_table_compress`](../../docs/core_catalog/bindings/seq.lm2#L571):**

  ```lm2
  seq\apr\table_compress(input_t input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При объединении дубликатов два значения объединяются и разделяются string ", ".

  </details>

  **Реализация C:** [apr_tables.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-1096)

  Источник: [apr_tables.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-488) · [Адаптер LMX: seq.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-563) · [apr_tables.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-499) · [Адаптер LMX: seq.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c9b8fa503766bb28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_copy`](../../docs/core_catalog/bindings/seq.lm2#L416)

  Создайте новую таблицу и скопируйте в нее другую таблицу.

  **Результат:** Копия таблицы передана

  **Форма вызова [`apr_table_copy`](../../docs/core_catalog/bindings/seq.lm2#L416):**

  ```lm2
  seq\apr\table_copy(input_p input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: ключи таблицы и соответствующие значения не копируются

  </details>

  **Реализация C:** [apr_tables.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-412)

  Источник: [apr_tables.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-234) · [Адаптер LMX: seq.lm2:398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-398) · [apr_tables.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-241) · [Адаптер LMX: seq.lm2:398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ff482533b6a62fc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_do`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bd5e5f28cadf9be7)

  Выполните итерацию по таблице, запустив предоставленную function один раз для каждого элемента таблицы. array varargs должен представлять собой список из нуля или более (char *) ключей, за которыми следует pointer NULL. Если задано ноль ключей, function `comp` будет вызываться для каждого элемента таблицы. В противном случае function вызывается только для тех элементов, которые соответствуют указанным ключам.

  **Результат:** FALSE, если одна из итераций comp() вернула ноль; TRUE, если все итерации вернули ненулевое значение.

  **Форма вызова `apr_table_do`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вызов function `comp` возвращает ноль, итерация продолжится с использованием следующего указанного ключа, если таковой имеется.

  ... array varargs из нуля или более (char *) ключей, за которыми следует NULL.

  см.: apr_table_do_callback_fn_t @see apr_table_vdo

  </details>

  **Реализация C:** [apr_tables.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-918)

  Источник: [apr_tables.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-388) · [Описание LMX: platform_extra_apr.lmx:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-776) · [apr_tables.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-407) · [Описание LMX: platform_extra_apr.lmx:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-776)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bd5e5f28cadf9be7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_elts`](../../docs/core_catalog/bindings/seq.lm2#L739)

  Получить элементы из таблицы.

  **Результат:** array, содержащий содержимое таблицы

  **Форма вызова [`apr_table_elts`](../../docs/core_catalog/bindings/seq.lm2#L739):**

  ```lm2
  seq\apr\table_elts(input_t)
  ```

  **Реализация C:** [apr_tables.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-390)

  Источник: [apr_tables.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-93) · [Адаптер LMX: seq.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-732) · [apr_tables.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-98) · [Адаптер LMX: seq.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_23f6e39c03c5bfdf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_get`](../../docs/core_catalog/bindings/seq.lm2#L585)

  Получите значение, связанное с данным ключом, из таблицы. После этого вызова данные все еще находятся в таблице.

  **Результат:** Значение, связанное с ключом, или NULL, если ключ не существует.

  **Форма вызова [`apr_table_get`](../../docs/core_catalog/bindings/seq.lm2#L585):**

  ```lm2
  seq\apr\table_get(input_t input_key)
  ```

  **Реализация C:** [apr_tables.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-471)

  Источник: [apr_tables.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-261) · [Адаптер LMX: seq.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-576) · [apr_tables.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-268) · [Адаптер LMX: seq.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a57c5c75fb227616).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_getm`](../../docs/core_catalog/bindings/seq.lm2#L433)

  Получите значения, связанные с данным ключом, из таблицы. Если существует более одного значения, верните список значений, разделенных запятыми. После этого вызова данные все еще находятся в таблице.

  **Результат:** Значение, связанное с ключом, или NULL, если ключ не существует.

  **Форма вызова [`apr_table_getm`](../../docs/core_catalog/bindings/seq.lm2#L433):**

  ```lm2
  seq\apr\table_getm(input_p input_t input_key)
  ```

  **Реализация C:** [apr_tables.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-1280)

  Источник: [apr_tables.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-270) · [Адаптер LMX: seq.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-421) · [apr_tables.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-279) · [Адаптер LMX: seq.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_156197f95e4362cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_make`](../../docs/core_catalog/bindings/seq.lm2#L251)

  Создайте новую таблицу.

  **Результат:** Новый стол.

  **Форма вызова [`apr_table_make`](../../docs/core_catalog/bindings/seq.lm2#L251):**

  ```lm2
  seq\apr\table_make(input_p input_nelts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта таблица может хранить только текстовые данные

  </details>

  **Реализация C:** [apr_tables.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-400)

  Источник: [apr_tables.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-225) · [Адаптер LMX: seq.lm2:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-242) · [apr_tables.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-232) · [Адаптер LMX: seq.lm2:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_87a7fbc53448997b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_merge`](../../docs/core_catalog/bindings/seq.lm2#L515)

  Добавьте данные в таблицу, объединив значение с уже сохраненными данными. Слияние осуществляется путем объединения двух значений, разделенных string ", ". Если ключ не найден, то эта function действует как apr_table_add().

  **Форма вызова [`apr_table_merge`](../../docs/core_catalog/bindings/seq.lm2#L515):**

  ```lm2
  seq\apr\table_merge(input_t input_key input_val)
  ```

  **Реализация C:** [apr_tables.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-698)

  Источник: [apr_tables.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-314) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486) · [apr_tables.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-323) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_01847e0abbc1806d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L525)

  Добавьте данные в таблицу, объединив значение с уже сохраненными данными. Слияние осуществляется путем объединения двух значений, разделенных string ", ". Если ключ не найден, то эта function действует как apr_table_addn().

  **Форма вызова [`apr_table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L525):**

  ```lm2
  seq\apr\table_mergen(input_t input_key input_val)
  ```

  **Реализация C:** [apr_tables.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-735)

  Источник: [apr_tables.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-326) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486) · [apr_tables.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-335) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_97036fed819452a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L558)

  Концептуально apr_table_overlap делает это:

  **Форма вызова [`apr_table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L558):**

  ```lm2
  seq\apr\table_overlap(input_a input_b input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  apr_array_header_t *barr = apr_table_elts(b);
  apr_table_entry_t *belt = (apr_table_entry_t *)barr->elts;
  int i;

  for (i = 0; i < barr->nelts; ++i) {
  if (flags & APR_OVERLAP_TABLES_MERGE) {
  apr_table_mergen(a, belt[i].key, belt[i].val);
  }
  else if (flags & APR_OVERLAP_TABLES_ADD) {
  apr_table_addn(a, belt[i].key, belt[i].val);
  }
  else {
  apr_table_setn(a, belt[i].key, belt[i].val);
  }
  }

  За исключением того, что он более эффективен (меньше места и процессорного времени), особенно когда b имеет много элементов.

  Обратите внимание на предположения относительно ключей и значений в b — они должны находиться в предке пула a.  На практике b и a обычно принадлежат одному и тому же пулу.

  </details>

  **Реализация C:** [apr_tables.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-1233)

  Источник: [apr_tables.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-456) · [Адаптер LMX: seq.lm2:548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-548) · [apr_tables.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-485) · [Адаптер LMX: seq.lm2:548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b6d9e668c8bd83cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L448)

  Объедините две таблицы в одну новую.

  **Результат:** Новая таблица, содержащая все данные из двух переданных

  **Форма вызова [`apr_table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L448):**

  ```lm2
  seq\apr\table_overlay(input_p input_overlay input_base)
  ```

  **Реализация C:** [apr_tables.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-843)

  Источник: [apr_tables.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-363) · [Адаптер LMX: seq.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-438) · [apr_tables.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-370) · [Адаптер LMX: seq.lm2:438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-438)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3d45fa020f8cf79a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_set`](../../docs/core_catalog/bindings/seq.lm2#L534)

  Добавьте пару ключ/значение в таблицу. Если другой элемент с таким же ключом уже существует, старые данные будут перезаписаны. При добавлении данных эта function создает копию ключа и значения.

  **Форма вызова [`apr_table_set`](../../docs/core_catalog/bindings/seq.lm2#L534):**

  ```lm2
  seq\apr\table_set(input_t input_key input_val)
  ```

  **Реализация C:** [apr_tables.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-500)

  Источник: [apr_tables.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-282) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486) · [apr_tables.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-291) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_456a6b06fd8aa13f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_setn`](../../docs/core_catalog/bindings/seq.lm2#L543)

  Добавьте пару ключ/значение в таблицу. Если другой элемент с таким же ключом уже существует, старые данные будут перезаписаны.

  **Форма вызова [`apr_table_setn`](../../docs/core_catalog/bindings/seq.lm2#L543):**

  ```lm2
  seq\apr\table_setn(input_t input_key input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: при добавлении данных эта function не создает копию ключа или значения, поэтому следует позаботиться о том, чтобы значения не изменились после их добавления.

  </details>

  **Реализация C:** [apr_tables.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-572)

  Источник: [apr_tables.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-294) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486) · [apr_tables.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-304) · [Адаптер LMX: seq.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9ab1abdeab615ef7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_unset`](../../docs/core_catalog/bindings/seq.lm2#L481)

  Удалить данные из таблицы.

  **Форма вызова [`apr_table_unset`](../../docs/core_catalog/bindings/seq.lm2#L481):**

  ```lm2
  seq\apr\table_unset(input_t input_key)
  ```

  **Реализация C:** [apr_tables.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-644)

  Источник: [apr_tables.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-307) · [Адаптер LMX: seq.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-474) · [apr_tables.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-312) · [Адаптер LMX: seq.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6464c2e6aeb95325).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L469)

  Выполните итерацию по таблице, запустив предоставленную function один раз для каждого элемента таблицы. parameter `vp` varargs должен представлять собой список из нуля или более (char *) ключей, за которыми следует pointer NULL. Если задано ноль ключей, function `comp` будет вызываться для каждого элемента таблицы. В противном случае function вызывается только для тех элементов, которые соответствуют указанным ключам.

  **Результат:** FALSE, если одна из итераций comp() вернула ноль; TRUE, если все итерации вернули ненулевое значение.

  **Форма вызова [`apr_table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L469):**

  ```lm2
  seq\apr\table_vdo(input_comp input_rec input_t input_vp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вызов function `comp` возвращает ноль, итерация продолжится с использованием следующего указанного ключа, если таковой имеется.

  см.: apr_table_do_callback_fn_t @see apr_table_do

  </details>

  **Реализация C:** [apr_tables.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-961)

  Источник: [apr_tables.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-414) · [Адаптер LMX: seq.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-453) · [apr_tables.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-433) · [Адаптер LMX: seq.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_743bf60dc1c16323).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-hash"></a>
## Хеш-таблицы и множества

Хеш-таблица связывает ключи со значениями. APR поддерживает обход и объединение таблиц; SDL setters задают значения свойств и при необходимости обработчик их освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ht`, `props`, `self`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `name`, `value`, `key`, `ke`, `hi`, `klen`, `len`, `val` | Ключ/имя свойства, значение и запасное значение при отсутствии ключа. В APR hash klen задаёт длину ключа; hi хранит текущую позицию итератора. |
| `p`, `pool`, `size`, `overlay`, `base`, `hash_func`, `merger`, `cleanup` | Источник/назначение копирования или объединения, размеры массива и callbacks сравнения/слияния/освобождения. Pool задаёт время жизни APR-контейнера. |

- [`seq\SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5394)

  Установите boolean свойство в группе свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5394):**

  ```lm2
  seq\sdl\SetBooleanProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetBooleanProperty

  </details>

  **Реализация C:** [SDL_properties.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-463)

  Источник: [SDL_properties.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-326) · [Адаптер LMX: seq.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5383) · [SDL_properties.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-341) · [Адаптер LMX: seq.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5383)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d62ff2c14628e7f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetBooleanProperty](https://wiki.libsdl.org/SDL3/SDL_SetBooleanProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5363)

  Установите свойство с плавающей запятой в группе свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5363):**

  ```lm2
  seq\sdl\SetFloatProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetFloatProperty

  </details>

  **Реализация C:** [SDL_properties.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-452)

  Источник: [SDL_properties.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-309) · [Адаптер LMX: seq.lm2:5352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5352) · [SDL_properties.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-324) · [Адаптер LMX: seq.lm2:5352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5352)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f0d57304edf41b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetFloatProperty](https://wiki.libsdl.org/SDL3/SDL_SetFloatProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5303)

  Установите integer свойство в группе свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5303):**

  ```lm2
  seq\sdl\SetNumberProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumberProperty

  </details>

  **Реализация C:** [SDL_properties.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-441)

  Источник: [SDL_properties.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-292) · [Адаптер LMX: seq.lm2:5292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5292) · [SDL_properties.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-307) · [Адаптер LMX: seq.lm2:5292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_453eeb780529228d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetNumberProperty](https://wiki.libsdl.org/SDL3/SDL_SetNumberProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5425)

  Установите свойство pointer в группе свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5425):**

  ```lm2
  seq\sdl\SetPointerProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPointerProperty
  са: SDL_HasProperty
  са: SDL_SetBooleanProperty
  са: SDL_SetFloatProperty
  са: SDL_SetNumberProperty
  са: SDL_SetPointerPropertyWithCleanup
  са: SDL_SetStringProperty

  </details>

  **Реализация C:** [SDL_properties.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-381)

  Источник: [SDL_properties.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-249) · [Адаптер LMX: seq.lm2:5414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5414) · [SDL_properties.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-270) · [Адаптер LMX: seq.lm2:5414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5414)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b705258b5d0e42d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetPointerProperty](https://wiki.libsdl.org/SDL3/SDL_SetPointerProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L5447)

  Установите свойство pointer в группе свойств с помощью function очистки, которая вызывается при удалении свойства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L5447):**

  ```lm2
  seq\sdl\SetPointerPropertyWithCleanup(input_props input_name input_value input_cleanup input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function очистки также вызывается, если установка свойства по какой-либо причине не удалась.

  Для простой установки основных datatype, таких как числа, логические значения или string, вместо этого используйте SDL_SetNumberProperty, SDL_SetBooleanProperty,  или SDL_SetStringProperty, поскольку эти function будут выполнять очистку от вашего имени. Эта function предназначена только для более сложных пользовательских данных.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPointerProperty
  са: SDL_SetPointerProperty
  са: SDL_CleanupPropertyCallback

  </details>

  **Реализация C:** [SDL_properties.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-355)

  Источник: [SDL_properties.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-218) · [Адаптер LMX: seq.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5430) · [SDL_properties.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-247) · [Адаптер LMX: seq.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8f06e1bf0c2fd07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetPointerPropertyWithCleanup](https://wiki.libsdl.org/SDL3/SDL_SetPointerPropertyWithCleanup) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5332)

  Установите строковое свойство в группе свойств.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5332):**

  ```lm2
  seq\sdl\SetStringProperty(input_props input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function создает копию string; вызывающему абоненту не нужно сохранять данные после завершения этого вызова.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetStringProperty

  </details>

  **Реализация C:** [SDL_properties.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-420)

  Источник: [SDL_properties.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-272) · [Адаптер LMX: seq.lm2:5322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5322) · [SDL_properties.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-290) · [Адаптер LMX: seq.lm2:5322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46eac1d90749d2e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetStringProperty](https://wiki.libsdl.org/SDL3/SDL_SetStringProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1212)

  Установите размер buffer чтения, выделенного корзиной FILE (по умолчанию — `APR_BUCKET_BUFF_SIZE`). Отображение memory отключено.) Актуально/используется только тогда, когда отображение memory отключено (@см. apr_bucket_file_enable_mmap)

  **Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

  **Форма вызова [`apr_bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1212):**

  ```lm2
  seq\apr_util\bucket_file_set_buf_size(input_b input_size)
  ```

  **Реализация C:** [apr_buckets_file.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-199)

  Источник: [apr_buckets.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1582) · [Адаптер LMX: seq.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1202) · [apr_buckets.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1592) · [Адаптер LMX: seq.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1202)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_58719e0168f97e21).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L682)

  Очистите все пары ключ/значение в hash table.

  **Форма вызова [`apr_hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L682):**

  ```lm2
  seq\apr\hash_clear(input_ht)
  ```

  **Реализация C:** [apr_hash.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-407)

  Источник: [apr_hash.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-198) · [Адаптер LMX: seq.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-677) · [apr_hash.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-202) · [Адаптер LMX: seq.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-677)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ae0e1cb0f7483546).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L354)

  Сделать копию hash table. Делает неглубокую копию.

  **Результат:** Только что созданная hash table

  **Форма вызова [`apr_hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L354):**

  ```lm2
  seq\apr\hash_copy(input_pool input_h)
  ```

  **Реализация C:** [apr_hash.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-324)

  Источник: [apr_hash.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-345) · [apr_hash.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8040cde72831c5c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_count`](../../docs/core_catalog/bindings/seq.lm2#L673)

  Получите количество пар ключ/значение в hash table.

  **Результат:** Количество пар ключ/значение в hash table.

  **Форма вызова [`apr_hash_count`](../../docs/core_catalog/bindings/seq.lm2#L673):**

  ```lm2
  seq\apr\hash_count(input_ht)
  ```

  **Реализация C:** [apr_hash.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-402)

  Источник: [apr_hash.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-191) · [Адаптер LMX: seq.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-666) · [apr_hash.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-196) · [Адаптер LMX: seq.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3abbbeae1e474cb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_do`](../../docs/core_catalog/bindings/seq.lm2#L173)

  Выполните итерацию по hash table, запустив предоставленную function один раз для каждого элемента hash table. function `comp` будет вызываться для каждого элемента hash table.

  **Результат:** FALSE, если одна из итераций comp() вернула ноль; TRUE, если все итерации вернули ненулевое значение.

  **Форма вызова [`apr_hash_do`](../../docs/core_catalog/bindings/seq.lm2#L173):**

  ```lm2
  seq\apr\hash_do(input_comp input_rec input_ht)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_hash_do_callback_fn_t

  </details>

  **Реализация C:** [apr_hash.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-527)

  Источник: [apr_hash.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-257) · [Адаптер LMX: seq.lm2:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-161) · [apr_hash.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-269) · [Адаптер LMX: seq.lm2:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_72cffc27c1115af5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_first`](../../docs/core_catalog/bindings/seq.lm2#L283)

  Начните перебирать записи в hash table. Нет ограничений на добавление или удаление записей хеша во время итерации (хотя результаты могут быть непредсказуемыми, если только вы не удалите текущую запись), и одновременно может выполняться несколько итераций.

  **Результат:** Состояние итерации

  **Пример из документации:**

  ```c
  int sum_values(apr_pool_t *p, apr_hash_t *ht)
  {
      apr_hash_index_t *hi;
      void *val;
      int sum = 0;
      for (hi = apr_hash_first(p, ht); hi; hi = apr_hash_next(hi)) {
          apr_hash_this(hi, NULL, NULL, &val);
          sum += *(int *)val;
      }
      return sum;
  }
  ```

  **Форма вызова [`apr_hash_first`](../../docs/core_catalog/bindings/seq.lm2#L283):**

  ```lm2
  seq\apr\hash_first(input_p input_ht)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример:

  </details>

  **Реализация C:** [apr_hash.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-140)

  Источник: [apr_hash.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-121) · [Адаптер LMX: seq.lm2:271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-271) · [apr_hash.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-148) · [Адаптер LMX: seq.lm2:271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4d92d2fd83c6a60e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_get`](../../docs/core_catalog/bindings/seq.lm2#L206)

  Найдите значение, связанное с ключом, в hash table.

  **Результат:** Возвращает NULL, если ключ отсутствует.

  **Форма вызова [`apr_hash_get`](../../docs/core_catalog/bindings/seq.lm2#L206):**

  ```lm2
  seq\apr\hash_get(input_ht input_key input_klen)
  ```

  **Реализация C:** [apr_hash.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-362)

  Источник: [apr_hash.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-111) · [Адаптер LMX: seq.lm2:195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-195) · [apr_hash.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ca121922ef57bf4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_make`](../../docs/core_catalog/bindings/seq.lm2#L694)

  Создайте hash table.

  **Результат:** Только что созданная hash table

  **Форма вызова [`apr_hash_make`](../../docs/core_catalog/bindings/seq.lm2#L694):**

  ```lm2
  seq\apr\hash_make(input_pool)
  ```

  **Реализация C:** [apr_hash.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-96)

  Источник: [apr_hash.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-687) · [apr_hash.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-78) · [Адаптер LMX: seq.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_beac14c3a147531e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L237)

  Создайте hash table с собственной хеш-function.

  **Результат:** Только что созданная hash table

  **Форма вызова [`apr_hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L237):**

  ```lm2
  seq\apr\hash_make_custom(input_pool input_hash_func)
  ```

  **Реализация C:** [apr_hash.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-114)

  Источник: [apr_hash.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-80) · [Адаптер LMX: seq.lm2:228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-228) · [apr_hash.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-86) · [Адаптер LMX: seq.lm2:228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-228)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f5b411137a6b1ad1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L393)

  Объедините две hash table в одну новую hash table. Если один и тот же ключ присутствует в обеих таблицах, вызовите предоставленную function слияния, чтобы создать объединенное значение для ключа в новой таблице. Обе hash table должны использовать одну и ту же хеш-function.

  **Результат:** Новая hash table, содержащая все данные из двух переданных

  **Форма вызова [`apr_hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L393):**

  ```lm2
  seq\apr\hash_merge(input_p input_h1 input_h2 input_merger input_data)
  ```

  **Реализация C:** [apr_hash.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-421)

  Источник: [apr_hash.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-217) · [Адаптер LMX: seq.lm2:375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-375) · [apr_hash.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-231) · [Адаптер LMX: seq.lm2:375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_54ec0da7d783f923).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_next`](../../docs/core_catalog/bindings/seq.lm2#L628)

  Продолжайте перебирать записи в hash table.

  **Результат:** pointer на обновленное состояние итерации.  NULL, если записей больше нет.

  **Форма вызова [`apr_hash_next`](../../docs/core_catalog/bindings/seq.lm2#L628):**

  ```lm2
  seq\apr\hash_next(input_hi)
  ```

  **Реализация C:** [apr_hash.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-127)

  Источник: [apr_hash.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-150) · [Адаптер LMX: seq.lm2:621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-621) · [apr_hash.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-621)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ed19e17ca820ddc0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L370)

  Объедините две hash table в одну новую hash table. Значения наложенного хеша переопределяют значения базового, если оба имеют один и тот же ключ. Обе hash table должны использовать одну и ту же хеш-function.

  **Результат:** Новая hash table, содержащая все данные из двух переданных

  **Форма вызова [`apr_hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L370):**

  ```lm2
  seq\apr\hash_overlay(input_p input_overlay input_base)
  ```

  **Реализация C:** [apr_hash.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-414)

  Источник: [apr_hash.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-204) · [Адаптер LMX: seq.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-359) · [apr_hash.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-213) · [Адаптер LMX: seq.lm2:359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-359)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f9f4864d3b10d2f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_set`](../../docs/core_catalog/bindings/seq.lm2#L223)

  Свяжите значение с ключом в hash table. Если значение равно NULL, запись хеша удаляется. Ключ хранится как есть, поэтому срок его действия должен быть не меньше срока действия пула hash table.

  **Форма вызова [`apr_hash_set`](../../docs/core_catalog/bindings/seq.lm2#L223):**

  ```lm2
  seq\apr\hash_set(input_ht input_key input_klen input_val)
  ```

  **Реализация C:** [apr_hash.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-374)

  Источник: [apr_hash.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-211) · [apr_hash.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7b5b408b917fc627).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this`](../../docs/core_catalog/bindings/seq.lm2#L190)

  Получите сведения о текущей записи из состояния итерации. pointer возврата должны указывать на переменную, которой будут присвоены соответствующие данные, или они могут иметь вид NULL, если данные не представляют интереса.

  **Форма вызова [`apr_hash_this`](../../docs/core_catalog/bindings/seq.lm2#L190):**

  ```lm2
  seq\apr\hash_this(input_hi input_key input_klen input_val)
  ```

  **Реализация C:** [apr_hash.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-155)

  Источник: [apr_hash.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-178) · [apr_hash.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-167) · [Адаптер LMX: seq.lm2:178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_169e0646294fbf4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L650)

  Получите ключ текущей записи из состояния итерации.

  **Результат:** pointer на ключ

  **Форма вызова [`apr_hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L650):**

  ```lm2
  seq\apr\hash_this_key(input_hi)
  ```

  **Реализация C:** [apr_hash.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-165)

  Источник: [apr_hash.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-170) · [Адаптер LMX: seq.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-643) · [apr_hash.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-643)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_45b03df6b0cd8b54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L639)

  Получите длину ключа текущей записи из состояния итерации.

  **Результат:** Длина ключа

  **Форма вызова [`apr_hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L639):**

  ```lm2
  seq\apr\hash_this_key_len(input_hi)
  ```

  <a id="worked-capi_7c0ae68a74e0cf63"></a>
  **Пример на LMX · `apr_hash_this_key_len`**

  Соберём входные данные для `hash_this_key_len` в одном описании метода.

  ```lm2
  ReadHashThisKeyLen:
      @seq\apr\apr_hash_index_t: hi
      return: seq\apr\apr_ssize_t
      run:
          return: seq\apr\hash_this_key_len(hi)
  ```

  При вызове `run` получим значение типа `apr_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [apr_hash.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-173)

  Источник: [apr_hash.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-177) · [Адаптер LMX: seq.lm2:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-632) · [apr_hash.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-182) · [Адаптер LMX: seq.lm2:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-632)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7c0ae68a74e0cf63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L661)

  Получите значение текущей записи из состояния итерации.

  **Результат:** pointer на значение

  **Форма вызова [`apr_hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L661):**

  ```lm2
  seq\apr\hash_this_val(input_hi)
  ```

  **Реализация C:** [apr_hash.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-181)

  Источник: [apr_hash.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-184) · [Адаптер LMX: seq.lm2:654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-654) · [apr_hash.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-189) · [Адаптер LMX: seq.lm2:654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e08e2974b22f92b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L144)

  Хэш-function по умолчанию.

  **Форма вызова [`apr_hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L144):**

  ```lm2
  seq\apr\hashfunc_default(input_key input_klen)
  ```

  **Реализация C:** [apr_hash.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_hash.c&lang=ru#line-270)

  Источник: [apr_hash.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-67) · [Адаптер LMX: seq.lm2:135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-135) · [apr_hash.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_hash.h&lang=ru#line-70) · [Адаптер LMX: seq.lm2:135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-135)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d934674398779f9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L3554)

  Установите размер cache. Эффективен только при компиляции с -DBGZF_CACHE.

  **Форма вызова [`bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L3554):**

  ```lm2
  seq\klib\bgzf_set_cache_size(input_fp input_size)
  ```

  **Реализация C:** [bgzf.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-455)

  Источник: [bgzf.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3547) · [bgzf.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_c133e6ae9c5c5404).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:163 (klib: bgzf_set_cache_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3547)

- [`seq\c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L6354)

  Общие function

  **Форма вызова [`c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L6354):**

  ```lm2
  seq\stc\c_basehash_n(input_key input_len)
  ```

  **Реализация в заголовке:** [common.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-240) · [Адаптер LMX: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

  Источник: [common.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-238) · [Адаптер LMX: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346) · [common.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-240) · [Адаптер LMX: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_38783cc945abaa7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L6360)

  **Форма вызова [`c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L6360):**

  ```lm2
  seq\stc\c_hash_n(input_key input_len)
  ```

  **Реализация в заголовке:** [common.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-254) · [Адаптер LMX: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

  Источник: [common.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-254) · [Адаптер LMX: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_51fdf6d81b52c5ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L5908)

  **Форма вызова [`c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L5908):**

  ```lm2
  seq\stc\c_hash_str(input_str)
  ```

  **Реализация в заголовке:** [common.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-263) · [Адаптер LMX: seq.lm2:5903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5903)

  Источник: [common.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-263) · [Адаптер LMX: seq.lm2:5903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5903)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_df58763885a12638).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L6566)

  **Форма вызова [`cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L6566):**

  ```lm2
  seq\stc\cbits_set_all(input_self input_value)
  ```

  **Реализация в заголовке:** [cbits.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-251) · [Адаптер LMX: seq.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6560)

  Источник: [cbits.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-200) · [Адаптер LMX: seq.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6560)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_fdef4e120a886653).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6577)

  **Форма вызова [`cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6577):**

  ```lm2
  seq\stc\cbits_set_pattern(input_self input_pattern)
  ```

  **Реализация в заголовке:** [cbits.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-254) · [Адаптер LMX: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

  Источник: [cbits.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-201) · [Адаптер LMX: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_15f6c44e5086d162).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7164)

  **Форма вызова [`csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7164):**

  ```lm2
  seq\stc\csview_hash(input_self)
  ```

  **Реализация в заголовке:** [csview.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:7159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7159)

  Источник: [csview.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:7159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9ca189933ffa8260).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:58 (stc: csview_hash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:7159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7159)

- [`seq\ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L4497)

  установить математические function по умолчанию

  **Форма вызова [`ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L4497):**

  ```lm2
  seq\klib\ke_set_default_func(input_ke)
  ```

  **Реализация C:** [kexpr.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-494)

  Источник: [kexpr.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-50) · [Адаптер LMX: seq.lm2:4491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4491) · [kexpr.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:4491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_c079b72b7b7175ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L4005)

  установите для переменной integer значение и верните вхождение переменной

  **Форма вызова [`ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L4005):**

  ```lm2
  seq\klib\ke_set_int(input_ke input_var input_x)
  ```

  **Реализация C:** [kexpr.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-432)

  Источник: [kexpr.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-37) · [Адаптер LMX: seq.lm2:3995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3995) · [kexpr.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:3995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_c7f2bd29dd19f81a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3990)

  установите для переменной реальное значение и верните вхождение переменной

  **Форма вызова [`ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3990):**

  ```lm2
  seq\klib\ke_set_real(input_ke input_var input_x)
  ```

  **Реализация C:** [kexpr.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-444)

  Источник: [kexpr.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3980) · [kexpr.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_2152d7fcafceb936).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L4020)

  установить пользовательскую function

  **Форма вызова [`ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L4020):**

  ```lm2
  seq\klib\ke_set_real_func1(input_ke input_name input_func)
  ```

  **Реализация C:** [kexpr.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-472)

  Источник: [kexpr.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:4010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4010) · [kexpr.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-47) · [Адаптер LMX: seq.lm2:4010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4010)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d01f5fe0eed0132d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L4034)

  **Форма вызова [`ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L4034):**

  ```lm2
  seq\klib\ke_set_real_func2(input_ke input_name input_func)
  ```

  **Реализация C:** [kexpr.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-483)

  Источник: [kexpr.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-48) · [Адаптер LMX: seq.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_17fe4aa4dcc1f7e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3975)

  установите переменную в строковое значение и верните вхождение переменной

  **Форма вызова [`ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3975):**

  ```lm2
  seq\klib\ke_set_str(input_ke input_var input_x)
  ```

  **Реализация C:** [kexpr.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-456)

  Источник: [kexpr.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3966) · [kexpr.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_2801ef6b87b2af61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L3360)

  **Форма вызова [`kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L3360):**

  ```lm2
  seq\klib\kh_hash_bytes(input_len input_s)
  ```

  **Реализация в заголовке:** [khashl.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-474) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

  Источник: [khashl.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-474) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_c84aa7525d610f03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L2852)

  **Форма вызова [`kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L2852):**

  ```lm2
  seq\klib\kh_hash_str(input_s)
  ```

  **Реализация в заголовке:** [khashl.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-466) · [Адаптер LMX: seq.lm2:2847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2847)

  Источник: [khashl.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-466) · [Адаптер LMX: seq.lm2:2847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2847)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_fb4d44cf84051e59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L2909)

  *********************************** Общие function хеширования и равенства * *************************************

  **Форма вызова [`kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L2909):**

  ```lm2
  seq\klib\kh_hash_uint32(input_x)
  ```

  **Реализация в заголовке:** [khashl.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-448) · [Адаптер LMX: seq.lm2:2903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2903)

  Источник: [khashl.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-440) · [Адаптер LMX: seq.lm2:2903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2903) · [khashl.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-448) · [Адаптер LMX: seq.lm2:2903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2903)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_595e61d227a3a7d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L2886)

  **Форма вызова [`kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L2886):**

  ```lm2
  seq\klib\kh_hash_uint64(input_x)
  ```

  **Реализация в заголовке:** [khashl.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-457) · [Адаптер LMX: seq.lm2:2881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2881)

  Источник: [khashl.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-457) · [Адаптер LMX: seq.lm2:2881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_59fb101745a9a391).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L5691)

  это хеш-function, используемые внутри, если вы хотите их протестировать или использовать для других целей.

  **Форма вызова [`stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L5691):**

  ```lm2
  seq\stb\stbds_hash_bytes(input_p input_len input_seed)
  ```

  **Реализация в заголовке:** [stb_ds.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1173) · [Адаптер LMX: seq.lm2:5682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5682)

  Источник: [stb_ds.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-517) · [Адаптер LMX: seq.lm2:5682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5682) · [stb_ds.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-518) · [Адаптер LMX: seq.lm2:5682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5682)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6211526ca91c9657).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L5718)

  **Форма вызова [`stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L5718):**

  ```lm2
  seq\stb\stbds_hash_string(input_str input_seed)
  ```

  **Реализация в заголовке:** [stb_ds.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1072) · [Адаптер LMX: seq.lm2:5711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5711)

  Источник: [stb_ds.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-519) · [Адаптер LMX: seq.lm2:5711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5711)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_bcca1658f75dc7f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7208)

  ---- Вспомогательные function контейнера ----

  **Форма вызова [`zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7208):**

  ```lm2
  seq\stc\zsview_hash(input_self)
  ```

  **Реализация в заголовке:** [zsview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-141) · [Адаптер LMX: seq.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7202)

  Источник: [zsview.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7202) · [zsview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-141) · [Адаптер LMX: seq.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1eadc6a5e8253623).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:141 (stc: zsview_hash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-141) · [Адаптер LMX: seq.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7202)

<a id="example-capi_3abbbeae1e474cb4"></a>
### Пример на LMX · `apr_hash_count`

В хеш-таблице APR запишем значения по ключам `alpha` и `beta`. Передадим непустые указатели на значения, сохранив ключи и пул памяти.

```lm2
DictionarySize:
    @seq\apr\apr_hash_t: dictionary
    return: uint
    run:
        return: seq\apr\hash_count(dictionary)
```

Два разных ключа дают две записи. Замена значения по уже известному ключу не увеличит счётчик.

[`apr_hash_count`](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3abbbeae1e474cb4) · [Исходные данные](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2#L54) · [Проверка вызова](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2#L68)

**Практические примеры**

- [Хранить настройки в хеш-таблице пула APR](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#scenario-more_systems_apr_hash_pool)

<a id="purpose-queues"></a>
## Очереди, списки и пул ресурсов

Очередь передаёт элементы между производителем и потребителем. Блокирующие и пробные операции различаются ожиданием; bucket-объекты отдельно описывают блоки памяти или потоковых данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `reslist`, `queue`, `plist`, `list`, `b`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `data`, `resource`, `pool`, `free_func`, `datap`, `queue_capacity`, `min`, `smax` | Передаваемый элемент или ресурс, ёмкость очереди/пула и время ожидания. Con/de создают и уничтожают ресурс с переданными params. |
| `buf`, `key`, `mp`, `nbyte`, `length`, `size`, `sizep`, `p` | Буфер/пул памяти с размером, ключ/значение списка или исходный элемент клонирования. Sizep/keyp/valuep получают сведения о текущем элементе соответствующего контейнера. |

- [`seq\bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L1114)

  Создайте сегмент, ссылаясь на memory в heap. Если вызывающая сторона запрашивает копирование данных, эта function всегда выделяет 4 КБ memory, чтобы в корзину можно было добавить больше данных, не требуя другого выделения. Поэтому не все данные могут быть помещены в корзину. Если копирование не запрошено, сегмент берет на себя ответственность за free()ing memory.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L1114):**

  ```lm2
  seq\apr_util\bucket_heap_create(input_buf input_nbyte input_free_func input_list)
  ```

  **Реализация C:** [apr_buckets_heap.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=ru#line-76)

  Источник: [apr_buckets.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1416) · [Адаптер LMX: seq.lm2:1098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1098) · [apr_buckets.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1430) · [Адаптер LMX: seq.lm2:1098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1098)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bb4b1b2cbd3241ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1539)

  Сделать корзину, переданную в корзину, ссылкой на данные heap

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1539):**

  ```lm2
  seq\apr_util\bucket_heap_make(input_b input_buf input_nbyte input_free_func)
  ```

  **Реализация C:** [apr_buckets_heap.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=ru#line-43)

  Источник: [apr_buckets.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1434) · [Адаптер LMX: seq.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1525) · [apr_buckets.h:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1443) · [Адаптер LMX: seq.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_28aed4ba2b764747).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L1157)

  Создайте сегмент, ссылающийся на memory, выделенную из пула.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L1157):**

  ```lm2
  seq\apr_util\bucket_pool_create(input_buf input_length input_pool input_list)
  ```

  **Реализация C:** [apr_buckets_pool.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=ru#line-122)

  Источник: [apr_buckets.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1447) · [Адаптер LMX: seq.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1144) · [apr_buckets.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1456) · [Адаптер LMX: seq.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1144)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5238a5162854a807).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1557)

  Сделайте так, чтобы сегмент, переданный в сегменте, ссылался на данные пула

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1557):**

  ```lm2
  seq\apr_util\bucket_pool_make(input_b input_buf input_length input_pool)
  ```

  **Реализация C:** [apr_buckets_pool.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=ru#line-93)

  Источник: [apr_buckets.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1461) · [Адаптер LMX: seq.lm2:1544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1544) · [apr_buckets.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1469) · [Адаптер LMX: seq.lm2:1544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1544)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5d399f3896f3f0c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1930)

  создать queue FIFO

  **Форма вызова [`apr_queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1930):**

  ```lm2
  seq\apr_util\queue_create(input_queue input_queue_capacity input_a)
  ```

  **Реализация C:** [apr_queue.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-101)

  Источник: [apr_queue.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-49) · [Адаптер LMX: seq.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1920) · [apr_queue.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-55) · [Адаптер LMX: seq.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1920)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_878aec08cbfda9c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L2110)

  прервать все thread, блокирующиеся в этой queue.

  **Форма вызова [`apr_queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L2110):**

  ```lm2
  seq\apr_util\queue_interrupt_all(input_queue)
  ```

  **Реализация C:** [apr_queue.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-362)

  Источник: [apr_queue.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2104) · [apr_queue.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-120) · [Адаптер LMX: seq.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ccd478834ba21042).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1830)

  вытащить/получить object из queue, блокируя, если queue уже пуста

  **Результат:** APR_EINTR блокировка была прервана (повторите попытку) APR_EOF, если queue была завершена APR_SUCCESS при успешном извлечении

  **Форма вызова [`apr_queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1830):**

  ```lm2
  seq\apr_util\queue_pop(input_queue input_data)
  ```

  **Реализация C:** [apr_queue.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-261)

  Источник: [apr_queue.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-70) · [Адаптер LMX: seq.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1820) · [apr_queue.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-79) · [Адаптер LMX: seq.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1820)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cdbe1f6b87177fbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1806)

  отправить/добавить object в queue, блокируя, если queue уже заполнена

  **Результат:** APR_EINTR блокировка прервана (попробуйте еще раз) APR_EOF queue прекращена APR_SUCCESS при успешной отправке

  **Форма вызова [`apr_queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1806):**

  ```lm2
  seq\apr_util\queue_push(input_queue input_data)
  ```

  **Реализация C:** [apr_queue.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-148)

  Источник: [apr_queue.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1796) · [apr_queue.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-68) · [Адаптер LMX: seq.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1796)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1b945eb1c646749e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_size`](../../docs/core_catalog/bindings/seq.lm2#L2127)

  возвращает размер queue.

  **Результат:** размер queue

  **Форма вызова [`apr_queue_size`](../../docs/core_catalog/bindings/seq.lm2#L2127):**

  ```lm2
  seq\apr_util\queue_size(input_queue)
  ```

  <a id="worked-capi_abec617f584ee888"></a>
  **Пример на LMX · `apr_queue_size`**

  Сравним результат `queue_size` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := seq\apr_util\queue_size(queue)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: это не потокобезопасно и предназначено для отчетности/мониторинга queue.

  </details>

  **Реализация C:** [apr_queue.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-251)

  Источник: [apr_queue.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2120) · [apr_queue.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_abec617f584ee888).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_term`](../../docs/core_catalog/bindings/seq.lm2#L2116)

  завершить queue, отправив прерывание всем блокирующим thread

  **Форма вызова [`apr_queue_term`](../../docs/core_catalog/bindings/seq.lm2#L2116):**

  ```lm2
  seq\apr_util\queue_term(input_queue)
  ```

  **Реализация C:** [apr_queue.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-379)

  Источник: [apr_queue.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-122) · [Адаптер LMX: seq.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2104) · [apr_queue.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-128) · [Адаптер LMX: seq.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ac23af31f64b6cf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1839)

  вытащить/получить object в queue, немедленно вернувшись, если queue пуста

  **Результат:** APR_EINTR операция блокировки была прервана (попробуйте еще раз) APR_EAGAIN queue пуста APR_EOF queue завершена APR_SUCCESS при успешном извлечении

  **Форма вызова [`apr_queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1839):**

  ```lm2
  seq\apr_util\queue_trypop(input_queue input_data)
  ```

  **Реализация C:** [apr_queue.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-325)

  Источник: [apr_queue.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-93) · [Адаптер LMX: seq.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1820) · [apr_queue.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1820)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6a50a9805998f358).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1815)

  нажать/добавить object в queue, немедленно вернувшись, если queue заполнена

  **Результат:** APR_EINTR операция блокировки была прервана (попробуйте еще раз) APR_EAGAIN queue заполнена APR_EOF queue завершена APR_SUCCESS при успешном нажатии

  **Форма вызова [`apr_queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1815):**

  ```lm2
  seq\apr_util\queue_trypush(input_queue input_data)
  ```

  **Реализация C:** [apr_queue.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-211)

  Источник: [apr_queue.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-81) · [Адаптер LMX: seq.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1796) · [apr_queue.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1796)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1db793b2cc6401a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1901)

  Извлеките ресурс из списка, при необходимости создав новый. Если мы достигли максимального количества ресурсов, мы заблокируем их до тех пор, пока один из них не станет доступным.

  **Форма вызова [`apr_reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1901):**

  ```lm2
  seq\apr_util\reslist_acquire(input_reslist input_resource)
  ```

  **Реализация C:** [apr_reslist.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-330)

  Источник: [apr_reslist.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1892) · [apr_reslist.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1892)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7721f189dbafa6bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L2158)

  Возвращает количество невыплаченных ресурсов.

  **Форма вызова [`apr_reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L2158):**

  ```lm2
  seq\apr_util\reslist_acquired_count(input_reslist)
  ```

  **Реализация C:** [apr_reslist.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-439)

  Источник: [apr_reslist.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-138) · [Адаптер LMX: seq.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2152) · [apr_reslist.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-142) · [Адаптер LMX: seq.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2152)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4d40a2e59ee3ad70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1866)

  Установите порядок очистки списка переписок. Если используется APR_RESLIST_CLEANUP_FIRST, деструкторы будут вызываться перед уничтожением дочерних пулов пула, использованного для создания списка ресурсов. Это позволяет явно уничтожать дочерние пулы внутри деструкторов reslist.

  **Форма вызова [`apr_reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1866):**

  ```lm2
  seq\apr_util\reslist_cleanup_order_set(input_reslist input_mode)
  ```

  **Реализация C:** [apr_reslist.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-470)

  Источник: [apr_reslist.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:1856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1856) · [apr_reslist.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:1856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1856)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0c984ed69b916d02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L1960)

  Создайте новый список ресурсов со следующими parameter: Если APR был скомпилирован без поддержки thread, hmax будет автоматически установлен на 1, а значения min и smax будут принудительно установлены на 1 для любого ненулевого значения.

  **Форма вызова [`apr_reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L1960):**

  ```lm2
  seq\apr_util\reslist_create(input_reslist input_min input_smax input_hmax input_ttl input_con input_de input_params input_pool)
  ```

  **Реализация C:** [apr_reslist.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-255)

  Источник: [apr_reslist.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:1935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1935) · [apr_reslist.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:1935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1935)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ae5ebb2e4509d7b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2141)

  Уничтожить данный список ресурсов и все ресурсы, контролируемые этим списком. FIXME: Следует ли блокировать до тех пор, пока не станут доступны все ресурсы, или, может быть, просто уничтожить все свободные, или, может быть, уничтожить их, даже если они могут использоваться чем-то другим? В настоящее время она будет прервана, если есть ресурсы, которые не были освобождены, поэтому предполагается, что все ресурсы были добавлены в список до вызова этой function.

  **Форма вызова [`apr_reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2141):**

  ```lm2
  seq\apr_util\reslist_destroy(input_reslist)
  ```

  **Реализация C:** [apr_reslist.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-325)

  Источник: [apr_reslist.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-97) · [Адаптер LMX: seq.lm2:2132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2132) · [apr_reslist.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:2132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d49dd64f5abbecab).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1880)

  Сделайте недействительным ресурс в пуле – например. соединение с базой данных, которое возвращает ошибку "lost connection" и не может быть восстановлено. Используйте это вместо apr_reslist_release, если ресурс плохой.

  **Форма вызова [`apr_reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1880):**

  ```lm2
  seq\apr_util\reslist_invalidate(input_reslist input_resource)
  ```

  **Реализация C:** [apr_reslist.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-454)

  Источник: [apr_reslist.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-144) · [Адаптер LMX: seq.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1871) · [apr_reslist.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-151) · [Адаптер LMX: seq.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1871)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6a292ae0fc583572).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L2148)

  Выполните плановое обслуживание списка ресурсов. Этот вызов может создать экземпляр новых ресурсов или истечь срок действия старых ресурсов.

  **Форма вызова [`apr_reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L2148):**

  ```lm2
  seq\apr_util\reslist_maintain(input_reslist)
  ```

  **Реализация C:** [apr_reslist.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-178)

  Источник: [apr_reslist.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:2132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2132) · [apr_reslist.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-159) · [Адаптер LMX: seq.lm2:2132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_07e13cec6174dec1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1887)

  Верните ресурс обратно в список доступных ресурсов.

  **Форма вызова [`apr_reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1887):**

  ```lm2
  seq\apr_util\reslist_release(input_reslist input_resource)
  ```

  **Реализация C:** [apr_reslist.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-414)

  Источник: [apr_reslist.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-121) · [Адаптер LMX: seq.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1871) · [apr_reslist.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1871)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0c913bd736cb83e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1851)

  Установите timeout, в течение которого сбор будет ждать свободного ресурса при превышении максимального количества ресурсов.

  **Форма вызова [`apr_reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1851):**

  ```lm2
  seq\apr_util\reslist_timeout_set(input_reslist input_timeout)
  ```

  **Реализация C:** [apr_reslist.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-433)

  Источник: [apr_reslist.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-129) · [Адаптер LMX: seq.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1844) · [apr_reslist.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-135) · [Адаптер LMX: seq.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1844)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5fe60ccf3a413a16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L4314)

  **Форма вызова [`kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L4314):**

  ```lm2
  seq\klib\kmp_alloc(input_mp)
  ```

  **Реализация C:** [kmempool.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=ru#line-51)

  Источник: [kmempool.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=ru#line-10) · [Адаптер LMX: seq.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4309)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6443aff1768f9e84).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4331)

  **Форма вызова [`kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4331):**

  ```lm2
  seq\klib\kmp_destroy(input_mp)
  ```

  **Реализация C:** [kmempool.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=ru#line-42)

  Источник: [kmempool.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=ru#line-9) · [Адаптер LMX: seq.lm2:4327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4327)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e8c7a248698c2b49).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L4323)

  **Форма вызова [`kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L4323):**

  ```lm2
  seq\klib\kmp_free(input_mp input_p)
  ```

  **Реализация C:** [kmempool.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=ru#line-65)

  Источник: [kmempool.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=ru#line-11) · [Адаптер LMX: seq.lm2:4318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4318)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e12d0dc607dc2dd2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L4610)

  **Форма вызова [`kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L4610):**

  ```lm2
  seq\klib\kmp_init(input_sz)
  ```

  **Реализация C:** [kmempool.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=ru#line-37)

  Источник: [kmempool.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:4605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4605)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ac11ad4c97cc8455).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L3631)

  **Форма вызова [`kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L3631):**

  ```lm2
  seq\klib\kt_forpool(input__fp input_func input_data input_n)
  ```

  **Реализация C:** [kthread.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-158)

  Источник: [kthread.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-13) · [Адаптер LMX: seq.lm2:3620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3620)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_78ce89e770030eef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4254)

  **Форма вызова [`kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4254):**

  ```lm2
  seq\klib\kt_forpool_destroy(input__fp)
  ```

  **Реализация C:** [kthread.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-145)

  Источник: [kthread.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-12) · [Адаптер LMX: seq.lm2:4250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_747c463067d38bd6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2770)

  **Форма вызова [`kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2770):**

  ```lm2
  seq\klib\kt_forpool_init(input_n_threads)
  ```

  **Реализация C:** [kthread.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-126)

  Источник: [kthread.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-11) · [Адаптер LMX: seq.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_070b45324d58ab3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L5005)

  Вставить свойства

  **Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L5005):**

  ```lm2
  seq\netcdf\ncproplistadd(input_plist input_key input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте запись NCP_CONST в список свойств.

  </details>

  **Реализация C:** [ncproplist.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-142)

  Источник: [ncproplist.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-134) · [ncproplist.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:4994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_131c08cf61302f81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L4968)

  Вставьте instance type NCP_BYTES.

  **Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L4968):**

  ```lm2
  seq\netcdf\ncproplistaddbytes(input_plist input_key input_value input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте байтовую string в список свойств.
  Проплист берет на себя управление значением => не освобождать.

  </details>

  **Реализация C:** [ncproplist.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-171)

  Источник: [ncproplist.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-161) · [ncproplist.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-107) · [Адаптер LMX: seq.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4955)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e69dc69d7ab0bd27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L4989)

  Добавить instance сложного type

  **Результат:** >= 0 в случае успеха, < 0 в противном случае.

  **Форма вызова [`ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L4989):**

  ```lm2
  seq\netcdf\ncproplistaddx(input_plist input_key input_value input_size input_userdata input_typefcn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Самый общий случай добавления свойства.
  Значение всегда является указателем некоторой произвольной сложной structure.
  Проплист берет на себя управление значением => не освобождать.

  </details>

  **Реализация C:** [ncproplist.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-223)

  Источник: [ncproplist.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-210) · [ncproplist.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:4973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4973)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4479b77529462f0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L5036)

  клон; ключи являются копиями, а значения копируются с использованием NCPtypefcn.

  **Форма вызова [`ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L5036):**

  ```lm2
  seq\netcdf\ncproplistclone(input_src input_clone)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Клонирование с использованием NCtypefcn для копирования значений

  </details>

  **Реализация C:** [ncproplist.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-247)

  Источник: [ncproplist.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-245) · [ncproplist.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:5028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5028)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d95d211b6bf80eba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L5079)

  Освободить memory, используемую списком свойств

  **Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L5079):**

  ```lm2
  seq\netcdf\ncproplistfree(input_arg1)
  ```

  **Реализация C:** [ncproplist.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-123)

  Источник: [ncproplist.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-117) · [ncproplist.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-101) · [Адаптер LMX: seq.lm2:5072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5072)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2cbf45b1a479efe5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L5023)

  Ключ поиска и return value.

  **Результат:** ::NC_NOERR, если найден ::NC_EINVAL в противном случае; возвращает данные в datap, если !null

  NC_NOERR, если ключ найден, NC_ENOOBJECT, если ключ не найден; NC_EXXX иначе

  **Форма вызова [`ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L5023):**

  ```lm2
  seq\netcdf\ncproplistget(input_arg1 input_key input_datap input_sizep)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ поиска и return value и размер

  </details>

  **Реализация C:** [ncproplist.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-309)

  Источник: [ncproplist.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-300) · [ncproplist.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-116) · [Адаптер LMX: seq.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5010)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ee0fd6dc1ce5c0a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L5056)

  получить i-й ключ+значение

  **Результат:** NC_NOERR в случае успеха, NC_EINVAL в противном случае.

  **Форма вызова [`ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L5056):**

  ```lm2
  seq\netcdf\ncproplistith(input_arg1 input_i input_keyp input_valuep input_sizep)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить i-й ключ+значение.a

  </details>

  **Реализация C:** [ncproplist.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-343)

  Источник: [ncproplist.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-333) · [ncproplist.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:5041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5041)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_20e5392d6fbe37a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`seq\ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L5067)

  Создать, бесплатно и т. д.

  **Результат:** pointer на созданный список свойств.

  **Форма вызова [`ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L5067):**

  ```lm2
  seq\netcdf\ncproplistnew()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создать новый пустой список свойств

  </details>

  **Реализация C:** [ncproplist.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-74)

  Источник: [ncproplist.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-69) · [ncproplist.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5060)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f41262d052a68150).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-sorting"></a>
## Сортировка и поиск

Сортировка задаёт порядок элементов через сравнение или разряды ключа. Двоичный поиск используют с уже упорядоченными данными и тем же правилом сравнения.

| Аргументы | Назначение и использование |
| --- | --- |
| `base`, `count`, `size`, `compare`, `items`, `temp`, `nmemb`, `key` | Массив, число и размер элементов, рабочая память и сравнение с пользовательским контекстом. Key задаёт искомое значение для поиска в упорядоченном массиве. |

- [`seq\bsearch`](../../docs/core_catalog/bindings/seq.lm2#L5465)

  Выполните двоичный поиск в ранее отсортированном array.

  **Результат:** pointer на соответствующий элемент array или NULL, если он не найден.

  **Форма вызова [`SDL_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L5465):**

  ```lm2
  seq\sdl\bsearch(input_key input_base input_nmemb input_size input_compare)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например:

  ```c
  typedef struct {
  int key;
  const char *string;
  } data;

  int SDLCALL compare(const void *a, const void *b)
  {
  const data *A = (const data *)a;
  const data *B = (const data *)b;

  if (A->n < B->n) {
  return -1;
  } else if (B->n < A->n) {
  return 1;
  } else {
  return 0;
  }
  }

  data values[] = {
  { 1, "first" }, { 2, "second" }, { 3, "third" }
  };
  data key = { 2, NULL };

  data *result = SDL_bsearch(&key, values, SDL_arraysize(values), sizeof(values[0]), compare);
  ```

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_bsearch_r
  са: SDL_qsort

  </details>

  **Реализация C:** [SDL_qsort.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=ru#line-572)

  Источник: [SDL_stdinc.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1933) · [Адаптер LMX: seq.lm2:5452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5452) · [SDL_stdinc.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1981) · [Адаптер LMX: seq.lm2:5452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5452)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bac64a8eef051d64).

  **По теме:** [DevDocs: bsearch (связанная операция C)](https://devdocs.io/c/algorithm/bsearch) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_bsearch](https://wiki.libsdl.org/SDL3/SDL_bsearch) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L5485)

  Выполните двоичный поиск в ранее отсортированном array, передав pointer пользовательских данных в function сравнения.

  **Результат:** pointer на соответствующий элемент array или NULL, если он не найден.

  **Форма вызова [`SDL_bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L5485):**

  ```lm2
  seq\sdl\bsearch_r(input_key input_base input_nmemb input_size input_compare input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например:

  ```c
  typedef enum {
  sort_increasing,
  sort_decreasing,
  } sort_method;

  typedef struct {
  int key;
  const char *string;
  } data;

  int SDLCALL compare(const void *userdata, const void *a, const void *b)
  {
  sort_method method = (sort_method)(uintptr_t)userdata;
  const data *A = (const data *)a;
  const data *B = (const data *)b;

  if (A->key < B->key) {
  return (method == sort_increasing) ? -1 : 1;
  } else if (B->key < A->key) {
  return (method == sort_increasing) ? 1 : -1;
  } else {
  return 0;
  }
  }

  data values[] = {
  { 1, "first" }, { 2, "second" }, { 3, "third" }
  };
  data key = { 2, NULL };

  data *result = SDL_bsearch_r(&key, values, SDL_arraysize(values), sizeof(values[0]), compare, (const void *)(uintptr_t)sort_increasing);
  ```

  Не используйте среду выполнения C для такой простой function, поскольку мы хотим разрешить callback SDLCALL и пользовательские данные.
  Замена SDL: взято из публичной библиотеки C (PDCLib):
  Предоставляется разрешение на использование, изменение и/или распространение по желанию.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_bsearch
  са: SDL_qsort_r

  </details>

  **Реализация C:** [SDL_qsort.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=ru#line-547)

  Источник: [SDL_qsort.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=ru#line-544) · [SDL_stdinc.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2053) · [Адаптер LMX: seq.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5470)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e89d77f2bc56972).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_bsearch_r](https://wiki.libsdl.org/SDL3/SDL_bsearch_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\qsort`](../../docs/core_catalog/bindings/seq.lm2#L5500)

  Сортировка array.

  **Форма вызова [`SDL_qsort`](../../docs/core_catalog/bindings/seq.lm2#L5500):**

  ```lm2
  seq\sdl\qsort(input_base input_nmemb input_size input_compare)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например:

  ```c
  typedef struct {
  int key;
  const char *string;
  } data;

  int SDLCALL compare(const void *a, const void *b)
  {
  const data *A = (const data *)a;
  const data *B = (const data *)b;

  if (A->n < B->n) {
  return -1;
  } else if (B->n < A->n) {
  return 1;
  } else {
  return 0;
  }
  }

  data values[] = {
  { 3, "third" }, { 1, "first" }, { 2, "second" }
  };

  SDL_qsort(values, SDL_arraysize(values), sizeof(values[0]), compare);
  ```

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_bsearch
  са: SDL_qsort_r

  </details>

  **Реализация C:** [SDL_qsort.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=ru#line-539)

  Источник: [SDL_stdinc.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1887) · [Адаптер LMX: seq.lm2:5490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5490) · [SDL_stdinc.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1931) · [Адаптер LMX: seq.lm2:5490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5490)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a204ba3f61235ee).

  **По теме:** [DevDocs: qsort (связанная операция C)](https://devdocs.io/c/algorithm/qsort) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_qsort](https://wiki.libsdl.org/SDL3/SDL_qsort) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L5517)

  Отсортируйте array, передав pointer пользовательских данных в function сравнения.

  **Форма вызова [`SDL_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L5517):**

  ```lm2
  seq\sdl\qsort_r(input_base input_nmemb input_size input_compare input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например:

  ```c
  typedef enum {
  sort_increasing,
  sort_decreasing,
  } sort_method;

  typedef struct {
  int key;
  const char *string;
  } data;

  int SDLCALL compare(const void *userdata, const void *a, const void *b)
  {
  sort_method method = (sort_method)(uintptr_t)userdata;
  const data *A = (const data *)a;
  const data *B = (const data *)b;

  if (A->key < B->key) {
  return (method == sort_increasing) ? -1 : 1;
  } else if (B->key < A->key) {
  return (method == sort_increasing) ? 1 : -1;
  } else {
  return 0;
  }
  }

  data values[] = {
  { 3, "third" }, { 1, "first" }, { 2, "second" }
  };

  SDL_qsort_r(values, SDL_arraysize(values), sizeof(values[0]), compare, (const void *)(uintptr_t)sort_increasing);
  ```

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_bsearch_r
  са: SDL_qsort

  </details>

  **Реализация C:** [SDL_qsort.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_qsort.c&lang=ru#line-521)

  Источник: [SDL_stdinc.h:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2000) · [Адаптер LMX: seq.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5505) · [SDL_stdinc.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2051) · [Адаптер LMX: seq.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5505)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a08d2eedce8698a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_qsort_r](https://wiki.libsdl.org/SDL3/SDL_qsort_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2451)

  **Форма вызова [`gb_radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2451):**

  ```lm2
  seq\gb\radix_sort_u16(input_items input_temp input_count)
  ```

  Источник: [gb.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1331) · [Адаптер LMX: seq.lm2:2444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2444)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_499c875eab45e1ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1331 (gb: gb_radix_sort_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1331) · [Адаптер LMX: seq.lm2:2444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2444)

- [`seq\radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2463)

  **Форма вызова [`gb_radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2463):**

  ```lm2
  seq\gb\radix_sort_u32(input_items input_temp input_count)
  ```

  Источник: [gb.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1332) · [Адаптер LMX: seq.lm2:2456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2456)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_607f282d424fad30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1332 (gb: gb_radix_sort_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1332) · [Адаптер LMX: seq.lm2:2456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2456)

- [`seq\radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2475)

  **Форма вызова [`gb_radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2475):**

  ```lm2
  seq\gb\radix_sort_u64(input_items input_temp input_count)
  ```

  Источник: [gb.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1333) · [Адаптер LMX: seq.lm2:2468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2468)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_525271138957a106).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1333 (gb: gb_radix_sort_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1333) · [Адаптер LMX: seq.lm2:2468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2468)

- [`seq\radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2487)

  **Форма вызова [`gb_radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2487):**

  ```lm2
  seq\gb\radix_sort_u8(input_items input_temp input_count)
  ```

  Источник: [gb.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1330) · [Адаптер LMX: seq.lm2:2480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2480)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8c185bfe8960a726).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1330 (gb: gb_radix_sort_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1330) · [Адаптер LMX: seq.lm2:2480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2480)

- [`seq\sort`](../../docs/core_catalog/bindings/seq.lm2#L2439)

  Примечание к лучшим алгоритмам сортировки (счет): используется быстрая сортировка для больших array, а сортировка вставками для небольших.

  **Форма вызова [`gb_sort`](../../docs/core_catalog/bindings/seq.lm2#L2439):**

  ```lm2
  seq\gb\sort(input_base input_count input_size input_compare_proc)
  ```

  **Реализация в заголовке:** [gb.h:5862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5862) · [Адаптер LMX: seq.lm2:2429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2429)

  Источник: [gb.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1321) · [Адаптер LMX: seq.lm2:2429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2429) · [gb.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1324) · [Адаптер LMX: seq.lm2:2429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2429)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3010a1a4b04d877e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1324 (gb: gb_sort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1324) · [Адаптер LMX: seq.lm2:2429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2429)

- [`seq\kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L3938)

  **Форма вызова [`kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L3938):**

  ```lm2
  seq\klib\kson_by_index(input_p input_i)
  ```

  **Реализация в заголовке:** [kson.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3931)

  Источник: [kson.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d6d933ac736dd654).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L3926)

  **Форма вызова [`kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L3926):**

  ```lm2
  seq\klib\kson_by_key(input_p input_key)
  ```

  **Реализация в заголовке:** [kson.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919)

  Источник: [kson.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_3d3fc868c10ca42c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_by_path`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a6994a7b0ac0713)

  **Форма вызова `kson_by_path`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kson.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=ru#line-138)

  Источник: [kson.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-37) · [Описание LMX: base_klib.lmx:480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=ru#line-480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6a6994a7b0ac0713).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4552)

  **Форма вызова [`kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4552):**

  ```lm2
  seq\klib\kson_destroy(input_kson)
  ```

  **Реализация C:** [kson.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=ru#line-111)

  Источник: [kson.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:4548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bc0a0cca7795359b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_format`](../../docs/core_catalog/bindings/seq.lm2#L4412)

  **Форма вызова [`kson_format`](../../docs/core_catalog/bindings/seq.lm2#L4412):**

  ```lm2
  seq\klib\kson_format(input_root)
  ```

  **Реализация C:** [kson.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=ru#line-186)

  Источник: [kson.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:4408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4408)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_65c59da2d3e09df6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L2602)

  **Форма вызова [`kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L2602):**

  ```lm2
  seq\klib\kson_parse(input_json)
  ```

  <a id="worked-capi_0425f146f2569bbb"></a>
  **Пример на LMX · `kson_parse`**

  Сохраним адрес, возвращённый `kson_parse`, и проверим его перед обращением к данным.

  ```lm2
  @seq\klib\kson_t: address := seq\klib\kson_parse(json)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [kson.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=ru#line-121)

  Источник: [kson.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-35) · [Адаптер LMX: seq.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0425f146f2569bbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L2325)

  **Форма вызова [`lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L2325):**

  ```lm2
  seq\ea_libc\lmx_ea_bsearch(input_key input_base input_count input_size input_compare)
  ```

  **Реализация C:** [bsearch.c:49 (bsearch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fbsearch.c&lang=ru#line-49)

  Источник: [lmx_ea_libc.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2313)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_582f7d6d42446691).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L2341)

  **Форма вызова [`lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L2341):**

  ```lm2
  seq\ea_libc\lmx_ea_heapsort(input_base input_count input_size input_compare)
  ```

  **Реализация C:** [heapsort.c:142 (heapsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort.c&lang=ru#line-142)

  Источник: [lmx_ea_libc.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-62) · [Адаптер LMX: seq.lm2:2330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2330)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_5469bac945ea6632).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2373)

  **Форма вызова [`lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2373):**

  ```lm2
  seq\ea_libc\lmx_ea_heapsort_r(input_base input_count input_size input_context input_compare)
  ```

  **Реализация C:** [heapsort_r.c:142 (heapsort_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort_r.c&lang=ru#line-142)

  Источник: [lmx_ea_libc.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-63) · [Адаптер LMX: seq.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2360)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4c1457398634b472).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L2355)

  **Форма вызова [`lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L2355):**

  ```lm2
  seq\ea_libc\lmx_ea_qsort(input_base input_count input_size input_compare)
  ```

  **Реализация C:** [qsort.c:255 (qsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fqsort.c&lang=ru#line-255)

  Источник: [lmx_ea_libc.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-60) · [Адаптер LMX: seq.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2345)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_2b8cc9503a024faf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`seq\lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2389)

  **Форма вызова [`lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2389):**

  ```lm2
  seq\ea_libc\lmx_ea_qsort_r(input_base input_count input_size input_context input_compare)
  ```

  Источник: [lmx_ea_libc.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:2377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2377)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e095861ff5677b80).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

<a id="purpose-expressions"></a>
## Разбор выражений и преобразования

Численные помощники вычисляют выражения, собственные значения и статистики битовых представлений. Их состояния и входные массивы относятся к конкретному алгоритму, отдельно от стандартных методов seq.

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `ku`, `ke`, `err`, `n`, `_s`, `b`, `q`, `y` | Разобранное выражение и его значение/тип либо численные массивы и параметры алгоритма. Eps/max_iter задают точность и предел итераций, err принимает ошибку разбора. |
| `fd`, `url`, `buf`, `nbytes`, `offset`, `whence` | Источник потока, байтовый буфер и длина для вспомогательного I/O; offset/whence задают позицию чтения. |

- [`seq\cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6159)

  **Форма вызова [`cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6159):**

  ```lm2
  seq\stc\cco_make_timer_sec(input_sec)
  ```

  **Реализация в заголовке:** [coroutine.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-405) · [Адаптер LMX: seq.lm2:6154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6154)

  Источник: [coroutine.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-405) · [Адаптер LMX: seq.lm2:6154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ea927c0bef9072f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L4209)

  **Форма вызова [`kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L4209):**

  ```lm2
  seq\klib\kbi_DNAcount64(input_y input_c)
  ```

  **Реализация в заголовке:** [kbit.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=ru#line-13) · [Адаптер LMX: seq.lm2:4202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4202)

  Источник: [kbit.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=ru#line-13) · [Адаптер LMX: seq.lm2:4202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7df32c931ac1efdd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L4629)

  **Форма вызова [`kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L4629):**

  ```lm2
  seq\klib\kbi_popcount64(input_y)
  ```

  <a id="worked-capi_b4d0dbe3a1b44fd8"></a>
  **Пример на LMX · `kbi_popcount64`**

  Сравним результат `kbi_popcount64` с порогом 16, включая саму границу.

  ```lm2
  uint64_t: measured := seq\klib\kbi_popcount64(y)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [kbit.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=ru#line-6) · [Адаптер LMX: seq.lm2:4624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4624)

  Источник: [kbit.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=ru#line-6) · [Адаптер LMX: seq.lm2:4624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4624)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_b4d0dbe3a1b44fd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L3449)

  Вычислите собственные значения и собственные векторы для трехдиагональной матрицы

  **Результат:** 0 об успехе; KE_EXCESS_ITER, если слишком много итераций

  **Форма вызова [`ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L3449):**

  ```lm2
  seq\klib\ke_core_sstq(input_n input_b input_c input_q input_cal_ev input_eps input_l)
  ```

  **Реализация C:** [keigen.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=ru#line-79)

  Источник: [keigen.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=ru#line-34) · [Адаптер LMX: seq.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3432) · [keigen.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=ru#line-47) · [Адаптер LMX: seq.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3432)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bb652c4c124466ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L3427)

  Преобразуйте действительную симметричную матрицу в трехдиагональную матрицу

  **Форма вызова [`ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L3427):**

  ```lm2
  seq\klib\ke_core_strq(input_n input_q input_b input_c)
  ```

  **Реализация C:** [keigen.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=ru#line-5)

  Источник: [keigen.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=ru#line-24) · [Адаптер LMX: seq.lm2:3418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3418) · [keigen.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=ru#line-32) · [Адаптер LMX: seq.lm2:3418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_151dd692a6911762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4506)

  свободная memory, выделяемая во время синтаксического анализа

  **Форма вызова [`ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4506):**

  ```lm2
  seq\klib\ke_destroy(input_ke)
  ```

  **Реализация C:** [kexpr.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-421)

  Источник: [kexpr.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-34) · [Адаптер LMX: seq.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4501) · [kexpr.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-35) · [Адаптер LMX: seq.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7a7904e9de8bd086).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L3413)

  Вычислите собственные значения/векторы для плотной симметричной матрицы

  **Результат:** 0 об успехе; KE_EXCESS_ITER, если слишком много итераций

  **Форма вызова [`ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L3413):**

  ```lm2
  seq\klib\ke_eigen_sd(input_n input_a input_v input_cal_ev input_eps input_max_iter)
  ```

  **Реализация C:** [keigen.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=ru#line-175)

  Источник: [keigen.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=ru#line-10) · [Адаптер LMX: seq.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3397) · [keigen.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=ru#line-22) · [Адаптер LMX: seq.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3397)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dfbe229775c63c57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L3901)

  оценить выражение; вернуть error code; окончательное значение возвращается через pointer

  **Форма вызова [`ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L3901):**

  ```lm2
  seq\klib\ke_eval(input_ke input__i input__r input__s input_ret_type)
  ```

  **Реализация C:** [kexpr.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-366)

  Источник: [kexpr.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:3887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3887) · [kexpr.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-57) · [Адаптер LMX: seq.lm2:3887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3887)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_54aa953f83028ec5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L3882)

  **Форма вызова [`ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L3882):**

  ```lm2
  seq\klib\ke_eval_int(input_ke input_err)
  ```

  **Реализация C:** [kexpr.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-401)

  Источник: [kexpr.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:3875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3875)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_204bff263cf8d2cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L3871)

  **Форма вызова [`ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L3871):**

  ```lm2
  seq\klib\ke_eval_real(input_ke input_err)
  ```

  **Реализация C:** [kexpr.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-411)

  Источник: [kexpr.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_c4c2774230082fc6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L3183)

  проанализировать выражение и вернуть ошибки в $err

  **Форма вызова [`ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L3183):**

  ```lm2
  seq\klib\ke_parse(input__s input_err)
  ```

  **Реализация C:** [kexpr.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-354)

  Источник: [kexpr.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-31) · [Адаптер LMX: seq.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3175) · [kexpr.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-32) · [Адаптер LMX: seq.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_fad7a63f20eb6de0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_print`](../../docs/core_catalog/bindings/seq.lm2#L4403)

  напечатайте выражение в обратной польской записи (RPN)

  **Форма вызова [`ke_print`](../../docs/core_catalog/bindings/seq.lm2#L4403):**

  ```lm2
  seq\klib\ke_print(input_ke)
  ```

  **Реализация C:** [kexpr.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-517)

  Источник: [kexpr.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4398) · [kexpr.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-62) · [Адаптер LMX: seq.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_3315d02ab00bf953).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L4487)

  отметить все переменные как неустановленные

  **Форма вызова [`ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L4487):**

  ```lm2
  seq\klib\ke_unset(input_e)
  ```

  **Реализация C:** [kexpr.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-508)

  Источник: [kexpr.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-53) · [Адаптер LMX: seq.lm2:4482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4482) · [kexpr.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=ru#line-54) · [Адаптер LMX: seq.lm2:4482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4482)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_02e4f818aba28355).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L4142)

  **Форма вызова [`kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L4142):**

  ```lm2
  seq\klib\kurl_buflen(input_ku input_len)
  ```

  **Реализация C:** [kurl.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-209)

  Источник: [kurl.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-32) · [Адаптер LMX: seq.lm2:4135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_561dd46dd2579bcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L4589)

  **Форма вызова [`kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L4589):**

  ```lm2
  seq\klib\kurl_close(input_ku)
  ```

  **Реализация C:** [kurl.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-127)

  Источник: [kurl.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-29) · [Адаптер LMX: seq.lm2:4584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4584)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_419fcb1ef4a5e3a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4245)

  **Форма вызова [`kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4245):**

  ```lm2
  seq\klib\kurl_destroy()
  ```

  **Реализация C:** [kurl.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-48)

  Источник: [kurl.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-25) · [Адаптер LMX: seq.lm2:4241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4939f5d3b5eb24e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2739)

  **Форма вызова [`kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2739):**

  ```lm2
  seq\klib\kurl_dopen(input_fd)
  ```

  **Реализация C:** [kurl.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-195)

  Источник: [kurl.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-28) · [Адаптер LMX: seq.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_641b0b47e6c3d65c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L4422)

  **Форма вызова [`kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L4422):**

  ```lm2
  seq\klib\kurl_eof(input_ku)
  ```

  **Реализация C:** [kurl.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-281)

  Источник: [kurl.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-35) · [Адаптер LMX: seq.lm2:4417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4417)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f8e0bd2d1d84c821).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L4427)

  **Форма вызова [`kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L4427):**

  ```lm2
  seq\klib\kurl_error(input_ku)
  ```

  **Реализация C:** [kurl.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-293)

  Источник: [kurl.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-37) · [Адаптер LMX: seq.lm2:4417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4417)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_75a1e06a63d62b87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L4432)

  **Форма вызова [`kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L4432):**

  ```lm2
  seq\klib\kurl_fileno(input_ku)
  ```

  **Реализация C:** [kurl.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-287)

  Источник: [kurl.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:4417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4417)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bd8691a0e231a6d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L4230)

  **Форма вызова [`kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L4230):**

  ```lm2
  seq\klib\kurl_init()
  ```

  **Реализация C:** [kurl.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-43)

  Источник: [kurl.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-24) · [Адаптер LMX: seq.lm2:4225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7a4ddbf7679d72cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L3231)

  **Форма вызова [`kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L3231):**

  ```lm2
  seq\klib\kurl_open(input_url input_opt)
  ```

  **Реализация C:** [kurl.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-141)

  Источник: [kurl.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:3224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0cca500a4b08c221).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L4170)

  **Форма вызова [`kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L4170):**

  ```lm2
  seq\klib\kurl_read(input_ku input_buf input_nbytes)
  ```

  **Реализация C:** [kurl.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-219)

  Источник: [kurl.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-30) · [Адаптер LMX: seq.lm2:4161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_b90ee98781deacbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L4156)

  **Форма вызова [`kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L4156):**

  ```lm2
  seq\klib\kurl_seek(input_ku input_offset input_whence)
  ```

  **Реализация C:** [kurl.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-241)

  Источник: [kurl.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-31) · [Адаптер LMX: seq.lm2:4147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_23c9c8d4325d88b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L4441)

  **Форма вызова [`kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L4441):**

  ```lm2
  seq\klib\kurl_tell(input_ku)
  ```

  **Реализация C:** [kurl.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-275)

  Источник: [kurl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=ru#line-34) · [Адаптер LMX: seq.lm2:4436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_fb43f7497500e365).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

<a id="purpose-statistical"></a>
## Случайные и статистические последовательности

Генераторы сохраняют состояние между выборками, распределения преобразуют случайные значения, а HMM-методы работают с параметрами модели. Для воспроизводимого примера задают начальное состояние явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `hp`, `rng`, `seed`, `hd`, `stream`, `d`, `r`, `he` | Состояние генератора/распределения и seed либо параметры HMM и последовательность наблюдений. Low/high задают диапазон выборки, размеры матриц — отдельные аргументы. |

- [`seq\calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2761)

  **Форма вызова [`calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2761):**

  ```lm2
  seq\klib\calloc2(input_n_row input_n_col input_size)
  ```

  **Реализация в заголовке:** [khmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-97) · [Адаптер LMX: seq.lm2:2754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2754)

  Источник: [khmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-97) · [Адаптер LMX: seq.lm2:2754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_97684286baa2bfe7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:97 (klib: calloc2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-97) · [Адаптер LMX: seq.lm2:2754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2754)

- [`seq\crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L7387)

  **Форма вызова [`crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L7387):**

  ```lm2
  seq\stc\crand32_from(input_seed)
  ```

  **Реализация в заголовке:** [random.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:7382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7382)

  Источник: [random.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:7382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7382)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_588cc6a864b59ec6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:185 (stc: crand32_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:7382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7382)

- [`seq\crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6178)

  **Форма вызова [`crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6178):**

  ```lm2
  seq\stc\crand32_make_uniform(input_low input_high)
  ```

  **Реализация в заголовке:** [random.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-202) · [Адаптер LMX: seq.lm2:6172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6172)

  Источник: [random.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-202) · [Адаптер LMX: seq.lm2:6172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6172)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ba45c3005f8eb2ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:202 (stc: crand32_make_uniform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-202) · [Адаптер LMX: seq.lm2:6172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6172)

- [`seq\crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L7047)

  **Форма вызова [`crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L7047):**

  ```lm2
  seq\stc\crand32_real()
  ```

  <a id="worked-capi_69c44d1a57682945"></a>
  **Пример на LMX · `crand32_real`**

  Измерим отклонение результата `crand32_real` от опорного значения `reference`.

  ```lm2
  double: observed := seq\stc\crand32_real(), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [random.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-191) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036)

  Источник: [random.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-191) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_69c44d1a57682945).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:191 (stc: crand32_real)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-191) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036)

- [`seq\crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6753)

  **Форма вызова [`crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6753):**

  ```lm2
  seq\stc\crand32_real_r(input_rng input_stream)
  ```

  **Реализация в заголовке:** [random.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:6746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6746)

  Источник: [random.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:6746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a1d020e6e48bc2c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:174 (stc: crand32_real_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:6746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6746)

- [`seq\crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L7395)

  **Форма вызова [`crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L7395):**

  ```lm2
  seq\stc\crand32_seed(input_seed)
  ```

  **Реализация в заголовке:** [random.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-182) · [Адаптер LMX: seq.lm2:7391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7391)

  Источник: [random.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-182) · [Адаптер LMX: seq.lm2:7391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a502f5810dcd5c8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:182 (stc: crand32_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-182) · [Адаптер LMX: seq.lm2:7391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7391)

- [`seq\crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6742)

  **Форма вызова [`crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6742):**

  ```lm2
  seq\stc\crand32_seed_r(input_rng input_seed)
  ```

  **Реализация в заголовке:** [random.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:6736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6736)

  Источник: [random.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:6736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6736)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_2db2a89c1ea677e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:156 (stc: crand32_seed_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:6736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6736)

- [`seq\crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L7060)

  **Форма вызова [`crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L7060):**

  ```lm2
  seq\stc\crand32_uint()
  ```

  **Реализация в заголовке:** [random.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-188) · [Адаптер LMX: seq.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7055)

  Источник: [random.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-188) · [Адаптер LMX: seq.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7055)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_dada9cb43f6a0463).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:188 (stc: crand32_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-188) · [Адаптер LMX: seq.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7055)

- [`seq\crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6765)

  Минимальная длина периода 2^32 для каждого stream. 2^31 stream (только нечетные числа)

  **Форма вызова [`crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6765):**

  ```lm2
  seq\stc\crand32_uint_r(input_rng input_stream)
  ```

  **Реализация в заголовке:** [random.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-165) · [Адаптер LMX: seq.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6757)

  Источник: [random.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-164) · [Адаптер LMX: seq.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6757) · [random.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-165) · [Адаптер LMX: seq.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_077602592beeda33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:165 (stc: crand32_uint_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-165) · [Адаптер LMX: seq.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6757)

- [`seq\crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7266)

  **Форма вызова [`crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7266):**

  ```lm2
  seq\stc\crand32_uniform(input_d)
  ```

  **Реализация в заголовке:** [random.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-217) · [Адаптер LMX: seq.lm2:7260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7260)

  Источник: [random.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-217) · [Адаптер LMX: seq.lm2:7260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_434330eb371ca80d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:217 (stc: crand32_uniform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-217) · [Адаптер LMX: seq.lm2:7260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7260)

- [`seq\crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6780)

  **Форма вызова [`crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6780):**

  ```lm2
  seq\stc\crand32_uniform_r(input_rng input_stream input_d)
  ```

  **Реализация в заголовке:** [random.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6770)

  Источник: [random.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6770)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e0ff6eab63085cf2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:209 (stc: crand32_uniform_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6770)

- [`seq\crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L7405)

  **Форма вызова [`crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L7405):**

  ```lm2
  seq\stc\crand64_from(input_seed)
  ```

  **Реализация в заголовке:** [random.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:7400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7400)

  Источник: [random.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:7400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_baf3789147a850db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:102 (stc: crand64_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:7400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7400)

- [`seq\crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6189)

  **Форма вызова [`crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6189):**

  ```lm2
  seq\stc\crand64_make_uniform(input_low input_high)
  ```

  **Реализация в заголовке:** [random.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-119) · [Адаптер LMX: seq.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6183)

  Источник: [random.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-119) · [Адаптер LMX: seq.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6183)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_97f2b1aa7b0b2db4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:119 (stc: crand64_make_uniform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-119) · [Адаптер LMX: seq.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6183)

- [`seq\crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L7276)

  **Форма вызова [`crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L7276):**

  ```lm2
  seq\stc\crand64_normal(input_d)
  ```

  **Реализация в заголовке:** [random.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-246) · [Адаптер LMX: seq.lm2:7271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7271)

  Источник: [random.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_79bc13c6d1ef2fbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:43 (stc: crand64_normal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7271)

- [`seq\crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6828)

  **Форма вызова [`crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6828):**

  ```lm2
  seq\stc\crand64_normal_r(input_rng input_stream input_d)
  ```

  **Реализация в заголовке:** [random.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-230) · [Адаптер LMX: seq.lm2:6819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6819)

  Источник: [random.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:6819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0dd2972a7f0ae055).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:44 (stc: crand64_normal_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:6819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6819)

- [`seq\crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L7052)

  **Форма вызова [`crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L7052):**

  ```lm2
  seq\stc\crand64_real()
  ```

  **Реализация в заголовке:** [random.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036)

  Источник: [random.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_7aff763c7397aa02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:108 (stc: crand64_real)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036)

- [`seq\crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6802)

  **Форма вызова [`crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6802):**

  ```lm2
  seq\stc\crand64_real_r(input_rng input_stream)
  ```

  **Реализация в заголовке:** [random.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:6795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6795)

  Источник: [random.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:6795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6795)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_94196b470a5677e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:91 (stc: crand64_real_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:6795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6795)

- [`seq\crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L7413)

  **Форма вызова [`crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L7413):**

  ```lm2
  seq\stc\crand64_seed(input_seed)
  ```

  **Реализация в заголовке:** [random.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:7409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7409)

  Источник: [random.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:7409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_6e08cc81b5c9709b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:99 (stc: crand64_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:7409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7409)

- [`seq\crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6791)

  **Форма вызова [`crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6791):**

  ```lm2
  seq\stc\crand64_seed_r(input_rng input_seed)
  ```

  **Реализация в заголовке:** [random.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:6785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6785)

  Источник: [random.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:6785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6785)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_42d1258d700e3319).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:73 (stc: crand64_seed_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:6785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6785)

- [`seq\crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L7068)

  **Форма вызова [`crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L7068):**

  ```lm2
  seq\stc\crand64_uint()
  ```

  **Реализация в заголовке:** [random.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7063)

  Источник: [random.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7063)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_705e426e5cdd70df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:105 (stc: crand64_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7063)

- [`seq\crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6814)

  Минимальная длина периода 2^64 для каждого stream. 2^63 stream (только нечетные числа)

  **Форма вызова [`crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6814):**

  ```lm2
  seq\stc\crand64_uint_r(input_rng input_stream)
  ```

  **Реализация в заголовке:** [random.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6806)

  Источник: [random.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-81) · [Адаптер LMX: seq.lm2:6806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6806) · [random.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6806)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0453ddda334a88dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:82 (stc: crand64_uint_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6806)

- [`seq\crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7287)

  **Форма вызова [`crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7287):**

  ```lm2
  seq\stc\crand64_uniform(input_d)
  ```

  **Реализация в заголовке:** [random.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7281)

  Источник: [random.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7281)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_011466c0fa53977e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:149 (stc: crand64_uniform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7281)

- [`seq\crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6843)

  **Форма вызова [`crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6843):**

  ```lm2
  seq\stc\crand64_uniform_r(input_rng input_stream input_d)
  ```

  **Реализация в заголовке:** [random.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:6833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6833)

  Источник: [random.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:6833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6833)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e00bcec216e13b67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:139 (stc: crand64_uniform_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:6833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6833)

- [`seq\hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L3800)

  function Q, которая должна быть максимизирована в EM

  **Форма вызова [`hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L3800):**

  ```lm2
  seq\klib\hmm_Q(input_hp input_he)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function EM-Q

  </details>

  **Реализация C:** [khmm.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-363)

  Источник: [khmm.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-361) · [khmm.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-88) · [Адаптер LMX: seq.lm2:3790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_38d28ecff2186262).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:89 (klib: hmm_Q)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:3790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3790)

- [`seq\hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L3859)

  **Форма вызова [`hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L3859):**

  ```lm2
  seq\klib\hmm_Q0(input_hp input_he)
  ```

  **Реализация C:** [khmm.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-326)

  Источник: [khmm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-90) · [Адаптер LMX: seq.lm2:3851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3851)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8ab9b8dd7b27c47c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:90 (klib: hmm_Q0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-90) · [Адаптер LMX: seq.lm2:3851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3851)

- [`seq\hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L3815)

  Витерби, прямые и обратные алгоритмы

  **Форма вызова [`hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L3815):**

  ```lm2
  seq\klib\hmm_Viterbi(input_hp input_hd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм Витерби

  </details>

  **Реализация C:** [khmm.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-83)

  Источник: [khmm.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-81) · [khmm.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:3805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3805)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4d0108a8a1c8b39a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:74 (klib: hmm_Viterbi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:3805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3805)

- [`seq\hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L3736)

  добавить счетчики he0 к счетчикам he1

  **Форма вызова [`hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L3736):**

  ```lm2
  seq\klib\hmm_add_expect(input_he0 input_he1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  добавить he0 к he1

  </details>

  **Реализация C:** [khmm.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-346)

  Источник: [khmm.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-344) · [khmm.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-86) · [Адаптер LMX: seq.lm2:3729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_cdb1f0d3d77383c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:87 (klib: hmm_add_expect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-87) · [Адаптер LMX: seq.lm2:3729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3729)

- [`seq\hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L3828)

  обратный алгоритм

  **Форма вызова [`hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L3828):**

  ```lm2
  seq\klib\hmm_backward(input_hp input_hd)
  ```

  **Реализация C:** [khmm.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-210)

  Источник: [khmm.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-208) · [khmm.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:3819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0606e983e49f42ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:77 (klib: hmm_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:3819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3819)

- [`seq\hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L4451)

  **Форма вызова [`hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L4451):**

  ```lm2
  seq\klib\hmm_delete_data(input_hd)
  ```

  **Реализация C:** [khmm.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-46)

  Источник: [khmm.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:4446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a34e58252f35fa8b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:69 (klib: hmm_delete_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:4446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4446)

- [`seq\hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L4460)

  **Форма вызова [`hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L4460):**

  ```lm2
  seq\klib\hmm_delete_exp(input_he)
  ```

  **Реализация C:** [khmm.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-71)

  Источник: [khmm.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:4456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_b4ecf8377bdac2a5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:72 (klib: hmm_delete_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:4456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4456)

- [`seq\hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L4470)

  **Форма вызова [`hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L4470):**

  ```lm2
  seq\klib\hmm_delete_par(input_hp)
  ```

  **Реализация C:** [khmm.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-24)

  Источник: [khmm.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:4465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7fcbac7ebdf22e16).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:66 (klib: hmm_delete_par)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:4465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4465)

- [`seq\hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L3765)

  ожидаемое количество переходов и выбросов

  **Форма вызова [`hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L3765):**

  ```lm2
  seq\klib\hmm_expect(input_hp input_hd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ожидаемое количество

  </details>

  **Реализация C:** [khmm.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-297)

  Источник: [khmm.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-295) · [khmm.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-84) · [Адаптер LMX: seq.lm2:3755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3755)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_52e3a753c87ca7f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:85 (klib: hmm_expect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-85) · [Адаптер LMX: seq.lm2:3755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3755)

- [`seq\hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L3837)

  прямой алгоритм

  **Форма вызова [`hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L3837):**

  ```lm2
  seq\klib\hmm_forward(input_hp input_hd)
  ```

  **Реализация C:** [khmm.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-145)

  Источник: [khmm.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-143) · [khmm.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-76) · [Адаптер LMX: seq.lm2:3819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8389c1ec5280e5e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:76 (klib: hmm_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-76) · [Адаптер LMX: seq.lm2:3819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3819)

- [`seq\hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L4381)

  логарифмическое правдоподобие наблюдений (естественное)

  **Форма вызова [`hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L4381):**

  ```lm2
  seq\klib\hmm_lk(input_hd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  логарифмическое правдоподобие наблюдения

  </details>

  **Реализация C:** [khmm.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-245)

  Источник: [khmm.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-243) · [khmm.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-78) · [Адаптер LMX: seq.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f29b7270c41e4a0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:79 (klib: hmm_lk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-79) · [Адаптер LMX: seq.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4374)

- [`seq\hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L3348)

  инициализировать и уничтожить hmm_data_t

  **Форма вызова [`hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L3348):**

  ```lm2
  seq\klib\hmm_new_data(input_L input_seq input_hp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  новый/удалить hmm_data_t

  </details>

  **Реализация C:** [khmm.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-37)

  Источник: [khmm.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-35) · [khmm.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-67) · [Адаптер LMX: seq.lm2:3337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_56c17ecfddd8f7d6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:68 (klib: hmm_new_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-68) · [Адаптер LMX: seq.lm2:3337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3337)

- [`seq\hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L4393)

  инициализировать и уничтожить hmm_exp_t

  **Форма вызова [`hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L4393):**

  ```lm2
  seq\klib\hmm_new_exp(input_hp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  новый/удалить hmm_exp_t

  </details>

  **Реализация C:** [khmm.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-60)

  Источник: [khmm.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-58) · [khmm.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-70) · [Адаптер LMX: seq.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_eef47ff45daf158f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:71 (klib: hmm_new_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-71) · [Адаптер LMX: seq.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4386)

- [`seq\hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2750)

  инициализировать и уничтожить hmm_par_t

  **Форма вызова [`hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2750):**

  ```lm2
  seq\klib\hmm_new_par(input_m input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  новый/удалить hmm_par_t

  </details>

  **Реализация C:** [khmm.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-10)

  Источник: [khmm.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-8) · [khmm.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_146269dc5da7c7de).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:65 (klib: hmm_new_par)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-65) · [Адаптер LMX: seq.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2743)

- [`seq\hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L3846)

  апостериорное декодирование

  **Форма вызова [`hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L3846):**

  ```lm2
  seq\klib\hmm_post_decode(input_hp input_hd)
  ```

  **Реализация C:** [khmm.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-264)

  Источник: [khmm.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-262) · [khmm.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:3819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_896d6db68f4a1387).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:83 (klib: hmm_post_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-83) · [Адаптер LMX: seq.lm2:3819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3819)

- [`seq\hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L3785)

  апостериорная вероятность в позиции последовательности

  **Форма вызова [`hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L3785):**

  ```lm2
  seq\klib\hmm_post_state(input_hp input_hd input_u input_prob)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  апостериорная вероятность состояний

  </details>

  **Реализация C:** [khmm.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-286)

  Источник: [khmm.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-284) · [khmm.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-80) · [Адаптер LMX: seq.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3770)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d49a601b24731755).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:81 (klib: hmm_post_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-81) · [Адаптер LMX: seq.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3770)

- [`seq\hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L4477)

  предварительно рассчитать hp->ae

  **Форма вызова [`hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L4477):**

  ```lm2
  seq\klib\hmm_pre_backward(input_hp)
  ```

  **Реализация C:** [khmm.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-194)

  Источник: [khmm.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-192) · [khmm.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-75) · [Адаптер LMX: seq.lm2:4465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4fb2bac07983c619).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:75 (klib: hmm_pre_backward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-75) · [Адаптер LMX: seq.lm2:4465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4465)

- [`seq\hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L3750)

  моделировать последовательности

  **Форма вызова [`hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L3750):**

  ```lm2
  seq\klib\hmm_simulate(input_hp input_L)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  симулировать последовательность

  </details>

  **Реализация C:** [khmm.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-386)

  Источник: [khmm.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-384) · [khmm.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:3741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3741)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d936d36d9ec5b7c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: khmm.h:92 (klib: hmm_simulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:3741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3741)

- [`seq\kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L4526)

  **Форма вызова [`kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L4526):**

  ```lm2
  seq\klib\kr_drand_r(input_r)
  ```

  **Реализация в заголовке:** [krng.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-47) · [Адаптер LMX: seq.lm2:4521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4521)

  Источник: [krng.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-47) · [Адаптер LMX: seq.lm2:4521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e04f1401b500c272).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L4535)

  **Форма вызова [`kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L4535):**

  ```lm2
  seq\klib\kr_rand_r(input_r)
  ```

  **Реализация в заголовке:** [krng.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-16) · [Адаптер LMX: seq.lm2:4530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4530)

  Источник: [krng.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-16) · [Адаптер LMX: seq.lm2:4530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4bd0f812a24298f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L4075)

  **Форма вызова [`kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L4075):**

  ```lm2
  seq\klib\kr_srand_r(input_r input_seed)
  ```

  **Реализация в заголовке:** [krng.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:4069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4069)

  Источник: [krng.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:4069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4069)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_876368020a19db7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L5779)

  для защиты от злоумышленников задайте в библиотеке случайное число, хотя бы time(), но лучше чем сильнее

  **Форма вызова [`stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L5779):**

  ```lm2
  seq\stb\stbds_rand_seed(input_seed)
  ```

  **Реализация в заголовке:** [stb_ds.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-907) · [Адаптер LMX: seq.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5774)

  Источник: [stb_ds.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-514) · [Адаптер LMX: seq.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5774) · [stb_ds.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-515) · [Адаптер LMX: seq.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5bd3b03bb8fc2135).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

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
        []int: values := [3 4 5]
        values[:] .: [7]
        values[1] := 8
        return: values
```

`ScalarFill\run()` возвращает `[7 8 7]`. [Исходный пример](../../docs/spec/examples/assignment_forms/005_scalar_fill.lm3).

[Массивы](../LMX_semantics.ru.md#arrays) · [Срезы](../../docs/spec/TERNARY_AND_SLICES.ru.md#slice-values)

[Все группы операторов](../operators.ru.md)
