# 086. Idempotent Consumer / Transactional Inbox

Suppress a repeated business action using a stable delivery identifier.

## Example

Deliver subscriber=7,event=51,delta=5 twice with an initial balance=100. The first commit succeeds, but the ACK is lost, so the broker redelivers.

**Result** — After both deliveries, balance=105 and there is exactly one inbox record (7,51). Both successful processing attempts may ACK. If the transaction fails, neither the marker nor the change remains, and no ACK is sent.

Added item 86. The invariant is limited to a single transactional database; an inbox record does not make an external payment exactly-once. Key retention, a retry with the same id and a different payload, poison messages, and retries require an explicit contract.

## LMX

```lmx
InboxMessage:
    @: db
    @: broker
    int: subscriber
    int: eventId
    int: delta
    apply:
        if: db\tryInsert(subscriber eventId)
            db\addBalance(delta)
    ---
    receiveEvent:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@apply, (db; broker; subscriber; eventId; delta)))
        broker\ack(eventId)
```

InboxMessage is the sole owner of the handler, but deduplication is stored in the database. tryInsert(subscriber,event) uses a unique key and returns false for an already committed record; the balance change and insertion belong to a single db.atomic. ack is an explicit broker port used after commit. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

[Standalone listing](examples/lmx/086_idempotent_consumer_inbox.lm3)

## Java

```java
interface InboxDb {
    void atomic(Runnable body);
    boolean tryInsert(int subscriber,int eventId);
    void addBalance(int delta);
}
interface Broker { void ack(int eventId); }
final class Inbox {
    static void receive(InboxDb db,Broker broker,int subscriber,int eventId,int delta) {
        db.atomic(() -> {
            if (db.tryInsert(subscriber,eventId)) db.addBalance(delta);
        });
        broker.ack(eventId);
    }
}
```

[Standalone listing](examples/java/086_idempotent_consumer_inbox.java)

## Go

```go
package patterns
type InboxDB interface {
    Atomic(func() error) error
    TryInsert(int,int) (bool,error)
    AddBalance(int) error
}
type Broker interface { Ack(int) error }
func Receive(db InboxDB,broker Broker,subscriber,eventID,delta int) error {
    err:=db.Atomic(func() error {
        inserted,err:=db.TryInsert(subscriber,eventID)
        if err!=nil { return err }
        if !inserted { return nil }
        return db.AddBalance(delta)
    })
    if err!=nil { return err }
    return broker.Ack(eventID)
}
```

[Standalone listing](examples/go/086_idempotent_consumer_inbox.go)

## Comparison

All variants tie a durable marker to the business change in one transaction. An ordinary in-memory set works for the lifetime of one process, but is not equivalent to a transactional inbox after restart.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 251 | 14 |
| Java | 337 | 14 |
| Go | 405 | 17 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Chris Richardson — Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) — Definition, mechanism, and boundaries of guarantees.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
