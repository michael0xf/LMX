# Необязательные значения

[Все группы операторов](../operators.ru.md)

Группа: `maybe`.

`Maybe` хранит признак присутствия и само значение. `some` отмечает, что значение есть, а `none` — что его нет. Ноль и пустая строка могут быть [явно переданными значениями](#operator-absence).

`mapOption` преобразует содержимое. Если следующий метод сам возвращает `Maybe`, соединить два шага помогает `bind`.

## Стандартные методы

### Значения и продолжения

| Метод | Форма | Действие |
| --- | --- | --- |
| `maybe.bind` (Maybe) | `bind(input, next)` | Передать присутствующее значение следующему методу, возвращающему Maybe. |
| `maybe.none` | `none()` | Создать Maybe без значения. |
| `maybe.some` | `some(value)` | Создать Maybe с присутствующим значением любого допустимого типа, включая null. |

### Обработка значений и полей

| Метод | Форма | Действие |
| --- | --- | --- |
| `maybe.filterOption` | `filterOption(input, accepts)` | Сохранить присутствующий Maybe, если предикат принимает его значение. |
| `maybe.flattenOption` | `flattenOption(input)` | Снять один уровень вложенности Maybe, сохранив внутренний контейнер. |
| `maybe.foldOption` | `foldOption(input, whenEmpty, whenPresent)` | Выполнить одну ветвь: для отсутствия или для присутствующего значения. |
| `maybe.mapOption` | `mapOption(input, transform)` | Преобразовать присутствующее значение в новый Maybe. |
| `maybe.orElse` | `orElse(input, fallback)` | Вернуть присутствующее значение или уже вычисленное резервное значение. |
| `maybe.orElseGet` | `orElseGet(input, fallback)` | Вернуть присутствующее значение или вызвать резервный метод без аргументов. |
| `maybe.orElseOption` | `orElseOption(input, fallback)` | Вернуть присутствующий Maybe или Maybe, полученный резервным вызовом. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

<a id="operator-absence"></a>
## Если счётчик равен нулю

Возьмём [строку с полем `count`](../operators.ru.md#operator-paths). Счётчик ещё не увеличивался, поэтому записан ноль. У старой версии программы такого поля вообще не было. Условимся подставлять 42 только при отсутствии поля.

| Вход | Что передать в `maybe.orElse` | Результат |
| --- | --- | --- |
| `{"count":0}` | `maybe.some(0)` и 42 | 0 |
| `{}` | `maybe.none()` и 42 | 42 |

![Резервное значение используется только при отсутствии поля.](../figures/maybe-some.ru.svg)

Сравните две строки из [примера MDN с `??` в JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing). Программа печатает 0.

```javascript
const baz = 0 ?? 42;
console.log(baz);
```

Граница аналогии — `null`. В JavaScript выражение `null ?? 42` даёт 42. У `Maybe` признак присутствия хранится отдельно, поэтому `some(null)` сохраняет переданное значение.

Если запасное значение надо читать из [файла настроек](../reading/configuration.ru.md#reading-content), передайте `orElseGet` метод чтения. Он понадобится только при отсутствии поля. Если [разбор JSON](../reading/json.ru.md#reading-example-json-parse) завершился ошибкой, сохраните [причину отказа](result.ru.md#operator-error).

[Все группы операторов](../operators.ru.md)
