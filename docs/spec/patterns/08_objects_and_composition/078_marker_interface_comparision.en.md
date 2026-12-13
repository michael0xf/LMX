# 078. Marker Interface

A separate marker admits an object to an operation without adding behavioral methods.

## Example

Check a marked and an unmarked object; encode the result as accepted*10 + rejected.

**Result** — 10.

Metadata is not authorization. A structural marker must not be considered an unforgeable capability or a literal equivalent of a Java nominal marker.

## LMX

```lmx
Marker:
    auditable:

Marked:
    auditable:

Unmarked:
    int: value := 7

Check:
    @: item
    return: int
    accepts:
        return: satisfies(item, @Marker) != 0
    demo:
        return: accepts(item := @Marked) * 10 + accepts(item := @Unmarked)
```

Call `Check\demo()`. A nonempty structural template with a named auditable branch is used. A completely empty Structure would not distinguish the presence of a marker.

[Standalone listing](examples/lmx/078_marker_interface.lm3)

## Java

```java
class Example {
    interface Auditable {}
    static class Marked implements Auditable {}
    static class Unmarked { int value = 7; }
    static int accepts(Object item) { return item instanceof Auditable ? 1 : 0; }
    static int demo() { return accepts(new Marked()) * 10 + accepts(new Unmarked()); }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/078_marker_interface.java)

## Python

```python
class Auditable:
    pass

class Marked(Auditable):
    pass

class Unmarked:
    value = 7

def accepts(item):
    return int(isinstance(item, Auditable))

def demo():
    return accepts(Marked()) * 10 + accepts(Unmarked())
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/078_marker_interface.py)

## Comparison

Java and Python check nominal membership. LMX checks the explicitly required structure; another author can construct such a branch. The positive scenario matches, but the strength of the nominal guarantee differs.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 180 | 13 |
| Java | 238 | 7 |
| Python | 177 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Oracle — java.io.Serializable](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/Serializable.html) — An actual Java marker with no methods or fields of its own.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
