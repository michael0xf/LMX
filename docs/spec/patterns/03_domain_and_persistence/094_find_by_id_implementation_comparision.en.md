# 094. FindById — implementation

The shared findFirst returns a Maybe containing the first element that matches the supplied predicate.

**Usage examples:** [016. Repository](016_repository_comparision.en.md)

## Example

Scan an ordered sequence of records and return the first one with the required id, or absence.

**Result** — For id 7, the original record 7 is returned; for a repeated id, the first is returned; an unknown id and an empty list yield absence.

LMX shows a shared algorithm with actual types and the original context. The reference implementations retain the explicitly specified application profile. Comparing a single profile does not imply equal library coverage or speed; the full cost also includes the shared dependencies and runtime of each language.

## LMX

```lmx
FxFindFirst:
    @: items accepts
    return: @
    findFirst:
        throws: copy(@FxThrows\predicate)
        @: heldItems := items
        FxSeqInfo\get(heldItems)
        int: count := length(heldItems)
        if: count = 0
            return: FxNone\none()
        @: heldAccepts := accepts
        int: i := 0
        while: i < count
            @:
                value := FxSeqRead\read(heldItems i)
                accepted := FxApply\apply(heldAccepts, FxOne\make(value))
            if: FxSeqPredicate\truth(accepted) != 0
                return: FxSome\some(value := value)
            i += 1
        return: FxNone\none()
```

The exact current definition of FxFindFirst is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md).

[Standalone listing](examples/lmx/094_find_by_id_implementation.lm3)

## Python

```python
def find_by_id(rows, id):
    for row in rows:
        if row.id == id:
            return row
    return None
```

Complete lookup.py; only for, field access, comparison, and return are used.

[Standalone listing](examples/python/094_find_by_id_implementation.py)

## C#

```csharp
#nullable enable
using System.Collections.Generic;
namespace ExampleLib {
    public interface IIdentified { int Id { get; } }
    public static class Records {
        public static T? FindById<T>(IEnumerable<T> rows, int id) where T : class, IIdentified {
            foreach (T row in rows) {
                if (row.Id == id) return row;
            }
            return null;
        }
    }
}
```

Complete ExampleLib.Records with a minimal Id contract; IEnumerable provides only basic traversal, and the search is written here.

[Standalone listing](examples/csharp/094_find_by_id_implementation.cs)

## Comparison

All three languages implement their own loop, id comparison, early return, and absence branch. Python next/filter and C# FirstOrDefault are not used to implement the helper. LMX and Python require the id field structurally; C# expresses the same required access through IIdentified. The generalized version is retained [separately](extended_comparisons/094_find_by_id_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[Generalized or asynchronous counterpart](extended_comparisons/094_find_by_id_implementation_generalized_comparision.md). It is retained separately and is not included in the size of this primary row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 400 | 20 |
| Python | 68 | 5 |
| C# | 266 | 13 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Repository](https://martinfowler.com/eaaCatalog/repository.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
