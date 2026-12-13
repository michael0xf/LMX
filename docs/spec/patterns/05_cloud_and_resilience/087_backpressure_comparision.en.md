# 087. Backpressure

The producer sends elements only within the credit explicitly granted by the consumer.

## Example

One credit is granted. The producer tries to send 7 and 8, then receives a new credit and retries 8.

**Result** — The first 7 is sent; the first attempt at 8 returns 0 without sending; the retry of 8 is sent. In-flight does not exceed 1.

This is a minimal credit protocol, not a complete Reactive Streams implementation. Remote reconnection requires epoch/sequence and credit recovery; other queues along the path must also be bounded.

## LMX

```lmx
ProducerMessage:
    int: value
    int: credit := 0
    @: consumer
    return: int
    grant:
        node\int\credit += 1
        return: node\int\credit
    offer:
        if: node\int\credit = 0
            return: 0
        node\int\credit -= 1
        post:
            ask:
                consumer\accept(value := value)
        ---
        return: 1
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

grant is a consumer request after one slot is freed; offer is an upstream request; both go through the serial owner. consumer.accept(int)/send(int):void accepts exactly one element. Grant is not duplicated in the chosen reliable local scenario; after processing completes, the consumer issues the next credit.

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

## Comparison

Credit limits transmission before downstream fills up, rather than merely rejecting it after overload. The LMX mailbox by itself does not provide this contract; the application implements it.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 187 | 17 |
| Go | 194 | 6 |
| C# | 166 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Reactive Streams — asynchronous backpressure](https://www.reactive-streams.org/) — The producer sends elements only within the credit explicitly granted by the consumer.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
