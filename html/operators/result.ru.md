# Результаты и отказы

[Все группы операторов](../operators.ru.md)

Группа: `result`.

## Стандартные методы

### Значения и продолжения

| Метод | Форма | Действие |
| --- | --- | --- |
| [`result\bind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L70) (Result) | `bind(input, next)` | Продолжить вычисление с успешным значением Result; сохранить имеющийся отказ. |
| [`result\err`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L60) | `err(reason)` | Создать Result с типизированной причиной отказа. |
| [`result\ok`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L50) | `ok(value)` | Создать успешный Result с типизированным значением. |

### Обработка значений и полей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`result\attempt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L161) | `attempt(operation, args)` | Представить успешный вызов как ok, а объявленный отказ — как err с исходными данными отказа. По умолчанию: `args` — `()`. |
| [`result\foldResult`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L140) | `foldResult(input, onError, onSuccess)` | Выполнить ветвь успеха или отказа с соответствующим значением. |
| [`result\mapErr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L112) | `mapErr(input, transform)` | Преобразовать причину отказа в новый Result. |
| [`result\mapResult`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L100) | `mapResult(input, transform)` | Преобразовать успешное значение в новый Result. |
| [`result\orElseResult`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L126) | `orElseResult(input, fallback)` | Обработать отказ методом, возвращающим Result. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

<a id="base-failures"></a>
## Именованные отказы и обработчики

| Метод | Действие |
| --- | --- |
| `throws` | Объявить конечный список имён обрабатываемых отказов метода. |
| `throw` | Завершить вызов именованным отказом с указанными данными. |
| `catch` | Сгруппировать именованные обработчики с общей DATA. |

[Отказы и обработчики](../LMX_semantics.ru.md#exceptions)

[Все группы операторов](../operators.ru.md)
