# 088. Structured Concurrency

The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.

## Example

Child tasks return 2 and 3: the result is 5. If the first fails, the second receives a stop request; the scope ends only after both stopped notifications.

**Result** — Success yields 5. On failure, the error is returned after both tasks have ended; no live child remains beyond the scope.

The parent-child hierarchy alone does not compute the joined result. A stuck, uncooperative Go task will delay the scope; LMX applies its close/watchdog profile; Erlang shutdown may not execute a user-defined finally. In this limited fixture, scope is called once in a separate, newly created collector process with an empty mailbox; it receives only the results and DOWN notifications from the two monitored children created. Use in a shared mailbox requires scope correlation and filtering by the scope's own monitor references; the gather shown here does not provide such general routing.

## LMX

```lmx
ScopeMessage:
    int: childId
    int: ok
    int: value
    []int: seen [0 0]
    int: remaining 2
    int: failed 0
    int: total 0
    @: lifecycle
    @: result
    stopped:
        if: node\seen[childId] = 1
            return
        node\seen[childId] := 1
        if: ok = 0
            node\failed := 1
            lifecycle\requestStopChildren()
        if: ok = 1
            node\total += value
        node\remaining -= 1
        if: node\remaining = 0
            result\finish(1 - node\failed, node\total)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through the standard Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; when ok=0, total is not a successful result. November 23 shortening: The two child IDs 0 and 1 select one shared duplicate-notification branch; lifecycle and result barrier are unchanged.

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

Go excerpt; imports are listed where needed; the package/harness is omitted. The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through the standard Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; when ok=0, total is not a successful result.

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

Erlang functions for a single module; -module/-export and the launching test are omitted. The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through the standard Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; when ok=0, total is not a successful result. In this limited fixture, scope is called once in a separate, newly created collector process with an empty mailbox; it receives only the results and DOWN notifications from the two monitored children created. Use in a shared mailbox requires scope correlation and filtering by the scope's own monitor references; the gather shown here does not provide such general routing.

[Standalone listing](examples/erlang/088_structured_concurrency.erl)

## Comparison

LMX uses the Message hierarchy already described and adds an explicit result barrier. Go shows cooperative cancellation, while Erlang shows monitoring and forced shutdown; these cancellation mechanisms are not identical.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 316 | 22 |
| Go | 517 | 20 |
| Erlang | 602 | 18 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.
- [Erlang — Supervision principles](https://www.erlang.org/doc/system/sup_princ.html) — The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
