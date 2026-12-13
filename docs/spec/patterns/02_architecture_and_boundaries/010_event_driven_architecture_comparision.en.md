# 010. Event-Driven Architecture

The publisher reports a fact, and subscribers process the event independently.

## Example

Send a quantity=3 event to Audit and Stock through two Message deliveries.

**Result** — Each address receives one event 3; completion of one handler does not mean completion of the other.

Delivery, publication, and processing are different events. A durable broker, replay, deduplication, and exactly-once effects do not follow from two send calls.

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

sendEvent(destination:Message-ref,quantity:int)→no result is a supplied adapter for the existing Message send/post; it creates a separate letter with the prepared arguments and delivers receiveEvent in the recipient's sequential turn. Audit and Stock are two separately created executable Messages derived from Consumer.

[Separate listing](examples/lmx/010_event_driven_architecture.lm3)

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

[Separate listing](examples/java/010_event_driven_architecture.java)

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

[Separate listing](examples/go/010_event_driven_architecture.go)

## Comparison

Explicit recipients make the example deterministic; the subscription catalog can be moved to a separate router Message. Java/Go Delivery must provide the same separate delivery lanes.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 215 | 13 |
| Java | 263 | 11 |
| Go | 241 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft — Event-driven architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven) — Producers, channels, and independent consumers.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
