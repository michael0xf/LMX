# 088. Structured Concurrency

The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.

## Common scenario

Child tasks return 2 and 3: the result is 5. If the first fails, the second receives a stop request; the scope ends only after both stopped notifications.

**Expected observation:** Success yields 5. On failure, the error is returned after both tasks have ended; no live child remains beyond the scope.

**Comparison boundary:** Protocol and ports. The parent-child hierarchy alone does not compute the joined result. A stuck, uncooperative Go task will delay the scope; LMX applies its close/watchdog profile; Erlang shutdown may not execute a user-defined finally. In this limited fixture, scope is called once in a separate, newly created collector process with an empty mailbox; it receives only the results and DOWN notifications from the two monitored children created. Use in a shared mailbox requires scope correlation and filtering by the scope's own monitor references; the gather shown here does not provide such general routing.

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

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through the standard Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; when ok=0, total is not a successful result. November 23 shortening: The two child IDs 0 and 1 select one shared duplicate-notification branch; lifecycle and result barrier are unchanged.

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

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through the standard Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; when ok=0, total is not a successful result. November 23 shortening: The two child IDs 0 and 1 select one shared duplicate-notification branch; lifecycle and result barrier are unchanged.

## Comparison

LMX uses the Message hierarchy already described and adds an explicit result barrier. Go shows cooperative cancellation, while Erlang shows monitoring and forced shutdown; these cancellation mechanisms are not identical.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 316 | 22 |
| Go | 517 | 20 |
| Erlang | 602 | 18 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A parent bounds two child tasks to its scope and waits for both even after a failure.

**Scenario.** Children return 2 and 3: result 5. If one fails, the other receives a stop request; scope finishes only after both stopped notifications.

**Expected observation.** Success yields 5. A failure is returned only after both tasks finish; no live child outlives the scope.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through ordinary Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; total is not a successful result when ok=0.

**Comparison.** LMX uses its existing Message hierarchy and adds an explicit result barrier. Go shows cooperative cancellation; Erlang uses monitors and shutdown signals. These cancellation mechanisms are not identical.

**Scope and limitations.** Parent-child hierarchy does not automatically join results. A noncooperative Go task delays the scope; LMX uses its close/watchdog profile; Erlang shutdown may skip application cleanup. In this bounded fixture, scope runs once in a dedicated new collector process with an empty mailbox; only results and DOWN notifications from its two monitored children reach it. Use in a shared mailbox requires scope correlation and filtering of owned monitor references; the shown gather is not a general mailbox router.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through ordinary Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; total is not a successful result when ok=0.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through ordinary Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; total is not a successful result when ok=0.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. The host launches exactly two direct children of ScopeMessage; stopped(childId:0|1,ok:0|1,value:int) arrives only after cleanup and safe child termination. lifecycle.requestStopChildren():void sends stop through ordinary Thread.children without a second registry. result.finish(ok:int,total:int):void closes the scope after the barrier; total is not a successful result when ok=0. In this bounded fixture, scope runs once in a dedicated new collector process with an empty mailbox; only results and DOWN notifications from its two monitored children reach it. Use in a shared mailbox requires scope correlation and filtering of owned monitor references; the shown gather is not a general mailbox router.

## Sources

- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.
- [Erlang — Supervision principles](https://www.erlang.org/doc/system/sup_princ.html) — The parent bounds the lifetimes of two child tasks by its scope and waits for both, even on error.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
