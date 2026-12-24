# Результаты и отказы

[Все группы операторов](../operators.ru.md)

Группа: `result`.

`Result` хранит либо успешное значение `ok`, либо причину отказа `err`. Метод `foldResult` выбирает обработчик полученного исхода.

Для преобразования значения используйте `mapResult`, для изменения причины отказа — `mapErr`. Чтобы после успеха вызвать следующий метод, возвращающий `Result`, используйте `bind`.

## Стандартные методы

### Значения и продолжения

| Метод | Форма | Действие |
| --- | --- | --- |
| `result.bind` (Result) | `bind(input, next)` | Продолжить вычисление с успешным значением Result; сохранить имеющийся отказ. |
| `result.err` | `err(reason)` | Создать Result с типизированной причиной отказа. |
| `result.ok` | `ok(value)` | Создать успешный Result с типизированным значением. |

### Обработка значений и полей

| Метод | Форма | Действие |
| --- | --- | --- |
| `result.attempt` | `attempt(operation, args)` | Представить успешный вызов как ok, а объявленный отказ — как err с исходными данными отказа. По умолчанию: `args` — `()`. |
| `result.foldResult` | `foldResult(input, onError, onSuccess)` | Выполнить ветвь успеха или отказа с соответствующим значением. |
| `result.mapErr` | `mapErr(input, transform)` | Преобразовать причину отказа в новый Result. |
| `result.mapResult` | `mapResult(input, transform)` | Преобразовать успешное значение в новый Result. |
| `result.orElseResult` | `orElseResult(input, fallback)` | Обработать отказ методом, возвращающим Result. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

<a id="base-failures"></a>
## Именованные отказы и обработчики

| Метод | Действие |
| --- | --- |
| `throws` | Объявить конечный список имён обрабатываемых отказов метода. |
| `throw` | Завершить вызов именованным отказом с указанными данными. |
| `catch` | Сгруппировать именованные обработчики с общей шапкой. У каждого вызова собственные входы. |

[Отказы и обработчики](../LMX_semantics.ru.md#exceptions)

<a id="operator-error"></a>
### Где остановился разбор

Пусть в [настройках](../reading/configuration.ru.md#reading-content) записано число повторов. Строка `0` задаёт вполне определённое число, `x` не начинается с цифры, а `7x` содержит лишний хвост. Если вернуть во всех сомнительных случаях ноль, мы потеряем причину ошибки.

![При разборе 7x распознана одна цифра. Буква x осталась за ней.](../figures/result-parse.ru.svg)

В [описании `std::from_chars`](https://eel.is/c++draft/charconv.from.chars) у результата два поля. `ec` сообщает об ошибке преобразования, `ptr` указывает, где остановился разбор. Вот проверка на C++17.

```cpp
#include <charconv>
#include <initializer_list>
#include <iostream>
#include <string_view>
#include <system_error>

int main() {
    for (std::string_view text : {"0", "x", "7x"}) {
        int value = 0;
        auto end = text.data() + text.size();
        auto [ptr, ec] = std::from_chars(text.data(), end, value);
        if (ec != std::errc{}) {
            std::cout << "invalid\n";
        } else if (ptr != end) {
            std::cout << "tail\n";
        } else {
            std::cout << value << '\n';
        }
    }
}
```

Вывод по порядку — `0`, `invalid` и `tail`. Число 7 удалось прочитать, но оно заняло только часть [исходного текста](pattern.ru.md#operator-match).

В LMX выбор зависит от того, где обрабатывают исход. `result.err(reason)` можно сохранить и разобрать позже. [`throw`](../LMX_semantics.ru.md#exceptions) завершает вызов, передавая управление обработчику подходящего отказа. Для [отсутствующего поля](maybe.ru.md#operator-absence) может хватить одного признака присутствия.

[Все группы операторов](../operators.ru.md)
