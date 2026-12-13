# 029. Lazy Load

Load a value on first access and retain a successful result.

## Example

Read holder.get twice; the loader returns 0. In a separate scenario, the first load throws an exception and the second returns 0.

**Result** — In the first scenario, the loader is called once. In the second, the error does not set loaded, so the second access retries loading.

Serialized access; thread safety does not follow from checking the flag twice. In LMX, a shared holder resides with its Message owner.

## LMX

```lmx
Holder:
    int: loaded := 0
    int: value := 0
    @: load
    return: int
    get:
        if: !node\int\loaded
            int: result := node\load()
            node\int\value := result
            node\int\loaded := 1
        return: node\int\value
```

loaded is separate from value: zero is a valid value, not absence. Changes to the stored holder go through node.

[Standalone listing](examples/lmx/029_lazy_load.lm3)

## Python

```python
class Holder:
    def __init__(self, load):
        self.load, self.loaded, self.value = load, False, 0
    def get(self):
        if not self.loaded:
            value = self.load()
            self.value, self.loaded = value, True
        return self.value
```

[Standalone listing](examples/python/029_lazy_load.py)

## C#

```csharp
using System;
public sealed class Holder(Func<int> load) {
    bool loaded;
    int value;
    public int Get() {
        if (!loaded) {
            int result=load();
            value=result;
            loaded=true;
        }
        return value;
    }
}
```

[Standalone listing](examples/csharp/029_lazy_load.cs)

## Comparison

All versions have the same marker and the same order: compute, store, then mark loaded.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 133 | 11 |
| Python | 176 | 8 |
| C# | 155 | 13 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Lazy Load](https://martinfowler.com/eaaCatalog/lazyLoad.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
