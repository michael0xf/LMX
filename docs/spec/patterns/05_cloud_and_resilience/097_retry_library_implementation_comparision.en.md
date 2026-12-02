# 097. Retry Library — Implementation

The shared retry retains the actual result and uses explicit retryOn/delay/limit.

**Usage examples:** [039. Retry](039_retry_comparision.en.md), [045. Ambassador](045_ambassador_comparision.en.md)

## Shared scenario

The first client specifies 3 attempts and a recording delay: request returns 503,503,200. The second client specifies 2 attempts with no delay: request returns 503,200. Also check immediate completion on 400 and the absence of retries with a limit of 1.

**Expected observation:** The first client receives 200 after 3 calls and delays [1,2]. The second receives 200 after 2 calls with no delays. 400 is returned after the first call; with a limit of 1, the response 503 is returned with no delay. An invalid attempt count is rejected before request.

**Comparison boundary:** Library implementation. LMX shows a shared algorithm with actual types and the original context. The reference implementations retain the explicitly specified application profile. Comparing a single profile does not imply equal library coverage or speed; the full cost also includes the shared dependencies and runtime of each language.

This is the complete shared implementation for the linked clients in all three languages; its cost is counted separately once and included in the component's total cost.

## LMX

```lmx
FxRetryValue:
    @: operation
    @: retryOn
    int: limit
    @: delay 0
    @: arguments ()
    required: operation retryOn limit
    return: @
    retry:
        throws: copy(@FxThrows\call) FxArity FxPredicate FxRecordArity ReceiverIndex
        int: heldLimit limit
        if: heldLimit < 1
            throw: FxArity()
        @: heldOperation operation
        @: heldArguments arguments
        @: heldRetryOn 0
        @: heldDelay 0
        if: heldLimit > 1
            heldRetryOn := retryOn
            heldDelay := delay
        int: attempt 1
        while: 1
            @: result FxApply\apply(heldOperation; heldArguments)
            if: attempt = heldLimit
                return: result
            @: retryArgs FxTwo\make(result; (attempt FxRecordOperands\record))
            if: FxSeqPredicate\truth(FxApply\apply(heldRetryOn; retryArgs)) = 0
                return: result
            if: heldDelay != 0
                FxApply\apply(heldDelay; FxOne\make((attempt FxRecordOperands\record)))
            attempt += 1

Http503:
    int: status
    int: attempt
    return: int
    retryOn:
        return: status = 503
```

The exact current definition of FxRetryValue is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). The modified LMX source has not been executed. Http503 is only the retryOn(status; attempt) profile, not a second retry loop.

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

The custom library policy is fully implemented: 1..31 attempts are allowed; only status 503 is retried; other statuses return immediately; delay is optional and is called only between attempts being retried, with intervals 1,2,4. The limit of 31 keeps the intermediate pause within int32. request():int and delay(int):void are supplied synchronous callbacks; the library does not implement the network or timer. No callback may wait for a reply whose processing requires the next turn of the occupied Message. All attempt/pause/status values are call locals, not shared mutable library state. The code has not been executed by the LMX runtime/reference-language compilers.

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

The custom library policy is fully implemented: 1..31 attempts are allowed; only status 503 is retried; other statuses return immediately; delay is optional and is called only between attempts being retried, with intervals 1,2,4. The limit of 31 keeps the intermediate pause within int32. request():int and delay(int):void are supplied synchronous callbacks; the library does not implement the network or timer. No callback may wait for a reply whose processing requires the next turn of the occupied Message. All attempt/pause/status values are call locals, not shared mutable library state. The code has not been executed by the LMX runtime/reference-language compilers.

[Standalone listing](examples/csharp/097_retry_library_implementation.cs)

## LMX walkthrough

The exact current definition of FxRetryValue is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). The modified LMX source has not been executed. Http503 is only the retryOn(status; attempt) profile, not a second retry loop.

## Comparison

Complete custom implementations of one API are compared, rather than an imported retry on one side and a manually written loop on the other. LMX uses an ordinary operand, Go an exported package function, and C# a static method. The library is supplied once for the two clients. Client size and implementation size are shown separately; their sum is not claimed to be smaller than the original standalone listings. The generalized 23-Nov version is retained [separately](extended_comparisons/097_retry_library_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[Generalized or asynchronous 23-Nov counterpart](extended_comparisons/097_retry_library_implementation_generalized_comparision.md). It is retained separately and is not included in the size of this primary row.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 747 | 37 |
| Go | 276 | 14 |
| C# | 420 | 20 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Generic retry preserves the actual result and uses explicit retryOn/delay/limit policies.

**Usage examples:** [039. Retry](039_retry_comparision.en.md), [045. Ambassador](045_ambassador_comparision.en.md)

**Scenario.** The first client chooses 3 attempts and a recording delay: request returns 503,503,200. The second chooses 2 attempts without delay: request returns 503,200. Also check immediate completion on 400 and no retry when the limit is 1.

**Expected observation.** The first client receives 200 after 3 calls and delays [1,2]. The second receives 200 after 2 calls without delays. A 400 returns after one call; limit 1 returns 503 without delay. An invalid attempt limit is rejected before request.

**LMX.** The exact current FxRetryValue definitions are extracted from the common core. Clients use canonical names and explicit domain arguments. The dependency ledger accounts for shared definitions once; no local duplicate algorithm is introduced. The revised LMX source has not been executed. Http503 is only the retryOn(status; attempt) profile, not a second retry loop.

**Comparison.** These are complete application implementations of the same API, not an imported retry on one side versus a handwritten loop on another. LMX uses an ordinary operand, Go an exported package function, and C# a static method. The two clients share one library implementation. Client and implementation sizes are reported separately; their sum is not claimed to be smaller than the original standalone listings. The wider 23-Nov contract remains in a separate comparison and does not replace this finite task.

**Scope and limitations.** LMX shows the common algorithm with actual types and original context. Foreign implementations retain the stated application profile. A comparison for one profile does not establish equal library coverage or speed; complete cost includes shared dependencies and each runtime.

### Dependencies and execution boundaries

- **LMX:** The exact current FxRetryValue definitions are extracted from the common core. Clients use canonical names and explicit domain arguments. The dependency ledger accounts for shared definitions once; no local duplicate algorithm is introduced. The revised LMX source has not been executed. Http503 is only the retryOn(status; attempt) profile, not a second retry loop.
- **Go:** The application-library policy is fully implemented: 1..31 attempts are admitted; only 503 is retried; other statuses return immediately; delay is optional and runs only between retried attempts with intervals 1,2,4. The limit of 31 keeps intermediate pause within int32. request():int and delay(int):void are supplied synchronous callbacks; the library implements neither networking nor a timer. Neither callback may wait for a reply that requires the busy Message to run another turn. All attempt/pause/status values are invocation locals, not shared mutable library state. The code has not been executed by an LMX runtime or control-language compilers.
- **C#:** The application-library policy is fully implemented: 1..31 attempts are admitted; only 503 is retried; other statuses return immediately; delay is optional and runs only between retried attempts with intervals 1,2,4. The limit of 31 keeps intermediate pause within int32. request():int and delay(int):void are supplied synchronous callbacks; the library implements neither networking nor a timer. Neither callback may wait for a reply that requires the busy Message to run another turn. All attempt/pause/status values are invocation locals, not shared mutable library state. The code has not been executed by an LMX runtime or control-language compilers.

## Sources

- [Microsoft Azure — Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) — Bounded retries of a transient failure with a delay between attempts.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
