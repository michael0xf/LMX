# 048. Transactional Outbox

Persist a business change and an outgoing event in a single local transaction.

## Shared scenario

A command changes account 7 to 120 and creates event id=51. The relay sends the event; in the test failure, the process crashes after publish and before markSent.

**Expected observation:** On rollback, neither the change nor the outbox row exists. After commit, both exist. After the test failure, the relay sends id=51 again: the consumer must be able to suppress the duplicate.

**Comparison boundary:** Protocol and ports. One relay, an ordered pending batch, and a unique event-id. Parallel relays require claim/lease. Broker acknowledgment, retries, and an idempotent consumer are specified by the infrastructure; exactly-once delivery is not promised.

## LMX

```lmx
OutboxMessage:
    @: db
    int: accountId
    int: cents
    int: eventId
    write:
        db\updateAccount(accountId; cents)
        db\insertOutbox(eventId; accountId; cents)
    execute:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@write; (db; accountId; cents; eventId)))

RelayMessage:
    @: db
    @: transport
    relay:
        @: batch node\db\pending()
        int: i 0
        while: i < length(batch)
            @: event batch[i]
            node\transport\publish(event := event)
            node\db\markSent(event\id)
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

One relay, an ordered pending batch, and a unique event-id. Parallel relays require claim/lease. Broker acknowledgment, retries, and an idempotent consumer are specified by the infrastructure; exactly-once delivery is not promised.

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

One relay, an ordered pending batch, and a unique event-id. Parallel relays require claim/lease. Broker acknowledgment, retries, and an idempotent consumer are specified by the infrastructure; exactly-once delivery is not promised.

[Standalone listing](examples/go/048_transactional_outbox.go)

## LMX walkthrough

OutboxMessage and RelayMessage are separate owners. db.atomic(write) calls write synchronously; the business row and outbox reside in the same transactional database. transport.publish is an adapter to Message/post or the HTTP profile; its successful return signifies the agreed broker acknowledgment, not execution by the consumer. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

## Comparison

Every version explicitly writes to the outbox before commit and calls markSent after publication. A queue of outgoing Messages at the end of a turn is not by itself equivalent to a durable database outbox.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 393 | 22 |
| Java | 563 | 21 |
| Go | 588 | 23 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Commit the business change and outgoing event in one local database transaction.

**Scenario.** Update account 7 to 120 and create event 51. Relay publishes; inject a crash after publish but before markSent.

**Expected observation.** Rollback leaves neither change nor outbox row. Commit persists both. The crash causes event 51 to be published again, so consumption must be idempotent.

**LMX.** OutboxMessage and RelayMessage are separate owners. db.atomic invokes write synchronously; both rows share a transaction. The transport port uses Message/post or HTTP; successful publish means the chosen broker acknowledgement, not consumer execution. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract.

**Comparison.** Every version inserts before commit and marks sent only after publication. End-of-turn Message staging is not a durable database outbox.

**Scope and limitations.** One relay, ordered batches and unique event IDs are assumed. Parallel relays need claims/leases. No exactly-once delivery is promised.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** OutboxMessage and RelayMessage are separate owners. db.atomic invokes write synchronously; both rows share a transaction. The transport port uses Message/post or HTTP; successful publish means the chosen broker acknowledgement, not consumer execution. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract.
- **Java:** One relay, ordered batches and unique event IDs are assumed. Parallel relays need claims/leases. No exactly-once delivery is promised.
- **Go:** One relay, ordered batches and unique event IDs are assumed. Parallel relays need claims/leases. No exactly-once delivery is promised.

## Sources

- [Chris Richardson — Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html) — Definition, mechanism, and boundaries of guarantees.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
