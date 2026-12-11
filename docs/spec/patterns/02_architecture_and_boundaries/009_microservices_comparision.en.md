# 009. Microservices

Services have their own deployment boundaries and communicate through a transport contract.

## Example

Checkout requests the cost of three units from Catalog using an endpoint and route; the fixture returns 30.

**Result** — One request to https://catalog.example/quote, quantity=3; a successful semantic reply contains 30.

Two separately launched services, an HTTP provider, codec/admission, and response mapping are required. This table counts only the core; physical independence, fault tolerance, and wire-contract versioning are not implemented by the listing.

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

[Separate listing](examples/go/009_microservices.go)

## Comparison

LMX already has an HTTP transport profile. Java/Go Exchange is the same explicitly excluded adapter. The shared external fixture passes quantity=3, checks endpoint/route, and calls catalog; this checks the business boundary, rather than proving network deployment.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 186 | 11 |
| Java | 241 | 7 |
| Go | 211 | 6 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [James Lewis and Martin Fowler — Microservices](https://martinfowler.com/articles/microservices.html) — Independent deployment and lightweight transport boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
