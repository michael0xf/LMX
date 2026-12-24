# Текстовые шаблоны

[Все группы операторов](../operators.ru.md)

Группа: `pattern`.

`Pattern` описывает, какие элементы принять и что сохранить из совпадения. Составьте шаблон из последовательностей, альтернатив и повторений. Затем решите, нужен ли [фрагмент или вся строка](#operator-match).

## Стандартные методы

### Композиция шаблонов

| Метод | Форма | Действие |
| --- | --- | --- |
| `pattern.ahead` | `ahead(pattern)` | Проверить шаблон впереди, сохранив текущую позицию. |
| `pattern.atomic` | `atomic(pattern)` | Зафиксировать первый выбранный вариант внутреннего шаблона. |
| `pattern.behind` | `behind(pattern)` | Проверить шаблон перед текущей позицией. |
| `pattern.capture` | `capture(name, pattern)` | Сохранить совпавший фрагмент под указанным именем. |
| `pattern.choice` | `choice(patterns)` | Выбрать подходящую альтернативу в заданном порядке. |
| `pattern.notAhead` | `notAhead(pattern)` | Проверить отсутствие совпадения впереди, сохранив текущую позицию. |
| `pattern.notBehind` | `notBehind(pattern)` | Проверить отсутствие совпадения перед текущей позицией. |
| `pattern.repeated` | `repeated(pattern, minimum, maximum, order)` | Повторить шаблон в заданных границах количества повторений. По умолчанию: `minimum` — `0`, `maximum` — `unbounded`, `order` — `extendFirst`. |
| `pattern.then` (Pattern) | `then(patterns)` | Соединить шаблоны в последовательное сопоставление. `patterns` передаёт одну последовательность шаблонов. |

### Число повторений шаблона

| Метод | Форма | Действие |
| --- | --- | --- |
| `pattern.atLeast` | `atLeast(left, right)` | Задать минимальное число повторений шаблона. |
| `pattern.atMost` | `atMost(left, right)` | Задать максимальное число повторений шаблона. |
| `pattern.optional` | `optional(left)` | Построить шаблон для нуля или одного совпадения. Запись в выражении: `left optional`. |
| `pattern.times` | `times(left, right)` | Задать точное число повторений шаблона. |

### Поиск совпадений и обработка результатов

| Метод | Форма | Действие |
| --- | --- | --- |
| `pattern.captureSpans` | `captureSpans(result, name)` | Получить границы всех захватов с указанным именем. |
| `pattern.captureValue` | `captureValue(result, name)` | Получить Maybe со значением последнего захвата указанного имени. |
| `pattern.captureValues` | `captureValues(result, name)` | Получить значения всех захватов с указанным именем. |
| `pattern.contains` | `contains(source, pattern)` | Проверить наличие совпадения в источнике. |
| `pattern.eachMatch` | `eachMatch(source, pattern)` | Последовательно получать совпадения в источнике. |
| `pattern.find` | `find(source, pattern)` | Найти первое подходящее совпадение. |
| `pattern.hasPrefix` | `hasPrefix(source, pattern)` | Проверить совпадение в начале источника. |
| `pattern.hasSuffix` | `hasSuffix(source, pattern)` | Проверить совпадение в конце источника. |
| `pattern.lastCapture` | `lastCapture(result, name)` | Получить Maybe с границами последнего захвата указанного имени. |
| `pattern.matchAt` | `matchAt(source, pattern, position)` | Найти совпадение, начинающееся в указанной позиции. |
| `pattern.matchedSpan` | `matchedSpan(result)` | Получить границы полного совпадения. |
| `pattern.matchedValue` | `matchedValue(result)` | Получить значение полного совпавшего фрагмента. |
| `pattern.matches` | `matches(source, pattern)` | Проверить совпадение шаблона со всем источником. |
| `pattern.replace` | `replace(source, pattern, replacement)` | Создать источник с заменой совпадений. |
| `pattern.replaceFirst` | `replaceFirst(source, pattern, replacement)` | Создать источник с заменой первого совпадения. |
| `pattern.split` | `split(source, pattern)` | Разделить источник по совпадениям шаблона. |
| `pattern.wholeMatch` | `wholeMatch(source, pattern)` | Вернуть Maybe с совпадением, покрывающим весь источник. |

### Примитивные шаблоны

| Метод | Форма | Действие |
| --- | --- | --- |
| `pattern.boundaryOf` | `boundaryOf(predicate)` | Проверить границу источника заданным предикатом. |
| `pattern.element` | `element(value)` | Построить шаблон для одного целого типизированного элемента. |
| `pattern.literal` | `literal(value)` | Построить шаблон для буквальной последовательности элементов выбранного источника. |
| `pattern.noneOf` | `noneOf(values)` | Сопоставить один элемент вне заданного набора. |
| `pattern.oneOf` | `oneOf(values)` | Сопоставить один элемент из заданного набора. |
| `pattern.sameAs` | `sameAs(name)` | Сопоставить содержимое с ранее именованным захватом. |
| `pattern.satisfy` | `satisfy(predicate)` | Сопоставить элемент, принятый предикатом. |
| `pattern.within` | `within(first, last, order)` | Сопоставить элемент включительного диапазона значений. По умолчанию: `order` — `0`. |

### Источники массивов

| Метод | Форма | Действие |
| --- | --- | --- |
| `pattern.arrayView` | `arrayView(items)` | Подготовить конечный типизированный массив как источник Pattern. |

### Текстовые источники

| Метод | Форма | Действие |
| --- | --- | --- |
| `pattern.byteText` | `byteText(source)` | Подготовить источник в профиле байтового текста. |
| `pattern.utf8Text` | `utf8Text(source)` | Подготовить источник в профиле текста UTF-8. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

<a id="base-match"></a>
## Выбор ветви по Pattern

| Метод | Действие |
| --- | --- |
| `match` | Выбрать ветвь по контракту выбранного семейства Pattern. |

[Выбор ветви](../LMX_semantics.ru.md#branches)

<a id="operator-match"></a>
### Поиск фрагмента и проверка всей строки

Строка `7x` содержит цифру. Можно ли использовать её как [число повторов](result.ru.md#operator-error)? Для этого цифры должны занимать всю строку.

«Если вся строка соответствует шаблону регулярного выражения, вернуть соответствующий объект Match». [Справочник Python, re.fullmatch, перевод](https://docs.python.org/3/library/re.html#re.fullmatch)

Для десятичного числа без знака построим шаблон из одной или нескольких цифр. `oneOf` задаёт набор допустимых символов, а второй аргумент `repeated` задаёт минимальное число повторений. В профиле `byteText` каждая цифра ASCII занимает один байт.

```lmx
source :@ pattern.byteText("7x")
digit :@ pattern.oneOf("0123456789")
digits :@ pattern.repeated(digit 1)
first :@ pattern.find(source digits)
whole :int pattern.matches(source digits)
```

В `first` есть совпадение для `7`. Поле `whole` равно 0 из-за оставшейся буквы `x`. Уберите букву, и `whole` станет равным 1. Если оставить только букву, поиск тоже закончится без совпадения.

![Поиск находит 7 в первых двух строках. Вся строка совпадает только во втором случае.](../figures/pattern-match.ru.svg)

Если нужны границы полного совпадения, `pattern.wholeMatch` вернёт его в [Maybe](maybe.ru.md#operator-absence). Для проверки только начала или конца строки служат [предикаты границы](../LMX_semantics.ru.md#pattern-boundary-predicates). Сравните [поиск](../reading/patterns-parsing.ru.md#reading-example-patterns-parsing-search) и [проверку всей строки](../reading/patterns-parsing.ru.md#reading-example-patterns-parsing-whole) в статье о разборе текста.

[Все группы операторов](../operators.ru.md)
