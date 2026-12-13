# 058. Thread Pool

A bounded set of workers is reused for a sequence of tasks.

## Example

Two workers process four tasks, 1,2,3,4, computing their squares.

**Result** — The result set is {1,4,9,16}; no more than two workers are active at once. The order of responses is unspecified.

A task pool is shown, not proof of two OS threads. Mailbox/buffer size and fairness are specified separately; LMX round-robin is not work stealing.

## LMX

```lmx
PoolMessage:
    int: job
    int: next := 0
    @: worker0
    @: worker1
    submit:
        @: selected := worker0
        if: node\int\next = 1
            selected := worker1
        node\int\next := 1 - node\int\next
        post:
            ask:
                selected\work(job := job)

WorkerMessage:
    int: job
    @: collector
    work:
        post:
            ask:
                collector\accept(value := job * job)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

The host creates exactly two WorkerMessage instances and one PoolMessage, explicitly passing worker0/worker1/collector references. collector.accept(int):void collects four results and serves as a barrier. Pool stores only application destinations; runtime membership remains Thread.children. The lifecycle harness terminates the workers after draining.

[Standalone listing](examples/lmx/058_thread_pool.lm3)

## Go

```go
func Pool(input []int) []int {
    jobs := make(chan int, len(input))
    results := make(chan int, len(input))
    for worker := 0; worker < 2; worker++ {
        go func() { for job := range jobs { results <- job * job } }()
    }
    for _, job := range input { jobs <- job }; close(jobs)
    out := make([]int, 0, len(input))
    for range input { out = append(out, <-results) }
    return out
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. The host creates exactly two WorkerMessage instances and one PoolMessage, explicitly passing worker0/worker1/collector references. collector.accept(int):void collects four results and serves as a barrier. Pool stores only application destinations; runtime membership remains Thread.children. The lifecycle harness terminates the workers after draining.

[Standalone listing](examples/go/058_thread_pool.go)

## Erlang

```erlang
pool(Input) ->
    Parent = self(),
    A = spawn(fun() -> worker(Parent) end),
    B = spawn(fun() -> worker(Parent) end),
    distribute(Input, A, B),
    A ! stop, B ! stop,
    [receive {result, V} -> V end || _ <- Input].
distribute([], _, _) -> ok;
distribute([X | Xs], A, B) -> A ! {job, X}, distribute(Xs, B, A).
worker(Parent) ->
    receive
        {job, X} -> Parent ! {result, X * X}, worker(Parent);
        stop -> ok
    end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. The host creates exactly two WorkerMessage instances and one PoolMessage, explicitly passing worker0/worker1/collector references. collector.accept(int):void collects four results and serves as a barrier. Pool stores only application destinations; runtime membership remains Thread.children. The lifecycle harness terminates the workers after draining.

[Standalone listing](examples/erlang/058_thread_pool.erl)

## Comparison

LMX limits the number of logical workers; their mapping to OS threads is determined by the standard Thread scheduler. A Go goroutine or an Erlang process likewise does not correspond to a dedicated OS thread.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 233 | 20 |
| Go | 290 | 11 |
| Erlang | 322 | 14 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — A bounded set of workers is reused for a sequence of tasks.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — A bounded set of workers is reused for a sequence of tasks.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
