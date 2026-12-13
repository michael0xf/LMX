# 060. Actor Model

An owner of isolated state receives complete operations through messages.

## Example

Two clients send add(2) and add(5) to a single counter whose initial state is 0.

**Result** — After execution of both operations has been acknowledged, read returns 7 regardless of their admission order.

There is no shared sender-clock ordering, exactly-once delivery, or automatic rollback. Retrying add after a lost response can double its effect.

## LMX

```lmx
CounterMessage:
    int: delta
    int: total := 0
    return: int
    add:
        node\int\total += delta
        return: read()
    read:
        return: node\int\total
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The shared sender waits for two semantic results before read. In Go, each command contains a separate reply channel; in Erlang, From/Ref correlate responses. After the update, add calls the read method already shown: this is an ordinary local call on the same owner, without a new message.

[Standalone listing](examples/lmx/060_actor_model.lm3)

## Go

```go
type Command struct { delta int; read bool; reply chan int }
func Counter(in <-chan Command) {
    total := 0
    for c := range in {
        if !c.read { total += c.delta }
        c.reply <- total
    }
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The shared sender waits for two semantic results before read. In Go, each command contains a separate reply channel; in Erlang, From/Ref correlate responses.

[Standalone listing](examples/go/060_actor_model.go)

## Erlang

```erlang
counter(Total) ->
    receive
        {add, Delta, From, Ref} ->
            Next = Total + Delta, From ! {Ref, Next}, counter(Next);
        {read, From, Ref} ->
            From ! {Ref, Total}, counter(Total)
    end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The shared sender waits for two semantic results before read. In Go, each command contains a separate reply channel; in Erlang, From/Ref correlate responses.

[Standalone listing](examples/erlang/060_actor_model.erl)

## Comparison

Message directly corresponds to the selected actor model: a single owner of a mutable graph and sequential execution. A structural callable and the transport do not create a shared mutable heap between owners.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 100 | 9 |
| Go | 141 | 8 |
| Erlang | 144 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — An owner of isolated state receives complete operations through messages.
- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — An owner of isolated state receives complete operations through messages.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
