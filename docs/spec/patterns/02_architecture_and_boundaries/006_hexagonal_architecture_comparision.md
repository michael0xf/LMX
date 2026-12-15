# 006. Hexagonal Architecture (Ports and Adapters)

Приложение задаёт, какие операции ему нужны от внешнего мира. Такой набор операций называют портом. Адаптер реализует порт для конкретной службы.

## Пример

Одно ядро вычисляет стоимость двух единиц с адаптерами цены 10 и 12.

**Результат** — 20 + 24 = 44; ядро не меняется при замене адаптера.

Адаптеры in-memory. Реальный SQL/HTTP adapter должен выполнять тот же порт с явно выбранными ошибками и временем жизни.

## LMX

```lmx
Adapters:
    return: int
    memory:
        return: 10
    alternate:
        return: 12

Core:
    quantity :int
    price :@
    return: int
    quote:
        return: quantity * price()
    demo:
        return: quote(2, @(Adapters\memory)) + quote(2, @(Adapters\alternate))
```

Вызов `Core\demo()`. price — явно supplied callable; ни глобального service locator, ни поиска реализации по имени нет.

[Отдельный листинг](examples/lmx/006_hexagonal_architecture.lm3)

## Java

```java
import java.util.function.IntSupplier;
class Example {
    static int quote(int quantity, IntSupplier price) {
        return quantity * price.getAsInt();
    }
    static int memory() { return 10; }
    static int alternate() { return 12; }
    static int demo() { return quote(2, Example::memory) + quote(2, Example::alternate); }
}
```

[Отдельный листинг](examples/java/006_hexagonal_architecture.java)

## Go

```go
package main
func quote(quantity int, price func() int) int { return quantity * price() }
func memory() int { return 10 }
func alternate() int { return 12 }
func demo() int { return quote(2, memory) + quote(2, alternate) }
```

[Отдельный листинг](examples/go/006_hexagonal_architecture.go)

## Сопоставление

Во всех языках порт имеет контракт ()→int и вызывается один раз. Функционального порта достаточно; отдельный класс адаптера здесь необязателен.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 187 | 14 |
| Java | 264 | 9 |
| Go | 183 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Alistair Cockburn — Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture) — Исходная статья автора о портах и адаптерах.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
