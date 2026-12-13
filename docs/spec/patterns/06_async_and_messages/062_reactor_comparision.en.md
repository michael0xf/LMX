# 062. Reactor

Descriptor readiness triggers a handler that performs the nonblocking read itself.

## Example

The provider reports ready(fd=3); ReadReady(3) returns 2 bytes, then would-block=0.

**Result** — The first readiness event leads to a read and one sink(2); would-block does not terminate the connection.

This is not an epoll/kqueue implementation or zero-copy I/O. Buffers, edge-triggered draining, re-registration, and provider errors require an extended contract.

## LMX

```lmx
ReactorMessage:
    int: fd
    @: io
    @: sink
    ready:
        int: n := io\readReady(fd)
        if: n > 0
            sink\write(n)
        if: n < 0
            io\unregister(fd)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

io.readReady(fd:int):int is a supplied nonblocking adapter: >0 is the byte count, 0 means would-block, and −1 means closure; unregister(fd):void disables readiness. sink.write(int):void records the byte count. The readiness demultiplexer belongs to the I/O provider and publishes messages to the owner; it does not start a second turn.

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

## Comparison

In LMX, a readiness event becomes a Message. The essential Reactor property is preserved: the handler reads the actual bytes after notification. The Go/Erlang loops show the same adapter boundary.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 100 | 10 |
| Go | 157 | 8 |
| Erlang | 168 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Douglas Schmidt — Reactor](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — Descriptor readiness triggers a handler that performs the nonblocking read itself.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
