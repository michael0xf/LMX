# 045. Ambassador

A local network intermediary hides the external endpoint and retry policy from the client.

**Separate implementation comparison:** [097. Retry Library — Implementation](097_retry_library_implementation_comparision.en.md)

## Shared scenario

The client requests the catalog. The Ambassador calls the specified endpoint: the first result is 503, the second is 200.

**Expected observation:** The client receives 200; the external provider is called twice with the same endpoint/route.

**Comparison boundary:** Library usage. The example retries only a safe read. TLS is not implemented manually; auth, backoff, and metrics are obligations of the selected provider/policy.

All clients in this narrow pair use the fully displayed shared component from the linked implementation row. It is counted separately once; the asynchronous library client has its own contract.

## LMX

```lmx
AmbassadorMessage:
    @: http
    return: int
    read:
        return: node\http\post("https://catalog.example"; "/catalog/read")
    catalog:
        throws: copy(@FxThrows\call) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(@read; @Http503\retryOn; 2)
```

retry uses the shared algorithm with Http503 as an explicit policy and two attempts. Endpoint and route remain in read; the absence of a delay is expressed by simply omitting the argument. read obtains the installed provider through node\http, so intermediate calls do not replace it. The result retains the client's actual int profile. The asynchronous retryPost remains a different operation with a Message job and a separate lifecycle.

[Standalone listing](examples/lmx/045_ambassador.lm3)

## Go

```go
import "example/retryhelper"
func Ambassador(post func(string, string) int) int {
    read := func() int { return post("https://catalog.example", "/catalog/read") }
    return retryhelper.Run(read, 2, nil)
}
```

http.post(endpoint,route): int is a supplied HTTPS provider with a fixed idempotent application/lmx read body. The return value is the status of the semantic reply. The Ambassador is deployed separately from the client on the same host; this is stated in the shared deployment profile. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding. RetryLibrary is a custom application library from the accompanying implementation example, not a native builtin or a new Message guarantee. The client count includes the import and usage, while the full shared library code is counted separately and once for the two users. The module path example/retryhelper is the build-defined name of the displayed retryhelper package; it is not an external hidden dependency. The application retains endpoint/route in read and selects two attempts with no delay. The library calls read; the remote operation remains a synchronous semantic HTTP reply, not a wait for its own mailbox.

[Standalone listing](examples/go/045_ambassador.go)

## C#

```csharp
using PatternHelpers;
static int Ambassador(System.Func<string,string,int> post) {
    int Read() => post("https://catalog.example", "/catalog/read");
    return RetryLibrary.Run(Read, 2);
}
```

http.post(endpoint,route): int is a supplied HTTPS provider with a fixed idempotent application/lmx read body. The return value is the status of the semantic reply. The Ambassador is deployed separately from the client on the same host; this is stated in the shared deployment profile. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding. RetryLibrary is a custom application library from the accompanying implementation example, not a native builtin or a new Message guarantee. The client count includes the import and usage, while the full shared library code is counted separately and once for the two users. The PatternHelpers namespace contains the static RetryLibrary shown alongside it; the client application includes this implementation. The application retains endpoint/route in read and selects two attempts with no delay. The library calls read; the remote operation remains a synchronous semantic HTTP reply, not a wait for its own mailbox.

[Standalone listing](examples/csharp/045_ambassador.cs)

## LMX walkthrough

retry uses the shared algorithm with Http503 as an explicit policy and two attempts. Endpoint and route remain in read; the absence of a delay is expressed by simply omitting the argument. read obtains the installed provider through node\http, so intermediate calls do not replace it. The result retains the client's actual int profile. The asynchronous retryPost remains a different operation with a Message job and a separate lifecycle.

## Comparison

The synchronous 22-Nov contract: callbacks that complete in finite time, with retries only for status 503. All three clients use the fully displayed helper 097. Its implementation is counted separately once. The asynchronous retryPost/Polly/backoff examples from 23-Nov are retained separately and are not mixed with this contract. [Asynchronous counterpart](extended_comparisons/045_ambassador_async_comparision.md). The LMX implementation is shared and generic; the reference client retains the stated application profile. This does not assert equal full coverage of the standard libraries.

## Separate extended contract

[Generalized or asynchronous 23-Nov counterpart](extended_comparisons/045_ambassador_async_comparision.md). It is retained separately and is not included in the size of this primary row.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 220 | 8 |
| Go | 177 | 5 |
| C# | 167 | 5 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A local network proxy hides the remote endpoint and retry policy from its client.

**Separate implementation comparison:** [097. Retry Library — Implementation](097_retry_library_implementation_comparision.en.md)

**Scenario.** The client requests a catalog. The ambassador calls its configured endpoint: first status 503, then 200.

**Expected observation.** The client receives 200; the remote provider is called twice with the same endpoint and route.

**LMX.** retry uses the common algorithm with an explicit Http503 policy and two attempts. Endpoint and route remain in read; delay is omitted by ordinary argument rules. read accesses the installed provider through node\http across intermediate calls. The client's actual int result profile is preserved. Asynchronous retryPost remains a different Message job operation.

**Comparison.** The synchronous 22-Nov contract retries completed callbacks only on status 503. All clients use the complete helper in 097, counted once separately. The wider asynchronous 23-Nov comparison is retained separately. The LMX implementation is shared and generic; the foreign client retains its stated application profile. The source comparison does not equate the complete general-purpose library coverage.

**Scope and limitations.** Only a safe read is retried. TLS is not hand-implemented; authentication, backoff and metrics belong to the selected provider and policy.

### Dependencies and execution boundaries

- **LMX:** retry uses the common algorithm with an explicit Http503 policy and two attempts. Endpoint and route remain in read; delay is omitted by ordinary argument rules. read accesses the installed provider through node\http across intermediate calls. The client's actual int result profile is preserved. Asynchronous retryPost remains a different Message job operation.
- **Go:** http.post(endpoint,route): int is a supplied HTTPS provider carrying a fixed idempotent application/lmx read body. It returns semantic-response status. The ambassador is deployed separately from its client on the same host, as specified by the shared deployment profile. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness. RetryLibrary is an application library implemented in the companion example, not a native builtin or a new Message guarantee. Client counts include import and use; the complete shared library is counted separately and once for its two consumers. Module path example/retryhelper is the build-assigned path of the shown retryhelper package, not a hidden external dependency. The application keeps endpoint/route in read and chooses two attempts with no delay. The library invokes read; the remote operation remains a synchronous semantic HTTP reply, not a wait on the owner mailbox.
- **C#:** http.post(endpoint,route): int is a supplied HTTPS provider carrying a fixed idempotent application/lmx read body. It returns semantic-response status. The ambassador is deployed separately from its client on the same host, as specified by the shared deployment profile. This C# fragment uses supplied delegates; namespace and test entry are shared harness. RetryLibrary is an application library implemented in the companion example, not a native builtin or a new Message guarantee. Client counts include import and use; the complete shared library is counted separately and once for its two consumers. Namespace PatternHelpers contains the adjacent static RetryLibrary implementation, included by the client application. The application keeps endpoint/route in read and chooses two attempts with no delay. The library invokes read; the remote operation remains a synchronous semantic HTTP reply, not a wait on the owner mailbox.

## Sources

- [Microsoft Azure — Ambassador](https://learn.microsoft.com/en-us/azure/architecture/patterns/ambassador) — A local network intermediary hides the external endpoint and retry policy from the client.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
