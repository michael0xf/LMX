# 042. API Gateway

A single HTTP endpoint selects an explicit route to one of the internal services.

## Example

The input decoder converts /orders to route=1 and /stock to route=2. An unknown path receives 404.

**Result** — Routes 1 and 2 call /orders/get and /stock/get, respectively; an unknown route does not call the provider.

TLS, authorization, body copying, and streaming are not shown. They remain obligations of the HTTP provider and admission in all three implementations.

## LMX

```lmx
GatewayMessage:
    int: route
    @: http
    return: int
    dispatch:
        if: route = 1
            return: http\post("https://orders.example" "/orders/get")
        if: route = 2
            return: http\post("https://stock.example" "/stock/get")
        return: 404
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

http.post(endpoint: string, route: string): int is the supplied HTTP provider: it encodes a fixed LMX body as application/lmx and returns the status of the synchronous semantic reply. URI decoding and the explicit route Table reside in the shared profile, not in magical method lookup.

[Standalone listing](examples/lmx/042_api_gateway.lm3)

## Go

```go
func Route(id int, post func(string, string) int) int {
    routes := map[int][2]string{
        1: {"https://orders.example", "/orders/get"},
        2: {"https://stock.example", "/stock/get"},
    }
    target, ok := routes[id]
    if !ok { return 404 }
    return post(target[0], target[1])
}
```

http.post(endpoint: string, route: string): int is the supplied HTTP provider: it encodes a fixed LMX body as application/lmx and returns the status of the synchronous semantic reply. URI decoding and the explicit route Table reside in the shared profile, not in magical method lookup. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/042_api_gateway.go)

## C#

```csharp
static int Route(int id, System.Func<string,string,int> post) {
    return id switch {
        1 => post("https://orders.example", "/orders/get"),
        2 => post("https://stock.example", "/stock/get"),
        _ => 404
    };
}
```

http.post(endpoint: string, route: string): int is the supplied HTTP provider: it encodes a fixed LMX body as application/lmx and returns the status of the synchronous semantic reply. URI decoding and the explicit route Table reside in the shared profile, not in magical method lookup. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/042_api_gateway.cs)

## Comparison

LMX already has an HTTP profile and admission; an application routing table is still required. The reference listings use the same transport contract.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 187 | 10 |
| Go | 227 | 9 |
| C# | 175 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Gateway Routing](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing) — A single HTTP endpoint selects an explicit route to one of the internal services.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
