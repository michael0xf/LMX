# 077. Multiton

A single owner provides one stable instance per key.

## Example

A closed set of keys, 0 and 1. Two lookups of key 0 share the value=7 write; key 1 retains 0.

**Result** — 70.

A closed, eager registry with two keys. A lazy open dictionary, eviction, and process/cluster-wide uniqueness are not implemented.

## LMX

```lmx
First:
    int: value := 0

Second:
    int: value := 0

Registry:
    int: key
    return: @
    get:
        if: key = 0
            return: First
        return: Second

Demo:
    return: int
    run:
        First\int\value := 0
        Second\int\value := 0
        @:
            a := Registry\get(key := 0)
            b := Registry\get(key := 0)
            c := Registry\get(key := 1)
        a\int\value := 7
        return: b\int\value * 10 + c\int\value
```

Call `Demo\run()`. The uniqueness scope is a specific Registry within one Message; a graph copy or another Message may have its own set.

[Standalone listing](examples/lmx/077_multiton.lm3)

## Java

```java
class Example {
    static class Settings { int value; }
    static class Registry {
        final Settings first = new Settings(), second = new Settings();
        Settings get(int key) { return key == 0 ? first : second; }
    }
    static int demo() {
        Registry r = new Registry();
        Settings a = r.get(0), b = r.get(0), c = r.get(1);
        a.value = 7;
        return b.value * 10 + c.value;
    }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/077_multiton.java)

## Python

```python
class Settings:
    def __init__(self):
        self.value = 0

class Registry:
    def __init__(self):
        self.first, self.second = Settings(), Settings()
    def get(self, key):
        return self.first if key == 0 else self.second

def demo():
    registry = Registry()
    a, b, c = registry.get(0), registry.get(0), registry.get(1)
    a.value = 7
    return b.value * 10 + c.value
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/077_multiton.py)

## Comparison

Unlike Flyweight, these objects are mutable and identified by key, not by automatically interned contents.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 272 | 22 |
| Java | 283 | 13 |
| Python | 291 | 13 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java Design Patterns — Multiton](https://java-design-patterns.com/patterns/multiton/) — One instance per key, including a finite eager set.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
