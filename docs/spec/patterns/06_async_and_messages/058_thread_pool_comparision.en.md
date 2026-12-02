# 058. Thread Pool

A bounded set of workers is reused for a sequence of tasks.

## Common scenario

Two workers process four tasks, 1,2,3,4, computing their squares.

**Expected observation:** The result set is {1,4,9,16}; no more than two workers are active at once. The order of responses is unspecified.

**Comparison boundary:** Protocol and ports. A task pool is shown, not proof of two OS threads. Mailbox/buffer size and fairness are specified separately; LMX round-robin is not work stealing.

## LMX

```lmx
PoolMessage:
    int: job
    int: next 0
    @: worker0
    @: worker1
    submit:
        @: selected worker0
        if: node\next = 1
            selected := worker1
        node\next := 1 - node\next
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

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. The host creates exactly two WorkerMessage instances and one PoolMessage, explicitly passing worker0/worker1/collector references. collector.accept(int):void collects four results and serves as a barrier. Pool stores only application destinations; runtime membership remains Thread.children. The lifecycle harness terminates the workers after draining.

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

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. The host creates exactly two WorkerMessage instances and one PoolMessage, explicitly passing worker0/worker1/collector references. collector.accept(int):void collects four results and serves as a barrier. Pool stores only application destinations; runtime membership remains Thread.children. The lifecycle harness terminates the workers after draining.

## Comparison

LMX limits the number of logical workers; their mapping to OS threads is determined by the standard Thread scheduler. A Go goroutine or an Erlang process likewise does not correspond to a dedicated OS thread.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 233 | 20 |
| Go | 290 | 11 |
| Erlang | 322 | 14 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A bounded set of workers is reused for a sequence of jobs.

**Scenario.** Two workers process four jobs 1,2,3,4, computing their squares.

**Expected observation.** The result multiset is {1,4,9,16}; no more than two workers are active. Reply order is unspecified.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. The host creates exactly two WorkerMessages and one PoolMessage, explicitly passing worker0/worker1/collector. collector.accept(int):void collects four results as a barrier. Pool stores application destinations; runtime membership remains Thread.children. The lifecycle harness closes workers after drain.

**Comparison.** LMX bounds logical workers; the ordinary Thread scheduler determines OS-thread mapping. Go goroutines and Erlang processes likewise are not dedicated OS threads.

**Scope and limitations.** This is a task pool, not proof of two OS threads. Mail/buffer capacity and fairness are separate; LMX round-robin is not work stealing.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. The host creates exactly two WorkerMessages and one PoolMessage, explicitly passing worker0/worker1/collector. collector.accept(int):void collects four results as a barrier. Pool stores application destinations; runtime membership remains Thread.children. The lifecycle harness closes workers after drain.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. The host creates exactly two WorkerMessages and one PoolMessage, explicitly passing worker0/worker1/collector. collector.accept(int):void collects four results as a barrier. Pool stores application destinations; runtime membership remains Thread.children. The lifecycle harness closes workers after drain.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. The host creates exactly two WorkerMessages and one PoolMessage, explicitly passing worker0/worker1/collector. collector.accept(int):void collects four results as a barrier. Pool stores application destinations; runtime membership remains Thread.children. The lifecycle harness closes workers after drain.

## Sources

- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — A bounded set of workers is reused for a sequence of tasks.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — A bounded set of workers is reused for a sequence of tasks.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
