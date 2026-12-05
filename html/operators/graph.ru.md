# Структуры и граф

[Все группы операторов](../operators.ru.md)

Группа: `graph`.

## Стандартные методы

### Поиск, сравнение и повтор

| Метод | Форма | Действие |
| --- | --- | --- |
| [`graph\equalFields`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx#L37) | `equalFields(first, second, same)` | Рекурсивно сравнить соответствующие поля в их порядке. По умолчанию: `same` — `0`. |

### Поля, свойства и адаптация операций

| Метод | Форма | Действие |
| --- | --- | --- |
| [`graph\asOperand`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L333) | `asOperand(operation, priority)` | Подготовить метод как оператор с указанным приоритетом и исходным контрактом результата. |
| [`graph\assoc`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L67) | `assoc(rows, key, same, keyIndex)` | Найти первую строку с подходящим ключом и вернуть её в Maybe. По умолчанию: `same` — `0`, `keyIndex` — `0`. |
| [`graph\getProperties`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L143) | `getProperties(properties, indicators, same)` | Найти первое свойство с одним из указанных ключей; вернуть ключ, значение и индекс. По умолчанию: `same` — `0`. |
| [`graph\getProperty`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L96) | `getProperty(properties, key, same)` | Найти первое значение свойства по ключу и вернуть его в Maybe. По умолчанию: `same` — `0`. |
| [`graph\mismatch`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L205) | `mismatch(first, second, same)` | Найти первый различающийся индекс или границу общего префикса при разной длине. По умолчанию: `same` — `0`. |
| [`graph\pairlis`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L82) | `pairlis(keys, values, tail)` | Составить строки ключ-значение из двух последовательностей и добавить указанный хвост. По умолчанию: `tail` — `()`. |
| [`graph\removeProperty`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L124) | `removeProperty(properties, key, same)` | Удалить первую пару с данным ключом и вернуть признак удаления. По умолчанию: `same` — `0`. |
| [`graph\searchSequence`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L226) | `searchSequence(items, pattern, same, start)` | Найти начало первого полного совпадения подпоследовательности с указанной позиции. По умолчанию: `same` — `0`, `start` — `0`. |
| [`graph\setProperty`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L110) | `setProperty(properties, key, value, same)` | Изменить первое совпавшее свойство или добавить новую пару ключ-значение. По умолчанию: `same` — `0`. |
| [`graph\substitute`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx#L244) | `substitute(items, oldValue, newValue, same)` | Создать массив с заменой всех элементов, равных указанному значению. По умолчанию: `same` — `0`. |

### Тип значения

| Метод | Форма | Действие |
| --- | --- | --- |
| [`graph\type`](../../docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx#L24) | `type(value)` | Получить канонический TypeRef одного целого значения. |

### Типы полей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`graph\types`](../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx#L24) | `types(source)` | Вернуть TypeRef непосредственных полей в их порядке, сохраняя общие описания типов. |

### Имена и сигнатуры

| Метод | Форма | Действие |
| --- | --- | --- |
| [`graph\names`](../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx#L20) | `names(source)` | Вернуть имена непосредственных полей; безымянные позиции сохраняют типизированное отсутствие имени. |
| [`graph\rename`](../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx#L33) | `rename(source, indices, labels)` | Скопировать граф и заменить имена выбранных полей. |
| [`graph\signature`](../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx#L8) | `signature(operation)` | Получить позиционное описание входов и результата метода. |

### Выбор и композиция полей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`graph\bindFields`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L216) | `bindFields(operation, bindings)` | Задать значения DATA по умолчанию через merge, сохранив входные позиции метода. |
| [`graph\composeData`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L198) | `composeData(code, overlay)` | Объединить фактическую DATA метода с явно переданными данными. |
| [`graph\defaults`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L48) | `defaults(source, fallback)` | Дополнить источник резервными полями; существующие поля источника сохраняются. |
| [`graph\derive`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L59) | `derive(base, extension)` | Построить производную структуру обычной композицией merge. |
| [`graph\diff`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L82) | `diff(before, after)` | Описать различия последовательностей по идентичности записей полей. |
| [`graph\omit`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L19) | `omit(source, indices)` | Создать последовательность без полей с указанными индексами. |
| [`graph\patch`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L129) | `patch(source, change)` | Применить заранее проверенные изменения к новому контейнеру полей. |
| [`graph\project`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L37) | `project(source, indices)` | Глубоко скопировать выбранные поля через одну общую карту графа. |
| [`graph\reorder`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L28) | `reorder(source, permutation)` | Создать последовательность полей по полной проверенной перестановке. |
| [`graph\select`](../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx#L10) | `select(source, indices)` | Выбрать поля по индексам, сохранив их типы и профиль хранения. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

<a id="base-graph-operations"></a>
## Базовые операции с графом

<a id="base-field-paths"></a>
### Пути к полям

| Запись | Действие |
| --- | --- |
| `object\field` | Выбрать поле графа по имени. |
| `object\[n]field` | Выбрать вхождение имени `field` с номером `n`, считая с нуля. |

[Пути](../LMX_semantics.ru.md#references)

<a id="base-graph-composition"></a>
### Композиция и просмотр значений

| Метод | Действие |
| --- | --- |
| `copy(@Source)` | Получить новые слоты с сохранением хранимых адресов целей и их родителей. |
| `merge(@Model @Values)` | Глубоко объединить не менее двух источников через общую карту копирования, сохраняя совместные ссылки и циклы. |
| `import(@Source)` | Открыть корневые константные объявления источника, сохраняя исходные объекты и их родителей. |
| `parent(value)` | Получить структурного родителя; у корня — 0. |
| `length(value)` | Получить число непосредственных полей Structure или элементов Array. |
| `typeof(value)` | Получить TypeRef — ссылку на каноническое системное описание фактического типа. |
| `moveField` | Перенести существующее поле с обновлением размещения и parent, сохранив его имя. |

Без явного аргумента `parent()` и `length()` используют DATA текущего запуска. Явный путь `S\length` выбирает пользовательское поле с этим именем.

```lmx
Original:
    int: x 5
    int: y 8

Copied:
    copy(@Original)
```

У `Copied` новые слоты, содержащие адреса исходных записей `Original`. Объекты, на которые они ссылаются, остаются общими.

[Copy, merge и import](../LMX_semantics.ru.md#composition) · [Заголовок экземпляра](../LMX_semantics.ru.md#header-receivers) · [Описание типа](../LMX_semantics.ru.md#get-type-descriptor)

[Все группы операторов](../operators.ru.md)
