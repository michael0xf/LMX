# 039. Retry

Bounded retries of a transient failure with a delay between attempts.

**Separate implementation comparison:** [097. Retry Library — Implementation](097_retry_library_implementation_comparision.en.md)

## Example

An idempotent read returns 503,503,200. Three attempts and delays of 1,2 units are allowed.

**Result** — Final result 200; three calls and two delays. Status 400 stops retries immediately.

A deadline, jitter, Retry-After, and protection for non-idempotent operations are not implemented. A retry after a timeout can duplicate an effect that has already occurred.

All clients in this narrow pair use the fully displayed shared component from the linked implementation row. It is counted separately once; the asynchronous library client has its own contract.

## LMX

```lmx
RetryMessage:
    @: request delay
    return: int
    Wait:
        delay :@
        attempt :int
        pause:
            delay(1 << (attempt - 1))
    ---
    run:
        throws: copy(@(FxThrows\call)) copy(@(partial\throws)) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(request, @(Http503\retryOn), 3, delay := partial(@(Wait\pause), (delay)))
```

`retry` calls the supplied method, checks its result and decides whether to try again. `Http503` allows a retry only after status 503. `Wait` converts the completed attempt number into delays of 1 and 2.

`request` performs one synchronous read; `delay` supplies the pause. In LMX the method runs in a separate Message. Waiting for the external read does not start another turn of the same owner. The asynchronous example covers an exchange completed by a later reply message.

[Standalone listing](examples/lmx/039_retry.lm3)

## Go

```go
import "example/retryhelper"
func Retry(request func() int, delay func(int)) int {
    return retryhelper.Run(request, 3, delay)
}
```

`request` is a supplied function returning the response status, and `delay` supplies the pause. `example/retryhelper` is the module containing the displayed retry library. The client selects three attempts; the shared library decides when another attempt is allowed.

[Standalone listing](examples/go/039_retry.go)

## C#

```csharp
using PatternHelpers;
static int Retry(System.Func<int> request, System.Action<int> delay) {
    return RetryLibrary.Run(request, 3, delay);
}
```

The `request` delegate returns the response status, while `delay` supplies the pause. `RetryLibrary` in `PatternHelpers` holds the shared retry policy. The client passes the two actions and selects three attempts.

[Standalone listing](examples/csharp/039_retry.cs)

## Comparison

All three clients use the shared component [097](097_retry_library_implementation_comparision.en.md). Each call completes synchronously; only status 503 permits a retry. The complete component is shown and counted separately once.

A later reply message is covered by the [asynchronous example](extended_comparisons/039_retry_async_comparision.md).

## Separate extended contract

[Generalized or asynchronous counterpart](extended_comparisons/039_retry_async_comparision.md). It is retained separately and is not included in the size of this primary row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 270 | 12 |
| Go | 112 | 4 |
| C# | 125 | 4 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) — Bounded retries of a transient failure with a delay between attempts.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
