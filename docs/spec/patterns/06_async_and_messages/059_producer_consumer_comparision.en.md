# 059. Producer-Consumer

A producer and a consumer are connected by a queue, preserving the order of a single sender.

## Common scenario

One producer sends 1,2,3, followed by finish. The consumer sums the values.

**Expected observation:** The result after finish is 6; each item is received once in this failure-free local scenario.

**Comparison boundary:** Protocol and ports. The result is the same, but overload behavior is not: a bounded LMX/Erlang path requires a credit/capacity protocol, shown separately in 87.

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
    int: total 0
    @: sink
    accept:
        node\total += value
    finish:
        sink\write(node\total)
```

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. sink.write(int):void is a supplied result sink. The host launches two Message instances and binds consumer. All four messages travel from a single sender to a single receiver; publication and admission preserve their order. Across different senders, finish requires an explicit barrier.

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

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. sink.write(int):void is a supplied result sink. The host launches two Message instances and binds consumer. All four messages travel from a single sender to a single receiver; publication and admission preserve their order. Across different senders, finish requires an explicit barrier.

## Comparison

LMX and Erlang express the consumer as the owner of state; Go shows a channel between the producer goroutine and the calling goroutine. The Go buffer is bounded at two; the basic mailbox does not acquire such a limit automatically.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 225 | 17 |
| Go | 154 | 7 |
| Erlang | 276 | 11 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A producer and consumer communicate through a queue while preserving one sender order.

**Scenario.** One producer sends 1,2,3 and then finish. The consumer sums the values.

**Expected observation.** After finish the result is 6; each item is consumed once in this failure-free local scenario.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. sink.write(int):void is a supplied result sink. The host launches two Messages and binds consumer. All four letters go from one sender to one recipient; publication/admission preserve their order. Across senders, finish needs an explicit barrier.

**Comparison.** LMX and Erlang make the consumer an owner of state; Go uses a channel between producer and caller goroutines. The Go buffer is bounded at two; the base mailbox does not acquire that limit automatically.

**Scope and limitations.** The result matches, but overload behavior differs: bounded LMX/Erlang delivery needs the credit/capacity protocol shown separately in 87.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. sink.write(int):void is a supplied result sink. The host launches two Messages and binds consumer. All four letters go from one sender to one recipient; publication/admission preserve their order. Across senders, finish needs an explicit barrier.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. sink.write(int):void is a supplied result sink. The host launches two Messages and binds consumer. All four letters go from one sender to one recipient; publication/admission preserve their order. Across senders, finish needs an explicit barrier.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. sink.write(int):void is a supplied result sink. The host launches two Messages and binds consumer. All four letters go from one sender to one recipient; publication/admission preserve their order. Across senders, finish needs an explicit barrier.

## Sources

- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — A producer and a consumer are connected by a queue, preserving the order of a single sender.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — A producer and a consumer are connected by a queue, preserving the order of a single sender.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
