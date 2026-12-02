# 010. Event-Driven Architecture

The publisher reports a fact, and subscribers process the event independently.

## Shared scenario

Send a quantity=3 event to Audit and Stock through two Message deliveries.

**Expected observation:** Each address receives one event 3; completion of one handler does not mean completion of the other.

**Comparison scope:** Protocol and ports. Delivery, publication, and processing are different events. A durable broker, replay, deduplication, and exactly-once effects do not follow from two send calls.

## LMX

```lmx
Publisher:
    @: audit
    @: stock
    @: sendEvent
    int: quantity
    publish:
        sendEvent(destination := audit; quantity := quantity)
        sendEvent(destination := stock; quantity := quantity)

Consumer:
    int: total 0
    int: quantity
    receiveEvent:
        node\total += quantity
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

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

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

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/010_event_driven_architecture.go)

## LMX walkthrough

sendEvent(destination:Message-ref,quantity:int)→no result is a supplied adapter for the existing Message send/post; it creates a separate letter with the prepared arguments and delivers receiveEvent in the recipient's sequential turn. Audit and Stock are two separately created executable Messages derived from Consumer.

## Comparison

Explicit recipients make the example deterministic; the subscription catalog can be moved to a separate router Message. Java/Go Delivery must provide the same separate delivery lanes.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 215 | 13 |
| Java | 263 | 11 |
| Go | 241 | 8 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A publisher reports a fact and independent subscribers process the event.

**Scenario.** Deliver an event carrying quantity=3 to Audit and Stock as two Message deliveries.

**Expected observation.** Each address receives one event carrying 3; one handler’s completion does not imply the other’s completion.

**LMX.** sendEvent(destination:Message-ref,quantity:int)→no result is a supplied adapter of existing Message send/post. It forms a separate letter and invokes receiveEvent on the recipient’s serial turn. Audit and Stock are separately created executing Messages based on Consumer.

**Comparison.** Explicit recipients make the example deterministic; a subscription catalog can live in a router Message. Java/Go Delivery must provide equivalent separate delivery lanes.

**Scope and limitations.** Sending, publication, and handling are distinct events. A durable broker, replay, deduplication, and exactly-once effects do not follow from two sends.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** sendEvent(destination:Message-ref,quantity:int)→no result is a supplied adapter of existing Message send/post. It forms a separate letter and invokes receiveEvent on the recipient’s serial turn. Audit and Stock are separately created executing Messages based on Consumer.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Microsoft — Event-driven architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven) — Producers, channels, and independent consumers.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
