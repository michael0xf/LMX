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
    @: request
    @: delay
    return: int
    Wait:
        @: delay
        int: attempt
        pause:
            delay(1 << (attempt - 1))
    ---
    run:
        throws: copy(@FxThrows\call) copy(@partial\throws) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(request, @Http503\retryOn, 3, delay := partial(@Wait\pause, (delay)))
```

The shared retry accepts a callback, a retry predicate, a limit, and an optional delay. Http503 specifies only the domain condition status = 503; Wait converts the completed attempt number into the previous intervals 1, 2. Iteration, retention of the actual result, and stopping reside in the core. request/read/delay are not executed when their references are passed. The synchronous provider is called in a separate Message and does not wait for its own mailbox. This is the same idempotent HTTP-read profile, not a new timer or scheduler guarantee.

[Standalone listing](examples/lmx/039_retry.lm3)

## Go

```go
import "example/retryhelper"
func Retry(request func() int, delay func(int)) int {
    return retryhelper.Run(request, 3, delay)
}
```

request(): int is one completed synchronous HTTP attempt at an idempotent read, returning a status; delay(int): void is a host timer. In the test, delay records the intervals. In LMX, the work is performed by a separate Message; waiting does not start a concurrent turn of the same owner. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding. A state machine with a separate answer turn is used for post request/reply, as in P54; this synchronous provider does not wait for its own mailbox. RetryLibrary is a custom application library from the accompanying implementation example, not a native builtin or a new Message guarantee. The client count includes the import and usage, while the full shared library code is counted separately and once for the two users. The module path example/retryhelper is the build-defined name of the displayed retryhelper package; it is not an external hidden dependency. The application selects three attempts and a supplied delay; the shared policy retries only 503 and calls delay with 1, then 2.

[Standalone listing](examples/go/039_retry.go)

## C#

```csharp
using PatternHelpers;
static int Retry(System.Func<int> request, System.Action<int> delay) {
    return RetryLibrary.Run(request, 3, delay);
}
```

request(): int is one completed synchronous HTTP attempt at an idempotent read, returning a status; delay(int): void is a host timer. In the test, delay records the intervals. In LMX, the work is performed by a separate Message; waiting does not start a concurrent turn of the same owner. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding. A state machine with a separate answer turn is used for post request/reply, as in P54; this synchronous provider does not wait for its own mailbox. RetryLibrary is a custom application library from the accompanying implementation example, not a native builtin or a new Message guarantee. The client count includes the import and usage, while the full shared library code is counted separately and once for the two users. The PatternHelpers namespace contains the static RetryLibrary shown alongside it; the client application includes this implementation. The application selects three attempts and a supplied delay; the shared policy retries only 503 and calls delay with 1, then 2.

[Standalone listing](examples/csharp/039_retry.cs)

## Comparison

The synchronous contract: callbacks that complete in finite time, with retries only for status 503. All three clients use the fully displayed helper 097. Its implementation is counted separately once. The asynchronous retryPost/Polly/backoff examples from are retained separately and are not mixed with this contract. [Asynchronous counterpart](extended_comparisons/039_retry_async_comparision.md). The LMX implementation is shared and generic; the reference client retains the stated application profile. This does not assert equal full coverage of the standard libraries.

## Separate extended contract

[Generalized or asynchronous counterpart](extended_comparisons/039_retry_async_comparision.md). It is retained separately and is not included in the size of this primary row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 264 | 13 |
| Go | 112 | 4 |
| C# | 125 | 4 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) — Bounded retries of a transient failure with a delay between attempts.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
