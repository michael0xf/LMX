# 079. Fluent Interface

API operations return a context for continuing a readable sequence.

## Example

Set the count to 3 and the price to 7 in one chain of calls, then obtain their product.

**Result** — 21; both setters return the original object.

One owner updates the settings sequentially. Both methods return the address of the same object.

## LMX

```lmx
Options:
    int: value count price
    return: @
    withCount:
        node\int\count := value
        return: @node
    withPrice:
        node\int\price := value
        return: @node

Demo:
    return: int
    run:
        @: options := Options\withCount(3)\withPrice(7)
        return: options\int\count * options\int\price
```

The first input is `value`. Both methods update fields through `node` and return the address of `Options`.

[Standalone listing](examples/lmx/079_fluent_interface.lm3)

## Java

```java
class Example {
    static class Options {
        int count, price;
        Options withCount(int value) { count = value; return this; }
        Options withPrice(int value) { price = value; return this; }
        int total() { return count * price; }
    }
    static int demo() { return new Options().withCount(3).withPrice(7).total(); }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/079_fluent_interface.java)

## Python

```python
class Options:
    def with_count(self, value):
        self.count = value
        return self
    def with_price(self, value):
        self.price = value
        return self
    def total(self):
        return self.count * self.price

def demo():
    return Options().with_count(3).with_price(7).total()
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/079_fluent_interface.py)

## LMX analysis

The first input is `value`. Both methods update fields through `node` and return the address of `Options`.

## Comparison

In all three versions the second method receives the object returned by the first. Reading the fields completes the LMX example.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 226 | 14 |
| Java | 251 | 9 |
| Python | 220 | 11 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Fluent Interface](https://martinfowler.com/bliki/FluentInterface.html) — A readable DSL-like API and returned context.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
