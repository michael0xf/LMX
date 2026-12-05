# Последовательности

Последовательности — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb и STC.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2513) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5929) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6253) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2322) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2424) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L859) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5439) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5238) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

## Стандартные методы

### Преобразование последовательностей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`seq\filter`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L33) | `filter(items, accepts)` | Сохранить элементы, принятые предикатом, в исходном порядке и профиле хранения. |
| [`seq\foldl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L61) | `foldl(items, seed, step)` | Последовательно накапливать результат слева направо, начиная с заданного значения. |
| [`seq\groupBy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L225) | `groupBy(items, keyOf, sameKey)` | Сгруппировать элементы по ключам, сохранив порядок групп и элементов. По умолчанию: `keyOf` — `0`, `sameKey` — `0`. |
| [`seq\map`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L13) | `map(items, transform)` | Применить метод к каждому элементу по порядку и собрать результаты. |
| [`seq\scanl`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L133) | `scanl(items, seed, step)` | Вернуть начальное значение и все промежуточные результаты накопления слева направо. |
| [`seq\transpose`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L184) | `transpose(rows)` | Транспонировать прямоугольную структуру строк. |
| [`seq\traverse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L159) | `traverse(items, next)` | Собрать присутствующие результаты Maybe; остановиться при первом отсутствии. |
| [`seq\zip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L85) | `zip(first, second)` | Составить пары соответствующих элементов до конца более короткой последовательности. |
| [`seq\zipWith`](../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx#L107) | `zipWith(first, second, combine)` | Применить бинарный метод к соответствующим элементам двух последовательностей. |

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

- [`seq\ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L5459) — Удалить свойство из группы свойств.
- [`seq\CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5701) — Скопировать группу свойств.
- [`seq\CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5664) — Создать группу свойств.
- [`seq\DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L5680) — Уничтожить группу свойств.
- [`seq\EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L5447) — Перечислить свойства в группе.
- [`seq\GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5482) — Получить булево свойство из группы.
- [`seq\GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5507) — Получить свойство с плавающей точкой из группы.
- [`seq\GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L5669) — Получить глобальные свойства SDL.
- [`seq\GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5547) — Получить числовое свойство из группы.
- [`seq\GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5572) — Получить свойство-указатель из группы.
- [`seq\GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L5464) — Получить тип свойства в группе.
- [`seq\HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L5469)
- [`seq\LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5685) — Заблокировать группу свойств.
- [`seq\UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L5690) — Разблокировать группу свойств.
- [`seq\array_append`](../../docs/core_catalog/bindings/seq.lm2#L293) — Создать новый массив, добавив один массив в конец другого.
- [`seq\array_cat`](../../docs/core_catalog/bindings/seq.lm2#L201) — Соединить два массива.
- [`seq\array_clear`](../../docs/core_catalog/bindings/seq.lm2#L180) — Удалить все элементы массива.
- [`seq\array_copy`](../../docs/core_catalog/bindings/seq.lm2#L276) — Скопировать весь массив.
- [`seq\array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L281) — Скопировать заголовки массива, отложив копирование элементов до последующего `push` или `arraycat`.
- [`seq\array_make`](../../docs/core_catalog/bindings/seq.lm2#L67)
- [`seq\array_pop`](../../docs/core_catalog/bindings/seq.lm2#L185) — Удалить элемент из массива, используемого как стек: первым вошёл — последним вышел.
- [`seq\array_push`](../../docs/core_catalog/bindings/seq.lm2#L190) — Добавить элемент в массив, используемый как стек: первым вошёл — последним вышел.
- [`seq\is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L170) — Проверить, пуст ли массив: равен `NULL` или не содержит элементов.
- [`seq\is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L380) — Проверить, пуста ли таблица: равна `NULL` или не содержит элементов.
- [`seq\table_add`](../../docs/core_catalog/bindings/seq.lm2#L418) — Добавить данные в таблицу независимо от наличия элемента с тем же ключом.
- [`seq\table_addn`](../../docs/core_catalog/bindings/seq.lm2#L423) — Добавить данные в таблицу независимо от наличия элемента с тем же ключом.
- [`seq\table_clear`](../../docs/core_catalog/bindings/seq.lm2#L385) — Удалить все элементы таблицы.
- [`seq\table_clone`](../../docs/core_catalog/bindings/seq.lm2#L332) — Создать новую таблицу с глубокой копией содержимого указанной таблицы.
- [`seq\table_compress`](../../docs/core_catalog/bindings/seq.lm2#L159) — Удалить избыточные записи таблицы, перезаписав или объединив дубликаты.
- [`seq\table_copy`](../../docs/core_catalog/bindings/seq.lm2#L337) — Создать новую таблицу и скопировать в неё другую таблицу.
- [`seq\table_do`](../../docs/core_catalog/bindings/seq.lm2#L29) — Обойти таблицу, вызвав указанную функцию один раз для каждого элемента.
- [`seq\table_elts`](../../docs/core_catalog/bindings/seq.lm2#L390) — Получить элементы таблицы.
- [`seq\table_get`](../../docs/core_catalog/bindings/seq.lm2#L401) — Получить значение по указанному ключу из таблицы.
- [`seq\table_getm`](../../docs/core_catalog/bindings/seq.lm2#L349) — Получить значения по указанному ключу из таблицы.
- [`seq\table_make`](../../docs/core_catalog/bindings/seq.lm2#L54) — Создать новую таблицу.
- [`seq\table_merge`](../../docs/core_catalog/bindings/seq.lm2#L428) — Добавить данные в таблицу, объединив значение с уже сохранёнными данными.
- [`seq\table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L433) — Добавить данные в таблицу, объединив значение с уже сохранёнными данными.
- [`seq\table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L147) — Добавить элементы таблицы `b` в `a`: объединить значения при `APR_OVERLAP_TABLES_MERGE`, сохранить дубликаты при `APR_OVERLAP_TABLES_ADD`, иначе заменить значения совпадающих ключей.
- [`seq\table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L321) — Объединить две таблицы в новую.
- [`seq\table_set`](../../docs/core_catalog/bindings/seq.lm2#L438) — Добавить пару ключ–значение в таблицу.
- [`seq\table_setn`](../../docs/core_catalog/bindings/seq.lm2#L443) — Добавить пару ключ–значение в таблицу.
- [`seq\table_unset`](../../docs/core_catalog/bindings/seq.lm2#L406) — Удалить данные из таблицы.
- [`seq\table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L15) — Обойти таблицу, вызвав указанную функцию один раз для каждого элемента.

<a id="purpose-hash"></a>
## Хеш-таблицы и множества

Хеш-таблица связывает ключи со значениями. APR поддерживает обход и объединение таблиц; SDL setters задают значения свойств и при необходимости обработчик их освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ht`, `props`, `self`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `name`, `value`, `key`, `ke`, `hi`, `klen`, `len`, `val` | Ключ/имя свойства, значение и запасное значение при отсутствии ключа. В APR hash klen задаёт длину ключа; hi хранит текущую позицию итератора. |
| `p`, `pool`, `size`, `overlay`, `base`, `hash_func`, `merger`, `cleanup` | Источник/назначение копирования или объединения, размеры массива и callbacks сравнения/слияния/освобождения. Pool задаёт время жизни APR-контейнера. |

- [`seq\SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L5494) — Задать булево свойство в группе.
- [`seq\SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L5519) — Задать свойство с плавающей точкой в группе.
- [`seq\SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L5559) — Задать целочисленное свойство в группе.
- [`seq\SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L5589) — Задать свойство-указатель в группе.
- [`seq\SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L5534) — Задать свойство-указатель в группе и функцию очистки, вызываемую при удалении свойства.
- [`seq\SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5594) — Задать строковое свойство в группе.
- [`seq\bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1053) — Задать размер буфера чтения bucket типа `FILE` при выключенном отображении памяти; по умолчанию `APR_BUCKET_BUFF_SIZE`.
- [`seq\hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L249) — Удалить все пары ключ–значение из хеш-таблицы.
- [`seq\hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L370) — Скопировать хеш-таблицу.
- [`seq\hash_count`](../../docs/core_catalog/bindings/seq.lm2#L254) — Получить число пар ключ–значение в хеш-таблице.
- [`seq\hash_do`](../../docs/core_catalog/bindings/seq.lm2#L42) — Обойти хеш-таблицу, вызвав указанную функцию один раз для каждого элемента.
- [`seq\hash_first`](../../docs/core_catalog/bindings/seq.lm2#L304) — Начать обход записей хеш-таблицы.
- [`seq\hash_get`](../../docs/core_catalog/bindings/seq.lm2#L105) — Найти значение по ключу в хеш-таблице.
- [`seq\hash_make`](../../docs/core_catalog/bindings/seq.lm2#L359) — Создать хеш-таблицу.
- [`seq\hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L79) — Создать хеш-таблицу с пользовательской хеш-функцией.
- [`seq\hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L120) — Объединить две хеш-таблицы в новую.
- [`seq\hash_next`](../../docs/core_catalog/bindings/seq.lm2#L211) — Продолжить обход записей хеш-таблицы.
- [`seq\hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L316) — Объединить две хеш-таблицы в новую.
- [`seq\hash_set`](../../docs/core_catalog/bindings/seq.lm2#L134) — Связать значение с ключом в хеш-таблице.
- [`seq\hash_this`](../../docs/core_catalog/bindings/seq.lm2#L239) — Получить сведения о текущей записи из состояния обхода.
- [`seq\hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L216) — Получить ключ текущей записи из состояния обхода.
- [`seq\hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L221) — Получить длину ключа текущей записи из состояния обхода.
- [`seq\hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L226) — Получить значение текущей записи из состояния обхода.
- [`seq\hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L265) — Вычислить хеш функцией по умолчанию.
- [`seq\bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L2796) — Задать размер кеша.
- [`seq\c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L6660)
- [`seq\c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L6665)
- [`seq\c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L7305)
- [`seq\cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L6609)
- [`seq\cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6676)
- [`seq\csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7264)
- [`seq\ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L3624)
- [`seq\ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L3046)
- [`seq\ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3033)
- [`seq\ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L3114)
- [`seq\ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L3119)
- [`seq\ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3666)
- [`seq\kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L2629)
- [`seq\kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L3326)
- [`seq\kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L3336)
- [`seq\kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L3341)
- [`seq\stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L6028)
- [`seq\stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L5963)
- [`seq\zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L7284)

<a id="example-capi_3abbbeae1e474cb4"></a>
### Пример: `seq\hash_count`

Подсчёт двух разных ключей после вставки alpha и beta в новую хеш-таблицу APR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: seq\apr\prepared\hash_count(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_ht` | `apr_hash_t` из живого пула APR с различными ключами `alpha` и `beta` и ненулевыми значениями. |

Условия примера:

- Инициализируйте APR и пул, создайте хеш-таблицу и используйте `APR_HASH_KEY_STRING` либо корректные явные длины ключей. Строки ключей и значения должны оставаться живыми.
- Вставка в хеш-таблицу APR заимствует хранилища ключа и значения; уничтожение владеющего пула освобождает таблицу. Нулевое значение означает удаление, поэтому пример использует ненулевые значения.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx#L63)

<a id="purpose-queues"></a>
## Очереди, списки и пул ресурсов

Очередь передаёт элементы между производителем и потребителем. Блокирующие и пробные операции различаются ожиданием; bucket-объекты отдельно описывают блоки памяти или потоковых данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `reslist`, `queue`, `plist`, `list`, `b`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `data`, `resource`, `pool`, `free_func`, `datap`, `queue_capacity`, `min`, `smax` | Передаваемый элемент или ресурс, ёмкость очереди/пула и время ожидания. Con/de создают и уничтожают ресурс с переданными params. |
| `buf`, `key`, `mp`, `nbyte`, `length`, `size`, `sizep`, `p` | Буфер/пул памяти с размером, ключ/значение списка или исходный элемент клонирования. Sizep/keyp/valuep получают сведения о текущем элементе соответствующего контейнера. |

- [`seq\bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L1140) — Создать bucket со ссылкой на память в куче.
- [`seq\bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1285) — Установить в переданном bucket ссылку на данные в куче.
- [`seq\bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L1111) — Создать bucket со ссылкой на память, выделенную из пула.
- [`seq\bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1299) — Установить в переданном bucket ссылку на данные в пуле.
- [`seq\queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1312) — Создать очередь FIFO.
- [`seq\queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L1549) — Прервать все потоки, ожидающие в этой очереди.
- [`seq\queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1570) — Извлечь объект из очереди, ожидая, если она пуста.
- [`seq\queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1575) — Добавить объект в очередь, ожидая, если она заполнена.
- [`seq\queue_size`](../../docs/core_catalog/bindings/seq.lm2#L1554)
- [`seq\queue_term`](../../docs/core_catalog/bindings/seq.lm2#L1559) — Завершить работу очереди, отправив прерывание всем ожидающим потокам.
- [`seq\queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1580) — Извлечь объект из очереди, немедленно вернувшись, если она пуста.
- [`seq\queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1585) — Добавить объект в очередь, немедленно вернувшись, если она заполнена.
- [`seq\reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1616) — Получить ресурс из списка, при необходимости создав новый.
- [`seq\reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L1595)
- [`seq\reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1086) — Задать порядок очистки `reslist`.
- [`seq\reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L897) — Создать новый список ресурсов с заданными параметрами.
- [`seq\reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1600) — Уничтожить указанный список ресурсов и все ресурсы, которыми он управляет.
- [`seq\reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1621) — Пометить ресурс пула как непригодный, например безвозвратно потерянное соединение с базой данных.
- [`seq\reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L1605) — Выполнить регулярное обслуживание списка ресурсов.
- [`seq\reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1626)
- [`seq\reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1097) — Задать тайм-аут ожидания свободного ресурса при достижении максимального числа ресурсов.
- [`seq\kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3742)
- [`seq\kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3747)
- [`seq\kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L3758)
- [`seq\kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L3935)
- [`seq\kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L2982)
- [`seq\kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3352)
- [`seq\kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2552)
- [`seq\ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L5246)
- [`seq\ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L5260)
- [`seq\ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L5276)
- [`seq\ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L5348)
- [`seq\ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L5312)
- [`seq\ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L5325)
- [`seq\ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L5291)
- [`seq\ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L5301)

<a id="purpose-sorting"></a>
## Сортировка и поиск

Сортировка задаёт порядок элементов через сравнение или разряды ключа. Двоичный поиск используют с уже упорядоченными данными и тем же правилом сравнения.

| Аргументы | Назначение и использование |
| --- | --- |
| `base`, `count`, `size`, `compare`, `items`, `temp`, `nmemb`, `key` | Массив, число и размер элементов, рабочая память и сравнение с пользовательским контекстом. Key задаёт искомое значение для поиска в упорядоченном массиве. |

- [`seq\bsearch`](../../docs/core_catalog/bindings/seq.lm2#L5609) — Выполнить двоичный поиск в отсортированном массиве.
- [`seq\bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L5625) — Выполнить двоичный поиск в отсортированном массиве, передавая функции сравнения указатель `userdata`.
- [`seq\qsort`](../../docs/core_catalog/bindings/seq.lm2#L5654)
- [`seq\qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L5640) — Отсортировать массив, передавая функции сравнения указатель `userdata`.
- [`seq\radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2446)
- [`seq\radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2451)
- [`seq\radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2456)
- [`seq\radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2461)
- [`seq\sort`](../../docs/core_catalog/bindings/seq.lm2#L2433)
- [`seq\kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L2955)
- [`seq\kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L3781)
- [`seq\kson_by_path`](../../docs/core_catalog/bindings/seq.lm2#L2831)
- [`seq\kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3702)
- [`seq\kson_format`](../../docs/core_catalog/bindings/seq.lm2#L3833)
- [`seq\kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L3584)
- [`seq\lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L2332)
- [`seq\lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L2346)
- [`seq\lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2366)
- [`seq\lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L2351)
- [`seq\lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2371)

<a id="purpose-expressions"></a>
## Разбор выражений и преобразования

Численные помощники вычисляют выражения, собственные значения и статистики битовых представлений. Их состояния и входные массивы относятся к конкретному алгоритму, отдельно от стандартных методов seq.

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `ku`, `ke`, `err`, `n`, `_s`, `b`, `q`, `y` | Разобранное выражение и его значение/тип либо численные массивы и параметры алгоритма. Eps/max_iter задают точность и предел итераций, err принимает ошибку разбора. |
| `fd`, `url`, `buf`, `nbytes`, `offset`, `whence` | Источник потока, байтовый буфер и длина для вспомогательного I/O; offset/whence задают позицию чтения. |

- [`seq\cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6259)
- [`seq\kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L3283)
- [`seq\kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L3914)
- [`seq\ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L2675) — Вычислить собственные значения и векторы трёхдиагональной матрицы.
- [`seq\ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L2689) — Преобразовать вещественную симметричную матрицу в трёхдиагональную.
- [`seq\ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3614)
- [`seq\ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L2658) — Вычислить собственные значения и векторы плотной симметричной матрицы.
- [`seq\ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L3638)
- [`seq\ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L3649)
- [`seq\ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L3654)
- [`seq\ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L3374)
- [`seq\ke_print`](../../docs/core_catalog/bindings/seq.lm2#L3619)
- [`seq\ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L3394)
- [`seq\kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L2818)
- [`seq\kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L3712)
- [`seq\kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3978)
- [`seq\kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2519)
- [`seq\kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L3717)
- [`seq\kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L3722)
- [`seq\kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L3727)
- [`seq\kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L3974)
- [`seq\kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L3893)
- [`seq\kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L3199)
- [`seq\kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L3007)
- [`seq\kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L3732)

<a id="purpose-statistical"></a>
## Случайные и статистические последовательности

Генераторы сохраняют состояние между выборками, распределения преобразуют случайные значения, а HMM-методы работают с параметрами модели. Для воспроизводимого примера задают начальное состояние явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `hp`, `rng`, `seed`, `hd`, `stream`, `d`, `r`, `he` | Состояние генератора/распределения и seed либо параметры HMM и последовательность наблюдений. Low/high задают диапазон выборки, размеры матриц — отдельные аргументы. |

- [`seq\calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2542)
- [`seq\crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L7397)
- [`seq\crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6276)
- [`seq\crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L7438)
- [`seq\crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6868)
- [`seq\crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L7402)
- [`seq\crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6857)
- [`seq\crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L6952)
- [`seq\crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6873)
- [`seq\crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7128)
- [`seq\crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6886)
- [`seq\crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L7413)
- [`seq\crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6288)
- [`seq\crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L7133)
- [`seq\crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6927)
- [`seq\crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L7440)
- [`seq\crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6909)
- [`seq\crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L7418)
- [`seq\crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6898)
- [`seq\crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L6957)
- [`seq\crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6914)
- [`seq\crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L7138)
- [`seq\crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6932)
- [`seq\hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L3569)
- [`seq\hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L3574)
- [`seq\hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L3538)
- [`seq\hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L3507)
- [`seq\hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L3543)
- [`seq\hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L3481)
- [`seq\hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L3496)
- [`seq\hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L3517)
- [`seq\hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L3548)
- [`seq\hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L3553)
- [`seq\hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L3486)
- [`seq\hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L2642)
- [`seq\hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L3522)
- [`seq\hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2530)
- [`seq\hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L3558)
- [`seq\hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L3088)
- [`seq\hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L3527)
- [`seq\hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L2807)
- [`seq\kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L3813)
- [`seq\kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L3823)
- [`seq\kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L3258)
- [`seq\stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L6102)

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
