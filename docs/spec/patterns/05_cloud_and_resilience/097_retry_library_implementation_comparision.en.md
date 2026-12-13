# 097. Retry Library — Implementation

The shared retry retains the actual result and uses explicit retryOn/delay/limit.

**Usage examples:** [039. Retry](039_retry_comparision.en.md), [045. Ambassador](045_ambassador_comparision.en.md)

## Example

The first client specifies 3 attempts and a recording delay: request returns 503,503,200. The second client specifies 2 attempts with no delay: request returns 503,200. Also check immediate completion on 400 and the absence of retries with a limit of 1.

**Result** — The first client receives 200 after 3 calls and delays [1,2]. The second receives 200 after 2 calls with no delays. 400 is returned after the first call; with a limit of 1, the response 503 is returned with no delay. An invalid attempt count is rejected before request.

LMX shows a shared algorithm with actual types and the original context. The reference implementations retain the explicitly specified application profile. Comparing a single profile does not imply equal library coverage or speed; the full cost also includes the shared dependencies and runtime of each language.

This is the complete shared implementation for the linked clients in all three languages; its cost is counted separately once and included in the component's total cost.

## LMX

```lmx
FxRetryValue:
    @: operation
    @: retryOn
    int: limit
    @: delay := 0
    @: arguments := ()
    return: @
    retry:
        throws: copy(@FxThrows\call) FxArity FxPredicate FxRecordArity ReceiverIndex
        int: heldLimit := limit
        if: heldLimit < 1
            throw: FxArity()
        @: heldOperation := operation
        @: heldArguments := arguments
        @: heldRetryOn := 0
        @: heldDelay := 0
        if: heldLimit > 1
            heldRetryOn := retryOn
            heldDelay := delay
        int: attempt := 1
        while: 1
            @: result := FxApply\apply(heldOperation heldArguments)
            if: attempt = heldLimit
                return: result
            @: retryArgs := FxTwo\make(result, (attempt FxRecordOperands\record))
            if: FxSeqPredicate\truth(FxApply\apply(heldRetryOn retryArgs)) = 0
                return: result
            if: heldDelay != 0
                FxApply\apply(heldDelay, FxOne\make((attempt FxRecordOperands\record)))
            attempt += 1

Http503:
    int: status
    int: attempt
    return: int
    retryOn:
        return: status = 503
```

The exact current definition of FxRetryValue is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). Http503 is only the retryOn(status attempt) profile, not a second retry loop.

[Standalone listing](examples/lmx/097_retry_library_implementation.lm3)

## Go

```go
package retryhelper
func Run(request func() int, attempts int, delay func(int)) int {
    if attempts < 1 || attempts > 31 { panic("attempts") }
    pause := 1
    for attempt := 0; attempt < attempts; attempt++ {
        status := request()
        if status != 503 { return status }
        if attempt + 1 < attempts && delay != nil {
            delay(pause)
            pause *= 2
        }
    }
    return 503
}
```

The custom library policy is fully implemented: 1..31 attempts are allowed; only status 503 is retried; other statuses return immediately; delay is optional and is called only between attempts being retried, with intervals 1,2,4. The limit of 31 keeps the intermediate pause within int32. request():int and delay(int):void are supplied synchronous callbacks; the library does not implement the network or timer. No callback may wait for a reply whose processing requires the next turn of the occupied Message. All attempt/pause/status values are call locals, not shared mutable library state.

[Standalone listing](examples/go/097_retry_library_implementation.go)

## C#

```csharp
#nullable enable
namespace PatternHelpers {
    public static class RetryLibrary {
        public static int Run(System.Func<int> request, int attempts,
                              System.Action<int>? delay = null) {
            if (attempts < 1 || attempts > 31)
                throw new System.ArgumentOutOfRangeException(nameof(attempts));
            int pause = 1;
            for (int attempt = 0; attempt < attempts; attempt++) {
                int status = request();
                if (status != 503) return status;
                if (attempt + 1 < attempts && delay != null) {
                    delay(pause);
                    pause *= 2;
                }
            }
            return 503;
        }
    }
}
```

[Standalone listing](examples/csharp/097_retry_library_implementation.cs)

## Comparison

Complete custom implementations of one API are compared, rather than an imported retry on one side and a manually written loop on the other. LMX uses an ordinary operand, Go an exported package function, and C# a static method. The library is supplied once for the two clients. Client size and implementation size are shown separately; their sum is not claimed to be smaller than the original standalone listings. The generalized version is retained [separately](extended_comparisons/097_retry_library_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[Generalized or asynchronous counterpart](extended_comparisons/097_retry_library_implementation_generalized_comparision.md). It is retained separately and is not included in the size of this primary row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 715 | 36 |
| Go | 276 | 14 |
| C# | 420 | 20 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) — Bounded retries of a transient failure with a delay between attempts.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
