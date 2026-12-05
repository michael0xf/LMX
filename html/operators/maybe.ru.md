# Необязательные значения

[Все группы операторов](../operators.ru.md)

Группа: `maybe`.

## Стандартные методы

### Значения и продолжения

| Метод | Форма | Действие |
| --- | --- | --- |
| [`maybe\bind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L30) (Maybe) | `bind(input, next)` | Передать присутствующее значение следующему методу, возвращающему Maybe. |
| [`maybe\none`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L22) | `none()` | Создать Maybe без значения. |
| [`maybe\some`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L14) | `some(value)` | Создать Maybe с присутствующим значением любого допустимого типа, включая null. |

### Обработка значений и полей

| Метод | Форма | Действие |
| --- | --- | --- |
| [`maybe\filterOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L24) | `filterOption(input, accepts)` | Сохранить присутствующий Maybe, если предикат принимает его значение. |
| [`maybe\flattenOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L89) | `flattenOption(input)` | Снять один уровень вложенности Maybe, сохранив внутренний контейнер. |
| [`maybe\foldOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L80) | `foldOption(input, whenEmpty, whenPresent)` | Выполнить одну ветвь: для отсутствия или для присутствующего значения. |
| [`maybe\mapOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L12) | `mapOption(input, transform)` | Преобразовать присутствующее значение в новый Maybe. |
| [`maybe\orElse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L41) | `orElse(input, fallback)` | Вернуть присутствующее значение или уже вычисленное резервное значение. |
| [`maybe\orElseGet`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L51) | `orElseGet(input, fallback)` | Вернуть присутствующее значение или вызвать резервный метод без аргументов. |
| [`maybe\orElseOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L64) | `orElseOption(input, fallback)` | Вернуть присутствующий Maybe или Maybe, полученный резервным вызовом. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

[Все группы операторов](../operators.ru.md)
