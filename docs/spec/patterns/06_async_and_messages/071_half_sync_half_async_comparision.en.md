# 071. Half-Sync / Half-Async

Asynchronous input is separated by a queue from synchronous processing and result output.

## Common scenario

Input delivers frames 3 and 4; the worker synchronously computes their squares; the writer receives 9 and 16.

**Expected observation:** Processing does not take place inside the I/O callback; results 9,16 are passed to the writer.

**Comparison boundary:** Protocol and ports. The arithmetic itself is deliberately brief; the benefit becomes apparent with blocking/CPU work. Capacity and backpressure must be coordinated, or the queue will merely move the overload elsewhere.

## LMX

```lmx
IngressMessage:
    int: frame
    @: worker
    received:
        post:
            ask:
                worker\process(frame := frame)

WorkerMessage:
    int: frame
    @: writer
    process:
        int: result frame * frame
        post:
            ask:
                writer\write(value := result)
```

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. The input I/O adapter sends an already extracted frame:int to IngressMessage and does not execute process in the I/O callback. writer.write(int):void is a supplied output adapter; in LMX, it is a separate Message. The host explicitly launches ingress,worker,writer. The reference versions receive decoded frames and Write.

[Standalone listing](examples/lmx/071_half_sync_half_async.lm3)

## Go

```go
func HalfSync(frames <-chan int, write func(int)) {
    jobs := make(chan int, 2)
    done := make(chan struct{})
    go func() {
        for frame := range jobs { write(frame * frame) }
        close(done)
    }()
    for frame := range frames { jobs <- frame }
    close(jobs); <-done
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. The input I/O adapter sends an already extracted frame:int to IngressMessage and does not execute process in the I/O callback. writer.write(int):void is a supplied output adapter; in LMX, it is a separate Message. The host explicitly launches ingress,worker,writer. The reference versions receive decoded frames and Write.

[Standalone listing](examples/go/071_half_sync_half_async.go)

## Erlang

```erlang
half_sync(Frames, Write) ->
    Parent = self(),
    Worker = spawn(fun() -> sync_worker(Write, Parent) end),
    [Worker ! {frame,F} || F <- Frames], Worker ! stop,
    receive drained -> ok end.
sync_worker(Write, Parent) ->
    receive
        {frame,F} -> Write(F * F), sync_worker(Write, Parent);
        stop -> Parent ! drained
    end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. The input I/O adapter sends an already extracted frame:int to IngressMessage and does not execute process in the I/O callback. writer.write(int):void is a supplied output adapter; in LMX, it is a separate Message. The host explicitly launches ingress,worker,writer. The reference versions receive decoded frames and Write.

[Standalone listing](examples/erlang/071_half_sync_half_async.erl)

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. The input I/O adapter sends an already extracted frame:int to IngressMessage and does not execute process in the I/O callback. writer.write(int):void is a supplied output adapter; in LMX, it is a separate Message. The host explicitly launches ingress,worker,writer. The reference versions receive decoded frames and Write.

## Comparison

The roles are separated using independent Message instances and mail. A Go channel connects the async-facing layer and the synchronous worker; Erlang separates the worker process from the sender.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 174 | 15 |
| Go | 205 | 10 |
| Erlang | 259 | 10 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Asynchronous ingress is separated by a queue from synchronous processing and response delivery.

**Scenario.** Ingress delivers frames 3 and 4; a worker computes each square synchronously; the writer receives 9 and 16.

**Expected observation.** Processing does not run inside the I/O callback; the writer receives 9,16.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. The ingress I/O adapter mails a framed int to IngressMessage without executing process on its I/O callback. writer.write(int):void is a supplied output adapter; in LMX it is another Message. The host explicitly launches ingress, worker and writer. Controls receive decoded frames and Write.

**Comparison.** Independent Messages and mail express the role separation. A Go channel connects the async-facing layer to a synchronous worker; Erlang separates the worker process from the sender.

**Scope and limitations.** Arithmetic is deliberately small; the pattern matters with blocking/CPU work. Capacity and backpressure must be coordinated or the queue merely relocates overload.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. The ingress I/O adapter mails a framed int to IngressMessage without executing process on its I/O callback. writer.write(int):void is a supplied output adapter; in LMX it is another Message. The host explicitly launches ingress, worker and writer. Controls receive decoded frames and Write.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. The ingress I/O adapter mails a framed int to IngressMessage without executing process on its I/O callback. writer.write(int):void is a supplied output adapter; in LMX it is another Message. The host explicitly launches ingress, worker and writer. Controls receive decoded frames and Write.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. The ingress I/O adapter mails a framed int to IngressMessage without executing process on its I/O callback. writer.write(int):void is a supplied output adapter; in LMX it is another Message. The host explicitly launches ingress, worker and writer. Controls receive decoded frames and Write.

## Sources

- [Douglas Schmidt — Half-Sync/Half-Async](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — Asynchronous input is separated by a queue from synchronous processing and result output.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
