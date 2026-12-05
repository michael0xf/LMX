# Вызовы и композиция методов

[Все группы операторов](../operators.ru.md)

Группа: `call`.

## Стандартные методы

### Значения и продолжения

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\done`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L118) | `done(value)` | Создать конечный результат Bounce. |
| [`call\more`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L127) | `more(thunk)` | Сохранить следующий отложенный вызов Bounce. |
| [`call\trampoline`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L139) | `trampoline(current)` | Выполнять продолжения Bounce до получения конечного результата. |

### Проверка границ и управление итерацией

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\between`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx#L10) | `between(left, right)` | Проверить включительные нижнюю и верхнюю границы значения. |
| [`call\iterateUntilStop`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx#L26) | `iterateUntilStop(iteration, body)` | Выполнять объявление итерации и связанное тело до отказа Stop источника. |

### Поиск, сравнение и повтор

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\allOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx#L85) | `allOf(predicates, contract)` | Соединить предикаты с общей сигнатурой и проверять их до первого ложного результата. По умолчанию: `contract` — `0`. |

### Сравнение, цепочки и повторы

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\equals`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx#L23) | `equals(first, second, projection, same)` | Один раз получить проекцию каждого значения и сравнить результаты общим механизмом равенства. По умолчанию: `projection` — `0`, `same` — `0`. |
| [`call\pipe`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx#L38) | `pipe(value, stages)` | Передавать значение через стадии по порядку, сохраняя точный тип последнего результата. |
| [`call\retry`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx#L101) | `retry(operation, retryOn, limit, delay, arguments)` | Повторять вызов по предикату результата, ограничению числа попыток и заданной задержке. По умолчанию: `delay` — `0`, `arguments` — `()`. |

### Обработка значений и полей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\tap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L176) | `tap(value, action)` | Выполнить действие со значением и вернуть исходную запись этого значения. |

### Описание сигнатур

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\->`](../../docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx#L33) | `T0 -> (T1 R)` | Построить сигнатуру из типов входов и последнего типа результата. Здесь показана сигнатура с двумя типами входов `T0`, `T1` и типом результата `R`. |

### Композиция и контракты вызовов

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\adapter`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L199) | `adapter(operation, before, after, contract)` | Построить адаптер с явно заданным внешним контрактом и обработкой входов и результата. |
| [`call\compose`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L24) | `compose(outer, inner)` | Передать результат внутреннего метода внешнему и получить их композицию. |
| [`call\contract`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L276) | `contract(operation, pre, post)` | Добавить предусловие и постусловие к существующей сигнатуре. |
| [`call\fix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L152) | `fix(operation)` | Связать вход self с получаемым методом для рекурсивных вызовов. |
| [`call\guard`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L297) | `guard(operation, accepts)` | Проверить предусловие над аргументами перед вызовом метода. |
| [`call\identity`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L40) | `identity(typeToken)` | Построить метод T → T, возвращающий переданное значение. |
| [`call\memoize`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L120) | `memoize(operation, sameKey)` | Кешировать успешные результаты по снимкам аргументов и выбранному сравнению. По умолчанию: `sameKey` — `0`. |
| [`call\overload`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L335) | `overload(candidates, accepts, contract)` | Выбрать ровно один вариант по явным предикатам и общему внешнему контракту. |
| [`call\permute`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L64) | `permute(operation, permutation)` | Переставить входные позиции метода вместе с их типами и передаваемыми значениями. |
| [`call\predicate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L230) | `predicate(operation)` | Привести логический результат метода к int 0 или 1. |

### Подготовка аргументов

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\curry`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L346) | `curry(operation)` | Разложить вызов на последовательные одноаргументные стадии с точными типами. |
| [`call\flip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L355) | `flip(operation)` | Поменять местами первые два входа метода, сохранив остальные позиции и типы. |
| [`call\partial`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L269) | `partial(operation, prefix)` | Связать начальные аргументы метода и получить метод с оставшимися входами. |
| [`call\record`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L52) | `record(left)` | Получить указатель на полную типизированную запись выбранного значения. |
| [`call\uncurry`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L423) | `uncurry(operation, contract, failures)` | Объединить стадии вызова по явно заданному полному контракту и списку отказов. |

### Вызов с набором аргументов

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\apply`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx#L66) | `apply(operation, args)` | Вызвать метод с переданным массивом фактических аргументов. |

### Отложенные вызовы и ресурсы

| Метод | Форма | Действие |
| --- | --- | --- |
| [`call\bracket`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L152) | `bracket(acquire, release, action, arguments)` | Получить ресурс, выполнить действие и освободить ресурс через finally. По умолчанию: `arguments` — `()`. |
| [`call\force`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L64) | `force(thunk)` | Вызвать отложенное вычисление и получить его типизированный результат. |
| [`call\lazy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L54) | `lazy(operation)` | Построить метод без аргументов, кеширующий первый успешный результат. |
| [`call\once`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L41) | `once(operation)` | Повторно использовать первый успешный результат метода. |
| [`call\recover`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L194) | `recover(operation, handler)` | Передать именованный отказ обработчику и получить результат исходного типа. |
| [`call\repeat`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L73) | `repeat(operation, count, args)` | Выполнить заданное число вызовов с указанными аргументами и собрать результаты. По умолчанию: `args` — `()`. |
| [`call\retryCall`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L113) | `retryCall(operation, attempts, args)` | Повторять вызов при объявленном отказе в пределах заданного числа попыток. По умолчанию: `args` — `()`. |
| [`call\runUntil`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L93) | `runUntil(step, finished, initial)` | Повторять преобразование состояния до выполнения условия завершения. |
| [`call\trace`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L256) | `trace(operation, sink)` | Передать наблюдателю события вызова, сохранив типы аргументов и результата. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

<a id="base-call-forms"></a>
## Сигнатуры и вызов

| Запись | Действие |
| --- | --- |
| `Name :: description` | Создать именованную позиционную сигнатуру по одному описанию входов и результата. |
| `A -> (... R)` | Построить описание сигнатуры из типов входов и последнего типа результата. |
| `method(args)`, `method: args` | Вызвать метод с переданными аргументами при потреблении в CODE. |
| `call(@Code)` | Вызвать указанное тело без явных аргументов. |
| `call(@Arguments @Code)` | Вызвать указанное тело с аргументами из переданного контейнера. |
| `return: T` в DATA | Описать тип результата дочернего метода. |
| `return: value` в CODE | Завершить текущий вызов с результатом; голый `return` завершает вызов без значения. |

DATA метода — его фактический родитель.

```lmx
SumData:
    int: a
    int: b
    return: int

SumSignature :: @SumData
```

`SumSignature` описывает два входа `int` и результат `int`. Структурное описание `SumData` передано целиком через `@SumData`.

[Сигнатуры](../LMX_semantics.ru.md#fn-signature) · [Вызов](../LMX_semantics.ru.md#structural-call)

[Все группы операторов](../operators.ru.md)
