# 079. Fluent Interface

API operations return a context for continuing a readable sequence.

## Common scenario

In one expression, configure count=3 and price=7 through operands that return the same context, then obtain the product.

**Expected observation:** 21; both setters return the original object.

**Comparison boundary:** Scenario core. Exactly two binary setters and one sequential owner are compared. This is shared mutable configuration; a persistent builder and an arbitrary number of right-hand arguments are not promised. The example becomes more expressive even if the header increases the character count.

## LMX

```lmx
Options:
    copy: sys\OPERANDS_TEMPLATE
    int: count 0
    int: price 0
    return: @
    withCount:
        @: target \left
        target\count := \right
        return: target
    withPrice:
        @: target \left
        target\price := \right
        return: target

Demo:
    return: int
    run:
        import: Options
        @: options (@Options withCount 3) withPrice 7
        return: options\count * options\price
```

Call Demo\run(). sys\OPERANDS_TEMPLATE is a supplied DATA fragment from the Interpreter example; the copy line is counted. Mode 0 passes the prepared target and number. Each setter uses exactly one right-hand argument and returns the same reference; parentheses explicitly specify left grouping.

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

withCount and withPrice are ordinary methods with a shared DATA header obtained through copy: sys\OPERANDS_TEMPLATE. \left receives a reference to Options, and \right[0] receives the setting value. Returning target links two actual operand applications into a chain; this is neither special setter syntax nor a hidden configuration library.

## Comparison

LMX now shows the fluent chain itself in an expression; Java and Python use a method chain. All three mutate and return the same object instead of creating independent configuration variants. The shared operand header is counted through the copy line.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 280 | 19 |
| Java | 251 | 9 |
| Python | 220 | 11 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

API operations return a context so the interaction can continue fluently.

**Scenario.** Set count=3 and price=7 in one expression using operations that return the same context, then obtain the product.

**Expected observation.** 21; both setters return the original object.

**LMX.** withCount and withPrice are ordinary methods whose shared DATA header comes from copy: sys\OPERANDS_TEMPLATE. \left obtains the Options reference and \right[0] the setting value. Returning target connects two actual operator applications; no special setter syntax or hidden settings library is introduced.

**Comparison.** LMX now shows the fluent chain directly in an expression; Java and Python use method chaining. All three mutate and return the same object rather than create independent configuration values. The common operand header is accounted for by the copy line.

**Scope and limitations.** The comparison covers two binary setters and one serial owner. This is shared mutable configuration, not a persistent builder or an arbitrary variadic setter. The expression is more direct even if the header increases its character count.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). sys\OPERANDS_TEMPLATE is the supplied DATA fragment from Interpreter; its copy line is counted. Mode 0 supplies the prepared target and number. Each setter consumes exactly one right argument and returns the same reference; parentheses explicitly group the chain to the left.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Martin Fowler — Fluent Interface](https://martinfowler.com/bliki/FluentInterface.html) — A readable DSL-like API and returned context.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
