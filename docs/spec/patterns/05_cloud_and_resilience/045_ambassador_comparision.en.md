# 045. Ambassador

A local network intermediary hides the external endpoint and retry policy from the client.

**Separate implementation comparison:** [097. Retry Library — Implementation](097_retry_library_implementation_comparision.en.md)

## Example

The client requests the catalog. The Ambassador calls the specified endpoint: the first result is 503, the second is 200.

**Result** — The client receives 200; the external provider is called twice with the same endpoint/route.

The example retries only a safe read. TLS is not implemented manually; auth, backoff, and metrics are obligations of the selected provider/policy.

All clients in this narrow pair use the fully displayed shared component from the linked implementation row. It is counted separately once; the asynchronous library client has its own contract.

## LMX

```lmx
AmbassadorMessage:
    @: http
    return: int
    read:
        return: node\http\post("https://catalog.example" "/catalog/read")
    catalog:
        throws: copy(@FxThrows\call) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(@read, @Http503\retryOn, 2)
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

## Comparison

The synchronous contract: callbacks that complete in finite time, with retries only for status 503. All three clients use the fully displayed helper 097. Its implementation is counted separately once. The asynchronous retryPost/Polly/backoff examples from are retained separately and are not mixed with this contract. [Asynchronous counterpart](extended_comparisons/045_ambassador_async_comparision.md). The LMX implementation is shared and generic; the reference client retains the stated application profile. This does not assert equal full coverage of the standard libraries.

## Separate extended contract

[Generalized or asynchronous counterpart](extended_comparisons/045_ambassador_async_comparision.md). It is retained separately and is not included in the size of this primary row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 219 | 8 |
| Go | 177 | 5 |
| C# | 167 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Ambassador](https://learn.microsoft.com/en-us/azure/architecture/patterns/ambassador) — A local network intermediary hides the external endpoint and retry policy from the client.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
