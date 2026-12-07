# 016. Repository

The domain collection interface hides how objects are retrieved.

**Separate implementation comparison:** [094. FindById — implementation](094_find_by_id_implementation_comparision.en.md)

## Shared scenario

The repository receives two already materialized records: id=7, cents=100 and id=9, cents=250. Find id=9, then the missing id=10.

**Expected observation:** The first lookup returns the original object with id=9; the second returns absence. The search itself does not create a new instance.

**Comparison boundary:** Library usage. An in-memory sequence, matching a single integer id and choosing the first record for duplicates. The original object is returned, not a snapshot. This is not a general LINQ engine, an ORM, or a database index. The client's dataclass/record describes the Account fields; the search algorithm is implemented separately and in full.

LMX uses existing core facilities or an explicitly named compact group defined in the linked implementation comparison. Clients in other languages use actual language facilities or an installed library.

## LMX

```lmx
Repository:
    []@: rows
    int: id
    return: @
    Match:
        int: id
        @: row
        return: int
        accepts:
            return: row\id = id
    ---
    find:
        throws: copy(@FxThrows\predicate) copy(@partial\throws)
        @: found findFirst(rows, partial(@Match\accepts, (id)))
        if: found\present != 0
            return: \found\value
        @: missing 0
        return: missing
```

findFirst performs the single shared search; the local Match defines only domain-specific id equality. id is the explicit first input of Match; partial binds it before passing the unary predicate to findFirst. The shared search is not restricted by the key type. Maybe is explicitly converted to the client's previous contract: the original reference on success and a null reference on absence. The traversal body is not repeated in the client.

[Standalone listing](examples/lmx/016_repository.lm3)

## Python

```python
from dataclasses import dataclass

@dataclass
class Account:
    id: int
    cents: int

class Repository:
    def __init__(self, rows): self.rows = rows
    def find(self, id): return next((row for row in self.rows if row.id == id), None)
```

Actual dataclass and next(generator, default) are used. Implementation 094 is not imported.

[Standalone listing](examples/python/016_repository.py)

## C#

```csharp
#nullable enable
using System.Collections.Generic;
using System.Linq;
public sealed record Account(int Id, int Cents);
public sealed class Repository(IReadOnlyList<Account> rows) {
    public Account? Find(int id) => rows.FirstOrDefault(row => row.Id == id);
}
```

Actual LINQ FirstOrDefault; Account retains the Id and Cents fields.

[Standalone listing](examples/csharp/016_repository.cs)

## LMX walkthrough

findFirst performs the single shared search; the local Match defines only domain-specific id equality. id is the explicit first input of Match; partial binds it before passing the unary predicate to findFirst. The shared search is not restricted by the key type. Maybe is explicitly converted to the client's previous contract: the original reference on success and a null reference on absence. The traversal body is not repeated in the client.

## Comparison

The original finite contract from 22-Nov and the short LMX client have been restored. The reference languages retain their natural standard facilities from 23-Nov. The narrow LMX implementation is shown separately; the more general algorithm from 23-Nov has a separate contract. The LMX implementation is shared and generic; the reference client retains the stated application profile. This does not assert equal full coverage of the standard libraries.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 258 | 18 |
| Python | 189 | 8 |
| C# | 227 | 7 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Domain collection access hides retrieval details.

**Separate implementation comparison:** [094. FindById — implementation](094_find_by_id_implementation_comparision.en.md)

**Scenario.** Use two materialized accounts (7,100) and (9,250); find 9 and then missing 10.

**Expected observation.** Return the existing account 9, then absence; do not create a second instance.

**LMX.** findFirst performs the shared search; local Match supplies only the domain id predicate. Match declares id as its first input; partial binds that explicit prefix before supplying the unary predicate to findFirst. The generic search does not restrict the key type. The client explicitly converts Maybe to its established result: the original reference or a null reference, with no copied traversal.

**Comparison.** The finite 22-Nov contract and short LMX client are restored. Controls retain the natural standard facilities from 23-Nov. The narrow LMX implementation is shown separately; the wider 23-Nov algorithm has its own contract. The LMX implementation is shared and generic; the foreign client retains its stated application profile. The source comparison does not equate the complete general-purpose library coverage.

**Scope and limitations.** This is an in-memory sequence matched by one integer id, returning the first duplicate. The original object is returned, not a snapshot. It is not a LINQ engine, ORM, or database index. Client dataclass/record declarations describe Account fields; the complete search algorithm is separately implemented.

### Dependencies and execution boundaries

- **LMX:** findFirst performs the shared search; local Match supplies only the domain id predicate. Match declares id as its first input; partial binds that explicit prefix before supplying the unary predicate to findFirst. The generic search does not restrict the key type. The client explicitly converts Maybe to its established result: the original reference or a null reference, with no copied traversal.
- **Python:** Uses real dataclass and next(generator, default); implementation094 is not imported.
- **C#:** Real LINQ FirstOrDefault; Account retains both Id and Cents.

## Sources

- [Python next](https://docs.python.org/3/library/functions.html#next) — Official contract; independent implementations were written for the stated comparison boundary.
- [LINQ FirstOrDefault](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.firstordefault) — Official contract; independent implementations were written for the stated comparison boundary.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
