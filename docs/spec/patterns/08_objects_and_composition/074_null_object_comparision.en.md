# 074. Null Object

A neutral implementation fulfills the same contract, removing the need for null checks in the client.

## Example

Perform work with value=10 and logging disabled through an object with empty behavior.

**Result** — 10; the logger is called once and does not modify state.

Empty behavior is valid only for optional logging. Such an object should not be used to conceal a required payment or write failure.

## LMX

```lmx
Silent:
    int: value
    write:
        return

Client:
    int: value
    @: log := @Silent\write
    return: int
    execute:
        log(value := value)
        return: value
    demo:
        return: execute(value := 10)
```

Call `Client\demo()`. Silent\write is an existing procedure method; neither initialized null-reference 0 nor uninit is substituted for it.

[Standalone listing](examples/lmx/074_null_object.lm3)

## Java

```java
import java.util.function.IntConsumer;
class Example {
    static final IntConsumer SILENT = value -> {};
    static int execute(int value, IntConsumer log) {
        log.accept(value);
        return value;
    }
    static int demo() { return execute(10, SILENT); }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/074_null_object.java)

## Python

```python
def silent(value):
    pass

def execute(value, log=silent):
    log(value)
    return value

def demo():
    return execute(10)
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/074_null_object.py)

## Comparison

A neutral callable is sufficient when the contract consists of a single operation. This is a functional implementation of Null Object, without requiring a separate class.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 139 | 13 |
| Java | 205 | 9 |
| Python | 98 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Special Case](https://martinfowler.com/eaaCatalog/specialCase.html) — A neutral object with the expected interface in place of null.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
