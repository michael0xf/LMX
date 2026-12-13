# 071. Half-Sync / Half-Async

Asynchronous input is separated by a queue from synchronous processing and result output.

## Example

Input delivers frames 3 and 4; the worker synchronously computes their squares; the writer receives 9 and 16.

**Result** — Processing does not take place inside the I/O callback; results 9,16 are passed to the writer.

The arithmetic itself is deliberately brief; the benefit becomes apparent with blocking/CPU work. Capacity and backpressure must be coordinated, or the queue will merely move the overload elsewhere.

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
        int: result := frame * frame
        post:
            ask:
                writer\write(value := result)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

The input I/O adapter sends an already extracted frame:int to IngressMessage and does not execute process in the I/O callback. writer.write(int):void is a supplied output adapter; in LMX, it is a separate Message. The host explicitly launches ingress,worker,writer. The reference versions receive decoded frames and Write.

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

## Comparison

The roles are separated using independent Message instances and mail. A Go channel connects the async-facing layer and the synchronous worker; Erlang separates the worker process from the sender.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 174 | 15 |
| Go | 205 | 10 |
| Erlang | 259 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Douglas Schmidt — Half-Sync/Half-Async](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — Asynchronous input is separated by a queue from synchronous processing and result output.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
