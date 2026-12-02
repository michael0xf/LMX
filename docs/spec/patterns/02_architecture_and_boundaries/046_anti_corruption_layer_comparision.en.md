# 046. Anti-Corruption Layer (ACL)

A translator preserves the domain model's meaning when accessing an external system.

## Shared scenario

Legacy returns a price of 12 in whole dollars; the new domain expects cents. For quantity=2, obtain 2400.

**Expected observation:** 2400; 12 becomes 1200 exactly at the ACL boundary.

**Comparison scope:** The scenario's core. One currency and whole-dollar amounts without overflow. Exchange rates, fractional dollars, rounding, schema migration, and legacy errors require additional rules.

## LMX

```lmx
Legacy:
    return: int
    dollars:
        return: 12

ACL:
    return: int
    cents:
        return: Legacy\dollars() * 100

Checkout:
    int: quantity
    return: int
    total:
        return: quantity * ACL\cents()
    demo:
        return: total(2)
```

Call Checkout\demo(). The unit conversion is written explicitly; the original primitive int carries no automatic currency knowledge.

[Separate listing](examples/lmx/046_anti_corruption_layer.lm3)

## Java

```java
class Example {
    static int legacyDollars() { return 12; }
    static int cents() { return legacyDollars() * 100; }
    static int total(int quantity) { return quantity * cents(); }
    static int demo() { return total(2); }
}
```

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

[Separate listing](examples/java/046_anti_corruption_layer.java)

## Go

```go
package main
func legacyDollars() int { return 12 }
func cents() int { return legacyDollars() * 100 }
func total(quantity int) int { return quantity * cents() }
func demo() int { return total(2) }
```

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/046_anti_corruption_layer.go)

## LMX walkthrough

Call Checkout\demo(). The unit conversion is written explicitly; the original primitive int carries no automatic currency knowledge.

## Comparison

The ACL handles semantic differences, rather than merely renaming a method. Moving Legacy behind HTTP does not change that responsibility; the transport adapter operates separately.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 165 | 15 |
| Java | 177 | 6 |
| Go | 162 | 5 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A translation boundary preserves domain meaning when accessing another system.

**Scenario.** Legacy returns a price of 12 whole dollars; the new domain expects cents. For quantity=2 obtain 2400.

**Expected observation.** 2400; 12 becomes 1200 exactly at the ACL boundary.

**LMX.** Call Checkout\demo(). Unit translation is explicit; a primitive int does not automatically know its currency.

**Comparison.** The ACL translates semantics, not just method names. Moving Legacy behind HTTP does not remove that responsibility; the transport adapter remains separate.

**Scope and limitations.** One currency and integral dollars without overflow. Exchange rates, fractions, rounding, schema migration, and legacy errors need extra rules.

### Dependencies and execution boundaries

- **LMX:** Call Checkout\demo(). Unit translation is explicit; a primitive int does not automatically know its currency.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Microsoft — Anti-Corruption Layer](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) — Isolating different semantic models.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
