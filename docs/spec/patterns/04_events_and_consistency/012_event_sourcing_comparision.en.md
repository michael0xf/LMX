# 012. Event Sourcing

Reconstruct state from a durable sequence of events.

## Example

The log contains deltas 100,20,-5. Reconstruct the balance, then append 10 with expected version 3 and reconstruct it again.

**Result** — The balance is 115, then 125. An append with an old version is rejected; replay does not resend external payments.

The listing uses a single event stream without snapshots or schema evolution. The store implements crash durability, checksums, and the transaction log. HTTP admission does not imply a durable append.

## LMX

```lmx
EventMessage:
    @: store
    int: expected
    int: delta
    return: int
    balance:
        @: events := node\@\store\read()
        int: result := 0
        int: i := 0
        while: i < length(events)
            result += events[i]
            i += 1
        return: result
    append:
        throws: Conflict
        if: !node\@\store\append(expected delta)
            throw: Conflict()
        return: balance()
```

EventMessage owns command handling. store.read() returns an ordered array of int values; append(expected,delta) atomically checks the version and durably appends the event. This is an explicit event-store port, not a property of the arena.

[Standalone listing](examples/lmx/012_event_sourcing.lm3)

## Java

```java
interface EventStore {
    int[] read();
    boolean append(int expected,int delta);
}
final class EventAccount {
    private final EventStore store;
    EventAccount(EventStore store) { this.store=store; }
    int balance() {
        int result=0;
        for (int delta:store.read()) result+=delta;
        return result;
    }
    int append(int expected,int delta) {
        if (!store.append(expected,delta)) throw new IllegalStateException("conflict");
        return balance();
    }
}
```

[Standalone listing](examples/java/012_event_sourcing.java)

## Go

```go
package patterns
import "fmt"
type EventStore interface { Read() []int; Append(int,int) bool }
type EventAccount struct { Store EventStore }
func (a *EventAccount) Balance() int {
    result:=0
    for _,delta:=range a.Store.Read() { result+=delta }
    return result
}
func (a *EventAccount) Append(expected,delta int) (int,error) {
    if !a.Store.Append(expected,delta) { return 0,fmt.Errorf("conflict") }
    return a.Balance(),nil
}
```

[Standalone listing](examples/go/012_event_sourcing.go)

## Comparison

In every language, state is the result of a single fold over the log. Message serializes its own accesses, while the version check also protects the log from other clients.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 247 | 18 |
| Java | 372 | 17 |
| Go | 366 | 13 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) — Definition, mechanism, and boundaries of guarantees.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
