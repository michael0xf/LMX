# 011. CQRS

Separate the command model from the read model.

## Example

WriteMessage accepts add(5). Until the event is delivered, ReadMessage returns 0. After the projection is delivered, it returns 5.

**Result** — The command changes the write-state and sends snapshot=5; a query returns 0 before delivery and 5 after delivery. A query does not call the command method.

The example has one writer and FIFO delivery without losses or duplicates. A durable outbox, recovery, and a projection version are additionally required for crash-safe deployment; separate GET/POST methods over a shared model alone do not constitute CQRS.

## LMX

```lmx
WriteMessage:
    int:
        balance := 0
        amount
    @: transport
    add:
        throws: Amount
        if: amount < 0
            throw: Amount()
        node\int\balance += amount
        node\@\transport\publish(node\int\balance)

ReadMessage:
    int:
        visible := 0
        snapshot
    return: int
    apply:
        node\int\visible := snapshot
        return: query()
    query:
        return: node\int\visible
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

[Standalone listing](examples/go/011_cqrs.go)

## Comparison

All listings show handlers for two sequential owners and a delivery port; startup runtime/network code is excluded from the length. CQRS allows synchronous projection, but this example deliberately shows an eventual-consistency window.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 271 | 21 |
| Java | 395 | 16 |
| Go | 347 | 12 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — CQRS](https://martinfowler.com/bliki/CQRS.html) — Definition, mechanism, and boundaries of guarantees.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
