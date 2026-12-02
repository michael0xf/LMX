# 012. Event Sourcing

Reconstruct state from a durable sequence of events.

## Shared scenario

The log contains deltas 100,20,-5. Reconstruct the balance, then append 10 with expected version 3 and reconstruct it again.

**Expected observation:** The balance is 115, then 125. An append with an old version is rejected; replay does not resend external payments.

**Comparison boundary:** Protocol and ports. The listing uses a single event stream without snapshots or schema evolution. The store implements crash durability, checksums, and the transaction log. HTTP admission does not imply a durable append.

## LMX

```lmx
EventMessage:
    @: store
    int: expected
    int: delta
    return: int
    balance:
        @: events node\store\read()
        int: result 0
        int: i 0
        while: i < length(events)
            result += events[i]
            i += 1
        return: result
    append:
        throws: Conflict
        if: !node\store\append(expected; delta)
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

The listing uses a single event stream without snapshots or schema evolution. The store implements crash durability, checksums, and the transaction log. HTTP admission does not imply a durable append.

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

The listing uses a single event stream without snapshots or schema evolution. The store implements crash durability, checksums, and the transaction log. HTTP admission does not imply a durable append.

[Standalone listing](examples/go/012_event_sourcing.go)

## LMX walkthrough

EventMessage owns command handling. store.read() returns an ordered array of int values; append(expected,delta) atomically checks the version and durably appends the event. This is an explicit event-store port, not a property of the arena.

## Comparison

In every language, state is the result of a single fold over the log. Message serializes its own accesses, while the version check also protects the log from other clients.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 248 | 18 |
| Java | 372 | 17 |
| Go | 366 | 13 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Rebuild state from a durable ordered event sequence.

**Scenario.** The stream contains 100,20,-5. Replay, append 10 with expected version 3, and replay again.

**Expected observation.** Balances are 115 then 125. A stale append fails; replay performs no external payments.

**LMX.** EventMessage owns command handling. store.read returns ordered int deltas; append atomically checks version and durably appends. This explicit event-store contract is not an arena property.

**Comparison.** Every version folds the same journal. A serial Message orders its own commands; the version check also protects against other writers.

**Scope and limitations.** One stream only, without snapshots or schema evolution. The store provides durability, checksums and transaction logging. HTTP admission is not durable append.

### Dependencies and execution boundaries

- **LMX:** EventMessage owns command handling. store.read returns ordered int deltas; append atomically checks version and durably appends. This explicit event-store contract is not an arena property.
- **Java:** One stream only, without snapshots or schema evolution. The store provides durability, checksums and transaction logging. HTTP admission is not durable append.
- **Go:** One stream only, without snapshots or schema evolution. The store provides durability, checksums and transaction logging. HTTP admission is not durable append.

## Sources

- [Martin Fowler — Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) — Definition, mechanism, and boundaries of guarantees.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
