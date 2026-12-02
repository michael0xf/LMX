# 090. MapReduce

Map generates keys, shuffle routes them to their owners, and reduce combines values by key.

## Common scenario

Two input partitions, [1,2] and [3,4], are grouped by parity. Map emits (n mod 2,1); reduce counts the items.

**Expected observation:** The result is {0:2,1:2}. Totals are read after four acknowledged reduce operations.

**Comparison boundary:** Protocol and ports. There is no spill-to-disk, restart of failed map tasks, deduplication, key sorting, or durable shuffle. Nonnegative integers are limited to four values; processing order does not affect the sum.

## LMX

```lmx
MapperMessage:
    int: value
    @: even
    @: odd
    @: barrier
    map:
        @: reducer even
        if: value % 2 = 1
            reducer := odd
        post:
            ask:
                reducer\add()
            answer:
                barrier\accepted

ReducerMessage:
    int: count 0
    return: int
    add:
        node\count += 1
        return: read()
    read:
        return: node\count
```

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. The host launches two MapperMessage and two ReducerMessage instances. Each partition item is sent to its mapper. barrier.accepted(int):void counts four semantic add responses; only then does the host request read from both reducers. A barrier is not inferred automatically from post grouping. Go/Erlang use one reducer for two keys: the same aggregation with a different placement. ReducerMessage reuses its read after changing count; the mapper, separate owners, and barrier acknowledgments remain the same.

[Standalone listing](examples/lmx/090_map_reduce.lm3)

## Go

```go
import "sync"
func MapReduce(parts [][]int) map[int]int {
    keys := make(chan int)
    var wg sync.WaitGroup
    for _, part := range parts {
        wg.Add(1)
        go func(xs []int) {
            defer wg.Done()
            for _, x := range xs { keys <- x % 2 }
        }(part)
    }
    go func(){ wg.Wait(); close(keys) }()
    totals := map[int]int{0:0,1:0}
    for key := range keys { totals[key]++ }
    return totals
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. The host launches two MapperMessage and two ReducerMessage instances. Each partition item is sent to its mapper. barrier.accepted(int):void counts four semantic add responses; only then does the host request read from both reducers. A barrier is not inferred automatically from post grouping. Go/Erlang use one reducer for two keys: the same aggregation with a different placement.

[Standalone listing](examples/go/090_map_reduce.go)

## Erlang

```erlang
map_reduce(Parts) ->
    Parent = self(),
    [spawn(fun() -> [Parent ! {key,X rem 2} || X <- Part] end) || Part <- Parts],
    reduce(lists:sum([length(P) || P <- Parts]), #{0=>0,1=>0}).
reduce(0, Totals) -> Totals;
reduce(N, Totals) ->
    receive {key,K} -> reduce(N-1, maps:update_with(K,fun(V)->V+1 end,1,Totals)) end.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. The host launches two MapperMessage and two ReducerMessage instances. Each partition item is sent to its mapper. barrier.accepted(int):void counts four semantic add responses; only then does the host request read from both reducers. A barrier is not inferred automatically from post grouping. Go/Erlang use one reducer for two keys: the same aggregation with a different placement.

[Standalone listing](examples/erlang/090_map_reduce.erl)

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. The host launches two MapperMessage and two ReducerMessage instances. Each partition item is sent to its mapper. barrier.accepted(int):void counts four semantic add responses; only then does the host request read from both reducers. A barrier is not inferred automatically from post grouping. Go/Erlang use one reducer for two keys: the same aggregation with a different placement. ReducerMessage reuses its read after changing count; the mapper, separate owners, and barrier acknowledgments remain the same.

## Comparison

LMX expresses shuffle by explicitly selecting the Message that owns the key; Go channels and Erlang mail carry the keys. This exposes the map/group/reduce algorithm, but it is not yet the distributed Google MapReduce engine.

### Minor notation variants

Positional arguments can be written as named arguments, and a Boolean return can be expressed using if/return. Such local changes to notation and calls to leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 216 | 22 |
| Go | 290 | 16 |
| Erlang | 267 | 7 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Map emits keys, shuffle routes them to owners, and reduce combines values per key.

**Scenario.** Two partitions [1,2] and [3,4] are grouped by parity. Map emits (n mod 2,1); reduce counts values.

**Expected observation.** Result {0:2,1:2}. Final reads occur after four acknowledged reduce operations.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. The host launches two MapperMessages and two ReducerMessages. Partition items are mailed to their mapper. barrier.accepted(int):void counts four semantic add replies; only then does the host read both reducers. post grouping does not imply a barrier. Go/Erlang use one reducer for both keys: the same aggregation with different placement. ReducerMessage reuses its read after changing count; the mapper, separate owners and barrier acknowledgements are unchanged.

**Comparison.** LMX expresses shuffle as explicit selection of the key owner Message; Go channels and Erlang mail carry keys. This exposes map/group/reduce without claiming to implement the distributed Google MapReduce engine.

**Scope and limitations.** There is no disk spill, failed-map restart, deduplication, key sorting or durable shuffle. The fixture uses four nonnegative integers; processing order does not affect the count.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. The host launches two MapperMessages and two ReducerMessages. Partition items are mailed to their mapper. barrier.accepted(int):void counts four semantic add replies; only then does the host read both reducers. post grouping does not imply a barrier. Go/Erlang use one reducer for both keys: the same aggregation with different placement. ReducerMessage reuses its read after changing count; the mapper, separate owners and barrier acknowledgements are unchanged.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. The host launches two MapperMessages and two ReducerMessages. Partition items are mailed to their mapper. barrier.accepted(int):void counts four semantic add replies; only then does the host read both reducers. post grouping does not imply a barrier. Go/Erlang use one reducer for both keys: the same aggregation with different placement.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. The host launches two MapperMessages and two ReducerMessages. Partition items are mailed to their mapper. barrier.accepted(int):void counts four semantic add replies; only then does the host read both reducers. post grouping does not imply a barrier. Go/Erlang use one reducer for both keys: the same aggregation with different placement.

## Sources

- [Dean and Ghemawat — MapReduce](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/) — Map generates keys, shuffle routes them to their owners, and reduce combines values by key.
- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — Map generates keys, shuffle routes them to their owners, and reduce combines values by key.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
