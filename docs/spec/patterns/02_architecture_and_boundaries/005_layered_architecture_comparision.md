# 005. Layered Architecture

В многослойном приложении каждый слой решает свою задачу. Представление передаёт запрос прикладному слою, а тот обращается к данным.

## Пример

Вычислить стоимость трёх единиц товара с ценой 10 через три явно разделённых слоя.

**Результат** — 30.

Физическое разделение по машинам не требуется. Отдельные модули/build rules нужны, чтобы запретить обход слоя на уровне проекта.

## LMX

```lmx
Data:
    return: int
    price:
        return: 10

Application:
    int: quantity
    return: int
    total:
        return: quantity * Data\price()

Presentation:
    int: quantity
    return: int
    handle:
        return: Application\total(quantity)
    demo:
        return: handle(3)
```

Вызов `Presentation\demo()`. Структуры задают слои и явные зависимости вниз. Сокращение: Same-named quantity uses ordinary autofill across the layer call.

[Отдельный листинг](examples/lmx/005_layered_architecture.lm3)

## Java

```java
class Example {
    static class Data { static int price() { return 10; } }
    static class Application {
        static int total(int quantity) { return quantity * Data.price(); }
    }
    static class Presentation {
        static int handle(int quantity) { return Application.total(quantity); }
    }
    static int demo() { return Presentation.handle(3); }
}
```

[Отдельный листинг](examples/java/005_layered_architecture.java)

## Go

```go
package main
func dataPrice() int { return 10 }
func applicationTotal(quantity int) int { return quantity * dataPrice() }
func presentationHandle(quantity int) int { return applicationTotal(quantity) }
func demo() int { return presentationHandle(3) }
```

[Отдельный листинг](examples/go/005_layered_architecture.go)

## Сопоставление

Короткий пример показывает зависимость application от concrete data; это намеренно отличается от инверсии зависимостей следующих трёх паттернов.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 195 | 16 |
| Java | 274 | 10 |
| Go | 217 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft — N-tier architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier) — Различие логических слоёв и физических tiers.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
