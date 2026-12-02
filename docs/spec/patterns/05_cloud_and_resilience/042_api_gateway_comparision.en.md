# 042. API Gateway

A single HTTP endpoint selects an explicit route to one of the internal services.

## Shared scenario

The input decoder converts /orders to route=1 and /stock to route=2. An unknown path receives 404.

**Expected observation:** Routes 1 and 2 call /orders/get and /stock/get, respectively; an unknown route does not call the provider.

**Comparison boundary:** Protocol and ports. TLS, authorization, body copying, and streaming are not shown. They remain obligations of the HTTP provider and admission in all three implementations.

## LMX

```lmx
GatewayMessage:
    int: route
    @: http
    return: int
    dispatch:
        if: route = 1
            return: http\post("https://orders.example"; "/orders/get")
        if: route = 2
            return: http\post("https://stock.example"; "/stock/get")
        return: 404
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. http.post(endpoint: string, route: string): int is the supplied HTTP provider: it encodes a fixed LMX body as application/lmx and returns the status of the synchronous semantic reply. URI decoding and the explicit route Table reside in the shared profile, not in magical method lookup.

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

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. http.post(endpoint: string, route: string): int is the supplied HTTP provider: it encodes a fixed LMX body as application/lmx and returns the status of the synchronous semantic reply. URI decoding and the explicit route Table reside in the shared profile, not in magical method lookup.

## Comparison

LMX already has an HTTP profile and admission; an application routing table is still required. The reference listings use the same transport contract.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 189 | 10 |
| Go | 227 | 9 |
| C# | 175 | 7 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One HTTP endpoint selects an explicit route to an internal service.

**Scenario.** Ingress maps /orders to route=1 and /stock to route=2. An unknown path receives 404.

**Expected observation.** Routes 1 and 2 invoke /orders/get and /stock/get respectively; an unknown route never invokes the provider.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. http.post(endpoint: string, route: string): int is a supplied provider that encodes the fixed LMX body as application/lmx and returns the synchronous semantic-response status. URI decoding and the explicit route Table belong to the shared profile, not magical method lookup.

**Comparison.** LMX already supplies the HTTP profile and admission model; an application route table is still needed. Control listings use the same transport contract.

**Scope and limitations.** TLS, authorization, body forwarding and streaming are not shown. They remain HTTP-provider and admission obligations in all three implementations.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. http.post(endpoint: string, route: string): int is a supplied provider that encodes the fixed LMX body as application/lmx and returns the synchronous semantic-response status. URI decoding and the explicit route Table belong to the shared profile, not magical method lookup.
- **Go:** http.post(endpoint: string, route: string): int is a supplied provider that encodes the fixed LMX body as application/lmx and returns the synchronous semantic-response status. URI decoding and the explicit route Table belong to the shared profile, not magical method lookup. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** http.post(endpoint: string, route: string): int is a supplied provider that encodes the fixed LMX body as application/lmx and returns the synchronous semantic-response status. URI decoding and the explicit route Table belong to the shared profile, not magical method lookup. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Gateway Routing](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing) — A single HTTP endpoint selects an explicit route to one of the internal services.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
