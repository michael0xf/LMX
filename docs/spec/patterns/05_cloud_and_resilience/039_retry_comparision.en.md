# 039. Retry

Bounded retries of a transient failure with a delay between attempts.

**Separate implementation comparison:** [097. Retry Library — Implementation](097_retry_library_implementation_comparision.en.md)

## Shared scenario

An idempotent read returns 503,503,200. Three attempts and delays of 1,2 units are allowed.

**Expected observation:** Final result 200; three calls and two delays. Status 400 stops retries immediately.

**Comparison boundary:** Library usage. A deadline, jitter, Retry-After, and protection for non-idempotent operations are not implemented. A retry after a timeout can duplicate an effect that has already occurred.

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

## LMX walkthrough

The shared retry accepts a callback, a retry predicate, a limit, and an optional delay. Http503 specifies only the domain condition status = 503; Wait converts the completed attempt number into the previous intervals 1, 2. Iteration, retention of the actual result, and stopping reside in the core. request/read/delay are not executed when their references are passed. The synchronous provider is called in a separate Message and does not wait for its own mailbox. This is the same idempotent HTTP-read profile, not a new timer or scheduler guarantee.

## Comparison

The synchronous 22-Nov contract: callbacks that complete in finite time, with retries only for status 503. All three clients use the fully displayed helper 097. Its implementation is counted separately once. The asynchronous retryPost/Polly/backoff examples from 23-Nov are retained separately and are not mixed with this contract. [Asynchronous counterpart](extended_comparisons/039_retry_async_comparision.md). The LMX implementation is shared and generic; the reference client retains the stated application profile. This does not assert equal full coverage of the standard libraries.

## Separate extended contract

[Generalized or asynchronous 23-Nov counterpart](extended_comparisons/039_retry_async_comparision.md). It is retained separately and is not included in the size of this primary row.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 264 | 13 |
| Go | 112 | 4 |
| C# | 125 | 4 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Bounded retry of a transient failure with delay between attempts.

**Separate implementation comparison:** [097. Retry Library — Implementation](097_retry_library_implementation_comparision.en.md)

**Scenario.** An idempotent read returns 503,503,200. Allow three attempts and delays of 1 and 2 units.

**Expected observation.** Final status 200; three calls and two delays. Status 400 stops retries immediately.

**LMX.** Generic retry takes an operation, a retry predicate, a limit and an optional delay. Http503 supplies only status = 503; Wait maps the completed attempt number to the original delays 1 and 2. Traversal, exact result handling and termination belong to the core. Passing callbacks does not execute them. The synchronous provider operates in a separate Message without waiting on its own mailbox; the HTTP idempotent-read boundary is unchanged.

**Comparison.** The synchronous 22-Nov contract retries completed callbacks only on status 503. All clients use the complete helper in 097, counted once separately. The wider asynchronous 23-Nov comparison is retained separately. The LMX implementation is shared and generic; the foreign client retains its stated application profile. The source comparison does not equate the complete general-purpose library coverage.

**Scope and limitations.** Deadline, jitter, Retry-After and non-idempotent-operation protection are outside this core. Retrying after timeout may duplicate an already completed effect.

### Dependencies and execution boundaries

- **LMX:** Generic retry takes an operation, a retry predicate, a limit and an optional delay. Http503 supplies only status = 503; Wait maps the completed attempt number to the original delays 1 and 2. Traversal, exact result handling and termination belong to the core. Passing callbacks does not execute them. The synchronous provider operates in a separate Message without waiting on its own mailbox; the HTTP idempotent-read boundary is unchanged.
- **Go:** request(): int is one completed synchronous HTTP attempt of an idempotent read; delay(int): void is a host timer. The test records delays. In LMX this runs in a separate Message; waiting never starts an overlapping owner turn. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness. post request/reply requires an event machine with a later answer turn, as in P54; this synchronous provider does not await its own mailbox. RetryLibrary is an application library implemented in the companion example, not a native builtin or a new Message guarantee. Client counts include import and use; the complete shared library is counted separately and once for its two consumers. Module path example/retryhelper is the build-assigned path of the shown retryhelper package, not a hidden external dependency. The application chooses three attempts and supplies delay; the shared policy retries only 503 and calls delay with 1, then 2.
- **C#:** request(): int is one completed synchronous HTTP attempt of an idempotent read; delay(int): void is a host timer. The test records delays. In LMX this runs in a separate Message; waiting never starts an overlapping owner turn. This C# fragment uses supplied delegates; namespace and test entry are shared harness. post request/reply requires an event machine with a later answer turn, as in P54; this synchronous provider does not await its own mailbox. RetryLibrary is an application library implemented in the companion example, not a native builtin or a new Message guarantee. Client counts include import and use; the complete shared library is counted separately and once for its two consumers. Namespace PatternHelpers contains the adjacent static RetryLibrary implementation, included by the client application. The application chooses three attempts and supplies delay; the shared policy retries only 503 and calls delay with 1, then 2.

## Sources

- [Microsoft Azure — Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) — Bounded retries of a transient failure with a delay between attempts.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
