# 043. Backends for Frontends

Different frontends receive separate aggregation operations over a shared backend.

## Example

The backend provides a price of 12 and shipping of 3. The mobile screen shows the price; web checkout shows the total including shipping.

**Result** — Mobile returns 12 with one call; Web returns 15 with two.

Monetary amounts in the example are integer abstract units. A cache, independent contract versions, and partial failures of the two backend calls are not shown.

## LMX

```lmx
MobileBffMessage:
    @: backend
    return: int
    show:
        return: backend\price()

WebBffMessage:
    @: backend
    return: int
    checkout:
        return: backend\price() + backend\shipping()
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

backend.price(): int and backend.shipping(): int are a supplied client for the shared service; the HTTP profile completes the semantic reply before returning. The host publishes distinct frontend routes and deploys two BFF Messages; the response schema here is scalar.

[Standalone listing](examples/lmx/043_backends_for_frontends.lm3)

## Go

```go
type Catalog interface { Price() int; Shipping() int }
func Mobile(c Catalog) int { return c.Price() }
func Web(c Catalog) int { return c.Price() + c.Shipping() }
```

backend.price(): int and backend.shipping(): int are a supplied client for the shared service; the HTTP profile completes the semantic reply before returning. The host publishes distinct frontend routes and deploys two BFF Messages; the response schema here is scalar. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/043_backends_for_frontends.go)

## C#

```csharp
interface ICatalog { int Price(); int Shipping(); }
static int Mobile(ICatalog c) => c.Price();
static int Web(ICatalog c) => c.Price() + c.Shipping();
```

backend.price(): int and backend.shipping(): int are a supplied client for the shared service; the HTTP profile completes the semantic reply before returning. The host publishes distinct frontend routes and deploys two BFF Messages; the response schema here is scalar. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/043_backends_for_frontends.cs)

## Comparison

The distinction lies in frontend-specific aggregation and independent deployment boundaries. Neither a Message nor a short function by itself creates a complete BFF.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 146 | 10 |
| Go | 136 | 3 |
| C# | 130 | 3 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Backends for Frontends](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends) — Different frontends receive separate aggregation operations over a shared backend.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
