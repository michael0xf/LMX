# 009. Microservices

Services have their own deployment boundaries and communicate through a transport contract.

## Shared scenario

Checkout requests the cost of three units from Catalog using an endpoint and route; the fixture returns 30.

**Expected observation:** One request to https://catalog.example/quote, quantity=3; a successful semantic reply contains 30.

**Comparison scope:** Protocol and ports. Two separately launched services, an HTTP provider, codec/admission, and response mapping are required. This table counts only the core; physical independence, fault tolerance, and wire-contract versioning are not implemented by the listing.

## LMX

```lmx
Catalog:
    int: quantity
    return: int
    quote:
        return: quantity * 10

Checkout:
    int: quantity
    @: exchange
    return: int
    buy:
        return: exchange(endpoint := "https://catalog.example", route := "/quote", quantity := quantity)
```

Checkout\buy(quantity := 3, exchange := suppliedAdapter). The exchange(endpoint:Array<char>, route:Array<char>, quantity:int)→int port constructs a complete application/lmx document, performs an HTTP exchange, and then returns a successful semantic reply; it communicates failure through the ordinary agreed outcome. Catalog\quote runs in the Catalog owner's Message.

[Separate listing](examples/lmx/009_microservices.lm3)

## Java

```java
class Example {
    interface Exchange { int quote(String endpoint, String route, int quantity); }
    static int catalog(int quantity) { return quantity * 10; }
    static int buy(int quantity, Exchange exchange) {
        return exchange.quote("https://catalog.example", "/quote", quantity);
    }
}
```

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

[Separate listing](examples/java/009_microservices.java)

## Go

```go
package main
type Exchange func(endpoint, route string, quantity int) int
func catalog(quantity int) int { return quantity * 10 }
func buy(quantity int, exchange Exchange) int {
    return exchange("https://catalog.example", "/quote", quantity)
}
```

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/009_microservices.go)

## LMX walkthrough

Checkout\buy(quantity := 3, exchange := suppliedAdapter). The exchange(endpoint:Array<char>, route:Array<char>, quantity:int)→int port constructs a complete application/lmx document, performs an HTTP exchange, and then returns a successful semantic reply; it communicates failure through the ordinary agreed outcome. Catalog\quote runs in the Catalog owner's Message.

## Comparison

LMX already has an HTTP transport profile. Java/Go Exchange is the same explicitly excluded adapter. The shared external fixture passes quantity=3, checks endpoint/route, and calls catalog; this checks the business boundary, rather than proving network deployment.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 186 | 11 |
| Java | 241 | 7 |
| Go | 211 | 6 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Services have independent deployment boundaries and communicate through a transport contract.

**Scenario.** Checkout asks Catalog for three units through an endpoint and route; the fixture returns 30.

**Expected observation.** One request to https://catalog.example/quote with quantity=3; the successful semantic reply contains 30.

**LMX.** Call Checkout\buy(quantity := 3, exchange := suppliedAdapter). exchange(endpoint:Array<char>, route:Array<char>, quantity:int)→int forms a complete application/lmx document, performs HTTP exchange, and returns a successful semantic reply; failures follow the agreed ordinary exit. Catalog\quote executes in Catalog’s owning Message.

**Comparison.** LMX already has an HTTP transport profile. Java/Go Exchange is the same excluded adapter. A common external fixture supplies quantity=3, checks endpoint/route, and invokes catalog; this checks the business boundary, not network deployment.

**Scope and limitations.** Two separately launched services, an HTTP provider, codec/admission, and response mapping are required. Only the core is counted; deployment independence, resilience, and wire-versioning are not implemented by the listing.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** Call Checkout\buy(quantity := 3, exchange := suppliedAdapter). exchange(endpoint:Array<char>, route:Array<char>, quantity:int)→int forms a complete application/lmx document, performs HTTP exchange, and returns a successful semantic reply; failures follow the agreed ordinary exit. Catalog\quote executes in Catalog’s owning Message.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [James Lewis and Martin Fowler — Microservices](https://martinfowler.com/articles/microservices.html) — Independent deployment and lightweight transport boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
