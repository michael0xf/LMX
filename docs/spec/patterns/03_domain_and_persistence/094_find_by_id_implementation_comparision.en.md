# 094. FindById — implementation

The shared findFirst returns a Maybe containing the first element that matches the supplied predicate.

**Usage examples:** [016. Repository](016_repository_comparision.en.md)

## Shared scenario

Scan an ordered sequence of records and return the first one with the required id, or absence.

**Expected observation:** For id 7, the original record 7 is returned; for a repeated id, the first is returned; an unknown id and an empty list yield absence.

**Comparison boundary:** Library implementation. LMX shows a shared algorithm with actual types and the original context. The reference implementations retain the explicitly specified application profile. Comparing a single profile does not imply equal library coverage or speed; the full cost also includes the shared dependencies and runtime of each language.

This is a standalone implementation comparison. All displayed code is counted here; the linked clients in other languages use actual library facilities. Shared runtime primitives and their boundaries are listed separately.

## LMX

```lmx
FxFindFirst:
    @: items
    @: accepts
    required: items accepts
    return: @
    findFirst:
        throws: copy(@FxThrows\predicate)
        @: heldItems items
        FxSeqInfo\get(heldItems)
        int: count length(heldItems)
        if: count = 0
            return: FxNone\none()
        @: heldAccepts accepts
        int: i 0
        while: i < count
            @: value FxSeqRead\read(heldItems; i)
            @: accepted FxApply\apply(heldAccepts; FxOne\make(value))
            if: FxSeqPredicate\truth(accepted) != 0
                return: FxSome\some(value := value)
            i += 1
        return: FxNone\none()
```

The exact current definition of FxFindFirst is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). The modified LMX source has not been executed.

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

## LMX walkthrough

The exact current definition of FxFindFirst is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). The modified LMX source has not been executed.

## Comparison

All three languages implement their own loop, id comparison, early return, and absence branch. Python next/filter and C# FirstOrDefault are not used to implement the helper. LMX and Python require the id field structurally; C# expresses the same required access through IIdentified. The generalized 23-Nov version is retained [separately](extended_comparisons/094_find_by_id_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[Generalized or asynchronous 23-Nov counterpart](extended_comparisons/094_find_by_id_implementation_generalized_comparision.md). It is retained separately and is not included in the size of this primary row.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 414 | 21 |
| Python | 68 | 5 |
| C# | 266 | 13 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Generic findFirst returns Maybe of the first element accepted by the supplied predicate.

**Usage examples:** [016. Repository](016_repository_comparision.en.md)

**Scenario.** Scan an ordered record sequence and return the first matching id or absence.

**Expected observation.** Id 7 returns its original record; duplicate ids return the first; unknown ids and empty sequences return absence.

**LMX.** The exact current FxFindFirst definitions are extracted from the common core. Clients use canonical names and explicit domain arguments. The dependency ledger accounts for shared definitions once; no local duplicate algorithm is introduced. The revised LMX source has not been executed.

**Comparison.** All implementations explicitly show their own loop, id comparison, early return, and absence branch. Python next/filter and C# FirstOrDefault are not used to implement the helper. LMX/Python require id structurally; C# exposes that required access through IIdentified. The wider 23-Nov contract remains in a separate comparison and does not replace this finite task.

**Scope and limitations.** LMX shows the common algorithm with actual types and original context. Foreign implementations retain the stated application profile. A comparison for one profile does not establish equal library coverage or speed; complete cost includes shared dependencies and each runtime.

### Dependencies and execution boundaries

- **LMX:** The exact current FxFindFirst definitions are extracted from the common core. Clients use canonical names and explicit domain arguments. The dependency ledger accounts for shared definitions once; no local duplicate algorithm is introduced. The revised LMX source has not been executed.
- **Python:** Complete lookup.py, using only for, field access, comparison, and return.
- **C#:** Complete ExampleLib.Records with the minimal Id contract; IEnumerable supplies basic traversal only, and search is implemented here.

## Sources

- [Martin Fowler — Repository](https://martinfowler.com/eaaCatalog/repository.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
