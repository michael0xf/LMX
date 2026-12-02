# 073. Service Locator

The client obtains a service through an explicitly chosen registry.

## Common scenario

Use key 1 to obtain the source 42; an unknown key is routed to fallback 0.

**Expected observation:** 42.

**Comparison boundary:** Scenario core. This minimum includes neither implementation replacement nor a dynamic dictionary. Adding a locator does not make the client's dependencies explicit in its signature.

## LMX

```lmx
Services:
    return: int
    answer:
        return: 42
    fallback:
        return: 0

Locator:
    int: key
    return: @
    resolve:
        if: key = 1
            return: Services\answer
        return: Services\fallback

Client:
    @: locator @Locator
    return: int
    demo:
        @: service locator\resolve(key := 1)
        return: service()
```

Call Client\demo(). Locator is a user-defined Structure explicitly accessible through DATA. It does not create a built-in process-global namespace.

[Standalone listing](examples/lmx/073_service_locator.lm3)

## Java

```java
import java.util.function.IntSupplier;
class Example {
    static class Locator {
        IntSupplier resolve(int key) { return key == 1 ? () -> 42 : () -> 0; }
    }
    static int client(Locator locator) { return locator.resolve(1).getAsInt(); }
    static int demo() { return client(new Locator()); }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/073_service_locator.java)

## Python

```python
class Locator:
    def resolve(self, key):
        return (lambda: 42) if key == 1 else (lambda: 0)

def client(locator):
    return locator.resolve(1)()

def demo():
    return client(Locator())
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/073_service_locator.py)

## LMX analysis

Call Client\demo(). Locator is a user-defined Structure explicitly accessible through DATA. It does not create a built-in process-global namespace.

## Comparison

Unlike DI, the client requests the specific service inside its own logic. All implementations use one fixed key and a defined fallback.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 224 | 19 |
| Java | 238 | 8 |
| Python | 151 | 7 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

The client retrieves a service from an explicitly chosen registry.

**Scenario.** Resolve key 1 to a source returning 42; unknown keys use a fallback returning 0.

**Expected observation.** 42.

**LMX.** Call Client\demo(). Locator is a user Structure explicitly available through DATA, not a built-in process-global namespace.

**Comparison.** Unlike DI, the client requests the concrete service within its own logic. Every version uses one fixed key and a defined fallback.

**Scope and limitations.** Dynamic dictionaries and service replacement are outside this minimum. A locator does not make each service dependency explicit in the client signature.

### Dependencies and execution boundaries

- **LMX:** Call Client\demo(). Locator is a user Structure explicitly available through DATA, not a built-in process-global namespace.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Martin Fowler — Service Locator versus Dependency Injection](https://martinfowler.com/articles/injection.html) — The author's comparison of locator and injection.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
