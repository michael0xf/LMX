# 060. Actor Model

An owner of isolated state receives complete operations through messages.

## Common scenario

Two clients send add(2) and add(5) to a single counter whose initial state is 0.

**Expected observation:** After execution of both operations has been acknowledged, read returns 7 regardless of their admission order.

**Comparison boundary:** Protocol and ports. There is no shared sender-clock ordering, exactly-once delivery, or automatic rollback. Retrying add after a lost response can double its effect.

## LMX

```lmx
CounterMessage:
    int: delta
    int: total 0
    return: int
    add:
        node\total += delta
        return: read()
    read:
        return: node\total
```

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The shared sender waits for two semantic results before read. In Go, each command contains a separate reply channel; in Erlang, From/Ref correlate responses. After the update, add calls the read method already shown: this is an ordinary local call on the same owner, without a new message.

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

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The shared sender waits for two semantic results before read. In Go, each command contains a separate reply channel; in Erlang, From/Ref correlate responses. After the update, add calls the read method already shown: this is an ordinary local call on the same owner, without a new message.

## Comparison

Message directly corresponds to the selected actor model: a single owner of a mutable graph and sequential execution. A structural callable and the transport do not create a shared mutable heap between owners.

### Minor notation variants

Positional arguments can be written as named arguments, and a Boolean return can be expressed using if/return. Such local changes to notation and calls to leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 100 | 9 |
| Go | 141 | 8 |
| Erlang | 144 | 7 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

An isolated state owner receives complete operations through messages.

**Scenario.** Two clients send add(2) and add(5) to one counter initially at zero.

**Expected observation.** After both operations are confirmed complete, read returns 7 in either admission order.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The harness waits for both semantic replies before read. Go commands use separate reply channels; Erlang From/Ref correlate responses. After the update, add reuses the included read method: an ordinary local call on the same owner, with no new letter.

**Comparison.** Message directly realizes this actor model: one mutable-graph owner and serial execution. Structural callables and transport do not create a shared mutable heap across owners.

**Scope and limitations.** There is no global sender-clock ordering, exactly-once delivery or automatic rollback. Retrying add after a lost reply may duplicate the effect.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The harness waits for both semantic replies before read. Go commands use separate reply channels; Erlang From/Ref correlate responses. After the update, add reuses the included read method: an ordinary local call on the same owner, with no new letter.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The harness waits for both semantic replies before read. Go commands use separate reply channels; Erlang From/Ref correlate responses.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. LMX creates one CounterMessage; add/read are ordinary methods in addressed post requests. The harness waits for both semantic replies before read. Go commands use separate reply channels; Erlang From/Ref correlate responses.

## Sources

- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — An owner of isolated state receives complete operations through messages.
- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — An owner of isolated state receives complete operations through messages.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
