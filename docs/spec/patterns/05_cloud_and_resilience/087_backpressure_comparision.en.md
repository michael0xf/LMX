# 087. Backpressure

The producer sends elements only within the credit explicitly granted by the consumer.

## Shared scenario

One credit is granted. The producer tries to send 7 and 8, then receives a new credit and retries 8.

**Expected observation:** The first 7 is sent; the first attempt at 8 returns 0 without sending; the retry of 8 is sent. In-flight does not exceed 1.

**Comparison boundary:** Protocol and ports. This is a minimal credit protocol, not a complete Reactive Streams implementation. Remote reconnection requires epoch/sequence and credit recovery; other queues along the path must also be bounded.

## LMX

```lmx
ProducerMessage:
    int: value
    int: credit 0
    @: consumer
    return: int
    grant:
        node\credit += 1
        return: node\credit
    offer:
        if: node\credit = 0
            return: 0
        node\credit -= 1
        post:
            ask:
                consumer\accept(value := value)
        ---
        return: 1
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. grant is a consumer request after one slot is freed; offer is an upstream request; both go through the serial owner. consumer.accept(int)/send(int):void accepts exactly one element. Grant is not duplicated in the chosen reliable local scenario; after processing completes, the consumer issues the next credit.

[Standalone listing](examples/lmx/087_backpressure.lm3)

## Go

```go
type Producer struct { credit int; send func(int) }
func (p *Producer) Grant() int { p.credit++; return p.credit }
func (p *Producer) Offer(value int) bool {
    if p.credit == 0 { return false }
    p.credit--; p.send(value); return true
}
```

grant is a consumer request after one slot is freed; offer is an upstream request; both go through the serial owner. consumer.accept(int)/send(int):void accepts exactly one element. Grant is not duplicated in the chosen reliable local scenario; after processing completes, the consumer issues the next credit. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/087_backpressure.go)

## C#

```csharp
sealed class Producer(System.Action<int> send) {
    int credit;
    public int Grant() => ++credit;
    public bool Offer(int value) {
        if (credit == 0) return false;
        credit--; send(value); return true;
    }
}
```

grant is a consumer request after one slot is freed; offer is an upstream request; both go through the serial owner. consumer.accept(int)/send(int):void accepts exactly one element. Grant is not duplicated in the chosen reliable local scenario; after processing completes, the consumer issues the next credit. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/087_backpressure.cs)

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. grant is a consumer request after one slot is freed; offer is an upstream request; both go through the serial owner. consumer.accept(int)/send(int):void accepts exactly one element. Grant is not duplicated in the chosen reliable local scenario; after processing completes, the consumer issues the next credit.

## Comparison

Credit limits transmission before downstream fills up, rather than merely rejecting it after overload. The LMX mailbox by itself does not provide this contract; the application implements it.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 187 | 17 |
| Go | 194 | 6 |
| C# | 166 | 8 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A producer sends items only within explicit consumer-issued credit.

**Scenario.** One credit is granted. The producer attempts 7 and 8, receives another credit, and retries 8.

**Expected observation.** 7 is sent; the first attempt at 8 returns 0 without sending; retrying 8 sends it. In-flight stays at most 1.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. grant is sent by the consumer after freeing one slot; offer comes from upstream; both run on the serial owner. consumer.accept(int)/send(int):void admits one item. Credits are not duplicated in this reliable local scenario; completing processing grants the next credit.

**Comparison.** Credit limits sending before downstream fills, rather than rejecting only after overload. The LMX mailbox does not supply this policy automatically; the application implements it.

**Scope and limitations.** This is a minimal credit protocol, not a complete Reactive Streams implementation. Remote reconnect requires epochs/sequences and credit recovery; other queues along the path must also be bounded.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. grant is sent by the consumer after freeing one slot; offer comes from upstream; both run on the serial owner. consumer.accept(int)/send(int):void admits one item. Credits are not duplicated in this reliable local scenario; completing processing grants the next credit.
- **Go:** grant is sent by the consumer after freeing one slot; offer comes from upstream; both run on the serial owner. consumer.accept(int)/send(int):void admits one item. Credits are not duplicated in this reliable local scenario; completing processing grants the next credit. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** grant is sent by the consumer after freeing one slot; offer comes from upstream; both run on the serial owner. consumer.accept(int)/send(int):void admits one item. Credits are not duplicated in this reliable local scenario; completing processing grants the next credit. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Reactive Streams — asynchronous backpressure](https://www.reactive-streams.org/) — The producer sends elements only within the credit explicitly granted by the consumer.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
