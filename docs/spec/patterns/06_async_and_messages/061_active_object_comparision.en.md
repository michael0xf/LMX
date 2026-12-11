# 061. Active Object

A call queues an operation for its owner and is separate from its execution.

## Example

A client sends compute(6); a separate worker doubles it and delivers 12.

**Result** — Submit does not execute compute on the client's execution lane; a single result of 12 is received.

Cancellation, timeout, and service termination require a lifecycle policy. Ending the client scope must not leave a callback targeting a dead stack; the destination here is a long-lived Message.

## LMX

```lmx
ClientMessage:
    @: service
    @: sink
    start:
        post:
            ask:
                service\compute(value := 6)
            answer:
                sink\accept

ServiceMessage:
    int: value
    return: int
    compute:
        return: value * 2
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

sink.accept(int):void is a supplied destination, pre-bound in answer. service is a separately created Message. The post tree is derived from the normative ask/answer contract; the original documentation contains no literal parser fixture. In Go, Submit may wait for admission to an unbuffered queue, but not for compute to finish.

[Standalone listing](examples/lmx/061_active_object.lm3)

## Go

```go
type Request struct { value int; reply chan int }
type Active chan Request
func NewActive() Active {
    a := make(Active)
    go func() { for r := range a { r.reply <- r.value * 2 } }()
    return a
}
func (a Active) Submit(value int) <-chan int {
    reply := make(chan int, 1)
    a <- Request{value, reply}; return reply
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. sink.accept(int):void is a supplied destination, pre-bound in answer. service is a separately created Message. The post tree is derived from the normative ask/answer contract; the original documentation contains no literal parser fixture. In Go, Submit may wait for admission to an unbuffered queue, but not for compute to finish.

[Standalone listing](examples/go/061_active_object.go)

## Erlang

```erlang
active() ->
    receive
        {compute, Value, From, Ref} ->
            From ! {Ref, Value * 2}, active();
        stop -> ok
    end.
submit(Pid, Value) ->
    Ref = make_ref(), Pid ! {compute, Value, self(), Ref}, Ref.
result(Ref) -> receive {Ref, Value} -> Value end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. sink.accept(int):void is a supplied destination, pre-bound in answer. service is a separately created Message. The post tree is derived from the normative ask/answer contract; the original documentation contains no literal parser fixture. In Go, Submit may wait for admission to an unbuffered queue, but not for compute to finish.

[Standalone listing](examples/erlang/061_active_object.erl)

## Comparison

In LMX, the transport for an ordinary call is already described by post. Go allocates a request/reply object; Erlang uses an envelope with Ref. Result methods are not selected again from a list of listeners.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 143 | 14 |
| Go | 247 | 11 |
| Erlang | 194 | 9 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Douglas Schmidt — Active Object and concurrency patterns](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — A call queues an operation for its owner and is separate from its execution.
- [Erlang — gen_server behaviour](https://www.erlang.org/doc/system/gen_server_concepts.html) — A call queues an operation for its owner and is separate from its execution.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
