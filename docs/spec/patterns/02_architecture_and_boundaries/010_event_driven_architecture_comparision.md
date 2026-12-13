# 010. Event-Driven Architecture

Событие сообщает об уже свершившемся факте. Каждый подписчик сам определяет, как на него отреагировать.

## Пример

Событие quantity=3 направить в Audit и Stock через две Message-доставки.

**Результат** — каждый адрес получает одно событие 3; completion одного обработчика не означает completion другого.

Доставка, публикация и обработка — разные события. Долговечный брокер, replay, deduplication и exactly-once effects не следуют из двух send-вызовов.

## LMX

```lmx
Publisher:
    @: audit
    @: stock
    @: sendEvent
    int: quantity
    publish:
        sendEvent(destination := audit, quantity := quantity)
        sendEvent(destination := stock, quantity := quantity)

Consumer:
    int: total := 0
    int: quantity
    receiveEvent:
        node\int\total += quantity
```

sendEvent(destination:Message-ref,quantity:int)→без результата — supplied адаптер существующего Message send/post; он создаёт отдельное письмо с сформированными аргументами и доставляет receiveEvent в последовательный turn адресата. Audit и Stock — два отдельно созданных исполняемых Message из Consumer.

[Отдельный листинг](examples/lmx/010_event_driven_architecture.lm3)

## Java

```java
class Example {
    interface Delivery { void send(String destination, int quantity); }
    static void publish(int quantity, Delivery delivery) {
        delivery.send("audit", quantity);
        delivery.send("stock", quantity);
    }
    static class Consumer {
        int total;
        void receiveEvent(int quantity) { total += quantity; }
    }
}
```

[Отдельный листинг](examples/java/010_event_driven_architecture.java)

## Go

```go
package main
type Delivery func(destination string, quantity int)
func publish(quantity int, delivery Delivery) {
    delivery("audit", quantity)
    delivery("stock", quantity)
}
type Consumer struct { Total int }
func (c *Consumer) ReceiveEvent(quantity int) { c.Total += quantity }
```

[Отдельный листинг](examples/go/010_event_driven_architecture.go)

## Сопоставление

Явные адресаты делают пример детерминированным; каталог подписок можно вынести в отдельный router Message. Java/Go Delivery обязаны обеспечивать такие же раздельные delivery lanes.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 215 | 13 |
| Java | 263 | 11 |
| Go | 241 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft — Event-driven architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven) — Производители, каналы и независимые потребители.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
