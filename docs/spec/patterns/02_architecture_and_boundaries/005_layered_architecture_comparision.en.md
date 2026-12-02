# 005. Layered Architecture

The presentation calls the application layer, which calls the data layer.

## Shared scenario

Calculate the cost of three units priced at 10 through three explicitly separated layers.

**Expected observation:** 30.

**Comparison scope:** The scenario's core. Physical separation across machines is unnecessary. Separate modules/build rules are required to prevent bypassing a layer at the project level.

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

Call Presentation\demo(). Structures define the layers and explicit downward dependencies. November 23 simplification: Same-named quantity uses ordinary autofill across the layer call.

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

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

[Separate listing](examples/java/005_layered_architecture.java)

## Go

```go
package main
func dataPrice() int { return 10 }
func applicationTotal(quantity int) int { return quantity * dataPrice() }
func presentationHandle(quantity int) int { return applicationTotal(quantity) }
func demo() int { return presentationHandle(3) }
```

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/005_layered_architecture.go)

## LMX walkthrough

Call Presentation\demo(). Structures define the layers and explicit downward dependencies. November 23 simplification: Same-named quantity uses ordinary autofill across the layer call.

## Comparison

The short example shows the application's dependency on concrete data; this deliberately differs from the dependency inversion in the next three patterns.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 195 | 16 |
| Java | 274 | 10 |
| Go | 217 | 5 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Presentation calls the application layer, which calls the data layer.

**Scenario.** Compute the cost of three units priced at 10 through three explicit layers.

**Expected observation.** 30.

**LMX.** Call Presentation\demo(). Structures represent layers and explicit downward dependencies.

**Comparison.** The application intentionally depends on concrete data, unlike dependency inversion in the following three patterns.

**Scope and limitations.** Physical tiers are not required. Separate modules/build rules are needed to forbid layer bypasses project-wide.

### Dependencies and execution boundaries

- **LMX:** Call Presentation\demo(). Structures represent layers and explicit downward dependencies.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Microsoft — N-tier architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier) — The distinction between logical layers and physical tiers.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
