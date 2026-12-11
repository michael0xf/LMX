# 072. Dependency Injection

The client receives a ready dependency from the application composition point.

## Example

One client reads a number from each of two supplied sources and doubles it. The sources return 5 and 7.

**Result** — 10 + 14 = 24.

The dependency scope is one client/call. A DI container, automatic scanning, lifetime scopes, and dependency cycles are outside the task.

## LMX

```lmx
Sources:
    return: int
    first:
        return: 5
    second:
        return: 7

Client:
    @: read
    return: int
    execute:
        return: read() * 2
    demo:
        return: execute(read := @Sources\first) + execute(read := @Sources\second)
```

Call `Client\demo()`. The named actual read explicitly specifies the dependency; this is neither implicit autofill nor a hidden registry.

[Standalone listing](examples/lmx/072_dependency_injection.lm3)

## Java

```java
import java.util.function.IntSupplier;
class Example {
    static class Client {
        final IntSupplier read;
        Client(IntSupplier read) { this.read = read; }
        int execute() { return read.getAsInt() * 2; }
    }
    static int demo() { return new Client(() -> 5).execute() + new Client(() -> 7).execute(); }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/072_dependency_injection.java)

## Python

```python
class Client:
    def __init__(self, read):
        self.read = read
    def execute(self):
        return self.read() * 2

def demo():
    return Client(lambda: 5).execute() + Client(lambda: 7).execute()
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/072_dependency_injection.py)

## Comparison

LMX shows injection at the call site; Java/Python show it through an object constructor. The source contract is the same: ()→int with no additional effects.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 165 | 13 |
| Java | 246 | 9 |
| Python | 154 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Inversion of Control Containers and Dependency Injection](https://martinfowler.com/articles/injection.html) — Separating configuration from dependency use.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
