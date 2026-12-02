# 077. Multiton

A single owner provides one stable instance per key.

## Common scenario

A closed set of keys, 0 and 1. Two lookups of key 0 share the value=7 write; key 1 retains 0.

**Expected observation:** 70.

**Comparison boundary:** Scenario core. A closed, eager registry with two keys. A lazy open dictionary, eviction, and process/cluster-wide uniqueness are not implemented.

## LMX

```lmx
First:
    int: value 0

Second:
    int: value 0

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
        First\value := 0
        Second\value := 0
        @: a Registry\get(key := 0)
        @: b Registry\get(key := 0)
        @: c Registry\get(key := 1)
        a\value := 7
        return: b\value * 10 + c\value
```

Call Demo\run(). The uniqueness scope is a specific Registry within one Message; a graph copy or another Message may have its own set.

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

## LMX analysis

Call Demo\run(). The uniqueness scope is a specific Registry within one Message; a graph copy or another Message may have its own set.

## Comparison

Unlike Flyweight, these objects are mutable and identified by key, not by automatically interned contents.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 246 | 21 |
| Java | 283 | 13 |
| Python | 291 | 13 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One owner provides one stable instance per key.

**Scenario.** For fixed keys 0 and 1, two reads of key 0 share a write of value=7; key 1 remains 0.

**Expected observation.** 70.

**LMX.** Call Demo\run(). Uniqueness is scoped to one Registry in one Message; copied graphs or other Messages can have another set.

**Comparison.** Unlike Flyweight, these objects are mutable and keyed, not automatically interned by content.

**Scope and limitations.** A fixed two-key eager registry. Lazy open dictionaries, eviction, and process/cluster-wide uniqueness are not implemented.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). Uniqueness is scoped to one Registry in one Message; copied graphs or other Messages can have another set.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Java Design Patterns — Multiton](https://java-design-patterns.com/patterns/multiton/) — One instance per key, including a finite eager set.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
