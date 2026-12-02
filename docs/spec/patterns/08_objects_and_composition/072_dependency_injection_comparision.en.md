# 072. Dependency Injection

The client receives a ready dependency from the application composition point.

## Common scenario

One client reads a number from each of two supplied sources and doubles it. The sources return 5 and 7.

**Expected observation:** 10 + 14 = 24.

**Comparison boundary:** Scenario core. The dependency scope is one client/call. A DI container, automatic scanning, lifetime scopes, and dependency cycles are outside the task.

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

Call Client\demo(). The named actual read explicitly specifies the dependency; this is neither implicit autofill nor a hidden registry.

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

## LMX analysis

Call Client\demo(). The named actual read explicitly specifies the dependency; this is neither implicit autofill nor a hidden registry.

## Comparison

LMX shows injection at the call site; Java/Python show it through an object constructor. The source contract is the same: ()→int with no additional effects.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 165 | 13 |
| Java | 246 | 9 |
| Python | 154 | 7 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

The composition root supplies a ready dependency to the client.

**Scenario.** One client reads and doubles values from two supplied sources returning 5 and 7.

**Expected observation.** 10 + 14 = 24.

**LMX.** Call Client\demo(). The named actual read explicitly supplies a dependency; this is neither implicit autofill nor a hidden registry.

**Comparison.** LMX uses call injection; Java/Python use constructor injection. The source contract is the same: ()→int with no additional effects.

**Scope and limitations.** A dependency belongs to one client/call. DI containers, scanning, lifetime scopes, and dependency cycles are excluded.

### Dependencies and execution boundaries

- **LMX:** Call Client\demo(). The named actual read explicitly supplies a dependency; this is neither implicit autofill nor a hidden registry.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Martin Fowler — Inversion of Control Containers and Dependency Injection](https://martinfowler.com/articles/injection.html) — Separating configuration from dependency use.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
