# 076. Simple Factory

A single function selects and creates a concrete product based on an input discriminator.

## Example

Create two products, kind=0 and kind=1, with costs 5 and 9.

**Result** — The sum is 14; each call creates a separate product.

kind is limited to 0 and 1; other kind values use the second variant in this fixture. Memory/construction differs; only the task shown is measured.

## LMX

```lmx
Small:
    int: cost := 5

Large:
    int: cost := 9

Factory:
    int: kind
    return: @
    create:
        if: kind = 0
            return: (merge(@Small, ()))
        return: (merge(@Large, ()))

Demo:
    return: int
    run:
        @: a := Factory\create(kind := 0)
        @: b := Factory\create(kind := 1)
        return: a\int\cost + b\int\cost
```

Call `Demo\run()`. An explicit group assembles the copy fields into one new product. The product has no method, so the grouping container's separate slots do not create ambiguity about state ownership.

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

## Comparison

Product-type selection is encapsulated in a function. This is Simple Factory, without a virtual factory method or an Abstract Factory family.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 211 | 17 |
| Java | 155 | 5 |
| Python | 141 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java Design Patterns — Factory programmatic example](https://java-design-patterns.com/patterns/factory/) — The original catalog with a static product-selection function; specifically the simple-factory form of the example is used.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
