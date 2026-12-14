# 088. Structured Concurrency

The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.

## Example

Child tasks return 2 and 3: the result is 5. If the first fails, the second receives a stop request; the scope ends only after both stopped notifications.

**Result** — Success yields 5. On failure, the error is returned after both tasks have ended; no live child remains beyond the scope.

The parent-child hierarchy alone does not compute the joined result. A stuck, uncooperative Go task will delay the scope; LMX applies its close/watchdog profile; Erlang shutdown may not execute a user-defined finally. In this limited fixture, scope is called once in a separate, newly created collector process with an empty mailbox; it receives only the results and DOWN notifications from the two monitored children created. Use in a shared mailbox requires scope correlation and filtering by the scope's own monitor references; the gather shown here does not provide such general routing.

## LMX

**Status:** Historical occurrence selection: owner and indices await ASTRA-OCC-1213 review. This LMX example is not validated for the new P0.

```lmx
# Historical square occurrence selection; owner and occurrence indices await review.
ScopeMessage:
    int: childId ok value
    []int: seen := [0 0]
    int:
        remaining := 2
        failed := 0
        total := 0
    @: lifecycle result
    stopped:
        if: node\[]int\seen[childId] = 1
            return
        node\[]int\seen[childId] := 1
        if: ok = 0
            node\[3]int\failed := 1
            lifecycle\requestStopChildren()
        if: ok = 1
            node\[3]int\total += value
        node\[3]int\remaining -= 1
        if: node\[3]int\remaining = 0
            result\finish(1 - node\[3]int\failed, node\[3]int\total)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

The host starts two direct children of `ScopeMessage`. Each reports `stopped` only after cleanup and termination. The `seen` field makes each child's notification count once.

The first failure calls `requestStopChildren()`. `result\finish` sends the final outcome only after both termination notifications. When `ok=0`, the accumulated total is not a successful result. The parent therefore waits for all children even when one fails.

[Standalone listing](examples/lmx/088_structured_concurrency.lm3)

## Go

```go
import ("context"; "sync")
type Outcome struct { value int; err error }
func Scope(a, b func(context.Context) (int, error)) (int, error) {
    ctx, cancel := context.WithCancel(context.Background()); defer cancel()
    out := make(chan Outcome, 2)
    var wg sync.WaitGroup
    for _, fn := range []func(context.Context)(int,error){a,b} {
        wg.Add(1)
        go func(f func(context.Context)(int,error)) {
            defer wg.Done(); v,e := f(ctx); out <- Outcome{v,e}
        }(fn)
    }
    total := 0; var first error
    for i:=0; i<2; i++ {
        r := <-out
        if r.err != nil && first == nil { first = r.err; cancel() }
        total += r.value
    }
    wg.Wait(); return total, first
}
```

Two goroutines run the actions with one cancellation context. The first failure calls `cancel()`, but each action must cooperate with cancellation. The `WaitGroup` keeps `Scope` open until both actions have finished.

[Standalone listing](examples/go/088_structured_concurrency.go)

## Erlang

```erlang
scope(A, B) ->
    Parent = self(),
    Children = [spawn_monitor(fun() -> Parent ! {result,self(),F()} end) || F <- [A,B]],
    gather(Children, 0, none).
gather([], Total, none) -> {ok,Total};
gather([], _, Error) -> {error,Error};
gather(Children, Total, Error) ->
    receive
        {result,_,{ok,V}} -> gather(Children, Total+V, Error);
        {result,_,{error,E}} ->
            [exit(P,shutdown) || {P,_} <- Children], gather(Children, Total, E);
        {'DOWN',Ref,process,_,normal} ->
            gather(lists:keydelete(Ref,2,Children), Total, Error);
        {'DOWN',Ref,process,_,Reason} ->
            Rest = lists:keydelete(Ref,2,Children),
            [exit(P,shutdown) || {P,_} <- Rest],
            gather(Rest, Total, case Error of none -> Reason; _ -> Error end)
    end.
```

Each action runs in a monitored process. On failure, `gather` sends `shutdown` to the others and continues waiting for `DOWN` messages confirming termination.

The example calls `scope` once in a separate process with an empty mailbox. That mailbox receives only results and `DOWN` messages from the two children. A shared mailbox would require filtering by the scope's monitor references; here the dedicated process supplies that isolation.

[Standalone listing](examples/erlang/088_structured_concurrency.erl)

## Comparison

LMX uses the Message hierarchy already described and adds an explicit result barrier. Go shows cooperative cancellation, while Erlang shows monitoring and forced shutdown; these cancellation mechanisms are not identical.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 434 | 21 |
| Go | 517 | 20 |
| Erlang | 602 | 18 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.
- [Erlang — Supervision principles](https://www.erlang.org/doc/system/sup_princ.html) — The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
