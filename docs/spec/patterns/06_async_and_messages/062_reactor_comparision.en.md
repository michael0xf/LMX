# 062. Reactor

Descriptor readiness triggers a handler that performs the nonblocking read itself.

## Common scenario

The provider reports ready(fd=3); ReadReady(3) returns 2 bytes, then would-block=0.

**Expected observation:** The first readiness event leads to a read and one sink(2); would-block does not terminate the connection.

**Comparison boundary:** Protocol and ports. This is not an epoll/kqueue implementation or zero-copy I/O. Buffers, edge-triggered draining, re-registration, and provider errors require an extended contract.

## LMX

```lmx
ReactorMessage:
    int: fd
    @: io
    @: sink
    ready:
        int: n io\readReady(fd)
        if: n > 0
            sink\write(n)
        if: n < 0
            io\unregister(fd)
```

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. io.readReady(fd:int):int is a supplied nonblocking adapter: >0 is the byte count, 0 means would-block, and −1 means closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The readiness demultiplexer belongs to the I/O provider and publishes messages to the owner; it does not start a second turn.

[Standalone listing](examples/lmx/062_reactor.lm3)

## Go

```go
func Reactor(ready <-chan int, readReady func(int) int,
             unregister func(int), write func(int)) {
    for fd := range ready {
        n := readReady(fd)
        if n > 0 { write(n) }
        if n < 0 { unregister(fd) }
    }
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. io.readReady(fd:int):int is a supplied nonblocking adapter: >0 is the byte count, 0 means would-block, and −1 means closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The readiness demultiplexer belongs to the I/O provider and publishes messages to the owner; it does not start a second turn.

[Standalone listing](examples/go/062_reactor.go)

## Erlang

```erlang
reactor(ReadReady, Unregister, Write) ->
    receive
        {ready, Fd} ->
            N = ReadReady(Fd),
            if N > 0 -> Write(N); N < 0 -> Unregister(Fd); true -> ok end,
            reactor(ReadReady, Unregister, Write);
        stop -> ok
    end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. io.readReady(fd:int):int is a supplied nonblocking adapter: >0 is the byte count, 0 means would-block, and −1 means closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The readiness demultiplexer belongs to the I/O provider and publishes messages to the owner; it does not start a second turn.

[Standalone listing](examples/erlang/062_reactor.erl)

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. io.readReady(fd:int):int is a supplied nonblocking adapter: >0 is the byte count, 0 means would-block, and −1 means closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The readiness demultiplexer belongs to the I/O provider and publishes messages to the owner; it does not start a second turn.

## Comparison

In LMX, a readiness event becomes a Message. The essential Reactor property is preserved: the handler reads the actual bytes after notification. The Go/Erlang loops show the same adapter boundary.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 100 | 10 |
| Go | 157 | 8 |
| Erlang | 168 | 8 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Descriptor readiness triggers a handler that performs a nonblocking read itself.

**Scenario.** A provider reports ready(fd=3); ReadReady(3) returns 2 bytes, then would-block=0.

**Expected observation.** The first readiness event performs a read and emits sink(2); would-block does not close the connection.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. io.readReady(fd:int):int is a supplied nonblocking adapter: >0 byte count, 0 would-block, -1 closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The I/O provider owns readiness demultiplexing and mails the owner without starting a second turn.

**Comparison.** An LMX readiness notification becomes a Message. The Reactor distinction is preserved: the handler reads actual bytes after notification. Go/Erlang loops show the same adapter boundary.

**Scope and limitations.** This does not implement epoll/kqueue or zero-copy I/O. Buffers, edge-triggered draining, rearming and provider errors require an extended contract.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. io.readReady(fd:int):int is a supplied nonblocking adapter: >0 byte count, 0 would-block, -1 closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The I/O provider owns readiness demultiplexing and mails the owner without starting a second turn.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. io.readReady(fd:int):int is a supplied nonblocking adapter: >0 byte count, 0 would-block, -1 closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The I/O provider owns readiness demultiplexing and mails the owner without starting a second turn.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. io.readReady(fd:int):int is a supplied nonblocking adapter: >0 byte count, 0 would-block, -1 closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The I/O provider owns readiness demultiplexing and mails the owner without starting a second turn.

## Sources

- [Douglas Schmidt — Reactor](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — Descriptor readiness triggers a handler that performs the nonblocking read itself.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
