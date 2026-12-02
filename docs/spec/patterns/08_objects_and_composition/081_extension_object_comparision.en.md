# 081. Extension Object

An object provides a separate extension with an additional interface and access to its state.

## Common scenario

Attach a Report extension to Host(value=7); query it and obtain the doubled value, 14.

**Expected observation:** 14; Host identity is preserved.

**Comparison boundary:** Scenario core. One predefined extension point. Query before install returns null, and the caller must handle absence; an open type registry and ABI are not shown.

## LMX

```lmx
Host:
    int: value 7
    @: extension 0
    @: addon
    return: @
    install:
        node\extension := addon
        return: addon
    query:
        return: node\extension

Report:
    @: target @Host
    return: int
    render:
        return: target\value * 2

Demo:
    return: int
    run:
        Host\install(addon := @Report)
        @: report Host\query()
        return: report\render()
```

Call Demo\run(). Report stores an explicit target reference; storing a reference in Host does not make Host the parent of Report\render.

[Standalone listing](examples/lmx/081_extension_object.lm3)

## Java

```java
class Example {
    static class Host {
        int value = 7; Report extension;
        void install(Report addon) { extension = addon; }
        Report query() { return extension; }
    }
    record Report(Host target) { int render() { return target.value * 2; } }
    static int demo() {
        Host host = new Host(); host.install(new Report(host));
        return host.query().render();
    }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/081_extension_object.java)

## Python

```python
class Host:
    def __init__(self):
        self.value, self.extension = 7, None
    def install(self, addon):
        self.extension = addon
    def query(self):
        return self.extension

class Report:
    def __init__(self, target):
        self.target = target
    def render(self):
        return self.target.value * 2

def demo():
    host = Host()
    host.install(Report(host))
    return host.query().render()
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/081_extension_object.py)

## LMX analysis

Call Demo\run(). Report stores an explicit target reference; storing a reference in Host does not make Host the parent of Report\render.

## Comparison

An additional interface of a separate object is provided. This differs from replacing Host itself or assigning a new lexical owner to a method.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 257 | 21 |
| Java | 285 | 12 |
| Python | 308 | 16 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

An object exposes a separate extension with additional behavior and access to its state.

**Scenario.** Attach a Report extension to Host(value=7), query it, and obtain twice the value, 14.

**Expected observation.** 14; Host identity is preserved.

**LMX.** Call Demo\run(). Report has an explicit target reference; storing it in Host does not make Host the parent of Report\render.

**Comparison.** A separate object provides the additional interface. This differs from replacing Host or assigning a method a new lexical owner.

**Scope and limitations.** One pre-existing extension point. Query before install returns null and callers must handle absence; an open type registry and ABI are not shown.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). Report has an explicit target reference; storing it in Host does not make Host the parent of Report\render.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Java Design Patterns — Extension Objects](https://java-design-patterns.com/patterns/extension-objects/) — Implementation of a query for an additional interface and the extension's relationship to the object.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
