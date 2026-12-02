# 063. Proactor

The read operation is started in advance; the handler receives an already completed result.

## Common scenario

SubmitRead(fd=3,token=7), followed by completion(7,2). The handler does not perform an additional read.

**Expected observation:** Exactly one submit and sink(2); completion with an unrelated token is ignored.

**Comparison boundary:** Protocol and ports. The provider must actually support operation completion: simulating the read in the handler would be Reactor. Cancellation/completion races and buffer lifetime remain the I/O adapter's responsibility.

## LMX

```lmx
ProactorMessage:
    int: token
    int: bytes
    @: io
    @: completionTarget
    @: sink
    begin:
        io\submitRead(3; 7; completionTarget)
    completed:
        if: token = 7
            sink\write(bytes)
```

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion, and completionTarget is a live address specifically of ProactorMessage. sink.write(int):void receives the byte count; −1 denotes the selected error. Erlang Ref is the same correlation token.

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

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion, and completionTarget is a live address specifically of ProactorMessage. sink.write(int):void receives the byte count; −1 denotes the selected error. Erlang Ref is the same correlation token.

## Comparison

The distinction from Reactor is when I/O takes place and what the notification contains. An LMX message does not itself turn a readiness provider into a completion provider.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 140 | 11 |
| Go | 214 | 8 |
| Erlang | 106 | 3 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Reading is initiated in advance; the handler receives an already completed result.

**Scenario.** SubmitRead(fd=3,token=7), then completion(7,2). The handler does not perform another read.

**Expected observation.** Exactly one submit and sink(2); a completion with a different token is ignored.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion; completionTarget is the live ProactorMessage address. sink.write(int):void receives byte count, with -1 denoting the fixture error. Erlang Ref is the correlation token.

**Comparison.** It differs from Reactor in when I/O happens and what the notification contains. An LMX Message does not itself turn a readiness provider into a completion provider.

**Scope and limitations.** The provider must genuinely complete the operation: reading inside the handler would be Reactor. Cancellation/completion races and buffer lifetime remain I/O-adapter obligations.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion; completionTarget is the live ProactorMessage address. sink.write(int):void receives byte count, with -1 denoting the fixture error. Erlang Ref is the correlation token.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion; completionTarget is the live ProactorMessage address. sink.write(int):void receives byte count, with -1 denoting the fixture error. Erlang Ref is the correlation token.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. io.submitRead(fd:int,token:int,target:MessageAddress):void is a supplied completion I/O provider that performs the read before sending completed(token,bytes). It retains the buffer until completion; completionTarget is the live ProactorMessage address. sink.write(int):void receives byte count, with -1 denoting the fixture error. Erlang Ref is the correlation token.

## Sources

- [Douglas Schmidt — Proactor and completion dispatch](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — The read operation is started in advance; the handler receives an already completed result.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
