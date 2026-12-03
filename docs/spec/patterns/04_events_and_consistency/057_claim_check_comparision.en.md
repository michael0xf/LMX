# 057. Claim Check

Pass a claim-check reference to large data while storing the data itself separately.

## Shared scenario

Store an ASCII payload of length 10000 and send only ticket(key,length). The recipient checks the permissions of its store port, reads the blob, and compares the length.

**Expected observation:** A small DTO consisting of two numbers travels through the queue/HTTP; the handler obtains the original payload of length 10000. A length mismatch raises Payload.

**Comparison boundary:** Protocol and ports. ASCII ensures the same length in chars/UTF-16/bytes. Length is no substitute for a digest. The store specifies access, retention, orphan cleanup, rereads, and token expiry; the ticket itself grants no permissions.

## LMX

```lmx
independent: TicketData:
    int: key 0
    int: size 0

SenderMessage:
    @: blobs
    @: transport
    []char: payload
    send:
        int: key blobs\put(payload)
        @: ticket (int: key 0; int: size 0)
        ticket\key := key
        ticket\size := length(payload)
        transport\publish(ticket := ticket)

ConsumerMessage:
    @: blobs
    @: consume
    @: ticket
    receivePayload:
        throws: Payload
        @: payload blobs\get(ticket\key)
        if: length(payload) != ticket\size
            throw: Payload()
        consume(payload := payload)
```

SenderMessage and ConsumerMessage are different owners. blobs.put/get is explicit external blob storage; transport.publish(ticket) uses Message/post or the documented HTTP application/lmx. Key is a portable identifier, not an arena address. The full payload does not enter the Message. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract. TicketData has an independent root; the sender copies ready-made primitive leaves and explicitly writes key/size before publish. The recipient receives values, not an initializer referring to a sender frame that has already finished.

[Standalone listing](examples/lmx/057_claim_check.lm3)

## Java

```java
import java.util.function.Consumer;
record Ticket(int key,int size) {}
interface Blobs { int put(String payload); String get(int key); }
final class ClaimCheck {
    static void send(Blobs blobs,Consumer<Ticket> publish,String payload) {
        int key=blobs.put(payload);
        publish.accept(new Ticket(key,payload.length()));
    }
    static void receive(Blobs blobs,Consumer<String> consume,Ticket ticket) {
        String payload=blobs.get(ticket.key());
        if (payload.length()!=ticket.size()) throw new IllegalStateException("payload");
        consume.accept(payload);
    }
}
```

ASCII ensures the same length in chars/UTF-16/bytes. Length is no substitute for a digest. The store specifies access, retention, orphan cleanup, rereads, and token expiry; the ticket itself grants no permissions.

[Standalone listing](examples/java/057_claim_check.java)

## Go

```go
package patterns
import "fmt"
type Ticket struct { Key,Size int }
type Blobs interface { Put(string) (int,error); Get(int) (string,error) }
func Send(blobs Blobs,publish func(Ticket) error,payload string) error {
    key,err:=blobs.Put(payload); if err!=nil { return err }
    return publish(Ticket{key,len(payload)})
}
func Receive(blobs Blobs,consume func(string) error,ticket Ticket) error {
    payload,err:=blobs.Get(ticket.Key); if err!=nil { return err }
    if len(payload)!=ticket.Size { return fmt.Errorf("payload") }
    return consume(payload)
}
```

ASCII ensures the same length in chars/UTF-16/bytes. Length is no substitute for a digest. The store specifies access, retention, orphan cleanup, rereads, and token expiry; the ticket itself grants no permissions.

[Standalone listing](examples/go/057_claim_check.go)

## LMX walkthrough

SenderMessage and ConsumerMessage are different owners. blobs.put/get is explicit external blob storage; transport.publish(ticket) uses Message/post or the documented HTTP application/lmx. Key is a portable identifier, not an arena address. The full payload does not enter the Message. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract. TicketData has an independent root; the sender copies ready-made primitive leaves and explicitly writes key/size before publish. The recipient receives values, not an initializer referring to a sender frame that has already finished.

## Comparison

In all variants, blob storage completes first and the ticket is then published. This is consistent with the LMX HTTP profile, which allows cursor/range for a large body.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 390 | 23 |
| Java | 488 | 14 |
| Go | 476 | 13 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Send a compact claim ticket while retaining the large payload externally.

**Scenario.** Store 10000 ASCII characters and publish only ticket(key,length). The receiver uses its authorized store port to fetch and validate length.

**Expected observation.** The queue/HTTP carries two integers; the consumer obtains the original 10000-character payload. A length mismatch raises Payload.

**LMX.** SenderMessage and ConsumerMessage are separate owners. blobs.put/get is explicit external storage; publish uses Message/post or the documented application/lmx HTTP profile. Key is portable, never an arena address; the body is not in the Message. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract. TicketData has an independent root; the sender copies ready primitive leaves and explicitly writes key/size before publish. The receiver obtains values, not an initializer referring to an expired sender frame.

**Comparison.** All versions persist the blob before publishing the ticket. LMX HTTP also supports cursor/range bodies for this role.

**Scope and limitations.** ASCII makes length comparable across char, UTF-16 and byte representations. Length is not a digest. Authorization, retention, orphan cleanup and expiry remain store policy; a ticket grants no automatic authority.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** SenderMessage and ConsumerMessage are separate owners. blobs.put/get is explicit external storage; publish uses Message/post or the documented application/lmx HTTP profile. Key is portable, never an arena address; the body is not in the Message. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract. TicketData has an independent root; the sender copies ready primitive leaves and explicitly writes key/size before publish. The receiver obtains values, not an initializer referring to an expired sender frame.
- **Java:** ASCII makes length comparable across char, UTF-16 and byte representations. Length is not a digest. Authorization, retention, orphan cleanup and expiry remain store policy; a ticket grants no automatic authority.
- **Go:** ASCII makes length comparable across char, UTF-16 and byte representations. Length is not a digest. Authorization, retention, orphan cleanup and expiry remain store policy; a ticket grants no automatic authority.

## Sources

- [Microsoft Azure Architecture Center — Claim Check](https://learn.microsoft.com/en-us/azure/architecture/patterns/claim-check) — Definition, mechanism, and boundaries of guarantees.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
