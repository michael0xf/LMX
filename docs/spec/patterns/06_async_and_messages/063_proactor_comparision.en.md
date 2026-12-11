# 063. Proactor

The read operation is started in advance; the handler receives an already completed result.

## Example

SubmitRead(fd=3,token=7), followed by completion(7,2). The handler does not perform an additional read.

**Result** — Exactly one submit and sink(2); completion with an unrelated token is ignored.

The provider must actually support operation completion: simulating the read in the handler would be Reactor. Cancellation/completion races and buffer lifetime remain the I/O adapter's responsibility.

## LMX

```lmx
ProactorMessage:
    int: token
    int: bytes
    @: io
    @: completionTarget
    @: sink
    begin:
        io\submitRead(3 7 completionTarget)
    completed:
        if: token = 7
            sink\write(bytes)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion, and completionTarget is a live address specifically of ProactorMessage. sink.write(int):void receives the byte count; −1 denotes the selected error. Erlang Ref is the same correlation token.

[Standalone listing](examples/lmx/063_proactor.lm3)

## Go

```go
type Completion struct { token, bytes int }
func Proactor(submit func(int, int, chan<- Completion), write func(int)) {
    completed := make(chan Completion, 1)
    submit(3, 7, completed)
    for c := range completed {
        if c.token == 7 { write(c.bytes); return }
    }
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion, and completionTarget is a live address specifically of ProactorMessage. sink.write(int):void receives the byte count; −1 denotes the selected error. Erlang Ref is the same correlation token.

[Standalone listing](examples/go/063_proactor.go)

## Erlang

```erlang
proactor(Submit, Write) ->
    Ref = make_ref(), Submit(3, Ref, self()),
    receive {completed, Ref, Bytes} -> Write(Bytes) end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion, and completionTarget is a live address specifically of ProactorMessage. sink.write(int):void receives the byte count; −1 denotes the selected error. Erlang Ref is the same correlation token.

[Standalone listing](examples/erlang/063_proactor.erl)

## Comparison

The distinction from Reactor is when I/O takes place and what the notification contains. An LMX message does not itself turn a readiness provider into a completion provider.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 138 | 11 |
| Go | 214 | 8 |
| Erlang | 106 | 3 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Douglas Schmidt — Proactor and completion dispatch](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — The read operation is started in advance; the handler receives an already completed result.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
