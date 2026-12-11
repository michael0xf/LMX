# 005. Layered Architecture

The presentation calls the application layer, which calls the data layer.

## Example

Calculate the cost of three units priced at 10 through three explicitly separated layers.

**Result** — 30.

Physical separation across machines is unnecessary. Separate modules/build rules are required to prevent bypassing a layer at the project level.

## LMX

```lmx
Data:
    return: int
    price:
        return: 10

Application:
    int: quantity
    return: int
    total:
        return: quantity * Data\price()

Presentation:
    int: quantity
    return: int
    handle:
        return: Application\total(quantity)
    demo:
        return: handle(3)
```

Call `Presentation\demo()`. Structures define the layers and explicit downward dependencies. November 23 simplification: Same-named quantity uses ordinary autofill across the layer call.

[Separate listing](examples/lmx/005_layered_architecture.lm3)

## Java

```java
class Example {
    static class Data { static int price() { return 10; } }
    static class Application {
        static int total(int quantity) { return quantity * Data.price(); }
    }
    static class Presentation {
        static int handle(int quantity) { return Application.total(quantity); }
    }
    static int demo() { return Presentation.handle(3); }
}
```

[Separate listing](examples/java/005_layered_architecture.java)

## Go

```go
package main
func dataPrice() int { return 10 }
func applicationTotal(quantity int) int { return quantity * dataPrice() }
func presentationHandle(quantity int) int { return applicationTotal(quantity) }
func demo() int { return presentationHandle(3) }
```

[Separate listing](examples/go/005_layered_architecture.go)

## Comparison

The short example shows the application's dependency on concrete data; this deliberately differs from the dependency inversion in the next three patterns.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 195 | 16 |
| Java | 274 | 10 |
| Go | 217 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft — N-tier architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier) — The distinction between logical layers and physical tiers.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
