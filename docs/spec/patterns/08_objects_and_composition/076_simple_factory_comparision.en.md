# 076. Simple Factory

A single function selects and creates a concrete product based on an input discriminator.

## Common scenario

Create two products, kind=0 and kind=1, with costs 5 and 9.

**Expected observation:** The sum is 14; each call creates a separate product.

**Comparison boundary:** Scenario core. kind is limited to 0 and 1; other kind values use the second variant in this fixture. Memory/construction differs; only the task shown is measured.

## LMX

```lmx
Small:
    int: cost 5

Large:
    int: cost 9

Factory:
    int: kind
    return: @
    create:
        if: kind = 0
            return: (merge(@Small; ()))
        return: (merge(@Large; ()))

Demo:
    return: int
    run:
        @: a Factory\create(kind := 0)
        @: b Factory\create(kind := 1)
        return: a\cost + b\cost
```

Call Demo\run(). An explicit group assembles the copy fields into one new product. The product has no method, so the grouping container's separate slots do not create ambiguity about state ownership.

[Standalone listing](examples/lmx/076_simple_factory.lm3)

## Java

```java
class Example {
    record Product(int cost) {}
    static Product create(int kind) { return new Product(kind == 0 ? 5 : 9); }
    static int demo() { return create(0).cost() + create(1).cost(); }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/076_simple_factory.java)

## Python

```python
class Product:
    def __init__(self, cost):
        self.cost = cost

def create(kind):
    return Product(5 if kind == 0 else 9)

def demo():
    return create(0).cost + create(1).cost
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/076_simple_factory.py)

## LMX analysis

Call Demo\run(). An explicit group assembles the copy fields into one new product. The product has no method, so the grouping container's separate slots do not create ambiguity about state ownership.

## Comparison

Product-type selection is encapsulated in a function. This is Simple Factory, without a virtual factory method or an Abstract Factory family.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 211 | 17 |
| Java | 155 | 5 |
| Python | 141 | 7 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One function selects and creates a concrete product from an input discriminator.

**Scenario.** Create products of kinds 0 and 1 with costs 5 and 9.

**Expected observation.** Sum 14; each call creates a separate product.

**LMX.** Call Demo\run(). The explicit group collects copy’s fields into one new product. The product has no method, so grouping slots introduce no method-owner ambiguity.

**Comparison.** Product selection is encapsulated in a function. This is Simple Factory, without a virtual factory method or Abstract Factory family.

**Scope and limitations.** The fixture uses kinds 0 and 1; other kinds take the second branch. Allocation/construction differs; only the shown task is measured.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). The explicit group collects copy’s fields into one new product. The product has no method, so grouping slots introduce no method-owner ambiguity.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Java Design Patterns — Factory programmatic example](https://java-design-patterns.com/patterns/factory/) — The original catalog with a static product-selection function; specifically the simple-factory form of the example is used.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
