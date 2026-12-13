# 053. Queue-Based Load Leveling

A buffer queue separates fast request intake from a limited processing rate.

## Example

The queue receives 1,2,3 at once. Each tick processes at most one element.

**Result** — After the first tick, only 1 has been processed; after three ticks, 1,2,3 have been processed and the queue is empty.

An in-memory queue does not survive a crash. Capacity, persistence, retry, and a dead-letter policy are extensions needed equally in every language.

## LMX

```lmx
BufferMessage:
    int: job
    @: queue
    @: process
    accept:
        queue\push(job)
    tick:
        if: queue\size() > 0
            int: next := queue\pop()
            process(next)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires a nonempty queue; process(int):void is completed processing. The host sends accept and tick to the owner; the mailbox does not start tick automatically. In Go/C#, calls on the instance are also serial.

[Standalone listing](examples/lmx/053_queue_based_load_leveling.lm3)

## Go

```go
type Buffer struct { jobs []int }
func (b *Buffer) Accept(job int) { b.jobs = append(b.jobs, job) }
func (b *Buffer) Tick(process func(int)) {
    if len(b.jobs) == 0 { return }
    job := b.jobs[0]; b.jobs = b.jobs[1:]; process(job)
}
```

queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires a nonempty queue; process(int):void is completed processing. The host sends accept and tick to the owner; the mailbox does not start tick automatically. In Go/C#, calls on the instance are also serial. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/053_queue_based_load_leveling.go)

## C#

```csharp
sealed class Buffer {
    readonly System.Collections.Generic.Queue<int> jobs = new();
    public void Accept(int job) => jobs.Enqueue(job);
    public void Tick(System.Action<int> process) {
        if (jobs.Count > 0) process(jobs.Dequeue());
    }
}
```

queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires a nonempty queue; process(int):void is completed processing. The host sends accept and tick to the owner; the mailbox does not start tick automatically. In Go/C#, calls on the instance are also serial. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/053_queue_based_load_leveling.cs)

## Comparison

The LMX inbox serves delivery, while the application buffer and service rate are specified explicitly here. No listing disguises an unbounded queue as backpressure.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 113 | 10 |
| Go | 189 | 6 |
| C# | 202 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Queue-Based Load Leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling) — A buffer queue separates fast request intake from a limited processing rate.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
