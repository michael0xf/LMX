# 064. Future / Promise

A result completed once is available to all waiting and late readers.

## Example

Two clients request the result before resolve(7), and a third requests it afterward. A repeated resolve(9) is rejected.

**Result** — Three clients receive 7; resolve accepts only the first value.

Errors, cancellation, lifetime, removal of lost clients, and distributed delivery are separate extensions. In this scenario, “rejected” means no change, without a separate error reply.

## LMX

```lmx
FutureMessage:
    int: requestId
    int: next
    int: ready := 0
    int: value := 0
    @: waiters
    @: replies
    reply:
        replies\send(requestId node\int\value)
    get:
        if: node\int\ready = 1
            reply()
            return
        waiters\push(requestId)
    resolve:
        if: node\int\ready = 1
            return
        node\int\value := next
        node\int\ready := 1
        while: waiters\size() > 0
            reply(waiters\pop())
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers a response to a live client Message. This is an explicitly chosen future protocol, not a built-in LMX Future type; the callback does not reference a completed frame. A repeated resolve is ignored without changing the result in all three versions. The shared reply is included in full in both the listing and the count. reply() receives requestId explicitly, while reply(waiters\pop()) receives the next ID positionally; both read the current node\value.

[Standalone listing](examples/lmx/064_future_promise.lm3)

## Go

```go
import "sync"
type Future struct { once sync.Once; done chan struct{}; value int }
func NewFuture() *Future { return &Future{done: make(chan struct{})} }
func (f *Future) Resolve(value int) {
    f.once.Do(func() { f.value = value; close(f.done) })
}
func (f *Future) Get() int { <-f.done; return f.value }
```

Go excerpt; imports are listed where needed; the package/harness is omitted. waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers a response to a live client Message. This is an explicitly chosen future protocol, not a built-in LMX Future type; the callback does not reference a completed frame. A repeated resolve is ignored without changing the result in all three versions.

[Standalone listing](examples/go/064_future_promise.go)

## Erlang

```erlang
future(pending, Waiters) ->
    receive
        {get, From, Ref} -> future(pending, [{From,Ref}|Waiters]);
        {resolve, Value} ->
            [P ! {R,Value} || {P,R} <- Waiters], future({ready,Value}, [])
    end;
future({ready,Value}, []) ->
    receive
        {get, From, Ref} -> From ! {Ref,Value}, future({ready,Value}, []);
        {resolve, _} -> future({ready,Value}, [])
    end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers a response to a live client Message. This is an explicitly chosen future protocol, not a built-in LMX Future type; the callback does not reference a completed frame. A repeated resolve is ignored without changing the result in all three versions.

[Standalone listing](examples/erlang/064_future_promise.erl)

## Comparison

LMX/Erlang retain waiters at the owner. In Go, close(done) both publishes the value and unblocks readers under the channel contract; this is not polling.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 267 | 21 |
| Go | 256 | 7 |
| Erlang | 292 | 11 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — A result completed once is available to all waiting and late readers.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — A result completed once is available to all waiting and late readers.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
