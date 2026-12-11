# 028. Identity Map

A single session returns one object for each key.

## Example

Call get(7) twice, then get(9); the loader creates a new object on each actual read.

**Result** — The loader is called twice. The two results for id=7 have the same identity; the object for id=9 is different.

A single sequential owner; a concurrent miss requires coordination. The application specifies invalidation between transactions and composite keys.

## LMX

```lmx
Session:
    @: cache
    @: load
    int: id
    return: @
    get:
        if: !cache\has(id)
            cache\set(id, load(id))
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

[Standalone listing](examples/csharp/028_identity_map.cs)

## Comparison

Python's dictionary, C# Dictionary, and the LMX map store references themselves. Copying the object on every get would defeat the pattern's purpose.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 98 | 9 |
| Python | 148 | 6 |
| C# | 245 | 12 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Identity Map](https://martinfowler.com/eaaCatalog/identityMap.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
