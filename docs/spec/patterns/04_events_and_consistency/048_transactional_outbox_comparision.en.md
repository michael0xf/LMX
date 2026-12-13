# 048. Transactional Outbox

Persist a business change and an outgoing event in a single local transaction.

## Example

A command changes account 7 to 120 and creates event id=51. The relay sends the event; in the test failure, the process crashes after publish and before markSent.

**Result** — On rollback, neither the change nor the outbox row exists. After commit, both exist. After the test failure, the relay sends id=51 again: the consumer must be able to suppress the duplicate.

One relay, an ordered pending batch, and a unique event-id. Parallel relays require claim/lease. Broker acknowledgment, retries, and an idempotent consumer are specified by the infrastructure; exactly-once delivery is not promised.

## LMX

```lmx
OutboxMessage:
    @: db
    int: accountId
    int: cents
    int: eventId
    write:
        db\updateAccount(accountId cents)
        db\insertOutbox(eventId accountId cents)
    execute:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@write, (db; accountId; cents; eventId)))

RelayMessage:
    @: db
    @: transport
    relay:
        @: batch := node\@\db\pending()
        int: i := 0
        while: i < length(batch)
            @: event := batch[i]
            node\@\transport\publish(event := event)
            node\@\db\markSent(event\id)
            i += 1
```

OutboxMessage and RelayMessage are separate owners. db.atomic(write) calls write synchronously; the business row and outbox reside in the same transactional database. transport.publish is an adapter to Message/post or the HTTP profile; its successful return signifies the agreed broker acknowledgment, not execution by the consumer. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

[Standalone listing](examples/lmx/048_transactional_outbox.lm3)

## Java

```java
import java.util.List;
record Event(int id,int accountId,int cents) {}
interface OutboxDb {
    void atomic(Runnable body);
    void updateAccount(int id,int cents);
    void insertOutbox(int eventId,int accountId,int cents);
    List<Event> pending();
    void markSent(int eventId);
}
interface Publisher { void publish(Event event); }
final class Outbox {
    static void execute(OutboxDb db,int id,int cents,int eventId) {
        db.atomic(() -> { db.updateAccount(id,cents); db.insertOutbox(eventId,id,cents); });
    }
    static void relay(OutboxDb db,Publisher publisher) {
        for (Event event:db.pending()) {
            publisher.publish(event);
            db.markSent(event.id());
        }
    }
}
```

[Standalone listing](examples/java/048_transactional_outbox.java)

## Go

```go
package patterns
type Event struct { ID,AccountID,Cents int }
type OutboxDB interface {
    Atomic(func() error) error
    UpdateAccount(int,int) error
    InsertOutbox(int,int,int) error
    Pending() ([]Event,error)
    MarkSent(int) error
}
func Execute(db OutboxDB,id,cents,eventID int) error {
    return db.Atomic(func() error {
        if err:=db.UpdateAccount(id,cents); err!=nil { return err }
        return db.InsertOutbox(eventID,id,cents)
    })
}
func Relay(db OutboxDB,publish func(Event) error) error {
    batch,err:=db.Pending(); if err!=nil { return err }
    for _,event:=range batch {
        if err=publish(event); err!=nil { return err }
        if err=db.MarkSent(event.ID); err!=nil { return err }
    }
    return nil
}
```

[Standalone listing](examples/go/048_transactional_outbox.go)

## Comparison

Every version explicitly writes to the outbox before commit and calls markSent after publication. A queue of outgoing Messages at the end of a turn is not by itself equivalent to a durable database outbox.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 390 | 22 |
| Java | 563 | 21 |
| Go | 588 | 23 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Chris Richardson — Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html) — Definition, mechanism, and boundaries of guarantees.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
