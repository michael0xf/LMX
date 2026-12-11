# 046. Anti-Corruption Layer (ACL)

A translator preserves the domain model's meaning when accessing an external system.

## Example

Legacy returns a price of 12 in whole dollars; the new domain expects cents. For quantity=2, obtain 2400.

**Result** — 2400; 12 becomes 1200 exactly at the ACL boundary.

One currency and whole-dollar amounts without overflow. Exchange rates, fractional dollars, rounding, schema migration, and legacy errors require additional rules.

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

Call `Checkout\demo()`. The unit conversion is written explicitly; the original primitive int carries no automatic currency knowledge.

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

[Separate listing](examples/java/046_anti_corruption_layer.java)

## Go

```go
package main
func legacyDollars() int { return 12 }
func cents() int { return legacyDollars() * 100 }
func total(quantity int) int { return quantity * cents() }
func demo() int { return total(2) }
```

[Separate listing](examples/go/046_anti_corruption_layer.go)

## Comparison

The ACL handles semantic differences, rather than merely renaming a method. Moving Legacy behind HTTP does not change that responsibility; the transport adapter operates separately.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 165 | 15 |
| Java | 177 | 6 |
| Go | 162 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft — Anti-Corruption Layer](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) — Isolating different semantic models.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
