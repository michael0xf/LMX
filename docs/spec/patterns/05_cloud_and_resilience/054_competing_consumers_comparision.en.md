# 054. Competing Consumers

Several workers request work from the sole owner of a queue.

## Shared scenario

The queue contains 1,2,3. Two worker Messages take turns calling take until it is exhausted.

**Expected observation:** Each value 1,2,3 is issued to exactly one worker in this failure-free run; an empty queue returns −1.

**Comparison boundary:** Protocol and ports. Removal is not equivalent to durable acknowledgment. A failure after take can lose work; redelivery requires leases/ack and idempotency. No global completion order is promised.

## LMX

```lmx
JobQueueMessage:
    @: queue
    return: int
    take:
        if: queue\size() = 0
            return: -1
        return: queue\pop()

WorkerMessage:
    int: job
    @: queueOwner
    @: selfAddress
    @: process
    start:
        post:
            ask:
                queueOwner\take()
            answer:
                selfAddress\received
    ---
    received:
        if: job = -1
            return
        process(job)
        start()
```

queue.size/pop is the FIFO of one JobQueueMessage. The host creates two WorkerMessages, explicitly passing queueOwner and selfAddress to each. Worker start and received send post and end their turns; received is invoked by the next input after the take result. There is no blocking wait for its own answer within a turn. process(int):void completes the work and writes to a thread-safe sink. Go closes the jobs channel; C# completes ChannelWriter and starts two Workers through Task.Run.

[Standalone listing](examples/lmx/054_competing_consumers.lm3)

## Go

```go
func Worker(jobs <-chan int, process func(int), done chan<- bool) {
    for job := range jobs { process(job) }
    done <- true
}
func Start(jobs <-chan int, process func(int)) {
    done := make(chan bool, 2)
    go Worker(jobs, process, done); go Worker(jobs, process, done)
    <-done; <-done
}
```

queue.size/pop is the FIFO of one JobQueueMessage. The host creates two WorkerMessages, explicitly passing queueOwner and selfAddress to each. Worker start and received send post and end their turns; received is invoked by the next input after the take result. There is no blocking wait for its own answer within a turn. process(int):void completes the work and writes to a thread-safe sink. Go closes the jobs channel; C# completes ChannelWriter and starts two Workers through Task.Run.

[Standalone listing](examples/go/054_competing_consumers.go)

## C#

```csharp
static async System.Threading.Tasks.Task Worker(
    System.Threading.Channels.ChannelReader<int> jobs,
    System.Action<int> process) {
    await foreach (int job in jobs.ReadAllAsync()) process(job);
}
static System.Threading.Tasks.Task Start(
    System.Threading.Channels.ChannelReader<int> jobs,
    System.Action<int> process) =>
    System.Threading.Tasks.Task.WhenAll(
        System.Threading.Tasks.Task.Run(() => Worker(jobs, process)),
        System.Threading.Tasks.Task.Run(() => Worker(jobs, process)));
```

queue.size/pop is the FIFO of one JobQueueMessage. The host creates two WorkerMessages, explicitly passing queueOwner and selfAddress to each. Worker start and received send post and end their turns; received is invoked by the next input after the take result. There is no blocking wait for its own answer within a turn. process(int):void completes the work and writes to a thread-safe sink. Go closes the jobs channel; C# completes ChannelWriter and starts two Workers through Task.Run.

[Standalone listing](examples/csharp/054_competing_consumers.cs)

## LMX walkthrough

queue.size/pop is the FIFO of one JobQueueMessage. The host creates two WorkerMessages, explicitly passing queueOwner and selfAddress to each. Worker start and received send post and end their turns; received is invoked by the next input after the take result. There is no blocking wait for its own answer within a turn. process(int):void completes the work and writes to a thread-safe sink. Go closes the jobs channel; C# completes ChannelWriter and starts two Workers through Task.Run.

## Comparison

Workers do not compete to execute one LMX Thread: requests compete at QueueMessage, then work proceeds in separate Messages. Go channels and .NET Channel provide their own atomic dispatch.

### Minor notation variants

Positional arguments can be written as named arguments, and a boolean return can be expressed through if/return. Such local changes to the notation and calls of leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 242 | 24 |
| Go | 233 | 9 |
| C# | 445 | 11 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Several workers request work from a single queue owner.

**Scenario.** A queue contains 1,2,3. Two worker Messages repeatedly take jobs until exhausted.

**Expected observation.** Each of 1,2,3 is issued to one worker in this failure-free run; an empty queue yields -1.

**LMX.** queue.size/pop is a FIFO of one JobQueueMessage. The host creates two WorkerMessages and explicitly supplies queueOwner and selfAddress. Worker start and received send post and end their turn; received is entered on a later input when take completes. No turn blocks awaiting its own answer handler. process(int):void completes work and writes to a thread-safe sink. Go closes jobs; C# completes ChannelWriter and starts both workers with Task.Run.

**Comparison.** Workers never concurrently execute one LMX Thread: take requests compete at QueueMessage, then work runs in distinct Messages. Go and .NET channels provide atomic dequeue.

**Scope and limitations.** Dequeue is not durable acknowledgement. Failure after take may lose work; redelivery requires leases/acks and idempotency. Global completion order is not promised.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** queue.size/pop is a FIFO of one JobQueueMessage. The host creates two WorkerMessages and explicitly supplies queueOwner and selfAddress. Worker start and received send post and end their turn; received is entered on a later input when take completes. No turn blocks awaiting its own answer handler. process(int):void completes work and writes to a thread-safe sink. Go closes jobs; C# completes ChannelWriter and starts both workers with Task.Run.
- **Go:** queue.size/pop is a FIFO of one JobQueueMessage. The host creates two WorkerMessages and explicitly supplies queueOwner and selfAddress. Worker start and received send post and end their turn; received is entered on a later input when take completes. No turn blocks awaiting its own answer handler. process(int):void completes work and writes to a thread-safe sink. Go closes jobs; C# completes ChannelWriter and starts both workers with Task.Run.
- **C#:** queue.size/pop is a FIFO of one JobQueueMessage. The host creates two WorkerMessages and explicitly supplies queueOwner and selfAddress. Worker start and received send post and end their turn; received is entered on a later input when take completes. No turn blocks awaiting its own answer handler. process(int):void completes work and writes to a thread-safe sink. Go closes jobs; C# completes ChannelWriter and starts both workers with Task.Run.

## Sources

- [Microsoft Azure — Competing Consumers](https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers) — Several workers request work from the sole owner of a queue.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
