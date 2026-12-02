# 061. Active Object

A call queues an operation for its owner and is separate from its execution.

## Common scenario

A client sends compute(6); a separate worker doubles it and delivers 12.

**Expected observation:** Submit does not execute compute on the client's execution lane; a single result of 12 is received.

**Comparison boundary:** Protocol and ports. Cancellation, timeout, and service termination require a lifecycle policy. Ending the client scope must not leave a callback targeting a dead stack; the destination here is a long-lived Message.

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

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. sink.accept(int):void is a supplied destination, pre-bound in answer. service is a separately created Message. The post tree is derived from the normative ask/answer contract; the original documentation contains no literal parser fixture. In Go, Submit may wait for admission to an unbuffered queue, but not for compute to finish.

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

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. sink.accept(int):void is a supplied destination, pre-bound in answer. service is a separately created Message. The post tree is derived from the normative ask/answer contract; the original documentation contains no literal parser fixture. In Go, Submit may wait for admission to an unbuffered queue, but not for compute to finish.

## Comparison

In LMX, the transport for an ordinary call is already described by post. Go allocates a request/reply object; Erlang uses an envelope with Ref. Result methods are not selected again from a list of listeners.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 143 | 14 |
| Go | 247 | 11 |
| Erlang | 194 | 9 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Invocation queues an operation for its owner and is separated from execution.

**Scenario.** The client submits compute(6); a separate executor doubles it and delivers 12.

**Expected observation.** Submit does not execute compute on the client lane; one result 12 is delivered.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. sink.accept(int):void is a supplied destination bound before sending. service is a separately created Message. The post tree follows the normative ask/answer contract; the source documentation contains no literal parser fixture. Go Submit may wait for unbuffered queue admission, but not compute completion.

**Comparison.** LMX already specifies transport of ordinary calls through post. Go uses a request/reply object; Erlang uses an envelope with Ref. Result destinations are not rediscovered through listener enumeration.

**Scope and limitations.** Cancellation, timeouts and service shutdown require lifecycle policy. Client scope exit must not leave a callback into a dead stack; the destination here is a long-lived Message.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. sink.accept(int):void is a supplied destination bound before sending. service is a separately created Message. The post tree follows the normative ask/answer contract; the source documentation contains no literal parser fixture. Go Submit may wait for unbuffered queue admission, but not compute completion.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. sink.accept(int):void is a supplied destination bound before sending. service is a separately created Message. The post tree follows the normative ask/answer contract; the source documentation contains no literal parser fixture. Go Submit may wait for unbuffered queue admission, but not compute completion.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. sink.accept(int):void is a supplied destination bound before sending. service is a separately created Message. The post tree follows the normative ask/answer contract; the source documentation contains no literal parser fixture. Go Submit may wait for unbuffered queue admission, but not compute completion.

## Sources

- [Douglas Schmidt — Active Object and concurrency patterns](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — A call queues an operation for its owner and is separate from its execution.
- [Erlang — gen_server behaviour](https://www.erlang.org/doc/system/gen_server_concepts.html) — A call queues an operation for its owner and is separate from its execution.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
