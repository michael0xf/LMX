# 090. MapReduce

Map generates keys, shuffle routes them to their owners, and reduce combines values by key.

## Example

Two input partitions, [1,2] and [3,4], are grouped by parity. Map emits (n mod 2,1); reduce counts the items.

**Result** — The result is {0:2,1:2}. Totals are read after four acknowledged reduce operations.

There is no spill-to-disk, restart of failed map tasks, deduplication, key sorting, or durable shuffle. Nonnegative integers are limited to four values; processing order does not affect the sum.

## LMX

```lmx
MapperMessage:
    int: value
    @: even
    @: odd
    @: barrier
    map:
        @: reducer := even
        if: value % 2 = 1
            reducer := odd
        post:
            ask:
                reducer\add()
            answer:
                barrier\accepted

ReducerMessage:
    int: count := 0
    return: int
    add:
        node\int\count += 1
        return: read()
    read:
        return: node\int\count
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

The host launches two MapperMessage and two ReducerMessage instances. Each partition item is sent to its mapper. barrier.accepted(int):void counts four semantic add responses; only then does the host request read from both reducers. A barrier is not inferred automatically from post grouping. Go/Erlang use one reducer for two keys: the same aggregation with a different placement. ReducerMessage reuses its read after changing count; the mapper, separate owners, and barrier acknowledgments remain the same.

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

## Comparison

LMX expresses shuffle by explicitly selecting the Message that owns the key; Go channels and Erlang mail carry the keys. This exposes the map/group/reduce algorithm, but it is not yet the distributed Google MapReduce engine.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 216 | 22 |
| Go | 290 | 16 |
| Erlang | 267 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Dean and Ghemawat — MapReduce](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/) — Map generates keys, shuffle routes them to their owners, and reduce combines values by key.
- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — Map generates keys, shuffle routes them to their owners, and reduce combines values by key.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
