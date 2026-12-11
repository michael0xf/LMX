# 054. Competing Consumers

Several workers request work from the sole owner of a queue.

## Example

The queue contains 1,2,3. Two worker Messages take turns calling take until it is exhausted.

**Result** — Each value 1,2,3 is issued to exactly one worker in this failure-free run; an empty queue returns −1.

Removal is not equivalent to durable acknowledgment. A failure after take can lose work; redelivery requires leases/ack and idempotency. No global completion order is promised.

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

[Standalone listing](examples/csharp/054_competing_consumers.cs)

## Comparison

Workers do not compete to execute one LMX Thread: requests compete at QueueMessage, then work proceeds in separate Messages. Go channels and .NET Channel provide their own atomic dispatch.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 242 | 24 |
| Go | 233 | 9 |
| C# | 445 | 11 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Competing Consumers](https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers) — Several workers request work from the sole owner of a queue.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
