# 064. Future / Promise

A result completed once is available to all waiting and late readers.

## Common scenario

Two clients request the result before resolve(7), and a third requests it afterward. A repeated resolve(9) is rejected.

**Expected observation:** Three clients receive 7; resolve accepts only the first value.

**Comparison boundary:** Protocol and ports. Errors, cancellation, lifetime, removal of lost clients, and distributed delivery are separate extensions. In this scenario, “rejected” means no change, without a separate error reply.

## LMX

```lmx
FutureMessage:
    int: requestId
    int: next
    int: ready 0
    int: value 0
    @: waiters
    @: replies
    reply:
        replies\send(requestId; node\value)
    get:
        if: node\ready = 1
            reply(requestId := requestId)
            return
        waiters\push(requestId)
    resolve:
        if: node\ready = 1
            return
        node\value := next
        node\ready := 1
        while: waiters\size() > 0
            reply(waiters\pop())
```

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers a response to a live client Message. This is an explicitly chosen future protocol, not a built-in LMX Future type; the callback does not reference a completed frame. A repeated resolve is ignored without changing the result in all three versions. The shared reply is included in full in both the listing and the count. reply(requestId := requestId) receives requestId explicitly, while reply(waiters\pop()) receives the next ID positionally; both read the current node\value.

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

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers a response to a live client Message. This is an explicitly chosen future protocol, not a built-in LMX Future type; the callback does not reference a completed frame. A repeated resolve is ignored without changing the result in all three versions. The shared reply is included in full in both the listing and the count. reply(requestId := requestId) receives requestId explicitly, while reply(waiters\pop()) receives the next ID positionally; both read the current node\value.

## Comparison

LMX/Erlang retain waiters at the owner. In Go, close(done) both publishes the value and unblocks readers under the channel contract; this is not polling.

### Minor notation variants

Positional arguments can be written as named arguments, and a Boolean return can be expressed using if/return. Such local changes to notation and calls to leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 288 | 21 |
| Go | 256 | 7 |
| Erlang | 292 | 11 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A once-completed result is available to current waiters and later readers.

**Scenario.** Two clients request the result before resolve(7), and a third after it. A second resolve(9) is rejected.

**Expected observation.** All three clients receive 7; resolve accepts only the first value.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers to a live client Message. This is an explicit future protocol, not a built-in LMX Future type; callbacks do not refer to ended frames. Repeated resolve is ignored without changing the result in all versions. The shared reply body is included and counted. reply(requestId := requestId) receives requestId explicitly, while reply(waiters\pop()) receives the next ID positionally; both read the current node\value.

**Comparison.** LMX/Erlang retain waiters at the owner. Go close(done) publishes the value and releases readers under channel synchronization; it is not polling.

**Scope and limitations.** Error, cancellation, lifetime, dead-client removal and remote delivery are extensions. Rejected in the scenario means no state change, without a separate error reply.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers to a live client Message. This is an explicit future protocol, not a built-in LMX Future type; callbacks do not refer to ended frames. Repeated resolve is ignored without changing the result in all versions. The shared reply body is included and counted. reply(requestId := requestId) receives requestId explicitly, while reply(waiters\pop()) receives the next ID positionally; both read the current node\value.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers to a live client Message. This is an explicit future protocol, not a built-in LMX Future type; callbacks do not refer to ended frames. Repeated resolve is ignored without changing the result in all versions.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. waiters is a supplied owner-local FIFO of IDs; replies.send(id,value):void delivers to a live client Message. This is an explicit future protocol, not a built-in LMX Future type; callbacks do not refer to ended frames. Repeated resolve is ignored without changing the result in all versions.

## Sources

- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — A result completed once is available to all waiting and late readers.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — A result completed once is available to all waiting and late readers.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
