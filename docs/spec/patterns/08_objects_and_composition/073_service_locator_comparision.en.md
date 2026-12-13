# 073. Service Locator

The client obtains a service through an explicitly chosen registry.

## Example

Use key 1 to obtain the source 42; an unknown key is routed to fallback 0.

**Result** — 42.

This minimum includes neither implementation replacement nor a dynamic dictionary. Adding a locator does not make the client's dependencies explicit in its signature.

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
    @: locator := @Locator
    return: int
    demo:
        @: service := locator\resolve(key := 1)
        return: service()
```

Call `Client\demo()`. Locator is a user-defined Structure explicitly accessible through DATA. It does not create a built-in process-global namespace.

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

## Comparison

Unlike DI, the client requests the specific service inside its own logic. All implementations use one fixed key and a defined fallback.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 224 | 19 |
| Java | 238 | 8 |
| Python | 151 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Service Locator versus Dependency Injection](https://martinfowler.com/articles/injection.html) — The author's comparison of locator and injection.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
