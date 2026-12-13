# 057. Claim Check

Pass a claim-check reference to large data while storing the data itself separately.

## Example

Store an ASCII payload of length 10000 and send only ticket(key,length). The recipient checks the permissions of its store port, reads the blob, and compares the length.

**Result** — A small DTO consisting of two numbers travels through the queue/HTTP; the handler obtains the original payload of length 10000. A length mismatch raises Payload.

ASCII ensures the same length in chars/UTF-16/bytes. Length is no substitute for a digest. The store specifies access, retention, orphan cleanup, rereads, and token expiry; the ticket itself grants no permissions.

## LMX

```lmx
independent: TicketData:
    int: key := 0
    int: size := 0

SenderMessage:
    @: blobs
    @: transport
    []char: payload
    send:
        int: key := blobs\put(payload)
        @: ticket := (int: key := 0; int: size := 0)
        ticket\int\key := key
        ticket\int\size := length(payload)
        transport\publish(ticket := ticket)

ConsumerMessage:
    @: blobs
    @: consume
    @: ticket
    receivePayload:
        throws: Payload
        @: payload := blobs\get(ticket\int\key)
        if: length(payload) != ticket\int\size
            throw: Payload()
        consume(payload := payload)
```

`SenderMessage` and `ConsumerMessage` own separate data. `blobs\put` stores the large object and returns a portable key; `blobs\get` later reads it by that key. Only the ticket containing the key and length travels in the message.

The sender writes the ready `key` and `size` values into the ticket before publishing it. The receiver therefore needs no locals from the sender's completed call. `receivePayload` checks the length of the retrieved object and passes it to `consume`.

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

[Standalone listing](examples/go/057_claim_check.go)

## Comparison

In all variants, blob storage completes first and the ticket is then published. This is consistent with the LMX HTTP profile, which allows cursor/range for a large body.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 390 | 23 |
| Java | 488 | 14 |
| Go | 476 | 13 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure Architecture Center — Claim Check](https://learn.microsoft.com/en-us/azure/architecture/patterns/claim-check) — Definition, mechanism, and boundaries of guarantees.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
