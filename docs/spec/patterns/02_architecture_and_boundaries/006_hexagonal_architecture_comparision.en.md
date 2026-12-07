# 006. Hexagonal Architecture (Ports and Adapters)

The application core receives external dependencies through ports.

## Shared scenario

One core calculates the cost of two units using price adapters of 10 and 12.

**Expected observation:** 20 + 24 = 44; the core remains unchanged when the adapter is replaced.

**Comparison scope:** The scenario's core. The adapters are in-memory. A real SQL/HTTP adapter must implement the same port with explicitly selected errors and lifetime.

## LMX

```lmx
Adapters:
    return: int
    memory:
        return: 10
    alternate:
        return: 12

Core:
    int: quantity
    @: price
    return: int
    quote:
        return: quantity * price()
    demo:
        return: quote(2, @Adapters\memory) + quote(2, @Adapters\alternate)
```

Call Core\demo(). price is an explicitly supplied callable; there is neither a global service locator nor lookup of an implementation by name.

[Separate listing](examples/lmx/006_hexagonal_architecture.lm3)

## Java

```java
import java.util.function.IntSupplier;
class Example {
    static int quote(int quantity, IntSupplier price) {
        return quantity * price.getAsInt();
    }
    static int memory() { return 10; }
    static int alternate() { return 12; }
    static int demo() { return quote(2, Example::memory) + quote(2, Example::alternate); }
}
```

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

[Separate listing](examples/java/006_hexagonal_architecture.java)

## Go

```go
package main
func quote(quantity int, price func() int) int { return quantity * price() }
func memory() int { return 10 }
func alternate() int { return 12 }
func demo() int { return quote(2, memory) + quote(2, alternate) }
```

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/006_hexagonal_architecture.go)

## LMX walkthrough

Call Core\demo(). price is an explicitly supplied callable; there is neither a global service locator nor lookup of an implementation by name.

## Comparison

In every language, the port has a ()→int contract and is called once. A functional port suffices; a separate adapter class is optional here.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 183 | 14 |
| Java | 264 | 9 |
| Go | 183 | 5 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

The application core receives external dependencies through ports.

**Scenario.** Use one core to price two units with adapters returning 10 and 12.

**Expected observation.** 20 + 24 = 44; replacing the adapter does not change the core.

**LMX.** Call Core\demo(). price is an explicitly supplied callable, not a global service locator or hidden name search.

**Comparison.** The port is ()→int and is called once in every language. A function is sufficient; a separate adapter class is optional.

**Scope and limitations.** These are in-memory adapters. A real SQL/HTTP adapter must implement the same port with explicit failure and lifetime rules.

### Dependencies and execution boundaries

- **LMX:** Call Core\demo(). price is an explicitly supplied callable, not a global service locator or hidden name search.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Alistair Cockburn — Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture) — The author's original article on ports and adapters.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
