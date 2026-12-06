# Последовательности

Последовательности — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb и STC.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2101) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4679) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4910) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L1929) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2022) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L12) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L710) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4269) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4103) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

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

- [`seq\ClearProperty`](../../docs/core_catalog/bindings/seq.lm2#L4350)

  Clear a property from a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\ClearProperty(props := input_props; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L497) · [SDL_properties.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c164360972172d71).

- [`seq\CopyProperties`](../../docs/core_catalog/bindings/seq.lm2#L4307)

  Copy a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\CopyProperties(src := input_src; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L136) · [SDL_properties.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_886bf223744e56fb).

- [`seq\CreateProperties`](../../docs/core_catalog/bindings/seq.lm2#L4622)

  Create a group of properties.

  **Результат:** an ID for a new group of properties, or 0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  seq\sdl\CreateProperties()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_properties.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L120) · [SDL_properties.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_904be658aca3f19d).

- [`seq\DestroyProperties`](../../docs/core_catalog/bindings/seq.lm2#L4288)

  Destroy a group of properties.

  **Форма вызова:**

  ```lm2
  seq\sdl\DestroyProperties(props := input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L548) · [SDL_properties.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d714b83cbbedec7).

- [`seq\EnumerateProperties`](../../docs/core_catalog/bindings/seq.lm2#L4323)

  Enumerate the properties contained in a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\EnumerateProperties(props := input_props; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L530) · [SDL_properties.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8190e5286692f2db).

- [`seq\GetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L4405)

  Get a boolean property from a group of properties.

  **Результат:** the value of the property, or `default_value` if it is not set or
  not a boolean property.

  **Форма вызова:**

  ```lm2
  seq\sdl\GetBooleanProperty(props := input_props; name := input_name; default_value := input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L475) · [SDL_properties.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6ee594c3da79c2b).

- [`seq\GetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L4436)

  Get a floating point property from a group of properties.

  **Результат:** the value of the property, or `default_value` if it is not set or
  not a float property.

  **Форма вызова:**

  ```lm2
  seq\sdl\GetFloatProperty(props := input_props; name := input_name; default_value := input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L453) · [SDL_properties.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23d0705623d0841a).

- [`seq\GetGlobalProperties`](../../docs/core_catalog/bindings/seq.lm2#L4629)

  Get the global SDL properties.

  **Результат:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  seq\sdl\GetGlobalProperties()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_properties.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L108) · [SDL_properties.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bef45b345cdc9803).

- [`seq\GetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L4374)

  Get a number property from a group of properties.

  **Результат:** the value of the property, or `default_value` if it is not set or
  not a number property.

  **Форма вызова:**

  ```lm2
  seq\sdl\GetNumberProperty(props := input_props; name := input_name; default_value := input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L431) · [SDL_properties.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49639e86b91acb45).

- [`seq\GetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L4467)

  Get a pointer property from a group of properties.

  **Результат:** the value of the property, or `default_value` if it is not set or
  not a pointer property.

  **Форма вызова:**

  ```lm2
  seq\sdl\GetPointerProperty(props := input_props; name := input_name; default_value := input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L374) · [SDL_properties.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_487a4063721ab5d7).

- [`seq\GetPropertyType`](../../docs/core_catalog/bindings/seq.lm2#L4337)

  Get the type of a property in a group of properties.

  **Результат:** the type of the property, or SDL_PROPERTY_TYPE_INVALID if it is
  not set.

  **Форма вызова:**

  ```lm2
  seq\sdl\GetPropertyType(props := input_props; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L358) · [SDL_properties.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e00a8ba6c3d0a9cd).

