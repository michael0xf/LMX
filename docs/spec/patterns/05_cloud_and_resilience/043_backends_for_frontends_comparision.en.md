# 043. Backends for Frontends

Different frontends receive separate aggregation operations over a shared backend.

## Shared scenario

The backend provides a price of 12 and shipping of 3. The mobile screen shows the price; web checkout shows the total including shipping.

**Expected observation:** Mobile returns 12 with one call; Web returns 15 with two.

**Comparison boundary:** Protocol and ports. Monetary amounts in the example are integer abstract units. A cache, independent contract versions, and partial failures of the two backend calls are not shown.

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

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. backend.price(): int and backend.shipping(): int are a supplied client for the shared service; the HTTP profile completes the semantic reply before returning. The host publishes distinct frontend routes and deploys two BFF Messages; the response schema here is scalar.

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

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. backend.price(): int and backend.shipping(): int are a supplied client for the shared service; the HTTP profile completes the semantic reply before returning. The host publishes distinct frontend routes and deploys two BFF Messages; the response schema here is scalar.

## Comparison

The distinction lies in frontend-specific aggregation and independent deployment boundaries. Neither a Message nor a short function by itself creates a complete BFF.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 146 | 10 |
| Go | 136 | 3 |
| C# | 130 | 3 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Different frontends receive separate aggregation operations over a shared backend.

**Scenario.** The backend returns price 12 and shipping 3. Mobile shows the price; web checkout shows the delivered total.

**Expected observation.** Mobile returns 12 after one backend call; Web returns 15 after two.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. backend.price(): int and backend.shipping(): int are supplied clients of the shared service; the HTTP profile completes the semantic reply before return. The host publishes separate frontend routes and deploys two BFF Messages; this example uses scalar responses.

**Comparison.** The difference is frontend-specific aggregation and independent deployment boundaries. Neither a Message nor a short function alone creates a complete BFF.

**Scope and limitations.** Amounts are integer fixture units. Caching, independently versioned contracts and partial failure across the two backend calls are outside this core.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. backend.price(): int and backend.shipping(): int are supplied clients of the shared service; the HTTP profile completes the semantic reply before return. The host publishes separate frontend routes and deploys two BFF Messages; this example uses scalar responses.
- **Go:** backend.price(): int and backend.shipping(): int are supplied clients of the shared service; the HTTP profile completes the semantic reply before return. The host publishes separate frontend routes and deploys two BFF Messages; this example uses scalar responses. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** backend.price(): int and backend.shipping(): int are supplied clients of the shared service; the HTTP profile completes the semantic reply before return. The host publishes separate frontend routes and deploys two BFF Messages; this example uses scalar responses. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Backends for Frontends](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends) — Different frontends receive separate aggregation operations over a shared backend.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
