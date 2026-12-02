# 028. Identity Map

A single session returns one object for each key.

## Shared scenario

Call get(7) twice, then get(9); the loader creates a new object on each actual read.

**Expected observation:** The loader is called twice. The two results for id=7 have the same identity; the object for id=9 is different.

**Comparison boundary:** Scenario core. A single sequential owner; a concurrent miss requires coordination. The application specifies invalidation between transactions and composite keys.

## LMX

```lmx
Session:
    @: cache
    @: load
    int: id
    return: @
    get:
        if: !cache\has(id)
            cache\set(id; load(id))
        return: cache\get(id)
```

cache is an explicit map with has/get/set; load is a supplied callable. The Identity Map belongs to one session or one Message, not to a hidden global registry.

[Standalone listing](examples/lmx/028_identity_map.lm3)

## Python

```python
class Session:
    def __init__(self, load): self.load, self.cache = load, {}
    def get(self, id):
        if id not in self.cache:
            self.cache[id] = self.load(id)
        return self.cache[id]
```

A single sequential owner; a concurrent miss requires coordination. The application specifies invalidation between transactions and composite keys.

[Standalone listing](examples/python/028_identity_map.py)

## C#

```csharp
using System;
using System.Collections.Generic;
public sealed class Session(Func<int,object> load) {
    readonly Dictionary<int,object> cache = new();
    public object Get(int id) {
        if (!cache.TryGetValue(id,out var value)) {
            value=load(id);
            cache.Add(id,value);
        }
        return value;
    }
}
```

A single sequential owner; a concurrent miss requires coordination. The application specifies invalidation between transactions and composite keys.

[Standalone listing](examples/csharp/028_identity_map.cs)

## LMX walkthrough

cache is an explicit map with has/get/set; load is a supplied callable. The Identity Map belongs to one session or one Message, not to a hidden global registry.

## Comparison

Python's dictionary, C# Dictionary, and the LMX map store references themselves. Copying the object on every get would defeat the pattern's purpose.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 98 | 9 |
| Python | 148 | 6 |
| C# | 245 | 12 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One session returns one object identity per key.

**Scenario.** Call get(7), get(7), get(9). The loader creates a fresh object on each real read.

**Expected observation.** The loader runs twice. Both results for 7 are the same object; the result for 9 differs.

**LMX.** cache supplies has/get/set; load is explicit. The identity map belongs to a session or one Message, never a hidden process registry.

**Comparison.** Each implementation stores references. Copying on every get would violate the identity requirement.

**Scope and limitations.** The owner is serial; concurrent misses need coordination. Cross-transaction invalidation and composite keys are application policy.

### Dependencies and execution boundaries

- **LMX:** cache supplies has/get/set; load is explicit. The identity map belongs to a session or one Message, never a hidden process registry.
- **Python:** The owner is serial; concurrent misses need coordination. Cross-transaction invalidation and composite keys are application policy.
- **C#:** The owner is serial; concurrent misses need coordination. Cross-transaction invalidation and composite keys are application policy.

## Sources

- [Martin Fowler — Identity Map](https://martinfowler.com/eaaCatalog/identityMap.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
