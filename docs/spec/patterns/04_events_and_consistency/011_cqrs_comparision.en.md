# 011. CQRS

Separate the command model from the read model.

## Shared scenario

WriteMessage accepts add(5). Until the event is delivered, ReadMessage returns 0. After the projection is delivered, it returns 5.

**Expected observation:** The command changes the write-state and sends snapshot=5; a query returns 0 before delivery and 5 after delivery. A query does not call the command method.

**Comparison boundary:** Protocol and ports. The example has one writer and FIFO delivery without losses or duplicates. A durable outbox, recovery, and a projection version are additionally required for crash-safe deployment; separate GET/POST methods over a shared model alone do not constitute CQRS.

## LMX

```lmx
WriteMessage:
    int: balance 0
    int: amount
    @: transport
    add:
        throws: Amount
        if: amount < 0
            throw: Amount()
        node\balance += amount
        node\transport\publish(node\balance)

ReadMessage:
    int: visible 0
    int: snapshot
    return: int
    apply:
        node\visible := snapshot
        return: query()
    query:
        return: node\visible
```

WriteMessage and ReadMessage are templates of two separate executable Messages. transport.publish(snapshot) is an explicit adapter to post/Message with a single projection recipient. It can use HTTP §32 with application/lmx and correlation; this is not a capability missing from LMX.

[Standalone listing](examples/lmx/011_cqrs.lm3)

## Java

```java
import java.util.function.IntConsumer;
final class WriteModel {
    private int balance;
    private final IntConsumer publish;
    WriteModel(IntConsumer publish) { this.publish=publish; }
    void add(int amount) {
        if (amount<0) throw new IllegalArgumentException("amount");
        balance+=amount;
        publish.accept(balance);
    }
}
final class ReadModel {
    private int visible;
    int apply(int snapshot) { visible=snapshot; return visible; }
    int query() { return visible; }
}
```

The example has one writer and FIFO delivery without losses or duplicates. A durable outbox, recovery, and a projection version are additionally required for crash-safe deployment; separate GET/POST methods over a shared model alone do not constitute CQRS.

[Standalone listing](examples/java/011_cqrs.java)

## Go

```go
package patterns
import "fmt"
type WriteModel struct { Balance int; Publish func(int) }
func (w *WriteModel) Add(amount int) error {
    if amount < 0 { return fmt.Errorf("amount") }
    w.Balance += amount
    w.Publish(w.Balance)
    return nil
}
type ReadModel struct { Visible int }
func (r *ReadModel) Apply(snapshot int) int { r.Visible=snapshot; return r.Visible }
func (r *ReadModel) Query() int { return r.Visible }
```

The example has one writer and FIFO delivery without losses or duplicates. A durable outbox, recovery, and a projection version are additionally required for crash-safe deployment; separate GET/POST methods over a shared model alone do not constitute CQRS.

[Standalone listing](examples/go/011_cqrs.go)

## LMX walkthrough

WriteMessage and ReadMessage are templates of two separate executable Messages. transport.publish(snapshot) is an explicit adapter to post/Message with a single projection recipient. It can use HTTP §32 with application/lmx and correlation; this is not a capability missing from LMX.

## Comparison

All listings show handlers for two sequential owners and a delivery port; startup runtime/network code is excluded from the length. CQRS allows synchronous projection, but this example deliberately shows an eventual-consistency window.

### Minor notation variants

Positional arguments can be written as named arguments, and a boolean return can be expressed through if/return. Such local changes to the notation and calls of leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 257 | 19 |
| Java | 395 | 16 |
| Go | 347 | 12 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Separate the command model from the read model.

**Scenario.** WriteMessage accepts add(5). ReadMessage returns 0 before projection delivery and 5 after delivery.

**Expected observation.** The command updates write-state and emits snapshot 5; queries observe 0 then 5 without calling command behavior.

**LMX.** The two templates are launched as separate executing Messages. transport.publish is an explicit post/Message adapter to the projection. It can use the existing HTTP application/lmx profile and correlation.

**Comparison.** Every listing contains two serial owners and a delivery port, excluding runtime startup and networking. The example deliberately exposes an eventual-consistency window.

**Scope and limitations.** One writer and FIFO delivery without loss/duplicates are assumed. Durable outbox, recovery and projection versioning are separate requirements; separate GET/POST methods over one model do not alone establish CQRS.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** The two templates are launched as separate executing Messages. transport.publish is an explicit post/Message adapter to the projection. It can use the existing HTTP application/lmx profile and correlation.
- **Java:** One writer and FIFO delivery without loss/duplicates are assumed. Durable outbox, recovery and projection versioning are separate requirements; separate GET/POST methods over one model do not alone establish CQRS.
- **Go:** One writer and FIFO delivery without loss/duplicates are assumed. Durable outbox, recovery and projection versioning are separate requirements; separate GET/POST methods over one model do not alone establish CQRS.

## Sources

- [Martin Fowler — CQRS](https://martinfowler.com/bliki/CQRS.html) — Definition, mechanism, and boundaries of guarantees.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
