# 053. Queue-Based Load Leveling

A buffer queue separates fast request intake from a limited processing rate.

## Shared scenario

The queue receives 1,2,3 at once. Each tick processes at most one element.

**Expected observation:** After the first tick, only 1 has been processed; after three ticks, 1,2,3 have been processed and the queue is empty.

**Comparison boundary:** Protocol and ports. An in-memory queue does not survive a crash. Capacity, persistence, retry, and a dead-letter policy are extensions needed equally in every language.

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
            int: next queue\pop()
            process(next)
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires a nonempty queue; process(int):void is completed processing. The host sends accept and tick to the owner; the mailbox does not start tick automatically. In Go/C#, calls on the instance are also serial.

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

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires a nonempty queue; process(int):void is completed processing. The host sends accept and tick to the owner; the mailbox does not start tick automatically. In Go/C#, calls on the instance are also serial.

## Comparison

The LMX inbox serves delivery, while the application buffer and service rate are specified explicitly here. No listing disguises an unbounded queue as backpressure.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 113 | 10 |
| Go | 189 | 6 |
| C# | 202 | 7 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A queue decouples burst admission from a limited processing rate.

**Scenario.** A burst enqueues 1,2,3. Each tick processes at most one item.

**Expected observation.** After one tick only 1 is processed; after three, 1,2,3 are processed and the queue is empty.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires nonempty input. process(int):void completes processing. The host sends accept and tick to the owner; mail does not generate ticks. Go/C# instances are likewise serial.

**Comparison.** The LMX inbox provides delivery; the application buffer and processing rate are explicit. No listing misrepresents an unbounded queue as backpressure.

**Scope and limitations.** The in-memory queue does not survive a crash. Capacity, persistence, retry and dead-letter policy are extensions required in every language.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires nonempty input. process(int):void completes processing. The host sends accept and tick to the owner; mail does not generate ticks. Go/C# instances are likewise serial.
- **Go:** queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires nonempty input. process(int):void completes processing. The host sends accept and tick to the owner; mail does not generate ticks. Go/C# instances are likewise serial. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** queue.push(int), size():int, pop():int is a supplied owner-local FIFO; pop requires nonempty input. process(int):void completes processing. The host sends accept and tick to the owner; mail does not generate ticks. Go/C# instances are likewise serial. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Queue-Based Load Leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling) — A buffer queue separates fast request intake from a limited processing rate.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