- [`seq\HasProperty`](../../docs/core_catalog/bindings/seq.lm2#L4358)

  Return whether a property exists in a group of properties.

  **Результат:** true if the property exists, or false if it doesn't.

  **Форма вызова:**

  ```lm2
  seq\sdl\HasProperty(props := input_props; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L343) · [SDL_properties.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41335ad8b39f8ea0).

- [`seq\LockProperties`](../../docs/core_catalog/bindings/seq.lm2#L4279)

  Lock a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\LockProperties(props := input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L157) · [SDL_properties.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adcd3ba84df2fdbb).

- [`seq\UnlockProperties`](../../docs/core_catalog/bindings/seq.lm2#L4294)

  Unlock a group of properties.

  **Форма вызова:**

  ```lm2
  seq\sdl\UnlockProperties(props := input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L181) · [SDL_properties.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d75e0e3ad3d4acc5).

- [`seq\array_append`](../../docs/core_catalog/bindings/seq.lm2#L181)

  Append one array to the end of another, creating a new array in the process.

  **Результат:** A new array containing the data from the two arrays passed in.

  **Форма вызова:**

  ```lm2
  seq\apr\array_append(p := input_p; first := input_first; second := input_second)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L199) · [apr_tables.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12f730edb47f9831).

- [`seq\array_cat`](../../docs/core_catalog/bindings/seq.lm2#L84)

  Concatenate two arrays together.

  **Форма вызова:**

  ```lm2
  seq\apr\array_cat(dst := input_dst; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L168) · [apr_tables.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a806ec14dcd21d8c).

- [`seq\array_clear`](../../docs/core_catalog/bindings/seq.lm2#L535)

  Remove all elements from an array. As the underlying storage is allocated from a pool, no memory is freed by this operation, but is available for reuse.

  **Форма вызова:**

  ```lm2
  seq\apr\array_clear(arr := input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L160) · [apr_tables.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d8495f5f495dc06a).

- [`seq\array_copy`](../../docs/core_catalog/bindings/seq.lm2#L214)

  Copy the entire array. The alternate apr_array_copy_hdr() copies only the header, and arranges for the elements to be copied if (and only if) the code subsequently does a push or arraycat.

  **Результат:** An exact copy of the array passed in

  **Форма вызова:**

  ```lm2
  seq\apr\array_copy(p := input_p; arr := input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L177) · [apr_tables.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6ce4f2cbf944e471).

- [`seq\array_copy_hdr`](../../docs/core_catalog/bindings/seq.lm2#L223)

  Copy the headers of the array, and arrange for the elements to be copied if and only if the code subsequently does a push or arraycat. The alternate apr_array_copy() copies the *entire* array.

  **Результат:** An exact copy of the array passed in

  **Форма вызова:**

  ```lm2
  seq\apr\array_copy_hdr(p := input_p; arr := input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L188) · [apr_tables.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f93fd254360b10e0).

- [`seq\array_make`](../../docs/core_catalog/bindings/seq.lm2#L364)

  Create an array.

  **Результат:** The new array

  **Форма вызова:**

  ```lm2
  seq\apr\array_make(p := input_p; nelts := input_nelts; elt_size := input_elt_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L114) · [apr_tables.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec8178bedba39003).

- [`seq\array_pop`](../../docs/core_catalog/bindings/seq.lm2#L517)

  Remove an element from an array (as a first-in, last-out stack). If there are no elements in the array, NULL is returned.

  **Результат:** Location of the element in the array.

  **Форма вызова:**

  ```lm2
  seq\apr\array_pop(arr := input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L152) · [apr_tables.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_08bc17debf0c4d3b).

- [`seq\array_push`](../../docs/core_catalog/bindings/seq.lm2#L525)

  Add a new element to an array (as a first-in, last-out stack). If there are no free spots in the array, then this function will allocate new space for the new element.

  **Результат:** Location for the new element in the array.

  **Форма вызова:**

  ```lm2
  seq\apr\array_push(arr := input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L124) · [apr_tables.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a65f7b06606b0c65).

- [`seq\is_empty_array`](../../docs/core_catalog/bindings/seq.lm2#L22)

  Determine if the array is empty (either NULL or having no elements).

  **Результат:** True if empty, False otherwise

  **Форма вызова:**

  ```lm2
  seq\apr\is_empty_array(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L107) · [apr_tables.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_694533da2ba3c66f).

- [`seq\is_empty_table`](../../docs/core_catalog/bindings/seq.lm2#L45)

  Determine if the table is empty (either NULL or having no elements).

  **Результат:** True if empty, False otherwise

  **Форма вызова:**

  ```lm2
  seq\apr\is_empty_table(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L100) · [apr_tables.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4a9e6d7a999572b9).

- [`seq\table_add`](../../docs/core_catalog/bindings/seq.lm2#L443)

  Add data to a table, regardless of whether there is another element with the same key. When adding data, this function makes a copy of both the key and the value.

  **Форма вызова:**

  ```lm2
  seq\apr\table_add(t := input_t; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L338) · [apr_tables.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0b186a7aa0028107).

- [`seq\table_addn`](../../docs/core_catalog/bindings/seq.lm2#L453)

  Add data to a table, regardless of whether there is another element with the same key. When adding data, this function does not make a copy of the key or the value, so care should be taken to ensure that the values will not change after they have been added.

  **Форма вызова:**

  ```lm2
  seq\apr\table_addn(t := input_t; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L350) · [apr_tables.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1d86e2408ff87add).

- [`seq\table_clear`](../../docs/core_catalog/bindings/seq.lm2#L623)

  Delete all of the elements from a table.

  **Форма вызова:**

  ```lm2
  seq\apr\table_clear(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L255) · [apr_tables.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dc7a9d5abbebe46a).

- [`seq\table_clone`](../../docs/core_catalog/bindings/seq.lm2#L293)

  Create a new table whose contents are deep copied from the given table. A deep copy operation copies all fields, and makes copies of dynamically allocated memory pointed to by the fields.

  **Результат:** A deep copy of the table passed in

  **Форма вызова:**

  ```lm2
  seq\apr\table_clone(p := input_p; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L244) · [apr_tables.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_baf2ce631863eb23).

- [`seq\table_compress`](../../docs/core_catalog/bindings/seq.lm2#L504)

  Eliminate redundant entries in a table by either overwriting or merging duplicates.

  **Форма вызова:**

  ```lm2
  seq\apr\table_compress(t := input_t; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L488) · [apr_tables.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c9b8fa503766bb28).

- [`seq\table_copy`](../../docs/core_catalog/bindings/seq.lm2#L301)

  Create a new table and copy another table into it.

  **Результат:** A copy of the table passed in

  **Форма вызова:**

  ```lm2
  seq\apr\table_copy(p := input_p; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L234) · [apr_tables.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ff482533b6a62fc5).

- [`seq\table_do`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bd5e5f28cadf9be7)

  Iterate over a table running the provided function once for every element in the table. The varargs array must be a list of zero or more (char *) keys followed by a NULL pointer. If zero keys are given, the `comp` function will be invoked for every element in the table. Otherwise, the function is invoked only for those elements matching the keys specified.

  **Результат:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [apr_tables.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L388) · [apr_tables.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bd5e5f28cadf9be7).

- [`seq\table_elts`](../../docs/core_catalog/bindings/seq.lm2#L34)

  Get the elements from a table.

  **Результат:** An array containing the contents of the table

  **Форма вызова:**

  ```lm2
  seq\apr\table_elts(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L93) · [apr_tables.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_23f6e39c03c5bfdf).

- [`seq\table_get`](../../docs/core_catalog/bindings/seq.lm2#L59)

  Get the value associated with a given key from the table. After this call, the data is still in the table.

  **Результат:** The value associated with the key, or NULL if the key does not exist.

  **Форма вызова:**

  ```lm2
  seq\apr\table_get(t := input_t; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L261) · [apr_tables.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a57c5c75fb227616).

- [`seq\table_getm`](../../docs/core_catalog/bindings/seq.lm2#L318)

  Get values associated with a given key from the table. If more than one value exists, return a comma separated list of values. After this call, the data is still in the table.

  **Результат:** The value associated with the key, or NULL if the key does not exist.

  **Форма вызова:**

  ```lm2
  seq\apr\table_getm(p := input_p; t := input_t; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L270) · [apr_tables.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_156197f95e4362cc).

- [`seq\table_make`](../../docs/core_catalog/bindings/seq.lm2#L348)

  Make a new table.

  **Результат:** The new table.

  **Форма вызова:**

  ```lm2
  seq\apr\table_make(p := input_p; nelts := input_nelts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L225) · [apr_tables.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87a7fbc53448997b).

- [`seq\table_merge`](../../docs/core_catalog/bindings/seq.lm2#L463)

  Add data to a table by merging the value with data that has already been stored. The merging is done by concatenating the two values, separated by the string ", ". If the key is not found, then this function acts like apr_table_add()

  **Форма вызова:**

  ```lm2
  seq\apr\table_merge(t := input_t; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L314) · [apr_tables.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_01847e0abbc1806d).

- [`seq\table_mergen`](../../docs/core_catalog/bindings/seq.lm2#L473)

  Add data to a table by merging the value with data that has already been stored. The merging is done by concatenating the two values, separated by the string ", ". If the key is not found, then this function acts like apr_table_addn()

  **Форма вызова:**

  ```lm2
  seq\apr\table_mergen(t := input_t; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L326) · [apr_tables.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_97036fed819452a9).

- [`seq\table_overlap`](../../docs/core_catalog/bindings/seq.lm2#L416)

  Conceptually, apr_table_overlap does this:

  **Форма вызова:**

  ```lm2
  seq\apr\table_overlap(a := input_a; b := input_b; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L456) · [apr_tables.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b6d9e668c8bd83cb).

- [`seq\table_overlay`](../../docs/core_catalog/bindings/seq.lm2#L334)

  Merge two tables into one new table.

  **Результат:** A new table containing all of the data from the two passed in

  **Форма вызова:**

  ```lm2
  seq\apr\table_overlay(p := input_p; overlay := input_overlay; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L363) · [apr_tables.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3d45fa020f8cf79a).

- [`seq\table_set`](../../docs/core_catalog/bindings/seq.lm2#L482)

  Add a key/value pair to a table. If another element already exists with the same key, this will overwrite the old data. When adding data, this function makes a copy of both the key and the value.

  **Форма вызова:**

  ```lm2
  seq\apr\table_set(t := input_t; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L282) · [apr_tables.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_456a6b06fd8aa13f).

- [`seq\table_setn`](../../docs/core_catalog/bindings/seq.lm2#L491)

  Add a key/value pair to a table. If another element already exists with the same key, this will overwrite the old data.

  **Форма вызова:**

  ```lm2
  seq\apr\table_setn(t := input_t; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L294) · [apr_tables.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9ab1abdeab615ef7).

- [`seq\table_unset`](../../docs/core_catalog/bindings/seq.lm2#L428)

  Remove data from the table.

  **Форма вызова:**

  ```lm2
  seq\apr\table_unset(t := input_t; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L307) · [apr_tables.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6464c2e6aeb95325).

- [`seq\table_vdo`](../../docs/core_catalog/bindings/seq.lm2#L402)

  Iterate over a table running the provided function once for every element in the table. The `vp` varargs parameter must be a list of zero or more (char *) keys followed by a NULL pointer. If zero keys are given, the `comp` function will be invoked for every element in the table. Otherwise, the function is invoked only for those elements matching the keys specified.

  **Результат:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Форма вызова:**

  ```lm2
  seq\apr\table_vdo(comp := input_comp; rec := input_rec; t := input_t; vp := input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_tables.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L414) · [apr_tables.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_743bf60dc1c16323).

<a id="purpose-hash"></a>
## Хеш-таблицы и множества

Хеш-таблица связывает ключи со значениями. APR поддерживает обход и объединение таблиц; SDL setters задают значения свойств и при необходимости обработчик их освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ht`, `props`, `self`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `name`, `value`, `key`, `ke`, `hi`, `klen`, `len`, `val` | Ключ/имя свойства, значение и запасное значение при отсутствии ключа. В APR hash klen задаёт длину ключа; hi хранит текущую позицию итератора. |
| `p`, `pool`, `size`, `overlay`, `base`, `hash_func`, `merger`, `cleanup` | Источник/назначение копирования или объединения, размеры массива и callbacks сравнения/слияния/освобождения. Pool задаёт время жизни APR-контейнера. |

- [`seq\SetBooleanProperty`](../../docs/core_catalog/bindings/seq.lm2#L4420)

  Set a boolean property in a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\SetBooleanProperty(props := input_props; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L326) · [SDL_properties.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d62ff2c14628e7f9).

- [`seq\SetFloatProperty`](../../docs/core_catalog/bindings/seq.lm2#L4451)

  Set a floating point property in a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\SetFloatProperty(props := input_props; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L309) · [SDL_properties.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f0d57304edf41b3).

- [`seq\SetNumberProperty`](../../docs/core_catalog/bindings/seq.lm2#L4389)

  Set an integer property in a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\SetNumberProperty(props := input_props; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L292) · [SDL_properties.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_453eeb780529228d).

- [`seq\SetPointerProperty`](../../docs/core_catalog/bindings/seq.lm2#L4482)

  Set a pointer property in a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\SetPointerProperty(props := input_props; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L249) · [SDL_properties.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b705258b5d0e42d).

- [`seq\SetPointerPropertyWithCleanup`](../../docs/core_catalog/bindings/seq.lm2#L4504)

  Set a pointer property in a group of properties with a cleanup function that is called when the property is deleted.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\SetPointerPropertyWithCleanup(props := input_props; name := input_name; value := input_value; cleanup := input_cleanup; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L218) · [SDL_properties.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8f06e1bf0c2fd07).

- [`seq\SetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L4535)

  Set a string property in a group of properties.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  seq\sdl\SetStringProperty(props := input_props; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_properties.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L272) · [SDL_properties.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46eac1d90749d2e4).

- [`seq\bucket_file_set_buf_size`](../../docs/core_catalog/bindings/seq.lm2#L1112)

  Set the size of the read buffer allocated by a FILE bucket (default is `APR_BUCKET_BUFF_SIZE`) memory-mapping is disabled only) Relevant/used only when memory-mapping is disabled (@see apr_bucket_file_enable_mmap)

  **Результат:** APR_SUCCESS normally, or an error code if the operation fails

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_file_set_buf_size(b := input_b; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1582) · [apr_buckets.h:1592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_58719e0168f97e21).

- [`seq\hash_clear`](../../docs/core_catalog/bindings/seq.lm2#L601)

  Clear any key/value pairs in the hash table.

  **Форма вызова:**

  ```lm2
  seq\apr\hash_clear(ht := input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L198) · [apr_hash.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ae0e1cb0f7483546).

- [`seq\hash_copy`](../../docs/core_catalog/bindings/seq.lm2#L237)

  Make a copy of a hash table Makes a shallow copy

  **Результат:** The hash table just created

  **Форма вызова:**

  ```lm2
  seq\apr\hash_copy(pool := input_pool; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L89) · [apr_hash.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8040cde72831c5c5).

- [`seq\hash_count`](../../docs/core_catalog/bindings/seq.lm2#L592)

  Get the number of key/value pairs in the hash table.

  **Результат:** The number of key/value pairs in the hash table.

  **Форма вызова:**

  ```lm2
  seq\apr\hash_count(ht := input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L191) · [apr_hash.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3abbbeae1e474cb4).

- [`seq\hash_do`](../../docs/core_catalog/bindings/seq.lm2#L101)

  Iterate over a hash table running the provided function once for every element in the hash table. The `comp` function will be invoked for every element in the hash table.

  **Результат:** FALSE if one of the comp() iterations returned zero; TRUE if all
  iterations returned non-zero

  **Форма вызова:**

  ```lm2
  seq\apr\hash_do(comp := input_comp; rec := input_rec; ht := input_ht)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L257) · [apr_hash.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_72cffc27c1115af5).

- [`seq\hash_first`](../../docs/core_catalog/bindings/seq.lm2#L381)

  Start iterating over the entries in a hash table. There is no restriction on adding or deleting hash entries during an iteration (although the results may be unpredictable unless all you do is delete the current entry) and multiple iterations can be in progress at the same time.

  **Результат:** The iteration state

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

  Example included in the pinned source documentation; not executed here.

  Источник: [apr_hash.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L121) · [apr_hash.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4d92d2fd83c6a60e).

- [`seq\hash_get`](../../docs/core_catalog/bindings/seq.lm2#L134)

  Look up the value associated with a key in a hash table.

  **Результат:** Returns NULL if the key is not present.

  **Форма вызова:**

  ```lm2
  seq\apr\hash_get(ht := input_ht; key := input_key; klen := input_klen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L111) · [apr_hash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ca121922ef57bf4f).

- [`seq\hash_make`](../../docs/core_catalog/bindings/seq.lm2#L613)

  Create a hash table.

  **Результат:** The hash table just created

  **Форма вызова:**

  ```lm2
  seq\apr\hash_make(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L73) · [apr_hash.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_beac14c3a147531e).

- [`seq\hash_make_custom`](../../docs/core_catalog/bindings/seq.lm2#L165)

  Create a hash table with a custom hash function

  **Результат:** The hash table just created

  **Форма вызова:**

  ```lm2
  seq\apr\hash_make_custom(pool := input_pool; hash_func := input_hash_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L80) · [apr_hash.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f5b411137a6b1ad1).

- [`seq\hash_merge`](../../docs/core_catalog/bindings/seq.lm2#L261)

  Merge two hash tables into one new hash table. If the same key is present in both tables, call the supplied merge function to produce a merged value for the key in the new table. Both hash tables must use the same hash function.

  **Результат:** A new hash table containing all of the data from the two passed in

  **Форма вызова:**

  ```lm2
  seq\apr\hash_merge(p := input_p; h1 := input_h1; h2 := input_h2; merger := input_merger; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L217) · [apr_hash.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_54ec0da7d783f923).

- [`seq\hash_next`](../../docs/core_catalog/bindings/seq.lm2#L547)

  Continue iterating over the entries in a hash table.

  **Результат:** a pointer to the updated iteration state.  NULL if there are no more
  entries.

  **Форма вызова:**

  ```lm2
  seq\apr\hash_next(hi := input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L150) · [apr_hash.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ed19e17ca820ddc0).

- [`seq\hash_overlay`](../../docs/core_catalog/bindings/seq.lm2#L278)

  Merge two hash tables into one new hash table. The values of the overlay hash override the values of the base if both have the same key. Both hash tables must use the same hash function.

  **Результат:** A new hash table containing all of the data from the two passed in

  **Форма вызова:**

  ```lm2
  seq\apr\hash_overlay(p := input_p; overlay := input_overlay; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L204) · [apr_hash.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f9f4864d3b10d2f9).

- [`seq\hash_set`](../../docs/core_catalog/bindings/seq.lm2#L151)

  Associate a value with a key in a hash table. If the value is NULL the hash entry is deleted. The key is stored as is, and so must have a lifetime at least as long as the hash table's pool.

  **Форма вызова:**

  ```lm2
  seq\apr\hash_set(ht := input_ht; key := input_key; klen := input_klen; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L99) · [apr_hash.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7b5b408b917fc627).

- [`seq\hash_this`](../../docs/core_catalog/bindings/seq.lm2#L118)

  Get the current entry's details from the iteration state. The return pointers should point to a variable that will be set to the corresponding data, or they may be NULL if the data isn't interesting.

  **Форма вызова:**

  ```lm2
  seq\apr\hash_this(hi := input_hi; key := input_key; klen := input_klen; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L158) · [apr_hash.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_169e0646294fbf4d).

- [`seq\hash_this_key`](../../docs/core_catalog/bindings/seq.lm2#L569)

  Get the current entry's key from the iteration state.

  **Результат:** The pointer to the key

  **Форма вызова:**

  ```lm2
  seq\apr\hash_this_key(hi := input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L170) · [apr_hash.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_45b03df6b0cd8b54).

- [`seq\hash_this_key_len`](../../docs/core_catalog/bindings/seq.lm2#L558)

  Get the current entry's key length from the iteration state.

  **Результат:** The key length

  **Форма вызова:**

  ```lm2
  seq\apr\hash_this_key_len(hi := input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L177) · [apr_hash.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7c0ae68a74e0cf63).

- [`seq\hash_this_val`](../../docs/core_catalog/bindings/seq.lm2#L580)

  Get the current entry's value from the iteration state.

  **Результат:** The pointer to the value

  **Форма вызова:**

  ```lm2
  seq\apr\hash_this_val(hi := input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L184) · [apr_hash.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e08e2974b22f92b6).

- [`seq\hashfunc_default`](../../docs/core_catalog/bindings/seq.lm2#L72)

  The default hash function.

  **Форма вызова:**

  ```lm2
  seq\apr\hashfunc_default(key := input_key; klen := input_klen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_hash.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L67) · [apr_hash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d934674398779f9b).

- [`seq\bgzf_set_cache_size`](../../docs/core_catalog/bindings/seq.lm2#L3214)

  Set the cache size. Only effective when compiled with -DBGZF_CACHE.

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_set_cache_size(fp := input_fp; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bgzf.h:157](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L157) · [bgzf.h:163](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c133e6ae9c5c5404).

- [`seq\c_basehash_n`](../../docs/core_catalog/bindings/seq.lm2#L5778)

  General functions

  **Форма вызова:**

  ```lm2
  seq\stc\c_basehash_n(key := input_key; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [common.h:238](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L238) · [common.h:240](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_38783cc945abaa7f).

- [`seq\c_hash_n`](../../docs/core_catalog/bindings/seq.lm2#L5784)

  **Форма вызова:**

  ```lm2
  seq\stc\c_hash_n(key := input_key; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [common.h:254](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_51fdf6d81b52c5ca).

- [`seq\c_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L5091)

  **Форма вызова:**

  ```lm2
  seq\stc\c_hash_str(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [common.h:263](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_df58763885a12638).

- [`seq\cbits_set_all`](../../docs/core_catalog/bindings/seq.lm2#L5963)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_set_all(self := input_self; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbits.h:200](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_fdef4e120a886653).

- [`seq\cbits_set_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6000)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_set_pattern(self := input_self; pattern := input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbits.h:201](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_15f6c44e5086d162).

- [`seq\csview_hash`](../../docs/core_catalog/bindings/seq.lm2#L5127)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_hash(self := input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [csview.h:58](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9ca189933ffa8260).

- [`seq\ke_set_default_func`](../../docs/core_catalog/bindings/seq.lm2#L3711)

  set default math functions

  **Форма вызова:**

  ```lm2
  seq\klib\ke_set_default_func(ke := input_ke)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:50](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L50) · [kexpr.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c079b72b7b7175ba).

- [`seq\ke_set_int`](../../docs/core_catalog/bindings/seq.lm2#L3284)

  set a variable to integer value and return the occurrence of the variable

  **Форма вызова:**

  ```lm2
  seq\klib\ke_set_int(ke := input_ke; var := input_var; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L37) · [kexpr.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c7f2bd29dd19f81a).

- [`seq\ke_set_real`](../../docs/core_catalog/bindings/seq.lm2#L3343)

  set a variable to real value and return the occurrence of the variable

  **Форма вызова:**

  ```lm2
  seq\klib\ke_set_real(ke := input_ke; var := input_var; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L40) · [kexpr.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2152d7fcafceb936).

- [`seq\ke_set_real_func1`](../../docs/core_catalog/bindings/seq.lm2#L3314)

  set a user-defined function

  **Форма вызова:**

  ```lm2
  seq\klib\ke_set_real_func1(ke := input_ke; name := input_name; func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L46) · [kexpr.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d01f5fe0eed0132d).

- [`seq\ke_set_real_func2`](../../docs/core_catalog/bindings/seq.lm2#L3328)

  **Форма вызова:**

  ```lm2
  seq\klib\ke_set_real_func2(ke := input_ke; name := input_name; func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_17fe4aa4dcc1f7e2).

- [`seq\ke_set_str`](../../docs/core_catalog/bindings/seq.lm2#L3299)

  set a variable to string value and return the occurrence of the variable

  **Форма вызова:**

  ```lm2
  seq\klib\ke_set_str(ke := input_ke; var := input_var; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:43](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L43) · [kexpr.h:44](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2801ef6b87b2af61).

- [`seq\kh_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L2946)

  **Форма вызова:**

  ```lm2
  seq\klib\kh_hash_bytes(len := input_len; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khashl.h:474](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c84aa7525d610f03).

- [`seq\kh_hash_str`](../../docs/core_catalog/bindings/seq.lm2#L2109)

  **Форма вызова:**

  ```lm2
  seq\klib\kh_hash_str(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khashl.h:466](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fb4d44cf84051e59).

- [`seq\kh_hash_uint32`](../../docs/core_catalog/bindings/seq.lm2#L2130)

  *********************************** Common hash and equality functions * ************************************

  **Форма вызова:**

  ```lm2
  seq\klib\kh_hash_uint32(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khashl.h:440](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L440) · [khashl.h:448](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_595e61d227a3a7d0).

- [`seq\kh_hash_uint64`](../../docs/core_catalog/bindings/seq.lm2#L2119)

  **Форма вызова:**

  ```lm2
  seq\klib\kh_hash_uint64(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khashl.h:457](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_59fb101745a9a391).

- [`seq\stbds_hash_bytes`](../../docs/core_catalog/bindings/seq.lm2#L4787)

  these are the hash functions used internally if you want to test them or use them for other purposes

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hash_bytes(p := input_p; len := input_len; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_ds.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L517) · [stb_ds.h:518](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6211526ca91c9657).

- [`seq\stbds_hash_string`](../../docs/core_catalog/bindings/seq.lm2#L4828)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hash_string(str := input_str; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_ds.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_bcca1658f75dc7f9).

- [`seq\zsview_hash`](../../docs/core_catalog/bindings/seq.lm2#L5188)

  ---- Container helper functions ----

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_hash(self := input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zsview.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L139) · [zsview.h:141](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1eadc6a5e8253623).

<a id="example-capi_3abbbeae1e474cb4"></a>
### Шаблон вызова: `seq\hash_count`

Подсчёт двух разных ключей после вставки alpha и beta в новую хеш-таблицу APR.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.apr_hash_t: ht
        return: unsigned
        run:
            return: seq\hash_count(ht := ht)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `ht` | An apr_hash_t from a live APR pool, containing distinct keys alpha and beta with nonnull values. |

Условия этого примера:

- Initialize APR and a pool, create a hash, and use APR_HASH_KEY_STRING or the correct explicit key lengths. Keep the key strings and values live.
- APR hash insertion borrows key/value storage; destroying the owner pool releases the hash. A null value means deletion, so the fixture uses nonnull values.

Проверка ожидает нативный результат: `2`.

[Пример LMX](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-queues"></a>
## Очереди, списки и пул ресурсов

Очередь передаёт элементы между производителем и потребителем. Блокирующие и пробные операции различаются ожиданием; bucket-объекты отдельно описывают блоки памяти или потоковых данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `reslist`, `queue`, `plist`, `list`, `b`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `data`, `resource`, `pool`, `free_func`, `datap`, `queue_capacity`, `min`, `smax` | Передаваемый элемент или ресурс, ёмкость очереди/пула и время ожидания. Con/de создают и уничтожают ресурс с переданными params. |
| `buf`, `key`, `mp`, `nbyte`, `length`, `size`, `sizep`, `p` | Буфер/пул памяти с размером, ключ/значение списка или исходный элемент клонирования. Sizep/keyp/valuep получают сведения о текущем элементе соответствующего контейнера. |

- [`seq\bucket_heap_create`](../../docs/core_catalog/bindings/seq.lm2#L742)

  Create a bucket referring to memory on the heap. If the caller asks for the data to be copied, this function always allocates 4K of memory so that more data can be added to the bucket without requiring another allocation. Therefore not all the data may be put into the bucket. If copying is not requested then the bucket takes over responsibility for free()ing the memory.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_heap_create(buf := input_buf; nbyte := input_nbyte; free_func := input_free_func; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1416) · [apr_buckets.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bb4b1b2cbd3241ef).

- [`seq\bucket_heap_make`](../../docs/core_catalog/bindings/seq.lm2#L1144)

  Make the bucket passed in a bucket refer to heap data

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_heap_make(b := input_b; buf := input_buf; nbyte := input_nbyte; free_func := input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1434) · [apr_buckets.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1443)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_28aed4ba2b764747).

- [`seq\bucket_pool_create`](../../docs/core_catalog/bindings/seq.lm2#L760)

  Create a bucket referring to memory allocated from a pool.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_pool_create(buf := input_buf; length := input_length; pool := input_pool; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1447) · [apr_buckets.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1456)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5238a5162854a807).

- [`seq\bucket_pool_make`](../../docs/core_catalog/bindings/seq.lm2#L1162)

  Make the bucket passed in a bucket refer to pool data

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_pool_make(b := input_b; buf := input_buf; length := input_length; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1461) · [apr_buckets.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5d399f3896f3f0c7).

- [`seq\queue_create`](../../docs/core_catalog/bindings/seq.lm2#L1560)

  create a FIFO queue

  **Форма вызова:**

  ```lm2
  seq\apr_util\queue_create(queue := input_queue; queue_capacity := input_queue_capacity; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_queue.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L49) · [apr_queue.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_878aec08cbfda9c7).

- [`seq\queue_interrupt_all`](../../docs/core_catalog/bindings/seq.lm2#L1742)

  interrupt all the threads blocking on this queue.

  **Форма вызова:**

  ```lm2
  seq\apr_util\queue_interrupt_all(queue := input_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_queue.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L115) · [apr_queue.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ccd478834ba21042).

- [`seq\queue_pop`](../../docs/core_catalog/bindings/seq.lm2#L1460)

  pop/get an object from the queue, blocking if the queue is already empty

  **Результат:** APR_EINTR the blocking was interrupted (try again)
  APR_EOF if the queue has been terminated
  APR_SUCCESS on a successful pop

  **Форма вызова:**

  ```lm2
  seq\apr_util\queue_pop(queue := input_queue; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_queue.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L70) · [apr_queue.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cdbe1f6b87177fbf).

- [`seq\queue_push`](../../docs/core_catalog/bindings/seq.lm2#L1436)

  push/add an object to the queue, blocking if the queue is already full

  **Результат:** APR_EINTR the blocking was interrupted (try again)
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful push

  **Форма вызова:**

  ```lm2
  seq\apr_util\queue_push(queue := input_queue; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_queue.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L59) · [apr_queue.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1b945eb1c646749e).

- [`seq\queue_size`](../../docs/core_catalog/bindings/seq.lm2#L1759)

  returns the size of the queue.

  **Результат:** the size of the queue

  **Форма вызова:**

  ```lm2
  seq\apr_util\queue_size(queue := input_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_queue.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L105) · [apr_queue.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_abec617f584ee888).

- [`seq\queue_term`](../../docs/core_catalog/bindings/seq.lm2#L1748)

  terminate the queue, sending an interrupt to all the blocking threads

  **Форма вызова:**

  ```lm2
  seq\apr_util\queue_term(queue := input_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_queue.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L122) · [apr_queue.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ac23af31f64b6cf7).

- [`seq\queue_trypop`](../../docs/core_catalog/bindings/seq.lm2#L1469)

  pop/get an object to the queue, returning immediately if the queue is empty

  **Результат:** APR_EINTR the blocking operation was interrupted (try again)
  APR_EAGAIN the queue is empty
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful pop

  **Форма вызова:**

  ```lm2
  seq\apr_util\queue_trypop(queue := input_queue; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_queue.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L93) · [apr_queue.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6a50a9805998f358).

- [`seq\queue_trypush`](../../docs/core_catalog/bindings/seq.lm2#L1445)

  push/add an object to the queue, returning immediately if the queue is full

  **Результат:** APR_EINTR the blocking operation was interrupted (try again)
  APR_EAGAIN the queue is full
  APR_EOF the queue has been terminated
  APR_SUCCESS on a successful push

  **Форма вызова:**

  ```lm2
  seq\apr_util\queue_trypush(queue := input_queue; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_queue.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L81) · [apr_queue.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1db793b2cc6401a6).

- [`seq\reslist_acquire`](../../docs/core_catalog/bindings/seq.lm2#L1531)

  Retrieve a resource from the list, creating a new one if necessary. If we have met our maximum number of resources, we will block until one becomes available.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_acquire(reslist := input_reslist; resource := input_resource)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L110) · [apr_reslist.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7721f189dbafa6bc).

- [`seq\reslist_acquired_count`](../../docs/core_catalog/bindings/seq.lm2#L1790)

  Return the number of outstanding resources.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_acquired_count(reslist := input_reslist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L138) · [apr_reslist.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4d40a2e59ee3ad70).

- [`seq\reslist_cleanup_order_set`](../../docs/core_catalog/bindings/seq.lm2#L1496)

  Set reslist cleanup order. If APR_RESLIST_CLEANUP_FIRST is used the destructors will be called before child pools of the pool used to create the reslist are destroyed. This allows to explicitly destroy the child pools inside reslist destructors.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_cleanup_order_set(reslist := input_reslist; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L161) · [apr_reslist.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0c984ed69b916d02).

- [`seq\reslist_create`](../../docs/core_catalog/bindings/seq.lm2#L1592)

  Create a new resource list with the following parameters: If APR has been compiled without thread support, hmax will be automatically set to 1 and values of min and smax will be forced to 1 for any non-zero value.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_create(reslist := input_reslist; min := input_min; smax := input_smax; hmax := input_hmax; ttl := input_ttl; con := input_con; de := input_de; params := input_params; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L66) · [apr_reslist.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ae5ebb2e4509d7b5).

- [`seq\reslist_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1773)

  Destroy the given resource list and all resources controlled by this list. FIXME: Should this block until all resources become available, or maybe just destroy all the free ones, or maybe destroy them even though they might be in use by something else? Currently it will abort if there are resources that haven't been released, so there is an assumption that all resources have been released to the list before calling this function.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_destroy(reslist := input_reslist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L97) · [apr_reslist.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d49dd64f5abbecab).

- [`seq\reslist_invalidate`](../../docs/core_catalog/bindings/seq.lm2#L1510)

  Invalidate a resource in the pool - e.g. a database connection that returns a "lost connection" error and can't be restored. Use this instead of apr_reslist_release if the resource is bad.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_invalidate(reslist := input_reslist; resource := input_resource)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L144) · [apr_reslist.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6a292ae0fc583572).

- [`seq\reslist_maintain`](../../docs/core_catalog/bindings/seq.lm2#L1780)

  Perform routine maintenance on the resource list. This call may instantiate new resources or expire old resources.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_maintain(reslist := input_reslist)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L154) · [apr_reslist.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_07e13cec6174dec1).

- [`seq\reslist_release`](../../docs/core_catalog/bindings/seq.lm2#L1517)

  Return a resource back to the list of available resources.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_release(reslist := input_reslist; resource := input_resource)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L121) · [apr_reslist.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0c913bd736cb83e6).

- [`seq\reslist_timeout_set`](../../docs/core_catalog/bindings/seq.lm2#L1481)

  Set the timeout the acquire will wait for a free resource when the maximum number of resources is exceeded.

  **Форма вызова:**

  ```lm2
  seq\apr_util\reslist_timeout_set(reslist := input_reslist; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_reslist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L129) · [apr_reslist.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5fe60ccf3a413a16).

- [`seq\kmp_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3602)

  **Форма вызова:**

  ```lm2
  seq\klib\kmp_alloc(mp := input_mp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kmempool.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L10)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6443aff1768f9e84).

- [`seq\kmp_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3620)

  **Форма вызова:**

  ```lm2
  seq\klib\kmp_destroy(mp := input_mp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kmempool.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e8c7a248698c2b49).

- [`seq\kmp_free`](../../docs/core_catalog/bindings/seq.lm2#L3612)

  **Форма вызова:**

  ```lm2
  seq\klib\kmp_free(mp := input_mp; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kmempool.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e12d0dc607dc2dd2).

- [`seq\kmp_init`](../../docs/core_catalog/bindings/seq.lm2#L3824)

  **Форма вызова:**

  ```lm2
  seq\klib\kmp_init(sz := input_sz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kmempool.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ac11ad4c97cc8455).

- [`seq\kt_forpool`](../../docs/core_catalog/bindings/seq.lm2#L3077)

  **Форма вызова:**

  ```lm2
  seq\klib\kt_forpool(_fp := input__fp; func := input_func; data := input_data; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kthread.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_78ce89e770030eef).

- [`seq\kt_forpool_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3541)

  **Форма вызова:**

  ```lm2
  seq\klib\kt_forpool_destroy(_fp := input__fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kthread.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_747c463067d38bd6).

- [`seq\kt_forpool_init`](../../docs/core_catalog/bindings/seq.lm2#L2390)

  **Форма вызова:**

  ```lm2
  seq\klib\kt_forpool_init(n_threads := input_n_threads)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kthread.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_070b45324d58ab3a).

- [`seq\ncproplistadd`](../../docs/core_catalog/bindings/seq.lm2#L4225)

  Insert properties

  **Результат:** >= 0 if succeed, < 0 if fail

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistadd(plist := input_plist; key := input_key; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ncproplist.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L134) · [ncproplist.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_131c08cf61302f81).

- [`seq\ncproplistaddbytes`](../../docs/core_catalog/bindings/seq.lm2#L4171)

  Insert an instance of type NCP_BYTES

  **Результат:** >= 0 if succeed, < 0 if fail

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistaddbytes(plist := input_plist; key := input_key; value := input_value; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ncproplist.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L161) · [ncproplist.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e69dc69d7ab0bd27).

- [`seq\ncproplistaddx`](../../docs/core_catalog/bindings/seq.lm2#L4193)

  Add instance of a complex type

  **Результат:** >= 0 if succeed, < 0 otherwise.

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistaddx(plist := input_plist; key := input_key; value := input_value; size := input_size; userdata := input_userdata; typefcn := input_typefcn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ncproplist.c:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L210) · [ncproplist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4479b77529462f0c).

- [`seq\ncproplistclone`](../../docs/core_catalog/bindings/seq.lm2#L4153)

  clone; keys are copies and values are copied using the NCPtypefcn

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistclone(src := input_src; clone := input_clone)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ncproplist.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L245) · [ncproplist.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d95d211b6bf80eba).

- [`seq\ncproplistfree`](../../docs/core_catalog/bindings/seq.lm2#L4248)

  Reclaim memory used by a property list

  **Результат:** >= 0 if succeed, < 0 if fail

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistfree(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ncproplist.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L117) · [ncproplist.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2cbf45b1a479efe5).

- [`seq\ncproplistget`](../../docs/core_catalog/bindings/seq.lm2#L4120)

  Lookup key and return value.

  **Результат:** ::NC_NOERR if found ::NC_EINVAL otherwise; returns the data in datap if !null

  NC_NOERR if key found, NC_ENOOBJECT if key not found; NC_EXXX otherwise

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistget(arg1 := input_arg1; key := input_key; datap := input_datap; sizep := input_sizep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ncproplist.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L300) · [ncproplist.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ee0fd6dc1ce5c0a1).

- [`seq\ncproplistith`](../../docs/core_catalog/bindings/seq.lm2#L4140)

  get the ith key+value

  **Результат:** NC_NOERR if success, NC_EINVAL otherwise

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistith(arg1 := input_arg1; i := input_i; keyp := input_keyp; valuep := input_valuep; sizep := input_sizep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ncproplist.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L333) · [ncproplist.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20e5392d6fbe37a6).

- [`seq\ncproplistnew`](../../docs/core_catalog/bindings/seq.lm2#L4236)

  Create, free, etc.

  **Результат:** pointer to the created property list.

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistnew()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [ncproplist.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L69) · [ncproplist.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f41262d052a68150).

<a id="purpose-sorting"></a>
## Сортировка и поиск

Сортировка задаёт порядок элементов через сравнение или разряды ключа. Двоичный поиск используют с уже упорядоченными данными и тем же правилом сравнения.

| Аргументы | Назначение и использование |
| --- | --- |
| `base`, `count`, `size`, `compare`, `items`, `temp`, `nmemb`, `key` | Массив, число и размер элементов, рабочая память и сравнение с пользовательским контекстом. Key задаёт искомое значение для поиска в упорядоченном массиве. |

- [`seq\bsearch`](../../docs/core_catalog/bindings/seq.lm2#L4555)

  Perform a binary search on a previously sorted array.

  **Результат:** a pointer to the matching element in the array, or NULL if not
  found.

  **Форма вызова:**

  ```lm2
  seq\sdl\bsearch(key := input_key; base := input_base; nmemb := input_nmemb; size := input_size; compare := input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:1933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1933) · [SDL_stdinc.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1981)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bac64a8eef051d64).

- [`seq\bsearch_r`](../../docs/core_catalog/bindings/seq.lm2#L4577)

  Perform a binary search on a previously sorted array, passing a userdata pointer to the compare function.

  **Результат:** a pointer to the matching element in the array, or NULL if not
  found.

  **Форма вызова:**

  ```lm2
  seq\sdl\bsearch_r(key := input_key; base := input_base; nmemb := input_nmemb; size := input_size; compare := input_compare; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_qsort.c:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_qsort.c#L544) · [SDL_stdinc.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2053)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e89d77f2bc56972).

- [`seq\qsort`](../../docs/core_catalog/bindings/seq.lm2#L4593)

  Sort an array.

  **Форма вызова:**

  ```lm2
  seq\sdl\qsort(base := input_base; nmemb := input_nmemb; size := input_size; compare := input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:1887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1887) · [SDL_stdinc.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1931)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a204ba3f61235ee).

- [`seq\qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L4611)

  Sort an array, passing a userdata pointer to the compare function.

  **Форма вызова:**

  ```lm2
  seq\sdl\qsort_r(base := input_base; nmemb := input_nmemb; size := input_size; compare := input_compare; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:2000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2000) · [SDL_stdinc.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2051)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a08d2eedce8698a0).

- [`seq\radix_sort_u16`](../../docs/core_catalog/bindings/seq.lm2#L2049)

  **Форма вызова:**

  ```lm2
  seq\gb\radix_sort_u16(items := input_items; temp := input_temp; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1331](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1331)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_499c875eab45e1ac).

- [`seq\radix_sort_u32`](../../docs/core_catalog/bindings/seq.lm2#L2062)

  **Форма вызова:**

  ```lm2
  seq\gb\radix_sort_u32(items := input_items; temp := input_temp; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1332](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1332)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_607f282d424fad30).

- [`seq\radix_sort_u64`](../../docs/core_catalog/bindings/seq.lm2#L2075)

  **Форма вызова:**

  ```lm2
  seq\gb\radix_sort_u64(items := input_items; temp := input_temp; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1333](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1333)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_525271138957a106).

- [`seq\radix_sort_u8`](../../docs/core_catalog/bindings/seq.lm2#L2088)

  **Форма вызова:**

  ```lm2
  seq\gb\radix_sort_u8(items := input_items; temp := input_temp; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1330](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8c185bfe8960a726).

- [`seq\sort`](../../docs/core_catalog/bindings/seq.lm2#L2036)

  Better sorting algorithms NOTE(bill): Uses quick sort for large arrays but insertion sort for small

  **Форма вызова:**

  ```lm2
  seq\gb\sort(base := input_base; count := input_count; size := input_size; compare_proc := input_compare_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1321](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1321) · [gb.h:1324](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1324)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3010a1a4b04d877e).

- [`seq\kson_by_index`](../../docs/core_catalog/bindings/seq.lm2#L2765)

  **Форма вызова:**

  ```lm2
  seq\klib\kson_by_index(p := input_p; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kson.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d6d933ac736dd654).

- [`seq\kson_by_key`](../../docs/core_catalog/bindings/seq.lm2#L2753)

  **Форма вызова:**

  ```lm2
  seq\klib\kson_by_key(p := input_p; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kson.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_3d3fc868c10ca42c).

- [`seq\kson_by_path`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a6994a7b0ac0713)

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [kson.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a6994a7b0ac0713).

- [`seq\kson_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3766)

  **Форма вызова:**

  ```lm2
  seq\klib\kson_destroy(kson := input_kson)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kson.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bc0a0cca7795359b).

- [`seq\kson_format`](../../docs/core_catalog/bindings/seq.lm2#L2227)

  **Форма вызова:**

  ```lm2
  seq\klib\kson_format(root := input_root)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kson.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_65c59da2d3e09df6).

- [`seq\kson_parse`](../../docs/core_catalog/bindings/seq.lm2#L2163)

  **Форма вызова:**

  ```lm2
  seq\klib\kson_parse(json := input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kson.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0425f146f2569bbb).

- [`seq\lmx_ea_bsearch`](../../docs/core_catalog/bindings/seq.lm2#L1945)

  **Форма вызова:**

  ```lm2
  seq\ea_libc\lmx_ea_bsearch(key := input_key; base := input_base; count := input_count; size := input_size; compare := input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_582f7d6d42446691).

- [`seq\lmx_ea_heapsort`](../../docs/core_catalog/bindings/seq.lm2#L1961)

  **Форма вызова:**

  ```lm2
  seq\ea_libc\lmx_ea_heapsort(base := input_base; count := input_count; size := input_size; compare := input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_5469bac945ea6632).

- [`seq\lmx_ea_heapsort_r`](../../docs/core_catalog/bindings/seq.lm2#L1993)

  **Форма вызова:**

  ```lm2
  seq\ea_libc\lmx_ea_heapsort_r(base := input_base; count := input_count; size := input_size; context := input_context; compare := input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4c1457398634b472).

- [`seq\lmx_ea_qsort`](../../docs/core_catalog/bindings/seq.lm2#L1975)

  **Форма вызова:**

  ```lm2
  seq\ea_libc\lmx_ea_qsort(base := input_base; count := input_count; size := input_size; compare := input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_2b8cc9503a024faf).

- [`seq\lmx_ea_qsort_r`](../../docs/core_catalog/bindings/seq.lm2#L2009)

  **Форма вызова:**

  ```lm2
  seq\ea_libc\lmx_ea_qsort_r(base := input_base; count := input_count; size := input_size; context := input_context; compare := input_compare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e095861ff5677b80).

<a id="purpose-expressions"></a>
## Разбор выражений и преобразования

Численные помощники вычисляют выражения, собственные значения и статистики битовых представлений. Их состояния и входные массивы относятся к конкретному алгоритму, отдельно от стандартных методов seq.

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `ku`, `ke`, `err`, `n`, `_s`, `b`, `q`, `y` | Разобранное выражение и его значение/тип либо численные массивы и параметры алгоритма. Eps/max_iter задают точность и предел итераций, err принимает ошибку разбора. |
| `fd`, `url`, `buf`, `nbytes`, `offset`, `whence` | Источник потока, байтовый буфер и длина для вспомогательного I/O; offset/whence задают позицию чтения. |

- [`seq\cco_make_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L5347)

  **Форма вызова:**

  ```lm2
  seq\stc\cco_make_timer_sec(sec := input_sec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [coroutine.h:405](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ea927c0bef9072f1).

- [`seq\kbi_DNAcount64`](../../docs/core_catalog/bindings/seq.lm2#L2892)

  **Форма вызова:**

  ```lm2
  seq\klib\kbi_DNAcount64(y := input_y; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kbit.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7df32c931ac1efdd).

- [`seq\kbi_popcount64`](../../docs/core_catalog/bindings/seq.lm2#L2294)

  **Форма вызова:**

  ```lm2
  seq\klib\kbi_popcount64(y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kbit.h:6](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L6)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b4d0dbe3a1b44fd8).

- [`seq\ke_core_sstq`](../../docs/core_catalog/bindings/seq.lm2#L3062)

  Compute eigenvalues and eigenvectors for a tridiagonal matrix

  **Результат:** 0 on success; KE_EXCESS_ITER if too many iterations

  **Форма вызова:**

  ```lm2
  seq\klib\ke_core_sstq(n := input_n; b := input_b; c := input_c; q := input_q; cal_ev := input_cal_ev; eps := input_eps; l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [keigen.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L34) · [keigen.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bb652c4c124466ac).

- [`seq\ke_core_strq`](../../docs/core_catalog/bindings/seq.lm2#L3038)

  Transform a real symmetric matrix to a tridiagonal matrix

  **Форма вызова:**

  ```lm2
  seq\klib\ke_core_strq(n := input_n; q := input_q; b := input_b; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [keigen.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L24) · [keigen.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_151dd692a6911762).

- [`seq\ke_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3720)

  free memory allocated during parsing

  **Форма вызова:**

  ```lm2
  seq\klib\ke_destroy(ke := input_ke)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L34) · [kexpr.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7a7904e9de8bd086).

- [`seq\ke_eigen_sd`](../../docs/core_catalog/bindings/seq.lm2#L3022)

  Compute eigenvalues/vectors for a dense symmetric matrix

  **Результат:** 0 on success; KE_EXCESS_ITER if too many iterations

  **Форма вызова:**

  ```lm2
  seq\klib\ke_eigen_sd(n := input_n; a := input_a; v := input_v; cal_ev := input_cal_ev; eps := input_eps; max_iter := input_max_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [keigen.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L10) · [keigen.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dfbe229775c63c57).

- [`seq\ke_eval`](../../docs/core_catalog/bindings/seq.lm2#L2705)

  evaluate expression; return error code; final value is returned via pointers

  **Форма вызова:**

  ```lm2
  seq\klib\ke_eval(ke := input_ke; _i := input__i; _r := input__r; _s := input__s; ret_type := input_ret_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L56) · [kexpr.h:57](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_54aa953f83028ec5).

- [`seq\ke_eval_int`](../../docs/core_catalog/bindings/seq.lm2#L2717)

  **Форма вызова:**

  ```lm2
  seq\klib\ke_eval_int(ke := input_ke; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_204bff263cf8d2cf).

- [`seq\ke_eval_real`](../../docs/core_catalog/bindings/seq.lm2#L2728)

  **Форма вызова:**

  ```lm2
  seq\klib\ke_eval_real(ke := input_ke; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:59](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_c4c2774230082fc6).

- [`seq\ke_parse`](../../docs/core_catalog/bindings/seq.lm2#L2543)

  parse an expression and return errors in $err

  **Форма вызова:**

  ```lm2
  seq\klib\ke_parse(_s := input__s; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L31) · [kexpr.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fad7a63f20eb6de0).

- [`seq\ke_print`](../../docs/core_catalog/bindings/seq.lm2#L2218)

  print the expression in Reverse Polish notation (RPN)

  **Форма вызова:**

  ```lm2
  seq\klib\ke_print(ke := input_ke)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:61](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L61) · [kexpr.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_3315d02ab00bf953).

- [`seq\ke_unset`](../../docs/core_catalog/bindings/seq.lm2#L3701)

  mark all variable as unset

  **Форма вызова:**

  ```lm2
  seq\klib\ke_unset(e := input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kexpr.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L53) · [kexpr.h:54](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_02e4f818aba28355).

- [`seq\kurl_buflen`](../../docs/core_catalog/bindings/seq.lm2#L3465)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_buflen(ku := input_ku; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_561dd46dd2579bcd).

- [`seq\kurl_close`](../../docs/core_catalog/bindings/seq.lm2#L3803)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_close(ku := input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_419fcb1ef4a5e3a0).

- [`seq\kurl_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3532)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_destroy()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [kurl.h:25](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4939f5d3b5eb24e3).

- [`seq\kurl_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2356)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_dopen(fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_641b0b47e6c3d65c).

- [`seq\kurl_eof`](../../docs/core_catalog/bindings/seq.lm2#L2246)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_eof(ku := input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f8e0bd2d1d84c821).

- [`seq\kurl_error`](../../docs/core_catalog/bindings/seq.lm2#L2251)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_error(ku := input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_75a1e06a63d62b87).

- [`seq\kurl_fileno`](../../docs/core_catalog/bindings/seq.lm2#L2256)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_fileno(ku := input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bd8691a0e231a6d6).

- [`seq\kurl_init`](../../docs/core_catalog/bindings/seq.lm2#L3517)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [kurl.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7a4ddbf7679d72cd).

- [`seq\kurl_open`](../../docs/core_catalog/bindings/seq.lm2#L2530)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_open(url := input_url; opt := input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0cca500a4b08c221).

- [`seq\kurl_read`](../../docs/core_catalog/bindings/seq.lm2#L3479)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_read(ku := input_ku; buf := input_buf; nbytes := input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b90ee98781deacbf).

- [`seq\kurl_seek`](../../docs/core_catalog/bindings/seq.lm2#L3453)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_seek(ku := input_ku; offset := input_offset; whence := input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_23c9c8d4325d88b7).

- [`seq\kurl_tell`](../../docs/core_catalog/bindings/seq.lm2#L2237)

  **Форма вызова:**

  ```lm2
  seq\klib\kurl_tell(ku := input_ku)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kurl.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_fb43f7497500e365).

<a id="purpose-statistical"></a>
## Случайные и статистические последовательности

Генераторы сохраняют состояние между выборками, распределения преобразуют случайные значения, а HMM-методы работают с параметрами модели. Для воспроизводимого примера задают начальное состояние явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `hp`, `rng`, `seed`, `hd`, `stream`, `d`, `r`, `he` | Состояние генератора/распределения и seed либо параметры HMM и последовательность наблюдений. Low/high задают диапазон выборки, размеры матриц — отдельные аргументы. |

- [`seq\calloc2`](../../docs/core_catalog/bindings/seq.lm2#L2381)

  **Форма вызова:**

  ```lm2
  seq\klib\calloc2(n_row := input_n_row; n_col := input_n_col; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.h:97](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_97684286baa2bfe7).

- [`seq\crand32_from`](../../docs/core_catalog/bindings/seq.lm2#L5262)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_from(seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:185](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_588cc6a864b59ec6).

- [`seq\crand32_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L5007)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_make_uniform(low := input_low; high := input_high)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:202](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ba45c3005f8eb2ca).

- [`seq\crand32_real`](../../docs/core_catalog/bindings/seq.lm2#L6207)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_real()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [random.h:191](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_69c44d1a57682945).

- [`seq\crand32_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6065)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_real_r(rng := input_rng; stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:174](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a1d020e6e48bc2c1).

- [`seq\crand32_seed`](../../docs/core_catalog/bindings/seq.lm2#L5270)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_seed(seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:182](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_a502f5810dcd5c8a).

- [`seq\crand32_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6042)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_seed_r(rng := input_rng; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:156](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_2db2a89c1ea677e6).

- [`seq\crand32_uint`](../../docs/core_catalog/bindings/seq.lm2#L6185)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_uint()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [random.h:188](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_dada9cb43f6a0463).

- [`seq\crand32_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6054)

  Minimum period length 2^32 per stream. 2^31 streams (odd numbers only)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_uint_r(rng := input_rng; stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:164](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L164) · [random.h:165](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_077602592beeda33).

- [`seq\crand32_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6272)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_uniform(d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:217](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_434330eb371ca80d).

- [`seq\crand32_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6079)

  **Форма вызова:**

  ```lm2
  seq\stc\crand32_uniform_r(rng := input_rng; stream := input_stream; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e0ff6eab63085cf2).

- [`seq\crand64_from`](../../docs/core_catalog/bindings/seq.lm2#L5280)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_from(seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:102](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_baf3789147a850db).

- [`seq\crand64_make_uniform`](../../docs/core_catalog/bindings/seq.lm2#L5019)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_make_uniform(low := input_low; high := input_high)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:119](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_97f2b1aa7b0b2db4).

- [`seq\crand64_normal`](../../docs/core_catalog/bindings/seq.lm2#L6282)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_normal(d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_79bc13c6d1ef2fbe).

- [`seq\crand64_normal_r`](../../docs/core_catalog/bindings/seq.lm2#L6127)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_normal_r(rng := input_rng; stream := input_stream; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:44](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0dd2972a7f0ae055).

- [`seq\crand64_real`](../../docs/core_catalog/bindings/seq.lm2#L6212)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_real()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [random.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_7aff763c7397aa02).

- [`seq\crand64_real_r`](../../docs/core_catalog/bindings/seq.lm2#L6113)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_real_r(rng := input_rng; stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:91](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_94196b470a5677e0).

- [`seq\crand64_seed`](../../docs/core_catalog/bindings/seq.lm2#L5288)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_seed(seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_6e08cc81b5c9709b).

- [`seq\crand64_seed_r`](../../docs/core_catalog/bindings/seq.lm2#L6090)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_seed_r(rng := input_rng; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_42d1258d700e3319).

- [`seq\crand64_uint`](../../docs/core_catalog/bindings/seq.lm2#L6193)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_uint()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [random.h:105](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_705e426e5cdd70df).

- [`seq\crand64_uint_r`](../../docs/core_catalog/bindings/seq.lm2#L6102)

  Minimum period length 2^64 per stream. 2^63 streams (odd numbers only)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_uint_r(rng := input_rng; stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:81](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L81) · [random.h:82](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0453ddda334a88dd).

- [`seq\crand64_uniform`](../../docs/core_catalog/bindings/seq.lm2#L6292)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_uniform(d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:149](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_011466c0fa53977e).

- [`seq\crand64_uniform_r`](../../docs/core_catalog/bindings/seq.lm2#L6141)

  **Форма вызова:**

  ```lm2
  seq\stc\crand64_uniform_r(rng := input_rng; stream := input_stream; d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [random.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/random.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e00bcec216e13b67).

- [`seq\hmm_Q`](../../docs/core_catalog/bindings/seq.lm2#L2623)

  the Q function that should be maximized in EM

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_Q(hp := input_hp; he := input_he)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:361](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L361) · [khmm.h:88](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_38d28ecff2186262).

- [`seq\hmm_Q0`](../../docs/core_catalog/bindings/seq.lm2#L2686)

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_Q0(hp := input_hp; he := input_he)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8ab9b8dd7b27c47c).

- [`seq\hmm_Viterbi`](../../docs/core_catalog/bindings/seq.lm2#L2649)

  Viterbi, forward and backward algorithms

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_Viterbi(hp := input_hp; hd := input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L81) · [khmm.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4d0108a8a1c8b39a).

- [`seq\hmm_add_expect`](../../docs/core_catalog/bindings/seq.lm2#L2580)

  add he0 counts to he1 counts

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_add_expect(he0 := input_he0; he1 := input_he1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:344](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L344) · [khmm.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_cdb1f0d3d77383c2).

- [`seq\hmm_backward`](../../docs/core_catalog/bindings/seq.lm2#L2660)

  backward algorithm

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_backward(hp := input_hp; hd := input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:208](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L208) · [khmm.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0606e983e49f42ba).

- [`seq\hmm_delete_data`](../../docs/core_catalog/bindings/seq.lm2#L3667)

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_delete_data(hd := input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a34e58252f35fa8b).

- [`seq\hmm_delete_exp`](../../docs/core_catalog/bindings/seq.lm2#L3676)

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_delete_exp(he := input_he)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_b4ecf8377bdac2a5).

- [`seq\hmm_delete_par`](../../docs/core_catalog/bindings/seq.lm2#L3685)

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_delete_par(hp := input_hp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.h:66](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7fcbac7ebdf22e16).

- [`seq\hmm_expect`](../../docs/core_catalog/bindings/seq.lm2#L2610)

  expected counts of transitions and emissions

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_expect(hp := input_hp; hd := input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:295](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L295) · [khmm.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_52e3a753c87ca7f4).

- [`seq\hmm_forward`](../../docs/core_catalog/bindings/seq.lm2#L2667)

  forward algorithm

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_forward(hp := input_hp; hd := input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L143) · [khmm.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8389c1ec5280e5e2).

- [`seq\hmm_lk`](../../docs/core_catalog/bindings/seq.lm2#L2197)

  log-likelihood of the observations (natural based)

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_lk(hd := input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:243](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L243) · [khmm.h:78](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f29b7270c41e4a0e).

- [`seq\hmm_new_data`](../../docs/core_catalog/bindings/seq.lm2#L2934)

  initialize and destroy hmm_data_t

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_new_data(L := input_L; seq := input_seq; hp := input_hp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L35) · [khmm.h:67](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_56c17ecfddd8f7d6).

- [`seq\hmm_new_exp`](../../docs/core_catalog/bindings/seq.lm2#L2208)

  initialize and destroy hmm_exp_t

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_new_exp(hp := input_hp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L58) · [khmm.h:70](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_eef47ff45daf158f).

- [`seq\hmm_new_par`](../../docs/core_catalog/bindings/seq.lm2#L2368)

  initialize and destroy hmm_par_t

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_new_par(m := input_m; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L8) · [khmm.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_146269dc5da7c7de).

- [`seq\hmm_post_decode`](../../docs/core_catalog/bindings/seq.lm2#L2674)

  posterior decoding

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_post_decode(hp := input_hp; hd := input_hd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:262](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L262) · [khmm.h:82](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_896d6db68f4a1387).

- [`seq\hmm_post_state`](../../docs/core_catalog/bindings/seq.lm2#L2597)

  posterior probability at the position on the sequence

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_post_state(hp := input_hp; hd := input_hd; u := input_u; prob := input_prob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:284](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L284) · [khmm.h:80](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d49a601b24731755).

- [`seq\hmm_pre_backward`](../../docs/core_catalog/bindings/seq.lm2#L3691)

  precalculate hp->ae

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_pre_backward(hp := input_hp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:192](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L192) · [khmm.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4fb2bac07983c619).

- [`seq\hmm_simulate`](../../docs/core_catalog/bindings/seq.lm2#L2636)

  simulate sequences

  **Форма вызова:**

  ```lm2
  seq\klib\hmm_simulate(hp := input_hp; L := input_L)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [khmm.c:384](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L384) · [khmm.h:91](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d936d36d9ec5b7c2).

- [`seq\kr_drand_r`](../../docs/core_catalog/bindings/seq.lm2#L3749)

  **Форма вызова:**

  ```lm2
  seq\klib\kr_drand_r(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [krng.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_e04f1401b500c272).

- [`seq\kr_rand_r`](../../docs/core_catalog/bindings/seq.lm2#L3740)

  **Форма вызова:**

  ```lm2
  seq\klib\kr_rand_r(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [krng.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4bd0f812a24298f5).

- [`seq\kr_srand_r`](../../docs/core_catalog/bindings/seq.lm2#L3384)

  **Форма вызова:**

  ```lm2
  seq\klib\kr_srand_r(r := input_r; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [krng.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_876368020a19db7b).

- [`seq\stbds_rand_seed`](../../docs/core_catalog/bindings/seq.lm2#L4877)

  for security against attackers, seed the library with a random number, at least time() but stronger is better

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_rand_seed(seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_ds.h:514](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L514) · [stb_ds.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5bd3b03bb8fc2135).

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
