# 059. Producer-Consumer

A producer and a consumer are connected by a queue, preserving the order of a single sender.

## Example

One producer sends 1,2,3, followed by finish. The consumer sums the values.

**Result** — The result after finish is 6; each item is received once in this failure-free local scenario.

The result is the same, but overload behavior is not: a bounded LMX/Erlang path requires a credit/capacity protocol, shown separately in 87.

## LMX

```lmx
ProducerMessage:
    @: consumer
    run:
        post:
            ask:
                consumer\accept(value := 1)
                consumer\accept(value := 2)
                consumer\accept(value := 3)
                consumer\finish()

ConsumerMessage:
    int: value
    int: total := 0
    @: sink
    accept:
        node\int\total += value
    finish:
        sink\write(node\int\total)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

sink.write(int):void is a supplied result sink. The host launches two Message instances and binds consumer. All four messages travel from a single sender to a single receiver; publication and admission preserve their order. Across different senders, finish requires an explicit barrier.

[Standalone listing](examples/lmx/059_producer_consumer.lm3)

## Go

```go
func ProducerConsumer() int {
    items := make(chan int, 2)
    go func() { for _, v := range []int{1, 2, 3} { items <- v }; close(items) }()
    total := 0
    for v := range items { total += v }
    return total
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. sink.write(int):void is a supplied result sink. The host launches two Message instances and binds consumer. All four messages travel from a single sender to a single receiver; publication and admission preserve their order. Across different senders, finish requires an explicit barrier.

[Standalone listing](examples/go/059_producer_consumer.go)

## Erlang

```erlang
producer_consumer() ->
    Parent = self(),
    Consumer = spawn(fun() -> consume(0, Parent) end),
    Consumer ! {item, 1}, Consumer ! {item, 2}, Consumer ! {item, 3},
    Consumer ! finish,
    receive {total, Total} -> Total end.
consume(Total, Parent) ->
    receive
        {item, V} -> consume(Total + V, Parent);
        finish -> Parent ! {total, Total}
    end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. sink.write(int):void is a supplied result sink. The host launches two Message instances and binds consumer. All four messages travel from a single sender to a single receiver; publication and admission preserve their order. Across different senders, finish requires an explicit barrier.

[Standalone listing](examples/erlang/059_producer_consumer.erl)

## Comparison

LMX and Erlang express the consumer as the owner of state; Go shows a channel between the producer goroutine and the calling goroutine. The Go buffer is bounded at two; the basic mailbox does not acquire such a limit automatically.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 225 | 17 |
| Go | 154 | 7 |
| Erlang | 276 | 11 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — A producer and a consumer are connected by a queue, preserving the order of a single sender.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — A producer and a consumer are connected by a queue, preserving the order of a single sender.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
