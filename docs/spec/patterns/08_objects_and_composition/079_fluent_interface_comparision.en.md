# 079. Fluent Interface

API operations return a context for continuing a readable sequence.

## Example

In one expression, configure count=3 and price=7 through operands that return the same context, then obtain the product.

**Result** — 21; both setters return the original object.

Exactly two binary setters and one sequential owner are compared. This is shared mutable configuration; a persistent builder and an arbitrary number of right-hand arguments are not promised. The example becomes more expressive even if the header increases the character count.

## LMX

```lmx
Options:
    copy: sys\OPERANDS_TEMPLATE
    int: count := 0
    int: price := 0
    return: @
    withCount:
        @: target := \left
        target\int\count := \right
        return: target
    withPrice:
        @: target := \left
        target\int\price := \right
        return: target

Demo:
    return: int
    run:
        import: Options
        @: options := (@Options withCount 3) withPrice 7
        return: options\int\count * options\int\price
```

Call `Demo\run()`. sys\OPERANDS_TEMPLATE is a supplied DATA fragment from the Interpreter example; the copy line is counted. Mode 0 passes the prepared target and number. Each setter uses exactly one right-hand argument and returns the same reference; parentheses explicitly specify left grouping.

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

withCount and withPrice are ordinary methods with a shared DATA header obtained through copy: sys\OPERANDS_TEMPLATE. \left receives a reference to Options, and \right receives the setting value. Returning target links two actual operand applications into a chain; this is neither special setter syntax nor a hidden configuration library.

## Comparison

LMX now shows the fluent chain itself in an expression; Java and Python use a method chain. All three mutate and return the same object instead of creating independent configuration variants. The shared operand header is counted through the copy line.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 280 | 19 |
| Java | 251 | 9 |
| Python | 220 | 11 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Fluent Interface](https://martinfowler.com/bliki/FluentInterface.html) — A readable DSL-like API and returned context.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
