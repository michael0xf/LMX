# 031. Specification

Combine predicates that are separate from the value being checked.

**Separate implementation comparison:** [095. Specification combinator — implementation](095_specification_combinator_implementation_comparision.en.md)

## Example

Combine nonnegative and below100 with AND; check -1,50,100.

**Result** — The results are false,true,false. The right predicate is not called when the left returns false.

Only int predicates without declared failures during value checking are shown. build does not run the checks in advance. SQL generation, serialization, and subsumption are excluded. This is an executable Specification, not satisfies. The short client and the complete combinator code are measured separately.

LMX uses existing core facilities or an explicitly named compact group defined in the linked implementation comparison. Clients in other languages use actual language facilities or an installed library.

## LMX

```lmx
Predicates:
    int: value
    return: int
    nonnegative:
        return: value >= 0
    below100:
        return: value < 100

SpecificationExample:
    return: @
    build:
        throws: copy(@FxThrows\adapter)
        return: allOf(predicates := (Predicates\nonnegative; @Predicates\below100))
```

allOf builds a shared callable with the predicates' actual signature and short-circuit evaluation. Traversal, signature checking, and node construction reside in the core; there is no local both. The example uses two int predicates, but the builder accepts any finite number of compatible predicates. An empty set requires an explicitly supplied contract. build does not execute predicate bodies.

[Standalone listing](examples/lmx/031_specification.lm3)

## Python

```python
def nonnegative(value): return value >= 0
def below100(value): return value < 100

def build():
    return lambda value: all(p(value) for p in (nonnegative, below100))
```

The actual builtin all with a lazy generator is used; specification.py is not included.

[Standalone listing](examples/python/031_specification.py)

## C#

```csharp
using System;
using System.Linq;
public static class Specifications {
    public static bool Nonnegative(int value) => value >= 0;
    public static bool Below100(int value) => value < 100;
    public static Func<int,bool> Build() {
        Func<int,bool>[] checks = [Nonnegative, Below100];
        return value => checks.All(p => p(value));
    }
}
```

Actual Enumerable.All preserves short-circuit evaluation.

[Standalone listing](examples/csharp/031_specification.cs)

## Comparison

The first check rules out −1. Both checks accept 50. The second check rules out 100. The combined condition accepts values from 0 inclusive to 100 exclusive.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 218 | 12 |
| Python | 140 | 4 |
| C# | 274 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Python all](https://docs.python.org/3/library/functions.html#all) — Official contract; independent implementations were written for the stated comparison boundary.
- [LINQ All](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.all) — Official contract; independent implementations were written for the stated comparison boundary.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
