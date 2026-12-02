# 031. Specification

Combine predicates that are separate from the value being checked.

**Separate implementation comparison:** [095. Specification combinator — implementation](095_specification_combinator_implementation_comparision.en.md)

## Shared scenario

Combine nonnegative and below100 with AND; check -1,50,100.

**Expected observation:** The results are false,true,false. The right predicate is not called when the left returns false.

**Comparison boundary:** Library usage. Only int predicates without declared failures during value checking are shown. build does not run the checks in advance. SQL generation, serialization, and subsumption are excluded. This is an executable Specification, not satisfies. The short client and the complete combinator code are measured separately.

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

## LMX walkthrough

allOf builds a shared callable with the predicates' actual signature and short-circuit evaluation. Traversal, signature checking, and node construction reside in the core; there is no local both. The example uses two int predicates, but the builder accepts any finite number of compatible predicates. An empty set requires an explicitly supplied contract. build does not execute predicate bodies.

## Comparison

The original finite contract from 22-Nov and the short LMX client have been restored. The reference languages retain their natural standard facilities from 23-Nov. The narrow LMX implementation is shown separately; the more general algorithm from 23-Nov has a separate contract. The LMX implementation is shared and generic; the reference client retains the stated application profile. This does not assert equal full coverage of the standard libraries.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 218 | 12 |
| Python | 140 | 4 |
| C# | 274 | 10 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Compose predicates independently of their candidate values.

**Separate implementation comparison:** [095. Specification combinator — implementation](095_specification_combinator_implementation_comparision.en.md)

**Scenario.** Combine nonnegative and below100 with AND; test -1,50,100.

**Expected observation.** Results are false,true,false; the right predicate is skipped when the left is false.

**LMX.** allOf builds a callable with the predicates' actual signature and short-circuit evaluation. Traversal, signature admission and node construction belong to the core. This client uses two integer predicates, while the builder accepts any finite compatible collection; an empty collection requires an explicit contract. build does not execute predicate bodies.

**Comparison.** The finite 22-Nov contract and short LMX client are restored. Controls retain the natural standard facilities from 23-Nov. The narrow LMX implementation is shown separately; the wider 23-Nov algorithm has its own contract. The LMX implementation is shared and generic; the foreign client retains its stated application profile. The source comparison does not equate the complete general-purpose library coverage.

**Scope and limitations.** Only int predicates without declared evaluation failures are included. build does not evaluate them early. SQL generation, serialization, and subsumption are excluded. Executable Specification is distinct from satisfies. Client and complete combinator implementation are measured separately.

### Dependencies and execution boundaries

- **LMX:** allOf builds a callable with the predicates' actual signature and short-circuit evaluation. Traversal, signature admission and node construction belong to the core. This client uses two integer predicates, while the builder accepts any finite compatible collection; an empty collection requires an explicit contract. build does not execute predicate bodies.
- **Python:** Real builtin all with a lazy generator; no specification.py import.
- **C#:** Real Enumerable.All preserves short-circuit evaluation.

## Sources

- [Python all](https://docs.python.org/3/library/functions.html#all) — Official contract; independent implementations were written for the stated comparison boundary.
- [LINQ All](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.all) — Official contract; independent implementations were written for the stated comparison boundary.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
