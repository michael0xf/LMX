# 029. Lazy Load

Load a value on first access and retain a successful result.

## Shared scenario

Read holder.get twice; the loader returns 0. In a separate scenario, the first load throws an exception and the second returns 0.

**Expected observation:** In the first scenario, the loader is called once. In the second, the error does not set loaded, so the second access retries loading.

**Comparison boundary:** Scenario core. Serialized access; thread safety does not follow from checking the flag twice. In LMX, a shared holder resides with its Message owner.

## LMX

```lmx
Holder:
    int: loaded 0
    int: value 0
    @: load
    return: int
    get:
        if: !node\loaded
            int: result node\load()
            node\value := result
            node\loaded := 1
        return: node\value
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

Serialized access; thread safety does not follow from checking the flag twice. In LMX, a shared holder resides with its Message owner.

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

Serialized access; thread safety does not follow from checking the flag twice. In LMX, a shared holder resides with its Message owner.

[Standalone listing](examples/csharp/029_lazy_load.cs)

## LMX walkthrough

loaded is separate from value: zero is a valid value, not absence. Changes to the stored holder go through node.

## Comparison

All versions have the same marker and the same order: compute, store, then mark loaded.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 133 | 11 |
| Python | 176 | 8 |
| C# | 155 | 13 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Load on first use and retain a successful value.

**Scenario.** Read twice when load returns zero. Separately test a failing first load followed by a successful zero.

**Expected observation.** The successful scenario loads once. A failed attempt leaves loaded false and can be retried.

**LMX.** loaded is separate from value because zero is valid. node updates the persistent holder fields.

**Comparison.** All versions compute first, store the result, then publish the loaded flag.

**Scope and limitations.** Access is serial. Two flag checks do not establish thread safety; a shared LMX holder is owned by a Message.

### Dependencies and execution boundaries

- **LMX:** loaded is separate from value because zero is valid. node updates the persistent holder fields.
- **Python:** Access is serial. Two flag checks do not establish thread safety; a shared LMX holder is owned by a Message.
- **C#:** Access is serial. Two flag checks do not establish thread safety; a shared LMX holder is owned by a Message.

## Sources

- [Martin Fowler — Lazy Load](https://martinfowler.com/eaaCatalog/lazyLoad.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
