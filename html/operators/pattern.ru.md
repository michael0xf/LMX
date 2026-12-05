# Текстовые шаблоны

[Все группы операторов](../operators.ru.md)

Группа: `pattern`.

## Стандартные методы

### Композиция шаблонов

| Метод | Форма | Действие |
| --- | --- | --- |
| [`pattern\ahead`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L395) | `ahead(pattern)` | Проверить шаблон впереди, сохранив текущую позицию. |
| [`pattern\atomic`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L269) | `atomic(pattern)` | Зафиксировать первый выбранный вариант внутреннего шаблона. |
| [`pattern\behind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L419) | `behind(pattern)` | Проверить шаблон перед текущей позицией. |
| [`pattern\capture`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L310) | `capture(name, pattern)` | Сохранить совпавший фрагмент под указанным именем. |
| [`pattern\choice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L44) | `choice(patterns)` | Выбрать подходящую альтернативу в заданном порядке. |
| [`pattern\notAhead`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L407) | `notAhead(pattern)` | Проверить отсутствие совпадения впереди, сохранив текущую позицию. |
| [`pattern\notBehind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L431) | `notBehind(pattern)` | Проверить отсутствие совпадения перед текущей позицией. |
| [`pattern\repeated`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L166) | `repeated(pattern, minimum, maximum, order)` | Повторить шаблон в заданных границах количества повторений. По умолчанию: `minimum` — `0`, `maximum` — `unbounded`, `order` — `extendFirst`. |
| [`pattern\then`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L31) (Pattern) | `then(patterns)` | Соединить шаблоны в последовательное сопоставление. `patterns` передаёт одну последовательность шаблонов. |

### Число повторений шаблона

| Метод | Форма | Действие |
| --- | --- | --- |
| [`pattern\atLeast`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx#L35) | `atLeast(left, right)` | Задать минимальное число повторений шаблона. |
| [`pattern\atMost`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx#L39) | `atMost(left, right)` | Задать максимальное число повторений шаблона. |
| [`pattern\optional`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx#L53) | `optional(left)` | Построить шаблон для нуля или одного совпадения. Запись в выражении: `left optional`. |
| [`pattern\times`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx#L31) | `times(left, right)` | Задать точное число повторений шаблона. |

### Поиск совпадений и обработка результатов

| Метод | Форма | Действие |
| --- | --- | --- |
| [`pattern\captureSpans`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L214) | `captureSpans(result, name)` | Получить границы всех захватов с указанным именем. |
| [`pattern\captureValue`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L248) | `captureValue(result, name)` | Получить Maybe со значением последнего захвата указанного имени. |
| [`pattern\captureValues`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L261) | `captureValues(result, name)` | Получить значения всех захватов с указанным именем. |
| [`pattern\contains`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L148) | `contains(source, pattern)` | Проверить наличие совпадения в источнике. |
| [`pattern\eachMatch`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L133) | `eachMatch(source, pattern)` | Последовательно получать совпадения в источнике. |
| [`pattern\find`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L107) | `find(source, pattern)` | Найти первое подходящее совпадение. |
| [`pattern\hasPrefix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L158) | `hasPrefix(source, pattern)` | Проверить совпадение в начале источника. |
| [`pattern\hasSuffix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L168) | `hasSuffix(source, pattern)` | Проверить совпадение в конце источника. |
| [`pattern\lastCapture`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L236) | `lastCapture(result, name)` | Получить Maybe с границами последнего захвата указанного имени. |
| [`pattern\matchAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L38) | `matchAt(source, pattern, position)` | Найти совпадение, начинающееся в указанной позиции. |
| [`pattern\matchedSpan`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L199) | `matchedSpan(result)` | Получить границы полного совпадения. |
| [`pattern\matchedValue`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L206) | `matchedValue(result)` | Получить значение полного совпавшего фрагмента. |
| [`pattern\matches`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L190) | `matches(source, pattern)` | Проверить совпадение шаблона со всем источником. |
| [`pattern\replace`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L302) | `replace(source, pattern, replacement)` | Создать источник с заменой совпадений. |
| [`pattern\replaceFirst`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L279) | `replaceFirst(source, pattern, replacement)` | Создать источник с заменой первого совпадения. |
| [`pattern\split`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L327) | `split(source, pattern)` | Разделить источник по совпадениям шаблона. |
| [`pattern\wholeMatch`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L49) | `wholeMatch(source, pattern)` | Вернуть Maybe с совпадением, покрывающим весь источник. |

### Примитивные шаблоны

| Метод | Форма | Действие |
| --- | --- | --- |
| [`pattern\boundaryOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L210) | `boundaryOf(predicate)` | Проверить границу источника заданным предикатом. |
| [`pattern\element`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L430) | `element(value)` | Построить шаблон для одного целого типизированного элемента. |
| [`pattern\literal`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L60) | `literal(value)` | Построить шаблон для буквальной последовательности элементов выбранного источника. |
| [`pattern\noneOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L105) | `noneOf(values)` | Сопоставить один элемент вне заданного набора. |
| [`pattern\oneOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L103) | `oneOf(values)` | Сопоставить один элемент из заданного набора. |
| [`pattern\sameAs`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L243) | `sameAs(name)` | Сопоставить содержимое с ранее именованным захватом. |
| [`pattern\satisfy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L179) | `satisfy(predicate)` | Сопоставить элемент, принятый предикатом. |
| [`pattern\within`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L141) | `within(first, last, order)` | Сопоставить элемент включительного диапазона значений. По умолчанию: `order` — `0`. |

### Источники массивов

| Метод | Форма | Действие |
| --- | --- | --- |
| [`pattern\arrayView`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx#L23) | `arrayView(items)` | Подготовить конечный типизированный массив как источник Pattern. |

### Текстовые источники

| Метод | Форма | Действие |
| --- | --- | --- |
| [`pattern\byteText`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx#L133) | `byteText(source)` | Подготовить источник в профиле байтового текста. |
| [`pattern\utf8Text`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx#L126) | `utf8Text(source)` | Подготовить источник в профиле текста UTF-8. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

<a id="base-match"></a>
## Выбор ветви по Pattern

| Метод | Действие |
| --- | --- |
| `match` | Выбрать ветвь по контракту выбранного семейства Pattern. |

[Выбор ветви](../LMX_semantics.ru.md#branches)

[Все группы операторов](../operators.ru.md)
