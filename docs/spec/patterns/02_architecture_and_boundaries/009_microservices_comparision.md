# 009. Microservices

Микросервисы развёртывают по отдельности. Чтобы получить данные соседа, сервис посылает ему запрос через согласованный интерфейс.

## Пример

Checkout запрашивает стоимость трёх единиц у Catalog по endpoint и route; fixture возвращает 30.

**Результат** — один запрос к https://catalog.example/quote, quantity=3; успешный semantic reply содержит 30.

Нужны два отдельно запускаемых сервиса, HTTP provider, codec/admission и response mapping. Эта таблица считает только ядро; физическая независимость, отказоустойчивость и версии wire-контракта не реализованы листингом.

## LMX

```lmx
Catalog:
    int: quantity
    return: int
    quote:
        return: quantity * 10

Checkout:
    int: quantity
    @: exchange
    return: int
    buy:
        return: exchange(endpoint := "https://catalog.example", route := "/quote", quantity := quantity)
```

Checkout\buy(quantity := 3, exchange := suppliedAdapter). Порт exchange(endpoint:Array<char>, route:Array<char>, quantity:int)→int формирует полный LMX-документ application/lmx, выполняет HTTP exchange, затем возвращает успешный semantic reply; failure передаёт обычным согласованным выходом. Catalog\quote выполняется в Message владельца Catalog.

[Отдельный листинг](examples/lmx/009_microservices.lm3)

## Java

```java
class Example {
    interface Exchange { int quote(String endpoint, String route, int quantity); }
    static int catalog(int quantity) { return quantity * 10; }
    static int buy(int quantity, Exchange exchange) {
        return exchange.quote("https://catalog.example", "/quote", quantity);
    }
}
```

[Отдельный листинг](examples/java/009_microservices.java)

## Go

```go
package main
type Exchange func(endpoint, route string, quantity int) int
func catalog(quantity int) int { return quantity * 10 }
func buy(quantity int, exchange Exchange) int {
    return exchange("https://catalog.example", "/quote", quantity)
}
```

[Отдельный листинг](examples/go/009_microservices.go)

## Сопоставление

LMX уже имеет HTTP transport profile. Java/Go Exchange — тот же явно исключённый адаптер. Общий внешний fixture передаёт quantity=3, проверяет endpoint/route и вызывает catalog; это проверка бизнес-границы, не доказательство сетевого развёртывания.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 186 | 11 |
| Java | 241 | 7 |
| Go | 211 | 6 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [James Lewis and Martin Fowler — Microservices](https://martinfowler.com/articles/microservices.html) — Независимое развёртывание и лёгкие транспортные границы.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
