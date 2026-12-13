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
        return: node\@\http\post("https://catalog.example" "/catalog/read")
    catalog:
        throws: copy(@FxThrows\call) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(@read, @Http503\retryOn, 2)
```

`read` holds the service address and request path. It accesses the installed HTTP provider through `node\http`, so intermediate calls use the same dependency.

`catalog` selects the policy: at most two attempts, retrying only after 503. No delay is supplied. The client therefore chooses the service and policy, while the shared `retry` performs the loop.

[Standalone listing](examples/lmx/045_ambassador.lm3)

## Go

```go
import "example/retryhelper"
func Ambassador(post func(string, string) int) int {
    read := func() int { return post("https://catalog.example", "/catalog/read") }
    return retryhelper.Run(read, 2, nil)
}
```

The `read` closure retains the service address and request path. `example/retryhelper` receives this action, a two-attempt limit and `nil` for the delay. The supplied `post` function performs a safe synchronous HTTPS read and returns its response status.

[Standalone listing](examples/go/045_ambassador.go)

## C#

```csharp
using PatternHelpers;
static int Ambassador(System.Func<string,string,int> post) {
    int Read() => post("https://catalog.example", "/catalog/read");
    return RetryLibrary.Run(Read, 2);
}
```

The local `Read` method retains the service address and request path. `RetryLibrary` in `PatternHelpers` calls it at most twice. The supplied `post` delegate performs a safe synchronous HTTPS read and returns its response status.

[Standalone listing](examples/csharp/045_ambassador.cs)

## Comparison

All three clients use the shared component [097](097_retry_library_implementation_comparision.en.md). Each call completes synchronously; only status 503 permits a retry. The complete component is shown and counted separately once.

A later reply message is covered by the [asynchronous example](extended_comparisons/045_ambassador_async_comparision.md).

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
