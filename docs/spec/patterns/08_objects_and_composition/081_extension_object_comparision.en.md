# 081. Extension Object

An object provides a separate extension with an additional interface and access to its state.

## Example

Attach a Report extension to Host(value=7); query it and obtain the doubled value, 14.

**Result** — 14; Host identity is preserved.

One predefined extension point. Query before install returns null, and the caller must handle absence; an open type registry and ABI are not shown.

## LMX

```lmx
Host:
    int: value := 7
    @:
        extension := 0
        addon
    return: @
    install:
        node\@\extension := addon
        return: addon
    query:
        return: node\@\extension

Report:
    @: target := @Host
    return: int
    render:
        return: target\int\value * 2

Demo:
    return: int
    run:
        Host\install(addon := @Report)
        @: report := Host\query()
        return: report\render()
```

Call `Demo\run()`. Report stores an explicit target reference; storing a reference in Host does not make Host the parent of Report\render.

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

## Comparison

An additional interface of a separate object is provided. This differs from replacing Host itself or assigning a new lexical owner to a method.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 271 | 22 |
| Java | 285 | 12 |
| Python | 308 | 16 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java Design Patterns — Extension Objects](https://java-design-patterns.com/patterns/extension-objects/) — Implementation of a query for an additional interface and the extension's relationship to the object.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
