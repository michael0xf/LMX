# 078. Marker Interface

A separate marker admits an object to an operation without adding behavioral methods.

## Common scenario

Check a marked and an unmarked object; encode the result as accepted*10 + rejected.

**Expected observation:** 10.

**Comparison boundary:** Scenario core. Metadata is not authorization. A structural marker must not be considered an unforgeable capability or a literal equivalent of a Java nominal marker.

## LMX

```lmx
Marker:
    auditable:

Marked:
    auditable:

Unmarked:
    int: value 7

Check:
    @: item
    return: int
    accepts:
        return: satisfies(item, @Marker) != 0
    demo:
        return: accepts(item := @Marked) * 10 + accepts(item := @Unmarked)
```

Call Check\demo(). A nonempty structural template with a named auditable branch is used. A completely empty Structure would not distinguish the presence of a marker.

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

## LMX analysis

Call Check\demo(). A nonempty structural template with a named auditable branch is used. A completely empty Structure would not distinguish the presence of a marker.

## Comparison

Java and Python check nominal membership. LMX checks the explicitly required structure; another author can construct such a branch. The positive scenario matches, but the strength of the nominal guarantee differs.

### Minor notation variants

Positional arguments can be written as named arguments, and a Boolean return can be expressed using if/return. Such local changes to notation and calls to leaf methods already shown are not repeated as complete listings.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 178 | 13 |
| Java | 238 | 7 |
| Python | 177 | 10 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A separate marker admits an object without adding behavioral methods.

**Scenario.** Check a marked and an unmarked object; encode accepted*10 + rejected.

**Expected observation.** 10.

**LMX.** Call Check\demo(). A nonempty structural requirement contains a named auditable branch. An entirely empty Structure would not distinguish the marker.

**Comparison.** Java and Python check nominal membership. LMX checks an explicit structure that another author can reproduce. The positive scenario matches, but nominal guarantees differ.

**Scope and limitations.** Metadata is not authority. A structural marker is neither an unforgeable capability nor a literal Java nominal-marker equivalent.

### Dependencies and execution boundaries

- **LMX:** Call Check\demo(). A nonempty structural requirement contains a named auditable branch. An entirely empty Structure would not distinguish the marker.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Oracle — java.io.Serializable](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/Serializable.html) — An actual Java marker with no methods or fields of its own.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
